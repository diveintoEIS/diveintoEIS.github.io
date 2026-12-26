const fs = require('fs');
const p = 'd:/Desktop/Desktop/课内课程/大三上学期/信息论/(14 封私信 _ 13 条消息) 课程笔记[信息论] - 知乎.html';
let s = fs.readFileSync(p, 'utf8');
let start = s.indexOf('<span id="content">');
let end = s.indexOf('</article>', start);
let body = s.slice(start, end);

// Split top-level blocks
function extractTopLevel(html) {
  const blocks = [];
  let i = 0;
  const tagRe = /<\/?(h[1-6]|p|figure|ul|ol|blockquote|div|table|pre|hr|br)\b[^>]*>/g;
  // find first div.RichText
  const m = html.match(/<div class="RichText[^"]*"[^>]*>/);
  const contentStart = m.index + m[0].length;
  let pos = contentStart;
  const openRe = /<(h[1-6]|p|figure|ul|ol|blockquote|table|pre|hr)\b[^>]*>/g;
  openRe.lastIndex = pos;
  let mm;
  while ((mm = openRe.exec(html))) {
    const tag = mm[1];
    if (tag === 'hr') { blocks.push({tag, html: mm[0]}); pos = openRe.lastIndex; continue; }
    // find matching close with nesting
    let depth = 1;
    let idx = openRe.lastIndex;
    const scanRe = new RegExp('<(/?)' + tag + '\\b[^>]*>', 'g');
    scanRe.lastIndex = idx;
    let sm;
    while ((sm = scanRe.exec(html))) {
      if (sm[1] === '/') depth--; else depth++;
      if (depth === 0) { idx = sm.index + sm[0].length; break; }
    }
    blocks.push({tag, html: html.slice(mm.index, idx)});
    pos = idx;
    openRe.lastIndex = idx;
  }
  return blocks;
}
const blocks = extractTopLevel(body);
console.log('blocks', blocks.length);
let counts = {};
for (const b of blocks) counts[b.tag] = (counts[b.tag] || 0) + 1;
console.log(counts);

function decodeEnt(t) {
  return t.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&#39;/g, "'").replace(/&nbsp;/g, ' ');
}

// convert block html to readable
function conv(html) {
  // figure
  if (html.startsWith('<figure')) {
    const urls = [];
    for (const m of html.matchAll(/<img[^>]*>/g)) {
      const o = m[0];
      const src = (o.match(/data-original="([^"]+)"/) || [])[1] || (o.match(/data-actualsrc="([^"]+)"/) || [])[1] || (o.match(/src="([^"]+)"/) || [])[1];
      if (src && src.startsWith('http') && !urls.includes(src)) urls.push(src);
    }
    return '[FIG ' + urls.join(' | ') + ']';
  }
  let h = html;
  // ztext-math spans -> TeX
  h = h.replace(/<span class="ztext-math"([^>]*)>[\s\S]*?<\/span><\/span><\/span>/g, (all, attrs) => {
    const m = attrs.match(/data-tex="([^"]*)"/);
    if (!m) return all;
    return ' $' + decodeEnt(m[1]) + '$ ';
  });
  // fallback: script math
  h = h.replace(/<script type="math\/tex;mode=inline">([\s\S]*?)<\/script>/g, (a, t) => ' $' + t + '$ ');
  h = h.replace(/<script type="math\/tex;mode=display">([\s\S]*?)<\/script>/g, (a, t) => ' $$' + t + '$$ ');
  h = h.replace(/<br\s*\/?>/g, '\n');
  h = h.replace(/<\/(h[1-6])>/g, '\n');
  h = h.replace(/<h([1-6])[^>]*>/g, (a, n) => '\n' + '#'.repeat(+n) + ' ');
  h = h.replace(/<li[^>]*>/g, '\n- ');
  h = h.replace(/<img[^>]*>/g, '[IMG]');
  h = h.replace(/<svg[\s\S]*?<\/svg>/g, '');
  h = h.replace(/<[^>]+>/g, '');
  h = decodeEnt(h);
  h = h.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n');
  return h.trim();
}

let out = blocks.map(b => conv(b.html)).filter(x => x).join('\n\n');
fs.writeFileSync('.workbuddy/notes_dump.txt', out, 'utf8');
console.log('dump len', out.length);
