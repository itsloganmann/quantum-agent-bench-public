import { medals } from './media.js';
import {
  $,
  $$,
  card,
  cta,
  heading,
  icon,
  esc,
  medal,
  name,
  num,
  pct,
  done,
  replay,
  theme,
  circle,
  intro,
} from './ui.js';
function hero(d, keys, current) {
  const key = keys[current],
    g = done(d).find((x) => x.event === key),
    e = d.events[key];
  return `<div class="poster art ${key}"></div><div class="heroinner">
 <div class="eyebrow">${icon('film', 17)} Featured replay · ${d.mode === 'demo' ? 'Simulation' : 'Preliminary'}</div>
 <h1>${esc(e.title)}</h1>
 <p>${intro[key] ?? esc(e.discipline)}</p>
 <div class="facts"><span>${icon('users')}8 agents</span><span>${icon('rounds')}${g.turns} rounds</span><span>${icon('flag')}${theme[key] || esc(e.discipline)}</span></div>
 <div class="buttons">${cta(replay(g).slice(1), 'Watch replay', 'play')}<a class="btn ghost" href="#events/${key}">Event details ${icon('arrow', 17)}</a></div></div>
 <div class="carousel"><div class="slides">${keys.map((k, i) => `<button aria-label="Feature ${esc(d.events[k].title)}" data-slide="${i}" aria-pressed="${current === i}"></button>`).join('')}</div>
 ${circle('back', 'previous', 'Previous event')}${circle('forward', 'next', 'Next event')}</div>`;
}
function table(d, k) {
  const rows = k ? [...d.table].sort((a, b) => a.results[k].rank - b.results[k].rank) : d.table;
  return `<table class="board"><thead><tr><th>Rank</th><th>Model</th>${k ? '<th>Trials</th><th>Mean</th>' : [0, 1, 2].map((i) => `<th>${medal(i)}</th>`).join('') + '<th>Pts</th>'}</tr></thead><tbody>${rows
    .map((p) => {
      let result = p.results[k],
        rank = k ? result.rank : p.rank;
      return `<tr><td class="rank m${rank - 1}">${rank}</td><td>${name(d, p.index, true)}</td>${k ? `<td>${result.n}</td><td>${pct(result.mean)}</td>` : p.medals.map((n) => `<td>${n}</td>`).join('') + `<td>${p.points}</td>`}</tr>`;
    })
    .join('')}</tbody></table>`;
}
export function home(d) {
  const keys = Object.keys(d.events).filter((k) => done(d).some((g) => g.event === k));
  const live = d.games.filter((g) => g.status === 'running');
  const recent = keys
    .slice(1)
    .concat(keys.slice(0, 1))
    .map((k) => done(d).find((g) => g.event === k));
  $('#content').innerHTML =
    `${live.map((g) => `<a class="banner" href="${replay(g)}">Watch in progress · ${esc(d.events[g.event].title)} ${icon('arrow')}</a>`).join('')}
 ${keys.length ? '<section class="hero" aria-label="Featured competition"></section>' : '<h1>Championship</h1><p>No games complete yet.</p>'}
 <div class="split">
 <section>${heading('trophy', 'Championship standings', `<label class="select"><select aria-label="Standings by discipline" id="filter"><option value="">All disciplines</option>${keys.map((k) => `<option value="${k}">${theme[k] || esc(d.events[k].discipline)}</option>`).join('')}</select>${icon('down', 15)}</label>`)}
 <div class="panel" id="board">${table(d, '')}</div>
 <p class="note">${d.mode === 'demo' ? 'Simulated standings from deterministic mock policies. No model inference.' : 'Preliminary data. Unverified.'} <a href="#methodology">Scoring rules</a></p></section>
 <section>${heading('film', 'Latest replays', `<a class="link" href="#events">View all ${icon('arrow', 16)}</a>`)}
 <div class="panel cards">${recent.map((g) => card(d, g)).join('')}</div></section></div>
 ${heading('activity', 'Performance by discipline', `<a class="link" href="#compare">Compare models ${icon('arrow', 16)}</a>`)}
 <div class="panel matrix">${d.table.map((row) => `<div>${name(d, row.index)}${keys.map((k) => `<a href="#events/${k}" style="--value:${row.results[k].mean * 100}%"><small>${theme[k] || esc(k)}</small>${pct(row.results[k].mean)}</a>`).join('')}</div>`).join('')}</div>`;
  medals(d);
  let current = 0;
  function show(i) {
    current = (i + keys.length) % keys.length;
    $('.hero').innerHTML = hero(d, keys, current);
    $('#back').onclick = () => show(current - 1);
    $('#forward').onclick = () => show(current + 1);
    $$('[data-slide]').forEach((el) => (el.onclick = () => show(+el.dataset.slide)));
  }
  if (keys.length) show(0);
  $('#filter').onchange = (ev) => ($('#board').innerHTML = table(d, ev.target.value));
}
