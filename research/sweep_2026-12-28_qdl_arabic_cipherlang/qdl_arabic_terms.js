// Qatar Digital Library, Arabic-interface term counts and Arabic/Persian source-language lists.
// qdl.qa refuses curl; run in the browser console on a https://www.qdl.qa/ tab (same-origin fetch, 2 s apart).
(async () => {
  const AR = '/' + encodeURIComponent('العربية') + '/search/site/';
  const out = {};
  for (const t of ['شفرة', 'رمز', 'مرموز', 'بالرمز', 'الرمز', 'تلگراف رمز', 'شيفرة', 'مشفر']) {
    for (const L of ['', 'العربية', 'الفارسية']) {
      const u = AR + encodeURIComponent(t) + (L ? '?f%5B0%5D=' + encodeURIComponent('source_language:' + L) : '');
      const d = new DOMParser().parseFromString(await (await fetch(u)).text(), 'text/html');
      out[t + '|' + (L || 'all')] = [...d.querySelectorAll('.search-result, .views-row')]
        .map(e => e.innerText.replace(/\s+/g, ' ').slice(0, 300));
      await new Promise(s => setTimeout(s, 2000));
    }
  }
  window.QDL_AR = out;
})();
// Source language "Cipher": https://www.qdl.qa/en/search/site?f%5B0%5D=source_language%3ACipher
