const fs = require('fs');
const p = 'd:/Desktop/Desktop/课内课程/大三上学期/信息论/(14 封私信 _ 13 条消息) 课程笔记[信息论] - 知乎.html';
let s = fs.readFileSync(p, 'utf8');
let start = s.indexOf('<span id="content">');
let end = s.indexOf('</article>', start);
let body = s.slice(start, end);
console.log('len', body.length);
// math script types
let types = {};
for (const m of body.matchAll(/<script type="([^"]+)"/g)) types[m[1]] = (types[m[1]] || 0) + 1;
console.log('script types', types);
// tables
console.log('tables', (body.match(/<table/g) || []).length);
console.log('pre', (body.match(/<pre/g) || []).length);
// print first figure fully
let f = body.match(/<figure[\s\S]*?<\/figure>/);
console.log('FIGURE:', f && f[0].slice(0, 1200));
// print first li
let li = body.match(/<li[\s\S]*?<\/li>/);
console.log('LI:', li && li[0].slice(0, 800));
// print a paragraph with img? and a math paragraph
let pi = body.indexOf('<p data-pid');
console.log('P:', body.slice(pi, pi + 600));
// find a p containing figure
let idx = body.indexOf('<figure');
console.log('BEFORE FIG:', body.slice(idx - 300, idx + 100));
