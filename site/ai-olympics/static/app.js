import { $, $$, archive, esc, icon, source, get } from './ui.js';
import { home } from './home.js';
import { events, models, compare, methodology } from './pages.js';
import { watch } from './watch.js';

let ids,
  cleanup = () => {},
  generation = 0;
const routes = { overview: home, events, models, compare, methodology, watch };
const title = (k) => k[0].toUpperCase() + k.slice(1);
async function render() {
  const tick = ++generation;
  cleanup();
  cleanup = () => {};
  const [part, ...args] = location.hash.slice(1).split('/');
  const page = Object.hasOwn(routes, part) ? part : 'overview';
  try {
    ids = await get('/api/seasons');
    if (!ids.length) {
      $('#content').innerHTML =
        '<h1>AI Olympics</h1><p>No local championships. Run <code>uv run python -m arena demo</code> to begin.</p>';
      return;
    }
    const url = new URL(location.href);
    const season = page === 'watch' ? args[0]?.split('.')[0] : url.searchParams.get('season');
    const id = ids.includes(season) ? season : ids[0];
    const d = await get('/api/seasons/' + id);
    if (tick !== generation) return;

    url.searchParams.set('season', id);
    history.replaceState(null, '', url);
    const label = d.mode === 'demo' ? 'Demo' : 'Preliminary';
    document.title = title(page) + ' | AI Olympics';
    $('header').innerHTML =
      `<div class="bar"><a class="brand" href="#overview"><img src="../brand/emula-mark.svg" alt="">AI OLYMPICS</a>
 <nav id="nav">${archive ? '<a class="return" href="../">Quantum Agent Bench</a>' : ''}${Object.keys(routes)
   .slice(0, -1)
   .map(
     (key) =>
       `<a href="#${key}" class="${key === (page === 'watch' ? 'events' : page) ? 'active' : ''}">${title(key)}</a>`,
   )
   .join('')}</nav>
 <div class="tools">${archive ? '<a class="qab" href="../">Quantum Agent Bench</a>' : `<a href="${source}" aria-label="GitHub repository">${icon('github', 22)}</a>`}
 <label class="select season"><select aria-label="Championship season">${ids.map((s) => `<option value="${s}" ${s === id ? 'selected' : ''}>${s === id ? label + ' · ' : ''}${title(s.replaceAll('-', ' '))}</option>`).join('')}</select>${icon('down', 14)}</label>
 <button id="theme" type="button">Theme</button>
 <button aria-label="Navigation" id="menu" aria-expanded="false" aria-controls="nav">${icon('menu', 24)}</button></div></div>
 <div class="simulation">Simulation only · Scripted players use model names. No model results.</div>`;
    bindTheme();
    $('#menu').onclick = () => $('#menu').setAttribute('aria-expanded', $('nav').classList.toggle('open'));
    $('.season select').onchange = (ev) => (location.href = '?season=' + ev.target.value + '#overview');
    $('footer').innerHTML =
      `<span>AI Olympics · Emula Labs</span><span>${label} · ${title(d.track)} · ${d.date.slice(0, 10)} UTC</span><a href="#methodology">Methodology</a>${archive ? '<a href="../">Back to Quantum Agent Bench</a>' : `<a href="${source}">Source code</a>`}`;
    $('#content').innerHTML = '';
    const dispose = await routes[page](d, ...args);
    if (tick !== generation) {
      if (dispose) dispose();
      return;
    }
    cleanup = dispose || (() => {});
    scrollTo(0, 0);
    if (location.hash === '#content') $('#content').focus();
  } catch (error) {
    console.error(error);
    $('#content').innerHTML =
      '<h1>Result unavailable</h1><a class="link" href="#events">Browse recorded games</a>';
  }
}
addEventListener('hashchange', render);
render();
