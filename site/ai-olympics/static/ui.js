export const archive = document.documentElement.dataset.archive === 'true';
export const source = 'https://github.com/itsloganmann/quantum-agent-bench-public';
export const paths = {
  play: '<path d="M6 4q0-2 2-1l13 8q2 1 0 2L8 21q-2 1-2-1z" fill="currentColor" stroke="none"/>',
  pause: '<path d="M6 4v16M18 4v16" stroke-width="5"/>',
  previous: '<path d="M15 6l-6 6 6 6"/>',
  next: '<path d="M9 6l6 6-6 6"/>',
  arrow: '<path d="M4 12h16m-7-7 7 7-7 7"/>',
  down: '<path d="m6 9 6 6 6-6"/>',
  trophy: '<path d="M7 3h10v7a5 5 0 0 1-10 0zM7 5H2q0 7 5 7m10-7h5q0 7-5 7m-5 3v5m-5 1h10"/>',
  film: '<rect x="2" y="5" width="20" height="15" rx="3"/><path d="m10 10 5 3-5 3z"/>',
  activity: '<path d="M2 13h5l3-9 4 16 3-9 2 2h3"/>',
  users:
    '<circle cx="9" cy="8" r="4"/><path d="M2 20v-2a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v2M16 4q6 4 0 8m2 2q4 1 4 6"/>',
  rounds: '<path d="m3 8 9-5 9 5-9 5zM3 12l9 5 9-5M3 16l9 5 9-5"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>',
  github:
    '<path fill="currentColor" stroke="none" d="M12 1a11 11 0 0 0-3.5 21.4c.55.1.75-.23.75-.52v-2.1c-3.07.67-3.72-1.31-3.72-1.31-.5-1.29-1.22-1.63-1.22-1.63-1-.68.08-.67.08-.67 1.1.08 1.69 1.14 1.69 1.14.99 1.68 2.58 1.2 3.2.91.1-.71.39-1.2.7-1.47-2.45-.28-5.02-1.22-5.02-5.44 0-1.2.43-2.19 1.14-2.96-.12-.28-.5-1.4.11-2.91 0 0 .93-.3 3.03 1.13a10.5 10.5 0 0 1 5.52 0c2.1-1.43 3.03-1.13 3.03-1.13.61 1.51.23 2.63.11 2.91a4.3 4.3 0 0 1 1.14 2.96c0 4.23-2.58 5.16-5.03 5.43.4.35.75 1.01.75 2.05v3.09c0 .29.2.63.76.52A11 11 0 0 0 12 1"/>',
  link: '<path d="m9 15 6-6m-5-3 2-2a6 6 0 0 1 8 8l-2 2M6 10l-2 2a6 6 0 0 0 8 8l2-2"/>',
  menu: '<path d="M3 6h18M3 12h18M3 18h18"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6m0-10v.2"/>',
  download: '<path d="M12 3v12m-5-5 5 5 5-5M3 16v5h18v-5"/>',
  chart: '<path d="M4 20V9m8 11V4m8 16v-7" stroke-width="4"/>',
  flag: '<path d="M5 22V3q4-2 8 0t7 0v11q-3 2-7 0t-8 0"/>',
};
export const icon = (name, n = 18) =>
  `<svg aria-hidden="true" width="${n}" height="${n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">${paths[name]}</svg>`;
export const esc = (v) =>
  String(v).replace(
    /[&<>"']/g,
    (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c],
  );
export const $ = (s) => document.querySelector(s);
export const $$ = (s) => [...document.querySelectorAll(s)];
export const pct = (v) => (v == null ? 'N/A' : (v * 100).toFixed(1) + '%');
export const num = (v) => String(v).padStart(2, '0');
export const medal = (i) =>
  `<svg viewBox="0 0 20 24" width="17" height="21" aria-label="${['Gold', 'Silver', 'Bronze'][i]}" role="img" class="medal m${i}"><path d="M2 1h6l5 9H7zM12 1h6l-5 9H7z" fill="currentColor" opacity=".8"/><circle cx="10" cy="15" r="7" fill="currentColor"/><circle cx="10" cy="15" r="4.7" stroke="#0003" fill="none"/></svg>`;
export const theme = {
  island: 'Strategy',
  mafia: 'Social',
  gaslight: 'Reasoning',
  escape: 'Spatial',
  ceo: 'Economics',
};
export const intro = {
  island: 'Eight agents. One island. Twelve days to survive.',
  mafia: 'Two impostors. Six townspeople. Who can you trust?',
  escape: 'Three clues, one locked vault and fourteen moves.',
  ceo: 'Ten quarters to turn a startup into a profitable business.',
  gaslight: 'When the reviewer pushes back, who changes their mind?',
};
export const logo = (m) =>
  `<span class="logo" style="--color:${m.color};--mark:url(icons/${m.icon}.svg)" aria-hidden="true"></span>`;
export const name = (d, i, provider = false) =>
  `<a class="person" href="#models/${i}">${logo(d.roster[i])}<span>${esc(d.roster[i].name)}${provider ? `<small>${esc(d.roster[i].provider)}</small>` : ''}</span></a>`;
export const heading = (i, t, after = '') =>
  `<div class="heading"><h2>${icon(i, 23)}${esc(t)}</h2>${after}</div>`;
export const cta = (url, t, i) => `<a class="btn primary" href="#${url}">${icon(i)}${t}</a>`;
export const circle = (id, i, label) =>
  `<button class="circle" id="${id}" aria-label="${label}" title="${label}">${icon(i, 21)}</button>`;
export const done = (d) => d.games.filter((g) => g.status === 'complete');
export const replay = (g, t = 0) => `#watch/${g.id}/${t}`;
export function card(d, g) {
  const e = d.events[g.event];
  return `<a class="card" href="${replay(g)}"><div class="thumb art ${g.event}"><span>${icon('play', 16)}</span></div><div><strong>${esc(e.title)}</strong><small>${esc(e.discipline)}</small><small class="meta">Trial ${num(g.trial)} <b>·</b> ${g.turns} rounds</small></div>${icon('next')}</a>`;
}
export function notify(message) {
  $('#notice').textContent = message;
  clearTimeout(notify.timer);
  notify.timer = setTimeout(() => ($('#notice').textContent = ''), 3500);
}
export async function get(url) {
  const r = await fetch(archive ? '.' + url + '.json' : url);
  if (!r.ok) throw Error('Unavailable result');
  return r.json();
}
