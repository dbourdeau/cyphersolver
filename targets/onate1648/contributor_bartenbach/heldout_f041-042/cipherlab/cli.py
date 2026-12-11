"""Command-line entry point:  python -m cipherlab <command> ...

  triage      fingerprint a transcription and suggest cipher types
  synth       make a synthetic cipher (with its key) from plaintext
  train-lm    build an n-gram language model from a corpus
  solve       attack a substitution / homophonic cipher; writes a run folder
  benchmark   blind-solve synthetic ciphers to measure what the solver can do
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import benchmark, ingest, languages, runlog, stats, synth
from .langmodel import NgramModel
from .solvers.substitution import solve


def _parse_merge(s: str | None) -> dict[str, str] | None:
    # "J=I,V=U" -> {"J": "I", "V": "U"}
    if not s:
        return None
    return dict(pair.split("=") for pair in s.split(","))


def cmd_triage(a):
    ct = ingest.load(a.file, mode=a.mode, group=a.group)
    freq = NgramModel.load(a.model).letter_freq if a.model else None
    report = stats.triage(ct, freq)
    print(json.dumps(report, indent=2, default=str) if a.json else stats.format_report(report))


def cmd_synth(a):
    text = Path(a.plaintext).read_text(encoding="utf-8")
    plain = synth.normalize(text)[a.offset:a.offset + a.length]
    kw = {}
    if a.kind == "homophonic":
        kw["n_symbols"] = a.symbols
    elif a.kind in ("transposition", "vigenere"):
        kw["key_len"] = a.key_len
    tokens, key = synth.make(a.kind, plain, seed=a.seed, **kw)
    out = Path(a.out)
    out.write_text(synth.to_file_text(tokens, key), encoding="utf-8")
    key["plaintext"] = plain
    out.with_suffix(".key.json").write_text(json.dumps(key, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {out} and {out.with_suffix('.key.json')} ({len(tokens)} symbols)")


def _train_one(corpus: Path, out: Path, order: int, alphabet: str, merge, holdout: float, lang: str | None):
    text = corpus.read_text(encoding="utf-8", errors="replace")
    model, held = NgramModel.train(text, order=order, alphabet=alphabet, merge=merge,
                                   source=corpus.name, holdout=holdout)
    model.meta["language"] = lang
    out.parent.mkdir(parents=True, exist_ok=True)
    model.save(out)
    out.with_suffix(".heldout.txt").write_text(held, encoding="utf-8")
    return model


def cmd_train(a):
    langs = list(languages.registry()["languages"]) if a.lang == "all" else ([a.lang] if a.lang else [])
    if langs:
        for lang in langs:
            pre = languages.preset(lang)
            corpus = languages.CORPORA_DIR / f"{lang}.txt"
            if not corpus.exists():
                print(f"skip {lang}: {corpus} missing (run scripts/fetch_corpora.py)", file=sys.stderr)
                continue
            m = _train_one(corpus, languages.model_path(lang, a.order), a.order,
                           a.alphabet or pre["alphabet"], _parse_merge(a.merge) or pre["merge"], a.holdout, lang)
            print(f"{lang}: {pre['name']:<40} alphabet={m.alphabet} ({m.size})  train={m.meta['train_chars']:,}  "
                  f"ref/char={m.meta.get('ref_score_per_char', 0):.3f}")
        return
    if not (a.corpus and a.out):
        sys.exit("give --lang, or a corpus path and --out")
    m = _train_one(Path(a.corpus), Path(a.out), a.order, a.alphabet or synth.ALPHABET, _parse_merge(a.merge),
                   a.holdout, None)
    print(json.dumps(m.meta, indent=2))


def _resolve_models(a) -> dict[str, Path]:
    if a.model:
        return {Path(a.model).stem: Path(a.model)}
    avail = languages.available_models()
    if not avail:
        sys.exit("no models found: run  python -m cipherlab train-lm --lang all")
    if a.lang in (None, "auto"):
        return avail
    wanted = a.lang.split(",")
    missing = [l for l in wanted if l not in avail]
    if missing:
        sys.exit(f"no model for {missing}; available: {sorted(avail)}")
    return {l: avail[l] for l in wanted}


def _parse_fix(spec: str | None) -> dict[str, str]:
    """Anchors: 'S1=E,114=#' or a JSON file {"symbol": "value"}."""
    if not spec:
        return {}
    if spec.endswith(".json"):
        data = json.loads(Path(spec).read_text(encoding="utf-8"))
        if "entries" in data:          # a key file from `crib`: use its confident entries
            from . import keyfile
            return keyfile.as_fixed(data)
        return data
    return dict(item.split("=", 1) for item in spec.split(","))


def _solve_kwargs(a) -> dict:
    return {"seed": a.seed, "restarts": a.restarts, "iterations": a.iterations, "mode": a.solver_mode,
            "kl_weight": a.kl_weight, "t_start": a.t_start, "units": a.units, "fixed": _parse_fix(a.fix),
            "syllable_cost": a.syllable_cost, "gap_cost": a.gap_cost}


def _settings(a) -> dict:
    kw = _solve_kwargs(a)
    kw["ordered"] = getattr(a, "ordered", False)
    kw["lexicon_size"] = getattr(a, "lexicon_size", None)
    return kw


def cmd_solve(a):
    models = _resolve_models(a)
    if len(models) > 1:
        return _solve_multi(a, models)
    (label, path), = models.items()
    a.model = str(path)
    ct = ingest.load_many(a.files, mode=a.mode, group=a.group)
    model = NgramModel.load(a.model)
    ids, symbols = ct.to_ids()
    run = runlog.start_run(a.name or Path(a.files[0]).stem, {
        "command": "solve", "input": [str(f) for f in a.files], "input_sha256": ct.sha256(),
        "symbols": len(symbols), "length": len(ct.cipher_tokens), "model": str(a.model), "model_meta": model.meta,
        "settings": _settings(a),
    }, root=a.runs)

    def progress(r, score, preview):
        print(f"  restart {r:>2}  score {score:10.1f}  {preview}", file=sys.stderr)

    if a.ordered:
        res = _solve_ordered(a, ids, symbols, model, progress)
    else:
        res = solve(ids, symbols, model, progress=progress, **_solve_kwargs(a))
    (run / "plaintext.txt").write_text(res.plaintext + "\n", encoding="utf-8")
    runlog.write_json(run / "result.json", res.__dict__)
    fit = f"{res.fit:.3f}" if res.fit else "n/a"
    mode = "onepart" if a.ordered else res.mode
    print(f"\nmode={mode}  score/char={res.score_per_char:.3f}  fit={fit}  ({res.seconds:.1f}s)")
    print(res.plaintext[:600])
    print(f"\nrun saved to {run}")


def _solve_ordered(a, ids, symbols, model, progress):
    """One-part (alphabetical) code hypothesis: letters + CV syllables + the corpus's commonest words."""
    from .solvers import onepart
    if not all(sym.replace(".", "", 1).isdigit() for sym in symbols):
        sys.exit("--ordered needs numeric code groups")
    lang = model.meta.get("language")
    corpus = languages.CORPORA_DIR / f"{lang}.txt"
    words = onepart.lexicon_from_text(corpus.read_text(encoding="utf-8"), model, a.lexicon_size) if corpus.exists() else []
    vocab = onepart.build_vocabulary(model, words)
    return onepart.solve_onepart(ids, symbols, model, vocab, seed=a.seed, restarts=a.restarts or 16,
                                 iterations=a.iterations or 400_000, t_start=a.t_start,
                                 kl_weight=a.kl_weight if a.kl_weight is not None else 1.0,
                                 fixed=_parse_fix(a.fix), progress=progress)


def _solve_multi(a, models: dict[str, Path]):
    """Solve under every language model and rank by how well each result fits its language."""
    ct = ingest.load_many(a.files, mode=a.mode, group=a.group)
    ids, symbols = ct.to_ids()
    run = runlog.start_run(a.name or f"{Path(a.files[0]).stem}_multilang", {
        "command": "solve", "input": [str(f) for f in a.files], "input_sha256": ct.sha256(),
        "symbols": len(symbols), "length": len(ct.cipher_tokens),
        "languages": {k: str(v) for k, v in models.items()}, "settings": _settings(a),
    }, root=a.runs)
    rows = []
    for lang, path in models.items():
        model = NgramModel.load(path)
        print(f"[{lang}] solving ...", file=sys.stderr)
        try:
            res = solve(ids, symbols, model, **_solve_kwargs(a))
        except ValueError as e:
            print(f"[{lang}] skipped: {e}", file=sys.stderr)
            continue
        (run / f"plaintext_{lang}.txt").write_text(res.plaintext + "\n", encoding="utf-8")
        runlog.write_json(run / f"result_{lang}.json", {**res.__dict__, "model_meta": model.meta})
        rows.append((res.fit or 0, lang, res))
    rows.sort(key=lambda r: -r[0])
    runlog.write_json(run / "ranking.json", [{"language": l, "fit": f, "score_per_char": r.score_per_char}
                                             for f, l, r in rows])
    print(f"\n{'lang':<6}{'fit':>7}  preview")
    for fit, lang, res in rows:
        print(f"{lang:<6}{fit:>7.3f}  {res.plaintext[:70]}")
    print("\nfit ~1.0 = reads like that language's held-out text; the best row is the likely language.")
    print(f"run saved to {run}")


def cmd_benchmark(a):
    if a.lang:
        a.model = str(languages.model_path(a.lang))
    model = NgramModel.load(a.model)
    held_path = Path(a.heldout) if a.heldout else Path(a.model).with_suffix(".heldout.txt")
    held = held_path.read_text(encoding="utf-8")
    lengths = [int(x) for x in a.lengths.split(",")]
    kinds = a.kinds.split(",")
    run = runlog.start_run(f"benchmark_{model.meta.get('language') or Path(a.model).stem}_{'-'.join(kinds)}", {
        "command": "benchmark", "model": str(a.model), "model_meta": model.meta, "heldout": str(held_path),
        "settings": {"kinds": kinds, "lengths": lengths, "trials": a.trials, "seed": a.seed,
                     "homophonic_symbols": a.symbols},
    }, root=a.runs)
    rows = benchmark.run(model, held, kinds=kinds, lengths=lengths, trials=a.trials, seed=a.seed,
                         homophonic_symbols=a.symbols,
                         progress=lambda r: print(f"  {r['kind']:<11} len={r['length']:<5} acc={r['accuracy']:.2f} "
                                                  f"({r['seconds']}s)", file=sys.stderr))
    summary = benchmark.summarize(rows)
    runlog.write_json(run / "result.json", {"rows": rows})
    (run / "summary.txt").write_text(summary + "\n", encoding="utf-8")
    print(summary)
    print(f"\nrun saved to {run}")


def cmd_script_import(a):
    from . import scriptlab
    if a.script != "linear_b":
        sys.exit("importers available: linear_b")
    src = languages.ROOT / "data" / "scripts" / "linear_b" / "LinearBInscriptions.js"
    if not src.exists():
        sys.exit("run: python scripts/fetch_corpora.py linear_b")
    out = src.with_name("corpus.txt")
    print(json.dumps(scriptlab.import_linear_b(src, out)), f"-> {out}")


def cmd_script_lab(a):
    from . import scriptlab
    corpus = scriptlab.load_corpus(a.corpus)
    blind, key = scriptlab.anonymize(corpus)  # analysis never sees sign names
    report = scriptlab.analyze(blind)
    run = runlog.start_run(a.name or f"scriptlab_{Path(a.corpus).parent.name}", {
        "command": "script-lab", "input": str(a.corpus),
        "input_sha256": __import__("hashlib").sha256(Path(a.corpus).read_bytes()).hexdigest(),
        "validate": a.validate,
    }, root=a.runs)
    runlog.write_json(run / "report.json", {"report": report, "sign_key": key})
    print(scriptlab.format_report(report, key if a.show_names else None))
    if a.validate == "linear_b":
        v = scriptlab.validate_linear_b(report, key)
        runlog.write_json(run / "validation.json", v)
        print("\nValidation against the known Linear B decipherment (analysis was blind):")
        print(f"  vowel signs among top-10 word-initial: {len(v['vowel_signs_in_top10_initial'])} "
              f"{v['vowel_signs_in_top10_initial']}  (chance ≈ {v['vowel_signs_expected_by_chance']})")
        print(f"  Kober partners sharing a consonant: {v['same_consonant_rate']:.0%}  (chance {v['same_consonant_chance']:.0%})")
        print(f"  Kober partners sharing a vowel:     {v['same_vowel_rate']:.0%}  (chance {v['same_vowel_chance']:.0%})")
    print(f"\nrun saved to {run}")


def cmd_crib(a):
    from . import crib
    toks, fixed = crib.read_cipher(a.cipher)
    plain = crib.read_plain(a.plain)
    for kv in a.fix or []:
        if "=" not in kv and kv.endswith(".json"):  # a key file: fix every entry it values
            from . import keyfile
            for k, e in keyfile.load(kv)["entries"].items():
                if e.get("p", 1) >= 0.5:
                    fixed[k] = crib.norm(e["piece"])
            continue
        k, v = kv.split("=", 1)
        fixed[k] = crib.norm(v)
    print(f"cipher tokens: {len(toks)}   plaintext letters: {len(plain)}   fixed: {len(fixed)}")
    res = crib.fit(toks, plain, max_len=a.max_len, iterations=a.iterations, band=a.band, fixed=fixed)
    print(f"EM iterations: {len(res.loglik)}   plaintext letters skipped: {len(res.skipped)}")
    print("\nKey (most frequent tokens first):")
    print(crib.format_key(res))
    if a.alignment:
        print("\nBest alignment:")
        print(crib.format_alignment(res))
    if a.save:
        from . import keyfile
        key = keyfile.from_crib(res, {"cipher": a.cipher, "plain": a.plain, "max_len": a.max_len,
                                      "band": a.band, "fixed": fixed})
        keyfile.save(key, a.save)
        print(f"\nkey saved to {a.save} ({len(key['entries'])} entries)")
        for tgt in a.target or []:
            ttoks, _ = crib.read_cipher([tgt])
            cv = keyfile.coverage(ttoks, key)
            print(f"coverage of {tgt}: {cv['share']:.0%} of tokens, {cv['covered_distinct']}/{cv['distinct']} distinct")


def cmd_decode(a):
    from . import crib, keyfile
    key = keyfile.load(a.key)
    toks, _ = crib.read_cipher(a.files)
    cv = keyfile.coverage(toks, key, a.min_prob)
    print(f"coverage: {cv['covered_tokens']}/{cv['tokens']} tokens ({cv['share']:.0%}), "
          f"{cv['covered_distinct']}/{cv['distinct']} distinct symbols")
    if cv["missing"]:
        print("not in key (most frequent first): " + "  ".join(f"{t}x{n}" for t, n in cv["missing"][:30]))
    text = keyfile.decode(toks, key, a.min_prob)
    print()
    for i in range(0, len(text), 100):
        print(text[i:i + 100])
    if a.plain:
        ref = crib.read_plain(a.plain)
        dec = crib.norm(keyfile.decode(toks, key, a.min_prob, show_unknown=False))
        acc = keyfile.char_accuracy(dec, ref)
        print(f"\nletter accuracy against the reference reading: {acc:.1%}")
        if a.controls:
            import numpy as np
            rng = np.random.default_rng(a.seed)
            ctrl = [keyfile.char_accuracy(crib.norm(keyfile.decode(toks, keyfile.shuffled(key, rng), a.min_prob,
                                                                   show_unknown=False)), ref)
                    for _ in range(a.controls)]
            beat = sum(c >= acc for c in ctrl)
            print(f"shuffle control ({a.controls} keys with the same pieces dealt at random): "
                  f"mean {np.mean(ctrl):.1%}, best {max(ctrl):.1%}; controls >= real: {beat}")


def cmd_compare(a):
    from . import compare
    print(compare.format_report(a.a, a.b))


def main(argv=None):
    p = argparse.ArgumentParser(prog="cipherlab", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add_input(sp):
        sp.add_argument("file")
        sp.add_argument("--mode", default="auto", choices=["auto", "chars", "tokens"])
        sp.add_argument("--group", type=int, help="re-chunk characters into N-character symbols")

    s = sub.add_parser("triage", help="fingerprint a transcription")
    add_input(s)
    s.add_argument("--model", help="language model for letter frequencies (default: English)")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_triage)

    s = sub.add_parser("crib", help="rebuild a key from cipher text with a known decipherment")
    s.add_argument("--cipher", nargs="+", required=True, help="cipher transcription files, in reading order")
    s.add_argument("--plain", nargs="+", required=True, help="decipherment (e.g. marginal reading) files, in order")
    s.add_argument("--fix", nargs="*", help="known values, e.g. 13=o")
    s.add_argument("--max-len", type=int, default=5)
    s.add_argument("--iterations", type=int, default=30)
    s.add_argument("--band", type=int, default=150)
    s.add_argument("--alignment", action="store_true", help="also print the best token-by-token alignment")
    s.add_argument("--save", help="write the key to this JSON file")
    s.add_argument("--target", nargs="*", help="report how much of these transcriptions the key covers")
    s.set_defaults(func=cmd_crib)

    s = sub.add_parser("decode", help="apply a key file to transcriptions; optional accuracy check")
    s.add_argument("files", nargs="+")
    s.add_argument("--key", required=True)
    s.add_argument("--min-prob", type=float, default=0.5)
    s.add_argument("--plain", nargs="*", help="reference decipherment to score against (held-out check)")
    s.add_argument("--controls", type=int, default=0, help="also score N shuffled-key controls")
    s.add_argument("--seed", type=int, default=0)
    s.set_defaults(func=cmd_decode)

    s = sub.add_parser("compare", help="diff two independent transcriptions of the same page")
    s.add_argument("a"); s.add_argument("b")
    s.set_defaults(func=cmd_compare)

    s = sub.add_parser("synth", help="make a synthetic cipher with known key")
    s.add_argument("plaintext")
    s.add_argument("--kind", default="simple", choices=list(synth.GENERATORS))
    s.add_argument("--length", type=int, default=400)
    s.add_argument("--offset", type=int, default=0)
    s.add_argument("--symbols", type=int, default=50)
    s.add_argument("--key-len", type=int, default=7)
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--out", required=True)
    s.set_defaults(func=cmd_synth)

    s = sub.add_parser("train-lm", help="train n-gram language model(s)")
    s.add_argument("corpus", nargs="?")
    s.add_argument("--lang", help="language code from corpora/registry.json, or 'all'")
    s.add_argument("--out", help="model path (.npz) when training from a corpus path")
    s.add_argument("--order", type=int, default=4)
    s.add_argument("--alphabet")
    s.add_argument("--merge", help='letter merges for historical alphabets, e.g. "J=I,V=U"')
    s.add_argument("--holdout", type=float, default=0.1)
    s.set_defaults(func=cmd_train)

    s = sub.add_parser("solve", help="solve a substitution / homophonic / nomenclator cipher")
    s.add_argument("files", nargs="+", help="one or more transcriptions believed to share a key")
    s.add_argument("--mode", default="auto", choices=["auto", "chars", "tokens"])
    s.add_argument("--group", type=int, help="re-chunk characters into N-character symbols")
    s.add_argument("--units", default="letters", choices=["letters", "letters+gap", "cv", "cv+gap"],
                   help="what a symbol may stand for: letters, CV syllables, '#' code word/null")
    s.add_argument("--fix", help="anchors, e.g. '23=E,114=#' or a JSON file (plain map, or a key file from 'crib')")
    s.add_argument("--ordered", action="store_true",
                   help="one-part code hypothesis: higher code number => alphabetically later letter/syllable/word")
    s.add_argument("--lexicon-size", type=int, default=1500, help="words offered to --ordered")
    s.add_argument("--syllable-cost", type=float, default=0.6)
    s.add_argument("--gap-cost", type=float, default=4.0)
    s.add_argument("--model", help="explicit model path")
    s.add_argument("--lang", help="language code(s), comma-separated, or 'auto' to try every trained model")
    s.add_argument("--solver-mode", default="auto", choices=["auto", "simple", "homophonic", "nomenclator"])
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--restarts", type=int)
    s.add_argument("--iterations", type=int)
    s.add_argument("--kl-weight", type=float)
    s.add_argument("--t-start", type=float)
    s.add_argument("--name")
    s.add_argument("--runs", default="runs")
    s.set_defaults(func=cmd_solve)

    s = sub.add_parser("benchmark", help="measure solver accuracy on synthetic ciphers")
    s.add_argument("--model")
    s.add_argument("--lang")
    s.add_argument("--heldout", help="held-out plaintext (default: <model>.heldout.txt)")
    s.add_argument("--kinds", default="simple,homophonic")
    s.add_argument("--lengths", default="100,200,400,800")
    s.add_argument("--trials", type=int, default=3)
    s.add_argument("--symbols", type=int, default=50)
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--runs", default="runs")
    s.set_defaults(func=cmd_benchmark)

    s = sub.add_parser("script-import", help="convert a downloaded script dataset to the lab's corpus format")
    s.add_argument("script", help="dataset name, e.g. linear_b")
    s.set_defaults(func=cmd_script_import)

    s = sub.add_parser("script-lab", help="blind statistical analysis of an undeciphered script")
    s.add_argument("corpus", help="one inscription per line, words by spaces, signs by '-'")
    s.add_argument("--validate", choices=["linear_b"], help="score the blind result against a known decipherment")
    s.add_argument("--show-names", action="store_true", help="print original sign names next to blind IDs")
    s.add_argument("--name")
    s.add_argument("--runs", default="runs")
    s.set_defaults(func=cmd_script_lab)

    a = p.parse_args(argv)
    a.func(a)


if __name__ == "__main__":
    main()
