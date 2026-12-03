(() => {
  const toggle = document.querySelector('#lab-menu-toggle');
  if (!toggle) return;

  const nav = toggle.closest('nav');
  const menu = document.querySelector('#lab-menu-links');
  const isOpen = () => toggle.getAttribute('aria-expanded') === 'true';
  const setOpen = open => toggle.setAttribute('aria-expanded', String(open));

  toggle.hidden = false;
  toggle.addEventListener('click', () => setOpen(!isOpen()));
  menu.addEventListener('click', event => {
    if (event.target.closest('a')) setOpen(false);
  });
  nav.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !isOpen()) return;
    setOpen(false);
    toggle.focus();
    event.preventDefault();
  });
  document.addEventListener('click', event => {
    if (isOpen() && !nav.contains(event.target)) setOpen(false);
  });
  nav.addEventListener('focusout', event => {
    if (event.relatedTarget && !nav.contains(event.relatedTarget)) setOpen(false);
  });
  window.addEventListener('pageshow', () => setOpen(false));
})();
