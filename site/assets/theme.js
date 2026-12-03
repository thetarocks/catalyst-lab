// Apply the saved appearance before the page styles load.
(() => {
  const atlas = document.currentScript?.hasAttribute('data-atlas-theme');
  const key = atlas ? 'organic-reaction-atlas-theme' : 'yourcatalyst-theme';
  const domain = 'yourcatalyst.in';
  const cookieName = 'yourcatalyst-theme';
  const parameter = 'yc-theme';
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  const themeColor = document.querySelector('meta[name="theme-color"]');
  const isCatalyst = host => host === domain || host.endsWith('.' + domain);
  const canShareCookie = location.protocol === 'https:' && isCatalyst(location.hostname);
  const valid = value => value === 'dark' || value === 'light' ? value : undefined;
  let links = [];
  let toggle;
  let preference;

  function readCookie() {
    if (!canShareCookie) return;
    try {
      const entry = document.cookie.split(';').map(item => item.trim()).find(item => item.startsWith(cookieName + '='));
      return valid(entry?.split('=')[1]);
    } catch {
      return undefined;
    }
  }

  function readLocal() {
    try { return valid(localStorage.getItem(key)); } catch { return undefined; }
  }

  function save(value) {
    try { localStorage.setItem(key, value); } catch { /* The current page still applies the choice. */ }
    if (canShareCookie && readCookie() !== value) {
      try {
        document.cookie = `${cookieName}=${value}; Domain=${domain}; Path=/; Max-Age=31536000; SameSite=Lax; Secure`;
      } catch { /* Navigation links can still carry the choice. */ }
    }
  }

  function apply() {
    const theme = preference ?? (system.matches ? 'dark' : 'light');
    const changed = root.dataset.theme !== theme;
    root.dataset.theme = theme;
    themeColor?.setAttribute('content', theme === 'dark' ? '#161525' : '#faf8f2');
    toggle?.setAttribute('aria-pressed', String(theme === 'dark'));
    for (const { link, url } of links) {
      if (preference) url.searchParams.set(parameter, preference);
      else url.searchParams.delete(parameter);
      link.href = url.href;
    }
    if (atlas && changed) window.dispatchEvent(new Event('atlas-themechange'));
  }

  function refresh() {
    preference = readCookie() ?? readLocal() ?? preference;
    apply();
  }

  const page = new URL(location.href);
  const shared = readCookie();
  const incoming = valid(page.searchParams.get(parameter));
  preference = incoming ?? shared ?? readLocal();
  if (incoming || (canShareCookie && preference && !shared)) save(preference);
  if (page.searchParams.has(parameter)) {
    page.searchParams.delete(parameter);
    try { history.replaceState(history.state, '', page); } catch { /* Some file previews restrict URL changes. */ }
  }
  apply();

  system.addEventListener('change', apply);
  window.addEventListener('focus', refresh);
  window.addEventListener('pageshow', refresh);
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) refresh();
  });

  document.addEventListener('DOMContentLoaded', () => {
    const candidates = document.querySelectorAll('a[href^="https://yourcatalyst.in/"], a[href^="https://lab.yourcatalyst.in/"], a[href^="https://thetarocks.github.io/organic-reaction-atlas/"]');
    links = [...candidates].map(link => ({link, url: new URL(link.href)}))
      .filter(({ url }) => url.origin !== location.origin);
    toggle = document.querySelector(atlas ? '#theme-toggle' : '.theme-toggle');
    apply();
    if (!toggle) return;
    toggle.hidden = false;
    toggle.addEventListener('click', () => {
      preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
      save(preference);
      apply();
    });
  });
})();
