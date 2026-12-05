// Monthly one-pager: node reports/templates/monthly/build.js <data.json> <out.pdf>
// Layout (RTL, 1920x1080): 01 activity counts + status lines | 02 events of the month | 03 finance charts.
// data.json schema: see reports/PROCESS.md section ה.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [dataPath, outPath] = process.argv.slice(2);
if (!dataPath || !outPath) { console.error('usage: build.js <data.json> <out.pdf>'); process.exit(1); }
const esc = (x) => String(x ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const nf = (n) => Number(n).toLocaleString('en-US');
const D = JSON.parse(fs.readFileSync(dataPath, 'utf8'));

const counts = D.counts.map((c) => `        <div class="c${c.hl ? ' hl' : ''}"><p class="v">${esc(c.v)}</p><p class="l">${esc(c.l)}</p>${c.s ? `<p class="s">${esc(c.s)}</p>` : ''}</div>`).join('\n');
const status = (D.status || []).map((s) => `        <p class="st"><b class="${s.done ? 'done' : ''}">${esc(s.tag)}</b>${esc(s.t)}</p>`).join('\n');
const events = D.events.map((e) => `        <div class="e${e.win ? ' win' : ''}"><p class="dt">${esc(e.date)}</p><div><p class="t">${esc(e.t)}</p>${e.d ? `<p class="d">${esc(e.d)}</p>` : ''}</div></div>`).join('\n');

// Vertical bar chart, months right-to-left in reading order (oldest on the right).
function bars(series, { w = 540, h = 140, prefix = '₪' } = {}) {
  const max = Math.max(...series.map((s) => s.v));
  const n = series.length, gap = 18, bw = (w - gap * (n - 1)) / n, top = 30, base = h - 30;
  const g = series.map((s, i) => {
    const x = w - (i + 1) * bw - i * gap; // RTL: first item on the right
    const bh = Math.max(2, (s.v / max) * (base - top));
    const y = base - bh;
    const fill = s.partial ? 'none' : (s.current ? '#C9A23A' : '#1E3A6E');
    const stroke = s.partial ? 'stroke="#C9A23A" stroke-width="2" stroke-dasharray="5 4"' : '';
    return `<rect x="${x}" y="${y}" width="${bw}" height="${bh}" fill="${fill}" ${stroke}/>` +
      `<text x="${x + bw / 2}" y="${y - 8}" text-anchor="middle" font-size="19" font-weight="800" fill="#0D1C38">${prefix}${nf(s.v)}</text>` +
      `<text x="${x + bw / 2}" y="${h - 6}" text-anchor="middle" font-size="17" fill="#6B7280">${esc(s.m)}</text>`;
  }).join('');
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="Heebo"><line x1="0" x2="${w}" y1="${h - 30}" y2="${h - 30}" stroke="#DCD4C2"/>${g}</svg>`;
}
// Horizontal stacked bar for the active standing-order base by page.
function stack(parts, w = 540) {
  const tot = parts.reduce((a, p) => a + p.v, 0);
  const cols = ['#C9A23A', '#E2C676', '#8DA2C7', '#C3CBDA'];
  let x = w; const seg = [], leg = [];
  parts.forEach((p, i) => {
    const pw = (p.v / tot) * w; x -= pw;
    seg.push(`<rect x="${x}" y="0" width="${pw}" height="22" fill="${cols[i % cols.length]}"/>`);
    leg.push(`<span style="display:inline-flex;align-items:center;gap:6px;margin-left:14px"><i style="width:12px;height:12px;background:${cols[i % cols.length]};display:inline-block"></i>${esc(p.name)} ₪${nf(p.v)}</span>`);
  });
  return `<svg width="${w}" height="22" style="margin-top:10px">${seg.join('')}</svg><p class="sub" style="margin-top:8px">${leg.join('')}</p>`;
}
const F = D.finance;
const fin = [
  `<div class="chart"><h4>תרומות חד-פעמיות<span>${esc(F.onetimeNote || '')}</span></h4>${bars(F.onetime)}</div>`,
  `<div class="chart"><h4>הו״ק חדשות (₪ לחודש)<span>${esc(F.recurringNote || '')}</span></h4>${bars(F.recurring)}</div>`,
  `<div class="base"><div class="top"><p>בסיס הו״ק פעיל</p><p class="v">₪${nf(F.base.v)}</p></div><p class="sub">${esc(F.base.sub)}</p>${stack(F.base.pages, 500)}</div>`,
  F.notes ? `<p class="notes">${F.notes.map((n) => `<span>${esc(n)}</span>`).join('<br>')}</p>` : '',
].join('\n');

const html = fs.readFileSync(path.join(__dirname, 'template.html'), 'utf8')
  .replaceAll('{{MONTH}}', esc(D.month)).replace('{{RANGE}}', esc(D.range || ''))
  .replace('{{SOURCE}}', esc(D.source || ''))
  .replace('{{COUNTS}}', counts).replace('{{STATUS}}', status)
  .replace('{{EVENTS}}', events).replace('{{FINANCE}}', fin);
(async () => {
  const tmp = path.join(path.dirname(path.resolve(outPath)), '.monthly-onepager.html');
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + tmp, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => {
    const foot = document.querySelector('.foot').getBoundingClientRect().top;
    return [...document.querySelectorAll('.sec > *:last-child, .e:last-child, .fin > *:last-child')].some((e) => e.getBoundingClientRect().bottom > foot + 1);
  });
  await p.pdf({ path: outPath, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
  await b.close();
  if (!process.env.KEEP_HTML) fs.unlinkSync(tmp);
  console.log(over ? 'WARNING: content runs past the page' : 'ok', outPath);
})();
