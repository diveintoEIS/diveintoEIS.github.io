const fs = require('fs');
const p = 'd:/Desktop/Desktop/课内课程/大三上学期/信息论/(14 封私信 _ 13 条消息) 课程笔记[信息论] - 知乎.html';
let s = fs.readFileSync(p, 'utf8');
let i = s.indexOf('Jenson');
console.log(s.slice(i, i + 2500));
