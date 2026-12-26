const fs = require('fs');
const blocks = JSON.parse(fs.readFileSync('.workbuddy/blocks.json', 'utf8'));

function escText(t) {
  let s = t;
  s = s.replace(/\\/g, '\\textbackslash{}');
  s = s.replace(/([&%#_{}])/g, '\\$1');
  s = s.replace(/~/g, '\\textasciitilde{}');
  s = s.replace(/\^/g, '\\textasciicircum{}');
  s = s.replace(/\$/g, '\\$');
  // unicode symbols
  s = s.replace(/≤/g, '$\\le$').replace(/≥/g, '$\\ge$').replace(/≠/g, '$\\ne$');
  s = s.replace(/∞/g, '$\\infty$').replace(/→/g, '$\\to$').replace(/×/g, '$\\times$');
  s = s.replace(/−/g, '$-$').replace(/…/g, '\\ldots{}');
  s = s.replace(/’/g, "'");
  return s;
}

function cleanMath(m) {
  let s = m.trim();
  // strip wrapping math delimiters
  let changed = true;
  while (changed) {
    changed = false;
    const before = s;
    s = s.replace(/^\$+/, '').replace(/\$+$/, '');
    s = s.replace(/^\\\[/, '').replace(/\\\]$/, '');
    s = s.replace(/^\\\(/, '').replace(/\\\)$/, '');
    s = s.replace(/\\+$/, '');
    s = s.trim();
    if (s !== before) changed = true;
  }
  s = s.replace(/\\gt\b/g, '>').replace(/\\lt\b/g, '<');
  s = s.replace(/\\bold\b/g, '\\boldsymbol');
  s = s.replace(/≤/g, '\\le ').replace(/≥/g, '\\ge ').replace(/≠/g, '\\ne ');
  s = s.replace(/∞/g, '\\infty ').replace(/→/g, '\\to ').replace(/×/g, '\\times ');
  s = s.replace(/−/g, '-');
  s = s.replace(/Π/g, '\\prod ');
  // wrap raw CJK runs in \text{} so math mode uses the CJK font
  s = s.replace(/[\u3000-\u303F\u4E00-\u9FFF\uFF01-\uFF5E]+/g, m => '\\text{' + m + '}');
  // remove trailing linebreak
  s = s.replace(/(\\\\\s*)+$/, '').trim();
  return s;
}

function mathToDisplay(tex) {
  let s = tex;
  s = s.replace(/\\begin\{align\*\}/g, '\\begin{aligned}').replace(/\\end\{align\*\}/g, '\\end{aligned}');
  s = s.replace(/\\begin\{align\}/g, '\\begin{aligned}').replace(/\\end\{align\}/g, '\\end{aligned}');
  if (s.includes('\\\\') && !s.includes('\\begin{')) {
    s = '\\begin{aligned}\n' + s + '\n\\end{aligned}';
  }
  return s;
}

function isDisplay(tex) {
  if (tex.includes('\\\\')) return true;
  if (/\\begin\{(aligned|align\*|align|array|matrix|bmatrix|pmatrix|cases|gather)/.test(tex)) return true;
  if (tex.length > 110) return true;
  return false;
}

let figIdx = 0;
let out = [];

function pushPara(s) {
  s = s.replace(/[ \t]+\n/g, '\n').replace(/\n+/g, ' ').trim();
  if (s) out.push(s + '\n');
}

function renderInlineMath(tex) {
  return '$' + tex + '$';
}

function renderBlock(b) {
  if (b.tag === 'figure') {
    figIdx++;
    const fn = '个人笔记插图/fig' + String(figIdx).padStart(3, '0') + '.jpg';
    out.push('\\ArticleFigure{' + fn + '}\n');
    return;
  }
  if (b.items) {
    const env = b.tag === 'ol' ? 'enumerate' : 'itemize';
    out.push('\\begin{' + env + '}');
    for (const it of b.items) {
      let s = it.text;
      s = s.replace(/\{\{M(\d+)\}\}/g, (a, n) => renderInlineMath(cleanMath(it.math[+n])));
      s = s.replace(/\{\{B\}\}/g, '\\textbf{').replace(/\{\{\/B\}\}/g, '}');
      out.push('  \\item ' + escText(s));
    }
    out.push('\\end{' + env + '}\n');
    return;
  }
  const text = b.text || '';
  const math = b.math || [];
  if (!text && math.length === 0) return;
  if (!text && math.length === 1) {
    out.push('\\[\n' + mathToDisplay(cleanMath(math[0])) + '\n\\]\n');
    return;
  }
  // tokenize
  const re = /\{\{M(\d+)\}\}|\{\{B\}\}|\{\{\/B\}\}/g;
  let pos = 0, m, buf = '';
  const flush = () => {
    if (buf.trim()) {
      pushPara(buf);
    }
    buf = '';
  };
  while ((m = re.exec(text))) {
    if (m.index > pos) buf += escText(text.slice(pos, m.index));
    if (m[0] === '{{B}}') buf += '\\textbf{';
    else if (m[0] === '{{/B}}') buf += '}';
    else {
      const tex = cleanMath(math[+m[1]]);
      if (isDisplay(tex)) {
        flush();
        out.push('\\[\n' + mathToDisplay(tex) + '\n\\]\n');
      } else {
        buf += '$' + tex + '$';
      }
    }
    pos = re.lastIndex;
  }
  if (pos < text.length) buf += escText(text.slice(pos));
  flush();
}

const preamble = String.raw`\documentclass[11pt,a4paper,openany,fontset=none]{ctexbook}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\setCJKmainfont{SimSun}[BoldFont=SimHei,ItalicFont=KaiTi]
\setCJKsansfont{SimHei}
\usepackage{amsmath,amssymb,bm,mathtools}
\usepackage{geometry,graphicx,booktabs,longtable,array,enumitem,fancyhdr,hyperref}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,calc,fit,shapes.geometric}
\geometry{left=25mm,right=22mm,top=24mm,bottom=24mm,headheight=15pt}
\linespread{1.18}
\setlength{\parindent}{2em}
\setlength{\parskip}{3pt}
\setlist{nosep,leftmargin=2em}
\allowdisplaybreaks
\raggedbottom
\setcounter{secnumdepth}{-1}
\setcounter{tocdepth}{1}
\setlength{\abovedisplayskip}{7pt}
\setlength{\belowdisplayskip}{7pt}
\setlength{\abovedisplayshortskip}{4pt}
\setlength{\belowdisplayshortskip}{4pt}
\setlength{\emergencystretch}{2em}
\hypersetup{hidelinks}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{个人笔记：信息论}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0pt}
\ctexset{
  chapter={format=\Large\bfseries,numbering=false,beforeskip=0pt,afterskip=14pt},
  section={format=\large\bfseries,beforeskip=11pt,afterskip=5pt},
  subsection={format=\normalsize\bfseries,beforeskip=9pt,afterskip=4pt}
}
\providecommand{\gt}{>}
\providecommand{\lt}{<}
\newcommand{\ArticleFigure}[1]{%
  \par\smallskip\noindent
  \begin{minipage}{\linewidth}\centering
  \includegraphics[width=0.82\linewidth,height=0.50\textheight,keepaspectratio]{#1}
  \end{minipage}\par\smallskip
}
\newcommand{\ArticleChapter}[1]{\chapter{#1}}
\begin{document}
\begin{titlepage}
\centering
\vspace*{0.25\textheight}
{\Huge\bfseries 个人笔记\par}
\vspace{1.2cm}
{\Large 信息论\par}
\vfill
\end{titlepage}
\tableofcontents
\clearpage
`;

let started = false;
let chapterCount = 0;
for (let i = 0; i < blocks.length; i++) {
  const b = blocks[i];
  if (b.tag === 'h2') continue;
  if (b.tag === 'h3') {
    let title = (b.text || '').replace(/\{\{B\}\}|\{\{\/B\}\}/g, '').trim();
    title = escText(title);
    if (chapterCount > 0) out.push('\\clearpage\n');
    out.push('\\ArticleChapter{' + title + '}\n');
    chapterCount++;
    continue;
  }
  // remove profanity in original notes
  if (b.text) b.text = b.text.replace(/fuck，/gi, '');
  renderBlock(b);
}

let body = out.join('\n');
fs.writeFileSync('个人笔记.tex', preamble + body + '\n%__END__\n\\end{document}\n', 'utf8');
console.log('figs used', figIdx, 'chapters', chapterCount, 'len', (preamble + body).length);
