(() => {
  const section = document.querySelector('.roast-process');
  if (!section) return;

  const rail = section.querySelector('.roast-process__rail');
  const frames = section.querySelector('.roast-process__photos');
  const notes = [...section.querySelectorAll('.roast-process__note')];
  const buttons = [...rail.querySelectorAll('button')];
  const desktop = window.matchMedia('(min-width: 800px)');
  const images = notes.map(note => note.querySelector('img'));
  images.forEach(image => frames.append(image));
  rail.hidden = false;
  section.classList.add('is-ready');

  let active = -1;
  function select(index) {
    if (active === index) return;
    active = index;
    notes.forEach((note, i) => {
      const current = i === active;
      note.toggleAttribute('data-current', current);
      images[i].hidden = !current;
      buttons[i].setAttribute('aria-pressed', String(current));
    });
  }

  function selectVisible() {
    if (!desktop.matches) return;
    const centre = window.innerHeight / 2;
    const rect = section.getBoundingClientRect();
    if (rect.bottom < 0 || rect.top > window.innerHeight) return;
    let bestDistance = Infinity;
    let nearest = 0;
    notes.forEach((note, i) => {
      const bounds = note.getBoundingClientRect();
      const distance = Math.abs(bounds.top + bounds.height / 2 - centre);
      if (distance < bestDistance) {
        bestDistance = distance;
        nearest = i;
      }
    });
    select(nearest);
  }

  let frame = 0;
  function onScroll() {
    if (!desktop.matches || frame) return;
    frame = requestAnimationFrame(() => { frame = 0; selectVisible(); });
  }

  buttons.forEach((button, i) => {
    button.addEventListener('click', () => {
      if (desktop.matches) notes[i].scrollIntoView({block: 'center', behavior: 'instant'});
      select(i);
    });
  });
  select(0);
  selectVisible();
  window.addEventListener('scroll', onScroll, {passive: true});
  window.addEventListener('resize', onScroll);
})();
