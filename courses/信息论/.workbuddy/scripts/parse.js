const fs = require('fs');
const p = 'd:/Desktop/Desktop/课内课程/大三上学期/信息论/(14 封私信 _ 13 条消息) 课程笔记[信息论] - 知乎.html';
let s = fs.readFileSync(p, 'utf8');
let start = s.indexOf('<span id="content">');
let end = s.indexOf('</article>', start);
let body = s.slice(start, end);

function decodeEnt(t) {
  return t.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&#39;/g, "'").replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&');
}

const m0 = body.match(/<div class="RichText[^"]*"[^>]*>/);
const contentStart = m0.index + m0[0].length;

function findBlocks(html) {
  const blocks = [];
  const openRe = /<(h[1-6]|p|figure|ul|ol|blockquote|table|pre|hr)\b[^>]*>/g;
  openRe.lastIndex = contentStart;
  let mm;
  while ((mm = openRe.exec(html))) {
    const tag = mm[1];
    if (tag === 'hr') { blocks.push({tag, html: mm[0]}); continue; }
    let depth = 1;
    const scanRe = new RegExp('<(/?)' + tag + '\\b[^>]*>', 'g');
    scanRe.lastIndex = openRe.lastIndex;
    let sm, endIdx = openRe.lastIndex;
    while ((sm = scanRe.exec(html))) {
      if (sm[1] === '/') depth--; else depth++;
      if (depth === 0) { endIdx = sm.index + sm[0].length; break; }
    }
    blocks.push({tag, html: html.slice(mm.index, endIdx)});
    openRe.lastIndex = endIdx;
  }
  return blocks;
}

// replace ztext-math spans using balanced span matching
function replaceMath(html) {
  const math = [];
  let out = '';
  let i = 0;
  while (true) {
    const idx = html.indexOf('<span class="ztext-math"', i);
    if (idx < 0) { out += html.slice(i); break; }
    out += html.slice(i, idx);
    // read data-tex (attribute may be long)
    const headEnd = html.indexOf('>', idx);
    const head = html.slice(idx, headEnd + 1);
    const tm = head.match(/data-tex="([^"]*)"/);
    let tex = tm ? decodeEnt(tm[1]) : '';
    // find matching end
    let depth = 0, pos = idx;
    const re = /<\/?span\b[^>]*>/g;
    re.lastIndex = idx;
    let m, endPos = idx;
    while ((m = re.exec(html))) {
      if (m[0].startsWith('</')) depth--; else depth++;
      if (depth === 0) { endPos = m.index + m[0].length; break; }
    }
    // display? check following siblings? ztext-math has no mode; data-eeimg=2 maybe display
    math.push(tex);
    out += '{{M' + (math.length - 1) + '}}';
    i = endPos;
  }
  return {html: out, math};
}

function cleanInline(html) {
  let imgs = [];
  // figure handled outside
  let h = html;
  h = h.replace(/<svg[\s\S]*?<\/svg>/g, '');
  h = h.replace(/<noscript>[\s\S]*?<\/noscript>/g, '');
  const rm = replaceMath(h);
  h = rm.html;
  // remove scripts
  h = h.replace(/<script[\s\S]*?<\/script>/g, '');
  h = h.replace(/<b>/g, '{{B}}').replace(/<\/b>/g, '{{/B}}');
  h = h.replace(/<br\s*\/?>/g, '\n');
  // links: keep text
  h = h.replace(/<li[^>]*>/g, '\n• ');
  h = h.replace(/<[^>]+>/g, '');
  h = decodeEnt(h);
  h = h.replace(/[ \t]+/g, ' ').replace(/ ?\n ?/g, '\n').trim();
  return {text: h, math: rm.math};
}

function proc(block) {
  const tag = block.tag;
  if (tag === 'figure') {
    const urls = [];
    for (const m of block.html.matchAll(/<img[^>]*>/g)) {
      const o = m[0];
      const src = (o.match(/data-original="([^"]+)"/) || [])[1] || (o.match(/src="([^"]+)"/) || [])[1];
      if (src && src.startsWith('http') && !urls.includes(src)) urls.push(src);
    }
    return {tag, urls};
  }
  if (tag === 'ul' || tag === 'ol') {
    const items = [...block.html.matchAll(/<li[^>]*>([\s\S]*?)<\/li>/g)].map(m => cleanInline(m[1]));
    return {tag, items};
  }
  return {tag, ...cleanInline(block.html)};
}

const blocks = findBlocks(body).map(proc);
fs.writeFileSync('.workbuddy/blocks.json', JSON.stringify(blocks, null, 1), 'utf8');
console.log('blocks', blocks.length);
// stats
let mathCount = 0;
for (const b of blocks) {
  if (b.math) mathCount += b.math.length;
  if (b.items) for (const it of b.items) mathCount += it.math.length;
}
console.log('math', mathCount, 'figs', blocks.filter(b => b.tag === 'figure').length);
