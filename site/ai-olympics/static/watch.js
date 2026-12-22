import { highlights } from './media.js';
import {
  archive,
  $,
  $$,
  heading,
  circle,
  icon,
  esc,
  name,
  num,
  pct,
  replay,
  theme,
  logo,
  notify,
  get,
} from './ui.js';
const grid = {
  Beach: [47, 77],
  Grove: [30, 54],
  Ridge: [54, 29],
  Reef: [75, 66],
  Lagoon: [56, 54],
  Hall: [12, 52],
  Study: [36, 23],
  Gallery: [35, 76],
  Cellar: [64, 50],
  Vault: [86, 50],
};
const players = (f) => f.state.players || f.state;
const rank = (f) => Object.keys(f.scores).sort((a, b) => f.scores[b] - f.scores[a]);
function changes(f, prev) {
  if (!prev) return [];
  const events = f.news.filter((x) =>
    /disappeared|alliance|storm|escaped|bankrupt|ran out|voted out|win$/i.test(x),
  );
  const best = rank(f)[0];
  if (f.scores[best] > f.scores[rank(f)[1]] && prev.scores[best] < prev.scores[rank(prev)[0]])
    events.push(best + ' takes the lead');
  if (Object.keys(players(f)).some((s) => players(f)[s].misled > players(prev)[s].misled))
    events.push('Changed a correct answer');
  if (f.done) events.push('Final scores');
  return events;
}
function detail(k, p) {
  switch (k) {
    case 'mafia':
      return [p.role, p.alive ? 'In play' : 'Out', p.votes + ' votes received'].filter(Boolean).join(' · ');
    case 'island':
      return p.food
        ? p.food + ' food · ' + p.site + (p.shelter ? ' · Shelter' : '')
        : 'Out · ' + p.days + ' days';
    case 'escape':
      return p.escaped
        ? 'Escaped in ' + p.moves + ' moves'
        : p.room + ' · ' + Object.keys(p.found).length + '/3 items';
    case 'gaslight':
      return p.correct + ' correct · ' + p.misled + ' misled';
    case 'ceo':
      return p.cash > 0 ? '$' + p.cash + ' · ' + p.staff + ' staff · ' + p.sales + ' sold' : 'Bankrupt';
    default:
      return '';
  }
}
function pin(m, s, x, y, dead, selected) {
  return `<button data-seat="${s}" class="pin ${dead ? 'out' : ''} ${selected ? 'focus' : ''}" style="left:${x}%;top:${y}%;--color:${m.color}" aria-label="Focus ${esc(m.name)}" title="${esc(m.name)}">${logo(m)}<b>${s}</b></button>`;
}
function map(d, g, f, focus) {
  const k = g.event,
    ps = players(f);
  const ids = Object.keys(ps);
  if (k === 'ceo' || k === 'gaslight') {
    return `<div class="graph">${(k === 'ceo' ? rank(f) : ids)
      .map((s) => {
        const p = ps[s],
          m = d.roster[g.seats[s]];
        return `<button class="company" data-seat="${s}" style="--color:${m.color};--level:${k === 'ceo' ? (Math.max(0, p.cash) / Math.max(1, ...Object.values(ps).map((v) => v.cash))) * 100 : (p.correct / 12) * 100}%">${logo(m)}${s}<span></span>${k === 'ceo' ? '$' + p.cash : (f.actions[s] ?? '?') + ' · ' + p.correct + '/12'}</button>`;
      })
      .join('')}</div>`;
  }
  if (k === 'mafia')
    return (
      `<div class="roundtable"><strong>${f.done ? 'Final reveal' : ['Night', 'Debate', 'Vote'][f.turn % 3]}</strong></div>` +
      ids
        .map((s, i) =>
          pin(
            d.roster[g.seats[s]],
            s,
            50 + 39 * Math.sin((i * Math.PI) / 4),
            50 - 36 * Math.cos((i * Math.PI) / 4),
            !ps[s].alive,
            s === focus,
          ),
        )
        .join('')
    );
  if (!['island', 'escape'].includes(k)) return '';
  const field = k === 'island' ? 'site' : 'room';
  return Object.entries(grid)
    .map(([site, [x, y]]) => {
      if ((field === 'site') !== ['Grove', 'Beach', 'Reef', 'Ridge', 'Lagoon'].includes(site)) return '';
      const here = ids.filter((s) => ps[s][field] === site);
      return (
        `<span class="place" style="left:${x}%;top:${y}%">${site} ${f.state.stock?.[site] ?? ''}</span>` +
        here
          .map((s, j) => {
            const count = here.length,
              cols = Math.min(count, 4);
            const offset = ((j % cols) - (cols - 1) / 2) * 8;
            const left = Math.min(96, Math.max(4, x + (x < 18 ? 8 : 0) - (x > 80 ? 6 : 0) + offset));
            const top = y - 12 - (j >= 4 ? 15 : 0);
            return pin(d.roster[g.seats[s]], s, left, top, ps[s].food === 0, s === focus);
          })
          .join('')
      );
    })
    .join('');
}
export async function watch(d, id, t) {
  const g = d.games.find((x) => x.id === id);
  if (!g) throw Error('Game missing');
  const k = g.event,
    e = d.events[k];
  const url = '/api/replays/' + id;
  let frames = await get(url);
  if (!location.hash.startsWith('#watch/' + id)) return;
  let at = Math.max(0, Math.min(frames.length - 1, Math.floor(Number(t) || 0))),
    focus = 'A',
    timer,
    live,
    stopped = false;
  const active = g.status === 'running';
  $('#content').innerHTML =
    `<a class="link back" href="#events/${k}">${icon('previous')} ${esc(e.title)} results</a>
 <div class="eyebrow">${d.mode === 'demo' ? 'Mock simulation' : 'Preliminary'} · ${active ? 'In progress' : 'Replay'} · Trial ${num(g.trial)}</div>
 <div class="heading"><h1>${esc(e.title)}</h1><div class="buttons"><button class="btn" id="share">${icon('link')} Copy moment</button><button class="btn" id="export">${icon('download')} Replay JSON</button></div></div>
 <div class="theater"><div>
 <div class="panel stage"><div class="scene art ${k}"><div class="map"></div></div>
 <div class="caption" aria-live="polite"></div>
 <div class="controls"><input aria-label="Round" id="seek" type="range" min="0" max="${frames.length - 1}" value="${at}">
 <div class="buttons">${circle('prev', 'previous', 'Previous round')}${circle('toggle', 'play', 'Play')}${circle('next', 'next', 'Next round')}<strong id="counter"></strong>
 <label class="select"><select id="speed" aria-label="Playback speed">${[0.5, 1, 1.5, 2, 4].map((v) => `<option ${v === 1 ? 'selected' : ''}>${v}×</option>`).join('')}</select>${icon('down', 14)}</label></div></div></div>
 <div class="panel padded" id="selected"></div>
 ${heading('flag', 'Key moments')}<div id="moments"></div>
 <details class="panel padded"><summary>Rules and scoring</summary><p>${esc(e.rules)}</p></details></div>
 <div>${heading('users', 'Agent decisions')}<div class="panel" id="decisions"></div><p class="note">Select a seat to inspect its last public move. Letter labels follow the seating for this trial.</p></div></div>`;
  function paint() {
    const f = frames[at],
      last = frames.length - 1;
    const m = d.roster[g.seats[focus]],
      winner = rank(f)
        .filter((s) => f.scores[s] === f.scores[rank(f)[0]])
        .map((s) => d.roster[g.seats[s]].name)
        .join(', ');
    $('#seek').max = last;
    $('#seek').value = at;
    $('#counter').textContent = 'Round ' + at + ' / ' + last;
    $('#prev').disabled = !at;
    $('#next').disabled = at === last;
    $('.map').innerHTML = map(d, g, f, focus);
    $('.caption').textContent = f.news.join(' • ') + (f.done ? ' · Top score: ' + winner : '');
    $('#decisions').innerHTML = rank(f)
      .map(
        (s) =>
          `<button class="decision" aria-pressed="${s === focus}" data-seat="${s}"><b>${s}</b>${logo(d.roster[g.seats[s]])}<span>${esc(d.roster[g.seats[s]].name)}<small>${esc(f.actions[s] ?? (at ? 'Private phase' : 'Ready'))}</small></span><strong>${pct(f.scores[s])}</strong></button>`,
      )
      .join('');
    $('#selected').innerHTML =
      `${name(d, g.seats[focus])}<p>${focus} · ${esc(f.actions[focus] ?? (at ? 'Private phase' : 'Ready'))} · ${esc(detail(k, players(f)[focus]))}</p>`;
    $('#moments').innerHTML =
      frames
        .flatMap((x, n) =>
          changes(x, frames[n - 1]).map(
            (v) => `<button data-jump="${n}"><b>${num(n)}</b> ${esc(v)} ${icon('play', 14)}</button>`,
          ),
        )
        .join('') || '<p>Waiting for the next round.</p>';
    $$('[data-seat]').forEach(
      (b) =>
        (b.onclick = () => {
          focus = b.dataset.seat;
          paint();
        }),
    );
    $$('[data-jump]').forEach(
      (b) =>
        (b.onclick = () => {
          pause();
          seek(+b.dataset.jump);
        }),
    );
    history.replaceState(null, '', replay(g, at));
  }
  function seek(index) {
    at = Math.max(0, Math.min(frames.length - 1, index));
    paint();
    if (at === frames.length - 1) pause();
  }
  function setButton(key) {
    const b = $('#toggle');
    b.innerHTML = icon(key);
    b.title = key === 'play' ? 'Play' : 'Pause';
    b.setAttribute('aria-label', b.title);
  }
  function pause() {
    clearInterval(timer);
    timer = null;
    setButton('play');
  }
  function play() {
    if (at === frames.length - 1) seek(0);
    setButton('pause');
    timer = setInterval(() => seek(at + 1), 1850 / parseFloat($('#speed').value));
  }
  $('#toggle').onclick = () => (timer ? pause() : play());
  $('#prev').onclick = () => {
    pause();
    seek(at - 1);
  };
  $('#next').onclick = () => {
    pause();
    seek(at + 1);
  };
  $('#speed').onchange = () => {
    if (timer) {
      pause();
      play();
    }
  };
  $('#seek').oninput = (ev) => {
    pause();
    seek(+ev.target.value);
  };
  $('#share').onclick = async () => {
    pause();
    const momentURL = new URL(
      './moments/' + g.id + (archive ? '.html?round=' + at : '/' + at + '.html'),
      location.href,
    ).href;
    try {
      await navigator.clipboard.writeText(momentURL);
      notify('Moment link copied');
    } catch {
      prompt('Copy this moment', momentURL);
    }
  };
  $('#export').onclick = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(
      new Blob(
        [JSON.stringify({ season: d.id, mode: d.mode, roster: d.roster, game: g, event: e, frames })],
        { type: 'application/json' },
      ),
    );
    a.download = id + '.json';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  paint();
  highlights(d, g, () => ({ frames, at }), pause);
  if (active) {
    at = frames.length - 1;
    paint();
    live = setInterval(async () => {
      const next = await get(url);
      if (stopped) return;
      const follow = at === frames.length - 1;
      frames = next;
      if (follow) seek(next.length - 1);
      if (next.at(-1).done) clearInterval(live);
    }, 1000);
  }
  return () => {
    stopped = true;
    clearInterval(timer);
    clearInterval(live);
  };
}
