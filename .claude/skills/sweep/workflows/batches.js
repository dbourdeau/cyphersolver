export const meta = {
  name: 'sweep-batches',
  description: 'Lead harness: one agent per batch file (triage with Haiku, rank with Sonnet); each writes its verdict file',
  whenToUse: 'Called by the /sweep skill. args {root, prompt, model, label, pairs: [{in, out}], extra?}',
  phases: [{ title: 'Batches', detail: 'one agent per batch file' }],
}

// args: root = repository root; prompt = absolute path of the stage prompt (research/harness/prompts/<stage>.md);
// model = 'haiku' | 'sonnet'; label = short stage name; pairs = [{in, out}] absolute batch / verdict file paths.
const A = args
const S = {
  type: 'object',
  properties: { out: { type: 'string' }, count: { type: 'number', description: 'objects written to the out file' } },
  required: ['out', 'count'],
}

const results = await parallel(A.pairs.map((p, i) => () => agent([
  `Read ${A.prompt} and follow it exactly.`,
  `Input: ${p.in} (a JSON list of catalogue hits). Output: write the JSON list your instructions describe to ${p.out},`,
  `one object for every "n" in the input, in UTF-8. Check it with \`python -m json.tool ${p.out}\` and fix it until it`,
  `parses. If the input is long, write the file after each half so nothing is lost if you are cut off.`,
  `Repository root: ${A.root}. Do not open any web page. Write nowhere else.`,
  A.extra || '',
  `Return {out, count}.`,
].filter(Boolean).join('\n'), { label: `${A.label} ${i}`, phase: 'Batches', model: A.model, schema: S })))

const ok = results.filter(Boolean)
log(`${ok.length}/${A.pairs.length} batch files written`)
return ok
