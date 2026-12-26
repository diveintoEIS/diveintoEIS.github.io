const fs = require('fs');
const blocks = JSON.parse(fs.readFileSync('.workbuddy/blocks.json', 'utf8'));
const figs = blocks.filter(b => b.tag === 'figure');
let list = figs.map((f, i) => `fig${String(i + 1).padStart(3, '0')}.jpg\t${f.urls[0]}`);
fs.writeFileSync('.workbuddy/figlist.txt', list.join('\n'), 'utf8');
console.log(figs.length);
console.log(figs.map(f => f.urls.join(',')).join('\n').slice(0, 500));
