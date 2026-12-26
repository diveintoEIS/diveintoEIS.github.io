const fs = require('fs');
const blocks = JSON.parse(fs.readFileSync('.workbuddy/blocks.json', 'utf8'));
let math = [];
function collect(x) {
  if (!x) return;
  if (x.math) math.push(...x.math);
  if (x.items) x.items.forEach(collect);
}
blocks.forEach(collect);
const chars = {};
for (const m of math) {
  for (const ch of m) {
    if (ch.charCodeAt(0) > 127) {
      chars[ch] = (chars[ch] || 0) + 1;
    }
  }
}
console.log(Object.entries(chars).map(([c, n]) => c + ' U+' + c.codePointAt(0).toString(16) + ' x' + n).join('\n'));
console.log('---- math count', math.length);
// find math containing $ or \[ or \]
let weird = math.filter(m => /\$|\\\[|\\\]|\\\(|\\\)/.test(m));
console.log('weird', weird.length);
weird.forEach((w, i) => console.log('>>', w.slice(0, 120).replace(/\n/g, ' ')));
