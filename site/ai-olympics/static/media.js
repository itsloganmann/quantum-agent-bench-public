import { $, icon, pct, num, notify } from './ui.js';
const white = '#f8f9fc',
  green = '#d8b25a',
  muted = '#abb3c0',
  dark = '#0e0f11';
function save(blob, filename) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
function paint(c) {
  const ctx = c.getContext('2d');
  const rect = (x, y, w, h, fill) => {
    ctx.fillStyle = fill;
    ctx.fillRect(x, y, w, h);
  };
  const text = (value, x, y, size, color = white, max = c.width, display = false, align = 'left') => {
    ctx.fillStyle = color;
    ctx.font = display ? `600 ${size}px "IBM Plex Mono", monospace` : `600 ${size}px "IBM Plex Sans", sans-serif`;
    ctx.textAlign = align;
    ctx.fillText(value, x, y, max);
  };
  return { rect, text };
}
async function exportFile(btn, filename, render, seconds = 0, vertical = false) {
  btn.disabled = true;
  const before = btn.innerHTML;
  btn.textContent = 'Preparing…';
  try {
    await document.fonts.ready;
    const canvas = document.createElement('canvas');
    canvas.width = vertical ? 720 : 1280;
    canvas.height = vertical ? 1280 : 720;
    render(canvas, 0);
    if (!seconds) {
      const blob = await new Promise((resolve) => canvas.toBlob(resolve));
      save(blob, filename + '.png');
      return;
    }
    if (!window.MediaRecorder || !canvas.captureStream) throw Error('Video unavailable');
    const stream = canvas.captureStream(24);
    const chunks = [];
    const media = new MediaRecorder(stream, { videoBitsPerSecond: 4000000 });
    media.ondataavailable = (e) => {
      if (e.data.size) chunks.push(e.data);
    };
    const result = new Promise((resolve, reject) => {
      media.onstop = () => resolve(new Blob(chunks, { type: media.mimeType }));
      media.onerror = reject;
    });
    media.start();
    try {
      const start = performance.now();
      let progress = 0;
      do {
        progress = Math.min(1, (performance.now() - start) / (1000 * seconds));
        render(canvas, progress);
        btn.textContent = `Rendering ${Math.floor(progress * 100)}%`;
        await new Promise((r) => setTimeout(r, 42));
      } while (progress < 1);
    } finally {
      media.stop();
      stream.getTracks().forEach((t) => t.stop());
    }
    const blob = await result;
    if (!blob.size) throw Error('Empty recording');
    save(blob, filename + (blob.type.includes('mp4') ? '.mp4' : '.webm'));
  } catch {
    notify('Export unavailable in this browser. Try a current Chromium browser.');
  } finally {
    btn.disabled = false;
    btn.innerHTML = before;
  }
}
function background(d, c, title) {
  const { rect, text } = paint(c);
  rect(0, 0, c.width, c.height, dark);
  rect(0, 0, c.width, 8, green);
  text('AI OLYMPICS', 42, 60, 34, green, 300, true);
  text(
    d.mode === 'demo' ? 'MOCK SIMULATION' : 'PRELIMINARY',
    c.width - 42,
    56,
    18,
    muted,
    330,
    false,
    'right',
  );
  text(title.toUpperCase(), 42, 137, 70, white, c.width - 84, true);
  return { rect, text };
}
export function medals(d) {
  const el = document.createElement('div');
  el.className = 'buttons exports';
  el.innerHTML = `<button class="link">${icon('download', 15)} Medal table</button>`;
  if (window.MediaRecorder)
    el.innerHTML += `<button class="link">${icon('film', 16)} Animated standings</button>`;
  $('#board').parentElement.append(el);
  Array.from(el.children).forEach(
    (b, i) =>
      (b.onclick = () =>
        exportFile(
          b,
          d.id + '-standings',
          (c, t) => {
            const { rect, text } = background(d, c, 'Championship standings');
            const cols = [680, 820, 960, 1140];
            ['GOLD', 'SILVER', 'BRONZE', 'POINTS'].forEach((n, j) =>
              text(n, cols[j], 167, 18, muted, 150, false, 'center'),
            );
            d.table.forEach((p, j) => {
              const m = d.roster[p.index],
                y = 184 + j * 62;
              const grow = i ? Math.min(1, Math.max(0, t * 3 - 0.14 * j)) : 1;
              rect(40, y, 1200, 57, '#171b21');
              rect(40, y, 6, 57, m.color);
              rect(46, y, (480 * grow * p.points) / Math.max(d.table[0].points, 1), 57, m.color + '24');
              text(p.rank, 78, y + 40, 34, m.color, 48, true);
              text(m.name, 151, y + 38, 26, white, 405);
              [...p.medals, p.points].forEach((n, k) =>
                text(n, cols[k], y + 38, 26, k === 3 ? green : white, 96, false, 'center'),
              );
            });
            text(`${d.id}   /   ${d.track}   /   ${d.date.slice(0, 10)} UTC`, 42, 705, 15, muted);
          },
          i ? 4 : 0,
        )),
  );
}
export function comparison(d, chosen) {
  const b = document.createElement('button');
  b.className = 'btn';
  b.innerHTML = icon('download') + ' Comparison image';
  $('#content').append(b);
  b.onclick = () =>
    exportFile(b, d.id + '-comparison', (c) => {
      const { rect, text } = background(d, c, 'Performance by event');
      const keys = Object.keys(d.events);
      const width = 820 / keys.length;
      keys.forEach((k, i) =>
        text(d.events[k].title, 410 + (i + 0.5) * width, 180, 18, muted, width - 10, false, 'center'),
      );
      [...chosen].forEach((id, j) => {
        const m = d.roster[id],
          y = 200 + j * 60;
        const p = d.table.find((x) => x.index === id);
        rect(40, y, 1200, 55, '#171b21');
        text(m.name, 62, y + 36, 25, m.color, 330);
        keys.forEach((k, i) => {
          const value = p.results[k]?.mean;
          const x = 410 + i * width;
          text(pct(value), x + width / 2, y + 34, 20, white, width - 8, false, 'center');
          rect(x + 10, y + 47, (width - 20) * (value ?? 0), 4, m.color);
        });
      });
    });
}
export function highlights(d, g, snapshot, pause) {
  const group = document.createElement('div');
  group.className = 'buttons exports';
  group.innerHTML = `<button class="link">${icon('download', 15)} Moment card</button>`;
  if (window.MediaRecorder)
    group.innerHTML += `<button class="link">${icon('film', 16)} Clip 16:9</button><button class="link">${icon('film', 16)} Clip 9:16</button>`;
  $('.stage').after(group);
  Array.from(group.children).forEach(
    (b, kind) =>
      (b.onclick = async () => {
        pause();
        const { frames, at } = snapshot();
        const image = new Image();
        image.src = './static/art/' + (g.event === 'island' ? 'island.png' : 'events.png');
        await image.decode();
        const vertical = kind === 2;
        const start = kind ? Math.max(0, at - 2) : at;
        const end = kind ? Math.min(frames.length - 1, Math.max(start + 3, at + 1)) : at;
        await exportFile(
          b,
          g.id + '-round-' + at,
          (c, t) => {
            const i = start + Math.min(end - start, Math.floor(t * (end - start + 1)));
            const f = frames[i];
            const { rect, text } = background(d, c, d.events[g.event].title);
            const crop = { mafia: [0, 0], escape: [1, 0], ceo: [0, 1], gaslight: [1, 1] }[g.event];
            const sw = image.width / (crop ? 2 : 1),
              sh = image.height / (crop ? 2 : 1);
            const w = vertical ? 640 : 520,
              h = vertical ? 324 : 275;
            const scale = Math.min(sw / w, sh / h);
            c.getContext('2d').drawImage(
              image,
              (crop?.[0] ?? 0) * sw + (sw - w * scale) / 2,
              (crop?.[1] ?? 0) * sh + (sh - h * scale) / 2,
              w * scale,
              h * scale,
              40,
              177,
              w,
              h,
            );
            text('TRIAL ' + num(g.trial) + '    /    ROUND ' + num(i), 42, 230 + h, 26, green);
            f.news.slice(0, 3).forEach((message, n) => text(message, 42, 278 + h + 36 * n, 24, white, w));
            const x = vertical ? 40 : 604,
              y = vertical ? 693 : 174;
            Object.keys(f.scores)
              .sort((a, b) => f.scores[b] - f.scores[a])
              .forEach((s, n) => {
                const m = d.roster[g.seats[s]],
                  yy = y + n * 63;
                rect(x, yy, 636, 57, '#161a21');
                rect(x, yy, 6, 57, m.color);
                text(s + '   ' + m.name, x + 19, yy + 37, 23, m.color, 246);
                text(f.actions[s] ?? (i ? 'Private' : 'Ready'), x + 282, yy + 36, 20, white, 199);
                text(pct(f.scores[s]), x + 615, yy + 37, 22, green, 110, false, 'right');
              });
            rect(40, c.height - 28, c.width - 80, 5, '#292f39');
            rect(
              40,
              c.height - 28,
              (c.width - 80) * (kind ? t : i / Math.max(1, frames.length - 1)),
              5,
              green,
            );
          },
          kind ? 6 : 0,
          vertical,
        );
      }),
  );
}
