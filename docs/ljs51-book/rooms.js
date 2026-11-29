const params = new URLSearchParams(location.search);
const get = id => document.getElementById(id);
const open = params.get('open') ?? '';
if (/^\d{1,3}$/.test(open)) {
  for (const id of ['returnToBook', 'damascusLink', 'mogilaLink', 'alexandriaLink']) {
    const link = get(id);
    const url = new URL(link.href);
    url.searchParams.set('open', open);
    link.href = url.href;
  }
}

if (params.get('room') === 'alexandria') {
  get('mogilaLink').removeAttribute('aria-current');
  get('alexandriaLink').setAttribute('aria-current', 'page');
  get('mogilaRoom').hidden = true;
  get('alexandriaRoom').hidden = false;
  const status = get('roomStatus');
  try {
    const { showAlexandria } = await import('./alexandria/viewer.js');
    showAlexandria(get('alexandriaView'), get('flyRoom'), get('resetRoom'), get('roomHints'));
    status.hidden = true;
  } catch (error) {
    status.textContent = 'The local 3D view could not load. You can still open the full reconstruction below.';
    console.error(error);
  }
} else {
  const viewer = document.createElement('iframe');
  viewer.id = 'model';
  viewer.title = 'Interactive 3D model of the Gothic library at Mogiła Abbey';
  viewer.src = 'https://sketchfab.com/models/abf15eb87b85435d9ace290b84d8d856/embed?autostart=1';
  viewer.allowFullscreen = true;
  get('mogilaView').append(viewer);
}
