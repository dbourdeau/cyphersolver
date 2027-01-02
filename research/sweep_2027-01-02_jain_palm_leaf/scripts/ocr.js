// node ocr.js <image folder> <text folder> <workers> [san+eng | san]   (run with NODE_PATH at a folder holding tesseract.js and its san + eng data)
// Resumable: pages with a text file are skipped.
const fs = require('fs'), path = require('path'), { createWorker } = require('tesseract.js');
const [src, out, n, langs = 'san+eng'] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const data = l => require.resolve(`@tesseract.js-data/${l}/package.json`).replace(/package\.json$/, '4.0.0_best_int');
const todo = fs.readdirSync(src).filter(f => f.endsWith('.png') && !fs.existsSync(path.join(out, f.replace('.png', '.txt'))));
(async () => {
  const lang = path.join(out, '..', 'lang');
  fs.mkdirSync(lang, { recursive: true });
  for (const l of ['san', 'eng']) fs.copyFileSync(path.join(data(l), `${l}.traineddata.gz`), path.join(lang, `${l}.traineddata.gz`));
  const t0 = Date.now(); let done = 0;
  await Promise.all([...Array(+n)].map(async () => {
    const w = await createWorker(langs.split('+'), 1, { langPath: lang, cacheMethod: 'none' });
    for (let f; (f = todo.shift());) {
      try {
        const r = await w.recognize(path.join(src, f));
        fs.writeFileSync(path.join(out, f.replace('.png', '.txt')), r.data.text); done++;
      } catch (e) { console.log('FAILED', f, String(e).slice(0, 100)); }
    }
    await w.terminate();
  }));
  console.log(done, 'pages', ((Date.now() - t0) / 1000).toFixed(0), 's');
})();
