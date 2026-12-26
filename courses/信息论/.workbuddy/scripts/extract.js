const fs = require('fs');
const p = 'd:/Desktop/Desktop/课内课程/大三上学期/信息论/(14 封私信 _ 13 条消息) 课程笔记[信息论] - 知乎.html';
let s = fs.readFileSync(p, 'utf8');
let start = 202523, end = 845179;
let body = s.slice(start, end);
// inspect imgs
let imgs = [...body.matchAll(/<img[^>]*>/g)];
console.log('imgs in body:', imgs.length);
for (const im of imgs.slice(0, 6)) {
  console.log(im[0].slice(0, 160));
}
console.log('---figure---');
let figs = [...body.matchAll(/<figure[\s\S]*?<\/figure>/g)];
console.log('figures:', figs.length);
if (figs.length) console.log(figs[0][0].slice(0, 300));
console.log('---math---');
let maths = [...body.matchAll(/<script type="math\/tex[^"]*">([\s\S]*?)<\/script>/g)];
console.log('math count:', maths.length);
console.log(maths.slice(0, 5).map(m => m[1]));
console.log('---blocks---');
let blocks = [...body.matchAll(/<(p|h2|h3|h4|li|blockquote|table)[^>]*>/g)];
let counts = {};
for (const b of blocks) counts[b[1]] = (counts[b[1]] || 0) + 1;
console.log(counts);
console.log(body.slice(0, 1200));
