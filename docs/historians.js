// Keep the site's image fallback for visitors without a local mail app.
(() => {
  const topic = document.getElementById('topic');
  const compose = document.getElementById('compose');
  function update() {
    const title = topic.value ? topic.selectedOptions[0].text : 'Collaboration proposal';
    const reference = topic.value ? 'https://cyphersolver.com/' + topic.value + '.html' : '';
    const subject = 'Historical research — ' + title;
    const body = ['Hello Cyphersolver,', '', title, reference, '', 'My research question or lead:',
      '', 'Relevant experience and languages:', '', 'How I would like to collaborate:',
      '', 'Name and optional affiliation:'].join('\r\n');
    compose.href = 'mailto:' + ['dnbourdeau', 'gmail.com'].join('@') +
      '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  }
  document.querySelectorAll('[data-topic]').forEach(a => a.addEventListener('click', () => {
    topic.value = a.dataset.topic;
    update();
  }));
  topic.parentElement.hidden = false;
  topic.addEventListener('change', update);
  update();
})();
