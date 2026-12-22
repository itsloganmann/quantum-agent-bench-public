function applyTheme(value) {
  document.documentElement.dataset.theme = value;
  document.querySelector('meta[name="theme-color"]').content =
    value === 'light' ? '#f5f3ec' : '#0e0f11';
}
let initial = 'dark';
try {
  if (localStorage.getItem('qab-theme') === 'light') initial = 'light';
} catch { /* Storage may be disabled. */ }
applyTheme(initial);

function bindTheme() {
  const btn = document.getElementById('theme');
  function label() {
    const next = document.documentElement.dataset.theme === 'dark' ? 'Light' : 'Dark';
    btn.textContent = next;
    btn.setAttribute('aria-label', 'Switch to the ' + next.toLowerCase() + ' theme');
  }
  label();
  btn.onclick = () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    label();
    try { localStorage.setItem('qab-theme', next); } catch { /* This visit only. */ }
  };
}
