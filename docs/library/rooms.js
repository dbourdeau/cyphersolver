const params = new URLSearchParams(location.search);
const ROOM = params.get('room') === 'sultanhasan' ? 'sultanhasan' : 'mogila';   // which glb room this page shows
const get = id => document.getElementById(id);
const desk = get('desk');
const deskBook = get('deskBook');
let opening = params.get('open') ?? '';
const VOY = params.get('book') === 'voynich';
const shelfBook = /^[a-z0-9_-]{1,64}$/.test(params.get('book') || '') ? params.get('book') : 'ljs51';
const bookParam = shelfBook !== 'ljs51' ? `&book=${shelfBook}` : '';
const ROOM_NAME = ROOM === 'sultanhasan' ? 'Sultan Hasan complex' : 'Mogiła Abbey';
const NAME = VOY ? 'the Voynich manuscript' : 'the cipher casebook';
get('openDesk').textContent = VOY ? 'Read MS 408 at the table' : 'Read LJS 51 at the table';
get('deskTitle').textContent = VOY ? 'MS 408 reading table' : 'LJS 51 reading table';
get('deskBook').title = `Turn the pages of ${VOY ? 'the Voynich manuscript' : 'LJS 51'} at the reading table`;
// the manuscript choice and the opening travel with every link
for (const id of ['pickLjs51', 'pickVoynich']) {
  const a = get(id);
  a.setAttribute('aria-current', String((id === 'pickVoynich') === VOY));
  const u = new URL(a.href);
  if (params.get('room')) u.searchParams.set('room', params.get('room'));
  a.dataset.base = u.href;
}
let roomBook;
function updateRoomLinks() {
  if (!/^\d{1,3}$/.test(opening)) return;
  for (const id of ['damascusLink', 'mogilaLink', 'sultanHasanLink', 'pickLjs51', 'pickVoynich']) {
    const link = get(id);
    const url = new URL(link.dataset.base || link.href);
    if (!link.dataset.base) link.dataset.base = link.href;
    url.searchParams.set('open', opening);
    link.href = url.href;
  }
}
for (const id of ['damascusLink', 'mogilaLink', 'sultanHasanLink']) {
  const a = get(id);
  const u = new URL(a.href);
  if (VOY) u.searchParams.set('book', 'voynich');
  a.href = u.href; a.dataset.base = u.href;
}
updateRoomLinks();

function openDesk() {
  if (desk.open) return;
  if (!deskBook.hasAttribute('src')) {
    const url = new URL('index.html?embed&desk', location.href);
    if (params.get('book') && params.get('book') !== 'ljs51') url.searchParams.set('book', params.get('book'));
    if (/^\d{1,3}$/.test(opening)) url.searchParams.set('open', opening);
    deskBook.src = url.href;
  }
  desk.showModal();
}
get('openDesk').onclick = openDesk;
window.addEventListener('message', event => {
  const sender = event.source;
  if (event.origin !== location.origin ||
      (sender !== deskBook.contentWindow && sender !== roomBook?.contentWindow) ||
      event.data?.type !== 'ljs51-opening' || !Number.isInteger(event.data.opening) ||
      event.data.opening < 0 || event.data.opening > 999) return;
  opening = String(event.data.opening);
  updateRoomLinks();
  const url = new URL(location.href);
  url.searchParams.set('open', opening);
  // a book taken from the room's shelf replaces the one in the room: follow it in the address and the desk
  const book = event.data.book;
  if (typeof book === 'string' && /^[a-z0-9_-]{1,64}$/.test(book) && book !== (params.get('book') || 'ljs51')) {
    if (book === 'ljs51') url.searchParams.delete('book'); else url.searchParams.set('book', book);
    params.set('book', book);
    get('pickLjs51').setAttribute('aria-current', String(book === 'ljs51'));
    get('pickVoynich').setAttribute('aria-current', String(book === 'voynich'));
    get('openDesk').textContent = 'Read it at the table';
    deskBook.removeAttribute('src');
    history.pushState({ book }, '', url);   // one history entry per book: Back returns to the one before
  } else history.replaceState(history.state, '', url);
  // the tab names the book on the table, and the room
  if (sender === roomBook?.contentWindow && typeof event.data.title === 'string' && event.data.title)
    document.title = `${event.data.title.slice(0, 160)} · ${ROOM_NAME} · The Library · Cyphersolver`;
});
// Back and Forward between books: put the address's book back on the table, in place (no new history entry)
window.addEventListener('popstate', () => {
  const p = new URLSearchParams(location.search);
  const book = /^[a-z0-9_-]{1,64}$/.test(p.get('book') || '') ? p.get('book') : 'ljs51';
  if (book === (params.get('book') || 'ljs51')) return;
  params.set('book', book);
  opening = p.get('open') ?? '';
  const u = new URL(`index.html?embed&room=${ROOM}`, location.href);
  if (book !== 'ljs51') u.searchParams.set('book', book);
  if (/^\d{1,3}$/.test(opening)) u.searchParams.set('open', opening);
  get('pickLjs51').setAttribute('aria-current', String(book === 'ljs51'));
  get('pickVoynich').setAttribute('aria-current', String(book === 'voynich'));
  deskBook.removeAttribute('src');
  roomBook.contentWindow.location.replace(u.href);
});

roomBook = document.createElement('iframe');
roomBook.id = 'model';
roomBook.title = `Read ${NAME} in ${ROOM === 'sultanhasan' ? 'the Sultan Hasan complex, Cairo' : 'the Gothic Library at Mogiła Abbey'}`;
const url = new URL(`index.html?embed&room=${ROOM}` + bookParam, location.href);
if (/^\d{1,3}$/.test(opening)) url.searchParams.set('open', opening);
roomBook.src = url.href;
get(ROOM === 'sultanhasan' ? 'sultanHasanView' : 'mogilaView').append(roomBook);
get('mogilaRoom').hidden = ROOM !== 'mogila';
get('sultanHasanRoom').hidden = ROOM !== 'sultanhasan';
get('mogilaLink').toggleAttribute('aria-current', ROOM === 'mogila');
get('sultanHasanLink').toggleAttribute('aria-current', ROOM === 'sultanhasan');
if (ROOM === 'sultanhasan') document.title = 'Reading rooms · Sultan Hasan complex, Cairo · The Library';

