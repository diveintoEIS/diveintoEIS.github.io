const fs = require('fs');
const blocks = JSON.parse(fs.readFileSync('.workbuddy/blocks.json', 'utf8'));
function inline(x) {
  let t = x.text;
  t = t.replace(/\{\{M(\d+)\}\}/g, (a, n) => ' $' + x.math[+n] + '$ ');
  return t;
}
let out = [];
let fi = 0;
blocks.forEach((b, i) => {
  if (b.tag === 'figure') {
    fi++;
    out.push(`[FIG${String(fi).padStart(2,'0')}] ${b.urls.join(' ')}`);
  } else if (b.items) {
    out.push(`<${b.tag}>`);
    b.items.forEach(it => out.push('  - ' + inline(it)));
  } else if (b.tag.startsWith('h')) {
    out.push(`\n${'#'.repeat(+b.tag[1])} ${inline(b)}`);
  } else {
    out.push(inline(b));
  }
});
fs.writeFileSync('.workbuddy/view.md', out.join('\n\n'), 'utf8');
console.log('written', out.length);
