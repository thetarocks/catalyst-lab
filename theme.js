// Load before the stylesheet so the saved theme is applied on the first paint.
(() => {
  const key = 'yourcatalyst-theme';
  const systemTheme = matchMedia('(prefers-color-scheme: dark)');
  const root = document.documentElement;
  const themeColor = document.querySelector('meta[name="theme-color"]');
  let toggle;
  let preference;

  function readPreference() {
    try {
      const stored = localStorage.getItem(key);
      return stored === 'dark' || stored === 'light' ? stored : undefined;
    } catch {
      return undefined;
    }
  }

  function applyTheme() {
    const theme = preference ?? (systemTheme.matches ? 'dark' : 'light');
    root.dataset.theme = theme;
    themeColor?.setAttribute('content', theme === 'dark' ? '#161525' : '#faf8f2');
    toggle?.setAttribute('aria-pressed', String(theme === 'dark'));
  }

  preference = readPreference();
  applyTheme();

  systemTheme.addEventListener('change', applyTheme);
  window.addEventListener('storage', (event) => {
    if (event.key === key || event.key === null) {
      preference = readPreference();
      applyTheme();
    }
  });

  document.addEventListener('DOMContentLoaded', () => {
    toggle = document.querySelector('.theme-toggle');
    if (!toggle) return;

    applyTheme();
    toggle.hidden = false;
    toggle.addEventListener('click', () => {
      preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try {
        localStorage.setItem(key, preference);
      } catch {
        // The switch still works for the current page when storage is unavailable.
      }
      applyTheme();
    });
  });
})();
