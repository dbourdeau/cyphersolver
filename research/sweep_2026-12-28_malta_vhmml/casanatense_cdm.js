// Casanatense ContentDM ("Scaffali Digitali"), page full-text counts in the printed manuscript catalogues.
// The site refused plain HTTP from the sweep's network (403), so this was run in the browser console on
// https://casanatense.contentdm.oclc.org/ . It sets window.QT = {term: [total, [page pointers]]}.
(async () => {
  window.QT = {};
  for (const t of ['cifra', 'cifre', 'cifrato', 'cifrata', 'cifrate', 'cifrati', 'zifra', 'deciferat*', 'decifrat*',
                   'Malta', 'inquisitore Malta']) {
    const u = '/digital/bl/dmwebservices/index.php?q=dmQuery/cataloghi/CISOSEARCHALL^' + encodeURIComponent(t) +
              '^all^and/title/title/200/1/0/0/0/0/json';
    const j = await (await fetch(u)).json();
    QT[t] = [j.pager && j.pager.total, (j.records || []).map(x => x.pointer)];
    await new Promise(s => setTimeout(s, 800));
  }
  // Page text: fetch('/digital/api/collections/cataloghi/items/<pointer>/false') -> .text
})();
