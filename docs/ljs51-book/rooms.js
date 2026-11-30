const params = new URLSearchParams(location.search);
const get = id => document.getElementById(id);
const desk = get('desk');
const deskBook = get('deskBook');
let opening = params.get('open') ?? '';
let roomBook;
function updateRoomLinks() {
  if (!/^\d{1,3}$/.test(opening)) return;
  for (const id of ['damascusLink', 'mogilaLink', 'alexandriaLink']) {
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

if (params.get('room') === 'alexandria') {
  get('openDesk').hidden = false;
  get('mogilaLink').removeAttribute('aria-current');
  get('alexandriaLink').setAttribute('aria-current', 'page');
  get('mogilaRoom').hidden = true;
  get('alexandriaRoom').hidden = false;
  const status = get('roomStatus');
  try {
    const { showAlexandria } = await import('./alexandria/viewer.js');
    showAlexandria(get('alexandriaView'), get('flyRoom'), get('resetRoom'), get('roomHints'), openDesk);
    status.hidden = true;
  } catch (error) {
    status.textContent = 'The local 3D view could not load. You can still open the full reconstruction below.';
    console.error(error);
  }
} else {
  roomBook = document.createElement('iframe');
  roomBook.id = 'model';
  roomBook.title = 'Read the cipher casebook in the Gothic Library at Mogiła Abbey';
  const url = new URL('index.html?embed&room=mogila', location.href);
  if (/^\d{1,3}$/.test(opening)) url.searchParams.set('open', opening);
  roomBook.src = url.href;
  get('mogilaView').append(roomBook);
}
