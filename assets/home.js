(() => {
  const film = document.querySelector('#film');
  const control = document.querySelector('#film-control');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const portrait = matchMedia('(max-width: 650px) and (orientation: portrait)');
  let pausedByReader = false;
  let inView = true;
  function chooseFilm() {
    film.src = portrait.matches ? '/assets/hero-mobile.mp4' : '/assets/hero-desktop.mp4';
    film.classList.remove('ready');
  }
  function play() {
    if (!film.getAttribute('src')) chooseFilm();
    film.play().catch(() => {});
  }
  function syncControl() {
    control.classList.toggle('playing', !film.paused);
    control.querySelector('span').textContent = film.paused ? 'Play film' : 'Pause film';
  }
  film.addEventListener('playing', () => {film.classList.add('ready'); syncControl();});
  film.addEventListener('pause', syncControl);
  control.hidden = false;
  control.addEventListener('click', () => {
    pausedByReader = !film.paused;
    if (pausedByReader) film.pause(); else play();
  });
  new IntersectionObserver(([entry]) => {
    inView = entry.isIntersecting;
    if (!inView) film.pause();
    else if (!pausedByReader && !reduced.matches && !navigator.connection?.saveData) play();
  }, {threshold: .05}).observe(film);
  portrait.addEventListener('change', () => {
    if (!film.getAttribute('src')) return;
    const resume = !film.paused;
    chooseFilm();
    if (resume && inView) play();
  });
  reduced.addEventListener('change', () => {
    if (reduced.matches) { film.pause(); film.classList.remove('ready'); }
    else if (!pausedByReader && inView) play();
  });
  const menu = document.querySelector('.mobile-nav');
  menu.addEventListener('click', e => {if (e.target.closest('a')) menu.open = false;});
  document.addEventListener('click', e => {if (!menu.contains(e.target)) menu.open = false;});
  document.addEventListener('keydown', e => {if (e.key === 'Escape' && menu.open) {menu.open=false;menu.querySelector('summary').focus();}});
})();
