const params = new URLSearchParams(location.search);
const ROOM = params.get('room') === 'sultanhasan' ? 'sultanhasan' : 'mogila';   // which glb room this page shows
const get = id => document.getElementById(id);
const desk = get('desk');
const deskBook = get('deskBook');
let opening = params.get('open') ?? '';
let roomBook;
function updateRoomLinks() {
  if (!/^\d{1,3}$/.test(opening)) return;
  for (const id of ['damascusLink', 'mogilaLink', 'sultanHasanLink']) {
    const link = get(id);
    const url = new URL(link.href);
    url.searchParams.set('open', opening);
    link.href = url.href;
  }
}
updateRoomLinks();

function openDesk() {
  if (desk.open) return;
  if (!deskBook.hasAttribute('src')) {
    const url = new URL('index.html?embed&desk', location.href);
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
  history.replaceState(history.state, '', url);
});

roomBook = document.createElement('iframe');
roomBook.id = 'model';
roomBook.title = ROOM === 'sultanhasan' ? 'Read the cipher casebook in the Sultan Hasan complex, Cairo' : 'Read the cipher casebook in the Gothic Library at Mogiła Abbey';
const url = new URL(`index.html?embed&room=${ROOM}`, location.href);
if (/^\d{1,3}$/.test(opening)) url.searchParams.set('open', opening);
roomBook.src = url.href;
get(ROOM === 'sultanhasan' ? 'sultanHasanView' : 'mogilaView').append(roomBook);
get('mogilaRoom').hidden = ROOM !== 'mogila';
get('sultanHasanRoom').hidden = ROOM !== 'sultanhasan';
get('mogilaLink').toggleAttribute('aria-current', ROOM === 'mogila');
get('sultanHasanLink').toggleAttribute('aria-current', ROOM === 'sultanhasan');
if (ROOM === 'sultanhasan') document.title = 'Reading rooms · Sultan Hasan complex, Cairo';

