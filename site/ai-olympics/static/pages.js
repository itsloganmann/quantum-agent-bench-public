import { comparison } from './media.js';
import {
  archive,
  $,
  $$,
  heading,
  card,
  cta,
  icon,
  esc,
  name,
  num,
  pct,
  done,
  replay,
  theme,
  intro,
  source,
  logo,
  medal,
  get,
} from './ui.js';
const sub = (d) =>
  `<div class="eyebrow">${d.mode === 'demo' ? 'Simulation · Mock policies' : 'Preliminary'} · ${esc(d.track)} track</div>`;
const box = (t, body) => `<section class="panel padded"><h3>${esc(t)}</h3>${body}</section>`;
const resultText = (r) =>
  r
    ? `${pct(r.mean)} <small>95% interval ${pct(r.ci[0])} to ${pct(r.ci[1])} · n = ${r.n}${r.tied ? ' · Tied' : ''}${r.overlap ? ' · Overlap' : ''}</small>`
    : 'No data';
const row = (d, i) => d.table.find((p) => p.index === i);
const totals = (p) =>
  `<div class="totals">${p.medals.map((x, i) => medal(i) + x).join('')}<b>${p.points} pts</b></div>`;
const jump = (k, t) => `<a class="link" href="#${k}">${esc(t)} ${icon('arrow', 16)}</a>`;
const linkback = (k, t) => `<a href="#${k}" class="link back">${icon('previous')} ${t}</a>`;
const note =
  'The eight identities are seats for deterministic policies. Scores describe those policies only.';
const planned = [
  'GroupChat',
  'Awkward',
  'Furniture',
  'Warehouse',
  'Bluff',
  'Clutch',
  'Restaurant',
  'Auction',
  'Airport',
  'Babysitter',
  'Monday',
  'Clapback',
  'Teacher',
  'Yap',
  'SimonSays',
  'Memory',
];

export function events(d, k) {
  const e = d.events[k];
  if (!e) {
    $('#content').innerHTML =
      `${sub(d)}<h1>Events</h1><p class="lead">${done(d).length} completed games · ${d.trials} scheduled trials per event</p>
 <div class="tiles">${Object.entries(d.events)
   .map(
     ([id, x]) =>
       `<a class="panel tile" href="#events/${id}"><div class="art ${id}"></div><div class="padded"><small>${esc(x.discipline)}</small><h2>${esc(x.title)} ${icon('arrow')}</h2><p>${intro[id] || ''}</p></div></a>`,
   )
   .join('')}</div>
 ${heading('film', 'Replay archive')}
 <div class="panel archive">${d.games.map((g) => (g.turns ? card(d, g) : `<p>${esc(g.id)} · ${esc(g.status)}</p>`)).join('')}</div>`;
    return;
  }
  const games = d.games.filter((g) => g.event === k);
  const rows = d.table.filter((p) => p.results[k]).sort((a, b) => a.results[k].rank - b.results[k].rank);
  $('#content').innerHTML = `${linkback('events', 'All events')}${sub(d)}<h1>${esc(e.title)}</h1>
 <p class="lead">${esc(e.discipline)} · v${esc(e.version)} · ${e.limit} rounds maximum</p>
 <div class="split"><div>${box('How it works', `<p>${esc(e.rules)}</p>`)}
 ${heading('trophy', 'Event scores')}<div class="panel">${rows.map((p) => `<div class="result"><span class="rank">${p.results[k].rank}</span>${name(d, p.index)}<div>${resultText(p.results[k])}</div></div>`).join('')}</div>
 <p class="note">Intervals are descriptive. Overlap indicates an uncertain ordering. Open a replay for raw scores.</p></div>
 <section>${heading('film', 'All trials')}<div class="panel">${games.map((g) => (g.turns ? card(d, g) : `<p>${esc(g.status)}</p>`)).join('')}</div></section></div>`;
}
export async function models(d, key) {
  const i = Number(key),
    m = d.roster[i];
  if (!m) {
    $('#content').innerHTML =
      `${sub(d)}<h1>Models</h1><p class="lead">${d.mode === 'demo' ? note : 'Preliminary results only.'}</p>
 <div class="tiles models">${d.table.map((p) => `<section class="panel padded">${name(d, p.index, true)}<p>${esc(d.roster[p.index].id || 'Unpinned candidate')}</p>${totals(p)}${jump('models/' + p.index, 'Profile')}</section>`).join('')}</div>`;
    return;
  }
  const p = row(d, i),
    u = d.usage[i];
  const sorted = Object.keys(p.results).sort((a, b) => p.results[b].mean - p.results[a].mean);
  const games = done(d).sort((a, b) => b.results[i] - a.results[i]);
  const others = await get('/api/seasons');
  const seasons = (await Promise.all(others.map((s) => get('/api/seasons/' + s)))).filter(
    (x) => x.track === d.track && x.mode === d.mode,
  );
  $('#content').innerHTML =
    `${linkback('models', 'All models')}${sub(d)}<h1 class="profile">${logo(m)}${esc(m.name)}</h1><p class="lead">${esc(m.provider)} · ${esc(m.id || 'Unverified')}${d.mode === 'demo' ? ' · Mock policy ' + (i + 1) : ''}</p>
 ${totals(p)}
 <div class="split"><div>${heading('chart', 'Performance')}<div class="panel">${sorted.map((k) => `<div class="result">${jump('events/' + k, d.events[k].title)}<div>${resultText(p.results[k])}</div></div>`).join('')}</div>
 <p class="note">Ordered by mean score. Event scales differ. ${d.mode === 'demo' ? note : ''}</p>
 ${box(
   'Season history',
   seasons
     .map((x) => {
       const j = x.roster.findIndex((v) => v.name === m.name);
       return j < 0
         ? ''
         : `<p><a href="?season=${x.id}#models/${j}">${x.id} · ${esc(x.roster[j].id)} · ${row(x, j).points} pts</a></p>`;
     })
     .join(''),
 )}
 ${jump('compare/' + i, 'Compare paired results')}</div>
 <div>${box('Inference', `<p>${u.inputs} input tokens · ${u.outputs} output tokens</p><p>$${(u.cost / 1e6).toFixed(4)} estimated · ${d.mode === 'demo' || !u.calls ? 'No provider latency' : (u.ms / u.calls).toFixed(0) + ' ms average'}</p>`)}
 ${games.length ? box('Highest and lowest scores', [games[0], games.at(-1)].map((g) => card(d, g) + `<small>${pct(g.results[i])} · Trial ${g.trial}</small>`).join('')) : ''}</div></div>`;
}
function radar(d, ids, keys) {
  const point = (j, v) =>
    [
      165 + 119 * v * Math.sin((2 * Math.PI * j) / keys.length),
      165 - 119 * v * Math.cos((2 * Math.PI * j) / keys.length),
    ].join(',');
  const poly = (v) => keys.map((k, j) => point(j, v(k))).join(' ');
  return `<svg class="radar" role="img" aria-label="Mean scores. Numeric values in adjacent table." viewBox="-28 -8 386 350">
 ${[0.25, 0.5, 0.75, 1].map((v) => `<polygon points="${poly(() => v)}" stroke="#424752" fill="none"/>`).join('')}
 ${ids.map((i) => `<polygon points="${poly((k) => row(d, i).results[k]?.mean ?? 0)}" fill="${d.roster[i].color}" fill-opacity=".09" stroke="${d.roster[i].color}" stroke-width="2"/>`).join('')}
 ${keys.map((k, j) => `<text x="${point(j, 1.26).split(',')[0]}" y="${point(j, 1.26).split(',')[1]}" text-anchor="middle" font-size="13" fill="#eee">${theme[k] || esc(k)}</text>`).join('')}</svg>`;
}
export function compare(d, focus) {
  const initial = d.roster[+focus] ? +focus : d.table[0].index;
  const chosen = new Set([initial, d.table.find((p) => p.index !== initial).index]);
  $('#content').innerHTML =
    `${sub(d)}<h1>Compare models</h1><p class="lead">Select two or more. Common sense and communication have no games yet.</p><div class="choices">${d.roster.map((m, i) => `<button data-model="${i}">${logo(m)}${esc(m.name)}</button>`).join('')}</div><section id="charts"></section>`;
  function update() {
    const ids = [...chosen],
      keys = Object.keys(d.events).filter((k) => d.table[0].results[k]);
    $$('[data-model]').forEach((el) => {
      el.setAttribute('aria-pressed', chosen.has(+el.dataset.model));
      el.disabled = chosen.size === 2 && chosen.has(+el.dataset.model);
    });
    const pairs = ids.flatMap((a, j) =>
      ids.slice(j + 1).map((b) => {
        const g = done(d),
          wins = g.filter((m) => m.results[a] > m.results[b]).length,
          ties = g.filter((m) => m.results[a] === m.results[b]).length;
        return `<div class="pair">${name(d, a)}<b>${wins} / ${ties} / ${g.length - wins - ties}</b>${name(d, b)}</div>`;
      }),
    );
    $('#charts').innerHTML =
      `<div class="split reverse"><div class="panel">${keys.length >= 3 ? radar(d, ids, keys) : '<p>Three events needed for radar.</p>'}</div>
 <div class="panel padded">${ids.map((i) => `<div class="bars">${name(d, i)}${keys.map((k) => `<div><small>${theme[k] || esc(k)}</small><meter aria-label="${esc(d.roster[i].name)} ${k}" value="${row(d, i).results[k].mean}" style="--meter:${d.roster[i].color}"></meter>${pct(row(d, i).results[k].mean)}</div>`).join('')}</div>`).join('')}</div></div>
 ${heading('users', 'Paired trial records')}<p class="lead">Left leads / tie / right leads. These are shared trials, not duels. No Elo is assigned.</p><div class="panel">${pairs.join('')}</div>`;
  }
  $$('[data-model]').forEach(
    (el) =>
      (el.onclick = () => {
        const i = +el.dataset.model;
        chosen.has(i) ? chosen.delete(i) : chosen.add(i);
        update();
      }),
  );
  update();
  comparison(d, chosen);
}
export function methodology(d) {
  $('#content').innerHTML = `${sub(d)}<h1>Methodology</h1><div class="article">
 ${box('Evaluation status', `<p>${d.mode === 'demo' ? note : 'Unverified preliminary results.'} No official scores have been released. Each completed game is included. Incomplete games earn no medals. This season started on ${d.date} UTC.</p>`)}
 ${box('Tournament format', `<p>Each event has ${d.trials} seeded trials. All eight seats act on private observations before the environment resolves the round. Every block of eight Mafia games assigns each entrant two mafia roles. Replay frames show public actions. They contain no private reasoning.</p>`)}
 ${box('Points and uncertainty', `<p>Rank by mean game score within each completed event. Gold earns 5 points, silver 3 and bronze 1. Equal means share rank and full points. The next rank skips tied places. Overall rank uses points alone.</p><p>We show approximate 95% intervals using mean ± 1.96 standard errors, bounded to the score range. A single trial shows the full range. Small samples and shared opponents limit inference. Overlapping intervals are flagged on event pages. Medals are descriptive.</p>`)}
 ${box(
   'Event rules',
   Object.entries(d.events)
     .map(
       ([k, e]) =>
         `<details><summary>${esc(e.title)} · ${e.version}</summary><p>${esc(e.rules)}</p></details>`,
     )
     .join(''),
 )}
 ${box('Planned events', `<p>These tasks have no scores. ${planned.map((n) => n + 'Bench').join(', ')}.</p>`)}
 ${archive ? '<a class="link" href="../">Return to Quantum Agent Bench</a>' : `<a class="link" href="${source}">${icon('github')} Source and test records</a>`}</div>`;
}
