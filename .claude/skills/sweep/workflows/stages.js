export const meta = {
  name: 'sweep-stages',
  description: 'Lead harness stages 4-7 per queued row: prior art (Haiku), leaf (Sonnet, 2 at once), vet (Sonnet), skeptic (Opus)',
  whenToUse: 'After `funnel.py queue`; args {root, dir, ns, date, by, scratch}. Then run `funnel.py ingest`, `export`, `check`.',
  phases: [
    { title: 'Prior art', detail: 'quick kill: held here, DECODE, Tomokiyo, Lasry, edition', model: 'haiku' },
    { title: 'Leaf', detail: 'find scans, look at full size; at most 2 at once', model: 'sonnet' },
    { title: 'Vet', detail: 'BRIEF row + vetting block or unvetted', model: 'sonnet' },
    { title: 'Skeptic', detail: 'try to refute every open', model: 'opus' },
  ],
}

// args: root = repository (worktree) root, dir = sweep folder (absolute), ns = row numbers queued with
// `funnel.py queue`, date = ISO date, by = who runs it, scratch = directory for page images (outside the repo).
const A = args
const prompt = (stage) => `${A.root}/research/harness/prompts/${stage}.md`
const outFile = (stage, n) => `${A.dir}/stages/${stage}/${n}.json`
const prev = (stages, n) => stages.map(s => outFile(s, n)).join(', ')

function brief(stage, n, extra) {
  return [
    `Read ${prompt(stage)} and follow it exactly.`,
    `Repository root: ${A.root} (run every command there, with absolute paths; Python is \`python\`).`,
    `The unit: run \`python ${A.root}/research/harness/funnel.py show ${A.dir} ${n}\` to read its row.`,
    extra || '',
    `Today is ${A.date}; the run is by ${A.by}.`,
    A.blind ? `BLIND TEST. This unit's verdict is already recorded in the repository and must not be read back. ` +
      `Wherever your instructions say known.py, run \`python ${A.root}/research/harness/blind_known.py\` instead. ` +
      `Do not open or grep research/leads.json, catalogue.json, CATALOGUE.md, decode_updates/, or anything under ` +
      `research/ other than research/harness/prompts and the scripts your instructions name. Do not use pages on ` +
      `dbourdeau.github.io or github.com/dbourdeau. Everything else (DECODE, Cryptiana, editions, the archive's own ` +
      `scans and catalogue) is fair.` : '',
    `Write your JSON object to ${outFile(stage, n)} (create the folder) in UTF-8, check it parses with ` +
      `\`python -m json.tool ${outFile(stage, n)}\`, fix it until it does, then return the same object.`,
    `Write nowhere else in the repository. Never get round a CAPTCHA, a bot check or a login wall.`,
  ].filter(Boolean).join('\n')
}

// Vision agents share the session rate limit (lesson of 18 Sept 2026): never more than two leaf agents at once.
let leafSlots = 2
const waiting = []
async function leafSlot(fn) {
  while (leafSlots === 0) await new Promise(r => waiting.push(r))
  leafSlots--
  try { return await fn() } finally { leafSlots++; const w = waiting.shift(); if (w) w() }
}

const S4 = { type: 'object', properties: { n: { type: 'number' }, verdict: { type: 'string', enum: ['pass', 'read', 'partly_read', 'duplicate'] }, closed: { type: 'string' } }, required: ['n', 'verdict'] }
const S5 = { type: 'object', properties: { n: { type: 'number' }, leaf: { type: 'string', enum: ['bare', 'partly_glossed', 'glossed', 'not_cipher', 'no_image'] } }, required: ['n', 'leaf'] }
const S6 = { type: 'object', properties: { n: { type: 'number' }, verdict: { type: 'string', description: '"open" if the vetting block has verdict open, else "unvetted" or the closing verdict' } }, required: ['n', 'verdict'] }
const S7 = { type: 'object', properties: { n: { type: 'number' }, refuted: { type: 'boolean' }, new_verdict: { type: 'string' } }, required: ['n', 'refuted'] }

// ns items come from `funnel.py queue`: {n, leaf}. leaf false = no scans and no pointer elsewhere; queue already
// wrote the stage 5 file, so no vision agent runs for that row. A bare number means leaf true.
const items = A.ns.map(x => typeof x === 'number' ? { n: x, leaf: true } : x)
const skipped = items.filter(x => !x.leaf).map(x => x.n)
if (skipped.length) log(`no leaf agent (not digitised, leaf written by funnel.py): n${skipped.join(', n')}`)

const results = await pipeline(
  items,
  it => agent(brief('priorart', it.n), { label: `prior art n${it.n}`, phase: 'Prior art', model: 'haiku', schema: S4 })
    .then(r => ({ n: it.n, leafAgent: it.leaf, s4: r, stop: !r || r.verdict !== 'pass' })),
  st => st.stop ? st : !st.leafAgent ? { ...st, s5: { n: st.n, leaf: 'no_image' } } : leafSlot(() => agent(
      brief('leaf', st.n, `Stage 4 output: ${prev(['priorart'], st.n)}. Scratch directory for images: ${A.scratch}/n${st.n}`),
      { label: `leaf n${st.n}`, phase: 'Leaf', model: 'sonnet', schema: S5 }))
    .then(r => ({ ...st, s5: r, stop: !r || !['bare', 'no_image', 'partly_glossed'].includes(r.leaf) })),
  st => st.stop ? st : agent(
      brief('vet', st.n, `Earlier outputs: ${prev(['priorart', 'leaf'], st.n)}. Sweep folder: ${A.dir}.`),
      { label: `vet n${st.n}`, phase: 'Vet', model: 'sonnet', schema: S6 })
    .then(r => ({ ...st, s6: r, stop: !r || r.verdict !== 'open' })),
  st => st.stop ? st : agent(
      brief('skeptic', st.n, `Earlier outputs: ${prev(['priorart', 'leaf', 'vet'], st.n)}.`),
      { label: `skeptic n${st.n}`, phase: 'Skeptic', model: 'opus', effort: 'high', schema: S7 })
    .then(r => ({ ...st, s7: r })),
)

const done = results.filter(Boolean)
log(`${done.length}/${A.ns.length} rows finished; run funnel.py ingest next`)
return done.map(st => ({
  n: st.n,
  priorart: st.s4 && st.s4.verdict,
  leaf: st.s5 && st.s5.leaf,
  vet: st.s6 && st.s6.verdict,
  skeptic: st.s7 ? (st.s7.refuted ? `refuted: ${st.s7.new_verdict}` : 'stands') : undefined,
}))
