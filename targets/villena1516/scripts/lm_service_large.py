"""lm_service_large.py MODEL_DIR DIR : second and third judge, with vLLM on two GPUs; used with ALIA-40b
(agustim/ALIA-40b-GPTQ-INT4) and Llama-3.3-70B-Instruct (casperhansen/llama-3.3-70b-instruct-awq), both in 4 bits.

It reads DIR/in/*.json and writes DIR/ans/<same name>. Request: [{"L": text before, "R": text after, "p": punctuation, "words": [...]}, ...]
Answer: [[log P(word + R | L), ...], ...]. The text before goes through the model once for each place (prefix cache). GMU, MNS and MBT are vLLM limits."""
import sys, json, time, os, glob, uuid

def main():
    from vllm import LLM, SamplingParams
    from transformers import AutoTokenizer
    MD, D = sys.argv[1:3]; NL = 230; os.makedirs(D + '/in', exist_ok=True); os.makedirs(D + '/ans', exist_ok=True); [os.chmod(D + s, 0o777) for s in ('', '/in', '/ans')]
    tok = AutoTokenizer.from_pretrained(MD); t0 = time.time()
    E = os.environ.get; llm = LLM(MD, tensor_parallel_size=2, max_model_len=512, gpu_memory_utilization=float(E('GMU', '0.92')), enable_prefix_caching=True, max_num_seqs=int(E('MNS', '128')), enforce_eager=True, max_logprobs=1, **({'max_num_batched_tokens': int(E('MBT'))} if E('MBT') else {}))
    print('loaded', round(time.time() - t0), 's', flush=True)

    def seqs(x):
        L = x['L']; a = L.split(' ')[-1] or 'de'; pre = tok(L).input_ids; pre = pre[-(16 * min(NL // 16, (len(pre) - 1) // 16) + 1):]; k = tok(a, add_special_tokens=False).input_ids; n = len(k); out = []
        T = [(w + x.get('p', '') + ' ' + x['R']).rstrip() for w in x['words']]
        for t, e in zip(T, tok([a + ' ' + t for t in T], add_special_tokens=False).input_ids): out.append(e[n:] if e[:n] == k else tok(' ' + t, add_special_tokens=False).input_ids)
        return pre, out

    def score(items, cache):
        kw = {'skip_reading_prefix_cache': False} if cache else {}
        sp = SamplingParams(max_tokens=1, prompt_logprobs=0, temperature=0, detokenize=False, **kw); P = []; own = []
        for i, x in enumerate(items):
            pre, S = seqs(x)
            salt = uuid.uuid4().hex                                       # only the candidates of one place share the cache
            for j, s in enumerate(S): P.append({'prompt_token_ids': pre + s, **({'cache_salt': salt} if cache else {})}); own.append((i, j, s))
        res = [[None] * len(x['words']) for x in items]; out = llm.generate(P, sp, use_tqdm=False)
        for (i, j, s), o in zip(own, out):
            tail = o.prompt_logprobs[-len(s):]; res[i][j] = round(sum(d[t].logprob for d, t in zip(tail, s)), 3)
        return res, sum(len(p['prompt_token_ids']) for p in P)

    # the cached run must give the same numbers as the plain one
    test = [{'L': 'El rey mandó que hablase a Xevres y le dijese las palabras, y que después él mandaría lo que fuese su', 'R': 'Al tiempo que don Pero Vélez dijo esto al rey, el embajador', 'p': '.', 'words': ['servicio', 'señor', 'saber', 'sospecha', 'siempre', 'secreto', 'son', 'sobre']}]
    cache = False
    try:
        a, _ = score(test, False); b, _ = score(test, True); d = max(abs(u - v) for p, q in zip(a, b) for u, v in zip(p, q)); print('test', dict(zip(test[0]['words'], a[0])), 'largest difference cached / plain', d, flush=True); cache = d < 0.6
    except Exception as e: print('prefix cache not usable:', repr(e)[:300], flush=True)
    idle = time.time(); print('ready', 'cache' if cache else 'plain', flush=True)
    while time.time() - idle < 2 * 3600:                                # stops by itself after two idle hours
        fs = sorted(glob.glob(D + '/in/*.json'))
        if not fs: time.sleep(.2); continue
        f = fs[0]; idle = time.time()
        try: it = json.load(open(f, encoding='utf-8')); a, n = score(it, cache)
        except Exception as e: a = {'error': repr(e)[:500]}; it = []; n = 0
        q = os.path.basename(f); json.dump(a, open(D + '/ans/.' + q, 'w', encoding='utf-8')); os.rename(D + '/ans/.' + q, D + '/ans/' + q); os.remove(f)
        print(q, len(it), 'places', n, 'tokens', round(time.time() - idle, 1), 's', flush=True)

if __name__ == '__main__': main()
