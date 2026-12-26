
## 信息论（Theory of Information）

我希望用非常简洁和精炼的语言描述这门课程，用一种定义-性质-定理-习的结构讲述信息论。关于信息论中许多的物理解释，我认为是非常好理解的，所以不再叙述。

{{B}}信息就是让不确定性减少的东西。{{/B}}


### 第一章 绪论

{{B}}定义1.1{{/B}}：事件的自信息

 $I(a_i)=\log\frac{1}{P(a_i)}$  称为一个事件的自信息。它表征了事件本身的信息度量。

（收到消息后获得的）信息量＝（收到消息前）的不确定性’

{{B}}定理1.1{{/B}}：Jenson's Ineq.

 $\begin{aligned} &\text{一般形式（凸函数 } f \text{）：}\\ &\quad f\left(\sum_{i} p_i x_i\right) \le \sum_{i} p_i f(x_i), \quad \sum_i p_i = 1,\ p_i \ge 0.\\ &\text{若 } f \text{ 为凹函数，则不等号反向：}\\ &\quad f\left(\sum_{i} p_i x_i\right) \ge \sum_{i} p_i f(x_i).\\ &\text{对于凹函数 } \log \text{（底数 } >1 \text{）：}\\ &\quad \log\left(\sum_{i} p_i x_i\right) \ge \sum_{i} p_i \log x_i.\\ &\text{概率期望形式（} \log \text{ 凹）：}\\ &\quad\bold{ \log \mathbb{E}[X] \ge \mathbb{E}[\log X]...(*)}\\ &\text{等号成立条件：} x_1 = x_2 = \cdots \text{（即 } X \text{ 为常数）。} \end{aligned}$ 


### 第二章 离散信源

{{B}}定义2.1{{/B}}：离散信源的表示

一个离散信源用其样本空间和概率空间表示，它的表示形式类似列分布式的方法：

 $\[ \begin{bmatrix} X\\P(x) \end{bmatrix} \]$ 

{{B}}定义2.2 {{/B}}：多维离散信信源的表示

若离散信源输出的消息是由一系列符号所组成的（不妨假设由N个符号组成，其中N为有限正整数或可数的无限值），这样的信源称为{{B}}多维的离散信源。{{/B}}

 $X=(X_1.X_2,...,X_N)$ 

{{B}}定义2.3{{/B}}：随机过程

一组依赖于时间  $t$  的随机变量  $X=X(t)$  ，被我们称为随机过程。严格引入随机过程需要考虑状态空间等概念，我们暂时略去。

信源输出的信息由随机过程描述。即：每一个时刻，信源输出信息服从该时刻  $X(t)$  的分布情况。

{{B}}定义2.4{{/B}}：信源熵（平均自信息）

顾名思义，这样一个量是用来表征{{B}}信源发送信息所承载的平均信息量。{{/B}}

这是一个加权求和，也即信源自信息的期望。  $H(X)=-\sum p_i\log p_i$  .

信源熵具有以下性质：

{{B}}性质2.4.1 对称性 {{/B}}可以表示为：改变  $p_i$  的顺序，不改变信源的熵。

{{B}}性质2.4.2 {{/B}}非负性 可以表示为  $H(X)\ge 0$ 

{{B}}性质2.4.3{{/B}} 可加性 若有独立信源  $X,Y$  ，则  $H(XY)=H(X)+H(Y)$  .这很容易从独立性的概率乘法公式证明。

为了推广这个结论，我们不得不引入条件熵  $H(Y|X)$  （见性质2.5.1）

{{B}}性质2.4.4{{/B}} 极值性（掌握证明）

 $H(p_1,p_2,...,p_q)\le H(\frac1q,\frac 1q,...\frac 1q)=\log q$  这也被称为 最大离散熵定理。

Proof tips：  $E[\log Y]\le \log(E[Y])$ 

{{B}}定义2.5 {{/B}}条件熵

在信源  $X$  输出一符号的条件下，信源  $Y$  再输出一符号所能提供的平均信息量称为条件熵。从定义，

很容易得到定义式：  $H(Y|X)=-\sum_{j}\sum_{i} p(x_j,y_i)\log p(y_i|x_j)$ 

{{B}}性质2.5.1 强可加性{{/B}} 这是上一条性质的推广。即一般情况下，  $H(XY)=H(X)+H(Y|X)=H(Y)+H(X|Y)$ 

这个定理直接用定义式证明即可（由于我们还没有严格定义联合熵，证明放在后面进行。见定义2.8）。画图法可以很好地理解它（我们会在后续介绍）。

性质2.5.2 上凸性 对于任意两组概率矢量  $P，Q$ 

 $H(\alpha P+(1-\alpha )Q)\ge\alpha H(P)+(1-\alpha)H(Q)$ 

How to prove it?

Proof：

 $\text{left }= -\sum_1^n[\alpha p(x_i)+(1-\alpha)p(y_i)]\log[\alpha p(x_i)+(1-\alpha)p(y_i)]\\ \text{right }= -\{\sum_1^n \alpha (p(x_i)\log p(x_i))+\sum_1^n(1-\alpha)(p(y_i)\log p(y_i))\}\\\text{let }f(t)=t\log t.t\in[0,1]\\f''(t)=\frac{-1}{t\ln 2}<0\Rightarrow f[\alpha t_1+(1-\alpha )t_2)]\ge f(\alpha t_1)+f[(1-\alpha)t_2]\text{(Jensen's ineq.)} $ 

{{B}}性质2.5.2 {{/B}}唯一性。

{{B}}定义2.6{{/B}} 离散无记忆信源及其拓展信源

离散无记忆信源：信源当前输出与过去输入无关的信源（也许我们可以用我们在数电中学习过的“组合逻辑”来类比）。我们曾经说过，一个信源的输出由一个随机过程描述。如果信源是一个无记忆信源，那么它对应的随机过程是严格平稳的，反之则不成立。

扩展信源：一个信源依次发出多个码元，以这些码元可能的组作为新的码，把原信源发送多个码元的过程合成为一个发送“合成码”的过程。

对于离散无记忆信源

{{B}}性质2.6.1{{/B}} 离散无记忆信源

 $ \begin{bmatrix} X^N\\P(X^N) \end{bmatrix} = \begin{bmatrix} a_1,a_2,...,a_i,...a_{q^N}\\p(a_1),p(a_2),...,p(a_i),...,p(a_{q^N})\end{bmatrix} \text{where }a_i=(a_{i_i},...a_{i_N})\Rightarrow p(a_i)=\Pi_{j=1}^Np(a_{i_j})\\$  为什么相乘？对无记忆信源，每一时刻的输出分布和过去无关（即独立，  $X_1X_2...X_{N-1}\perp\!\!\!\perp X_{N}$  ，则 可以用数学归纳： $\text{1. }p(a_1)=p(a_1)\\\text{2. if }p(a_1a_2...a_{n-1})=p(a_1)p(a_2)...p(a_{n-1})\\p(a_1a_2...a_n)=p(a_1a_2...a_{n-1}\cdot a_n)=p(a_1a_2...a_{n-1})\cdot p(a_n|a_1a_2...a_{n-1})=p(a_1a_2...a_{n-1})p(a_n)=(a_1)p(a_2)...p(a_{n-1})p(a_n)$ 

{{B}}性质2.6.2 {{/B}}N次扩展信源的熵

对于一般离散无记忆信源的扩展信源，  $H(X^N)=NH(X)$ 

单位：bit/symbol

N次离散无记忆扩展信源的熵等于各符号熵之和。（注意使用条件）

Proof：

[FIG01] https://picx.zhimg.com/v2-91b65336cf3b4adde363da2465eaa1c5_r.jpg

到这里，我们已经基本理解了{{B}}一个{{/B}}离散信源的刻画。接下来，考虑一个二维离散信源。

{{B}}定义2.7{{/B}} 二维离散信源、平稳信源、二维/N维离散平稳信源

设信源的输出是二维平面上的数据点  $(x,y),x\in X_x,y\in Y_y$  且  $\sum_j\sum_ip(x_i,y_j) = 1$  ,那么它是一个二维离散信源。

对于平稳信源，我们可能先要复习一下随即数学课程中的平稳随机过程概念，即：{{B}}任意时刻信源发出符号的概率分布完全相同{{/B}}的随机过程（严格平稳）。由此我们当然知道了：

N维离散平稳信源：

 $P(x_i x_{i+1} \dots x_{i+N}) = P(x_j x_{j+1} \dots x_{j+N}) \quad (i \neq j)\\P(x_i x_{i+1} \dots x_{i+N}) = P(x_i)P(x_{i+1} \mid x_i) \dots P(x_{i+N} \mid x_i x_{i+1} \dots x_{i+N-1})$ 

对于二维离散信源，定义

定义2.8 联合熵、平均符号熵、条件熵

联合熵

 $H(XY)=-\sum_i\sum_jP(x_iy_j)\log P(x_i,y_j)$ 

平均符号熵

 $\bar H(XY)=\frac{1}{2}H(XY)$ 

条件熵（我们已经定义过，让我们简单回顾）

 $H(Y|X)=\sum_i\sum_j P(x_iy_j)\log\frac{1}{P(y_j|x_i)}$  （尽管我们考试一般不这么计算它，但是在写代码的时候呢？）

啊！学到这里，你终于可以证明上面的强可加性了！

 $\begin{align*} H(X_1X_2) &= -\sum_{i=1}^q \sum_{j=1}^q P(a_i a_j) \log P(a_i a_j) \\[1.5ex] &= -\sum_{i=1}^q \sum_{j=1}^q P(a_i a_j) \log[P(a_i)P(a_j \mid a_i)] \\[1.5ex] &= \underbrace{-\sum_{i=1}^q \sum_{j=1}^q P(a_i a_j) \log P(a_i)}_{\displaystyle H(X_1)}     \underset{\displaystyle }{\underbrace{- \sum_{i=1}^q \sum_{j=1}^q P(a_i a_j) \log P(a_j \mid a_i)}_{\displaystyle H(X_2 \mid X_1)}} \end{align*}$ 

除此之外还有以下性质：{{B}}二维离散平稳有记忆信源的熵小于等于二维平稳无记忆信源的熵。{{/B}}

 $\begin{align*} & \qquad H(X_2 \mid X_1) \le H(X_2) \\[1.5ex] & \textbf{Proof：} \\[1.5ex] & \qquad H(X_2 \mid X_1) - H(X_2) = \sum_{x_2} \sum_{x_1} p(x_2, x_1) \log \frac{p(x_2)}{p(x_2 \mid x_1)} \\ & \overset{\text{Jensen's ineq.}} {\le} \log \left( \sum_{x_2} \sum_{x_1} p(x_2, x_1) \frac{p(x_2)}{p(x_2 \mid x_1)} \right) = 0 \end{align*}$ 

{{B}}信源统计独立时等号成立.{{/B}}

{{B}}对于一般的平稳离散信源，以下性质成立：{{/B}}

{{B}}性质2.8.1{{/B}}条件熵关于N是非递增的。

 $\begin{align*} & H(X_N \mid X_1X_2 \dots X_{N-1}) \le H(X_{N-1} \mid X_1X_2 \dots X_{N-2}) \\[1.5ex] & \text{Proof：} \quad H(AB|C) = H(B|C) + H(A|BC) \\[1ex] & \qquad\qquad\qquad\qquad \text{(Easy proof by Jensen's ineq.)} \\ & H(A|BC) = H(AB|C) - H(B|C) \le H(A|C) + H(B|C) - H(B|C) \le H(A|C) \\[3ex] & \qquad\qquad H(X_N \mid X_1X_2 \dots X_{N-1}) \le H(X_N \mid X_2 \dots X_{N-1}) \\ & \qquad\qquad = H(X_{N-1} \mid X_1 \dots X_{N-2}) \quad \text{平稳性} \end{align*}$ 

{{B}}性质2.8.2{{/B}} 对于给定N，平均符号熵大于条件熵。

即：  $H_N(X)=\bar H(X_1X_2X_3...X_N)\gt H(X_N|X_1X_2...X_{N-1}) $ 

Proof:  $\frac{1}{N}H(X_1X_2...X_N)\overset{强可加性}{==}\frac 1N [H(X_1)+H(X_2|X_1)+...H(X_N|X_{N-1}...X_2X_1))]\overset{性质2.8.1}{\gt} H(X_N|X_1X_2...X_{N-1}) $ 

{{B}}性质2.8.3 {{/B}}平均符号熵随N的增加而非递增

即：

 $\begin{align*} & \qquad \qquad H_N(X) \le H_{N-1}(X) \\[2ex] & \text{证明} \quad \text{由于} \quad H_N(X) = H(X_1X_2 \dots X_N)/N \\[1ex] & \qquad \qquad \qquad \quad = [H(X_1X_2 \dots X_{N-1}) + H(X_N | X_1X_2 \dots X_{N-1})]/N \\[1ex] & \qquad \qquad \qquad \quad = [(N-1)H_{N-1}(X) + H(X_N | X_1X_2 \dots X_{N-1})]/N \\[-0.5ex] & \qquad \qquad \qquad \quad \text{why?} \\[1ex] & \text{可得} \quad H_N(X) \le [(N-1)H_{N-1}(X) + H_N(X)]/N \\[1ex] & \qquad \qquad H_N(X) \le H_{N-1}(X) \\[2ex] & \text{考虑的相关性越多，平均不确定性越小} \end{align*}$ 

{{B}}性质2.8.4 极限熵{{/B}}

平均符号熵的极限 $ 4) \text{ 极限熵 } H_\infty = \lim_{N \to \infty} H_N(X) \text{ 存在，并且：}\\    H_\infty = \lim_{N \to \infty} H_N(X) = \lim_{N \to \infty} H(X_N \mid X_1X_2 \dots X_{N-1})  \\  \text{证明：由于 } H_N(X) \le H_{N-1}(X)  \\  \text{有 } 0 \le H_N(X) \le H_{N-1}(X) \dots \le H_1(X) < \infty \quad \text{(存在性)}  \\  \text{现另设一正整数 } k \text{，有} \\ \begin{aligned} H_{N+k}(X) &= [H(X_1X_2 \dots X_{N-1}) + H(X_N \mid X_1X_2 \dots X_{N-1}) \\ &\quad + \dots + H(X_{N+k} \mid X_1X_2 \dots X_{N+k-1})] / (N+k) \\ &\le [H(X_1X_2 \dots X_{N-1}) + (k+1)H(X_N \mid X_1X_2 \dots X_{N-1})] / (N+k) \end{aligned} \\ \text{当 } k \text{ 趋于 } \infty \text{，} N \text{ 固定时，有} \\ H_\infty(X) \le H(X_N \mid X_1X_2 \dots X_{N-1}) \\ \text{当 } N \text{ 趋于 } \infty \text{，即证} \\ H_\infty(X) \le H(X_N \mid X_1X_2 \dots X_{N-1}) \\ \text{另外，由性质2) 知，} \lim_{N \to \infty} H_N(X) \ge \lim_{N \to \infty} H(X_N \mid X_1X_2 \dots X_{N-1}) $ 

{{B}}定义2.9{{/B}} 马尔可夫信源

若一个信源满足下面两个条件，则称为马尔可夫信源：
（1）某一时刻信源输出的符号的概率只与当前所处的状态有关，而与以前的状态无关；
（2）信源的当前状态由当前输出符号和前一时刻信源状态唯一确定。

m阶马尔可夫离散信源的数学模型可由一组信源符号集和一组条件概率确定：

 $$$ \begin{bmatrix} X \\ P(X_{m+1} \mid X_1 \cdots X_m) \end{bmatrix} = \left\{ \begin{array}{c} x_1, x_2, \cdots, x_n \\ p(x_{k_{m+1}} \mid x_{k_1} x_{k_2} \cdots x_{k_m}) \end{array} \right\}  \text{并满足} \quad \sum_{k_{m+1}=1}^{n} p(x_{k_{m+1}} \mid x_{k_1} x_{k_2} \cdots x_{k_m}) = 1; \qquad k_1, k_2, \cdots, k_{m+1} = 1, 2, \cdots, n $$$ 

{{B}}定义2.9.1 {{/B}}状态空间  $S$ 

状态空间就是信源所有可能处于的“状态”的集合。

设信源的基本符号集（字母表）为  $ \mathcal{A} = \{a_1, a_2, \dots, a_q\}$ 

如果信源是一个 m 阶马尔可夫信源（即当前输出只与前 m个符号有关），那么它的状态定义为长度为 m的符号序列：  $s_i = (x_{n-m}, x_{n-m+1}, \dots, x_{n-1}) $ 

此时，状态空间就是所有可能的状态（即所有长度为 m的符号组合）构成的集合：

 $\mathcal{S} = \{s_1, s_2, \dots, s_J\} $ 

状态之间的转移概率  $p(s_j|s_i)$  .

[FIG02] https://pic2.zhimg.com/v2-addaa0e7a2ad55db2ccc2605a071de75_r.jpg

{{B}}定义2.9.2 {{/B}}状态转移矩阵

对图2.9.1-1，  $$$ \begin{array}{c@{\quad} c}  & \begin{array}{ccccc} e_1 & e_2 & e_3 & e_4 & e_5 \end{array} \\ \begin{array}{c} e_1 \\ e_2 \\ e_3 \\ e_4 \\ e_5 \end{array} & \begin{bmatrix} \frac{1}{2} & \frac{1}{4} & 0 & \frac{1}{4} & 0 \\[1ex] 0 & \frac{1}{2} & \frac{1}{2} & 0 & 0 \\[1ex] 0 & \frac{3}{4} & \frac{1}{4} & 0 & 0 \\[1ex] 0 & 0 & 0 & 0 & 1 \\[1ex] 0 & 0 & 0 & \frac{3}{4} & \frac{1}{4} \end{bmatrix} \end{array} $$$  是它的状态转移矩阵。

{{B}}性质2.9.1 {{/B}}M阶马尔可夫信源的平均信息量

 $$$ \begin{aligned} H_\infty &= \lim_{N\to\infty} H(X_N \mid X_1, X_2, \dots, X_{N-1}) = H(X_{m+1} \mid X_1 X_2 \dots X_m) \\ &= H_{m+1} = \sum_{i=1}^{n^m} p(s_i) H(X \mid s_i) \\ &= -\sum_{i=1}^{n^m} \sum_{j=1}^{n} p(s_i) p(a_j \mid s_i) \log_2 p(a_j \mid s_i) \\ &= -\sum_{i=1}^{n^m} \sum_{j=1}^{n^m} p(s_i) p(s_j \mid s_i) \log_2 p(s_j \mid s_i) \end{aligned} $$$ 

{{B}}性质2.9.2 {{/B}}马尔可夫链的平稳分布

齐次马尔可夫链：下一时刻的状态只与当前状态有关，与当前时间无关。  $\text{若齐次马尔可夫链对一切 } i, j \text{ 存在不依赖于 } i \text{ 的极限} \\  \lim_{n \to \infty} p_n(s_j \mid s_i) = p(s_j)   \text{且满足} \\  p(s_j) > 0, \quad \sum_{j=1}^{n^m} p(s_j) = 1  \\ \text{则称其具有遍历性，} p(s_j) \text{ 称为平稳分布。}  \\  p(s_j) = \sum_{i=1}^{n^m} p(s_i)p(s_j \mid s_i), \quad j = 1, 2, \dots, n^m  $ 

第二章附录:实际信源的近似

 $\text{信源熵的相对率 }\eta\text{：为了衡量符号间的相互依赖度，定义信源实际的信息熵与同样符号数的最大熵的比值为信源熵的相对率：}\eta = H_\infty / H_0 \\ \text{信源冗余度 }\xi\text{：1减去信源熵的相对率 }\eta\text{，即 }\xi = 1 - \eta = (H_0 - H_\infty) / H_0 \\ \text{信息结构/信息变差 }I_{0\infty}\text{：} I_{0\infty} = H_0 - H_\infty \text{。} \\ \text{信源的实际熵应为 }H_\infty\text{，但 }H_\infty\text{ 很难得到，于是用 }H_0\text{ 来表达信源。} \\ \text{离散信源的时间熵} \\ \text{应用中通常习惯于看单位时间里发出的平均信息量，由此得出时间熵的概念。} \\ \text{时间熵就是用单位时间来表示的熵，} \\ \text{通常用 }H_t\text{ 表示，} \\ \text{单位时间的主量纲用秒（s）表示，因此 }H_t\text{ 的主量纲为比特每秒（b/s或bps），} \\ \text{也常用 kb/s、Mb/s、Gb/s（或 kbps、Mbps、Gbps）等，分别表示千比特每秒、兆比特每秒和吉比特每秒。}$ 


### 第三章 离散信道及其容量

{{B}}定义3.1{{/B}} 离散信道的数学模型

离散信道的数学模型是符号集  $X$  向符号集  $Y$  的依概率映射，可以表示为

 $\vec X\overset{P(\vec y |\vec x)：}{\rightarrow }\vec Y$ 

一般我们可以将信道做以下分类：

（1）无干扰信道。  $p(y_i|x_j)=0\text{ or }1$  对任意  $(i,j)$  成立

（2）有干扰无记忆信道。充要条件：  $p(\vec y|\vec x)=p(y_1...y_N|x_1...x_N)=\Pi p(y_i|x_i)$ 

证明见P69.需要复习联合概率分布到边缘概率分布的部分知识。

（3）有干扰有记忆信道。

{{B}}定义3.2{{/B}} 信道疑义度

表示输出端收到输出变量Y的符号后，对于输入端的变量X尚存在的平均不确定性。

 $H(X|Y)$ 

定义3.3 互信息、平均互信息：

互信息——  $y_j $  {{B}}对{{/B}}  $x_i $  {{B}}的互信息量定义为后验概率与先验概率比值的对数{{/B}}

 $\begin{aligned} I(x_i; y_j) &= \log_2 \frac{p(x_i/y_j)}{p(x_i)} \qquad (i=1,2,\dots,n; j=1,2,\dots,m) \\ &= \log_2 \frac{1}{p(x_i)} - \log_2 \frac{1}{p(x_i/y_j)} \\ &= I(x_i) - I(x_i/y_j) \end{aligned}$ 

平均互信息——互信息按照{{B}}联合概率加权的统计平均值{{/B}}

 $I(X;Y)=I(Y;X)=H(X)-H(X|Y)（信道疑义度）=H(Y)-H(Y|X)（噪声熵）$ 

<ul>

  - 表示接收到输出符号后平均每个符号获得的关于X的信息量。单位：bit/N-symbol比特每信道

  - 表示以发送端（信源）的熵为参考，在接收端平均每收到一个符号所获得的信息量。

  - 表示通信前、后整个系统不确定度减少量

定义式：  $I(X;Y)=\sum_i\sum_jp(x_iy_j)\log\frac{p(y_i/x_i)}{p(y_j)}$ 

{{B}}性质3.3.1 非负性{{/B}}（当X与Y统计独立时，等于0）---Jensen's Ineq

{{B}}性质3.3.2 极值性{{/B}}  $I(X;Y)\leq H(X)$  表明接收者通过信道获得的信息量不可能超过信源本身固有的信息量

{{B}}性质3.3.3 对称性{{/B}}

{{B}}性质3.3.4 凸性{{/B}} 从定义式，根据  $f(t)=t\log t$  的凸性求证

若固定信道，  $I(X;Y)=f(P(x_i))$ 

若固定信源，  $I(X;Y)=f[P(y_j|x_i)]$ 

一般地，则是二者的二元函数。

{{B}}定理3.1.1{{/B}} 给定信道转移概率  $P(y|x)$  ,  $I (X;Y)$  是  $P(x)$  的上凸函数。

{{B}}当固定某信道时，选择不同的信源（其概率分布不同）与信道连接，在信道输出端收到每个符号后获得的信息量是不同的。而且对于每一个固定信道，一定存在有一种信源（某一种概率分布P(x)）,使输出端获得的平均信息量为最大。{{/B}}

我们经常要求解这个最值。首先看定理3.1.1的证明吧，这是一个不太容易的证明。

[FIG03] https://pic2.zhimg.com/v2-fb5f9b07cda93c4280b4b1d20aefdcf3_r.jpg

{{B}}定理3.1.2{{/B}} 给定信源分布  $P(X)$  ,平均互信息  $I(X;Y)$  是信道转移概率  $P(y|x)$  的下凸函数。

{{B}}当信源固定后，选择不同的信道来传输同一信源符号，在信道输出端获得关于信源信息量是不同的。对每一种信源都存在一种最差的信道，此信道的干扰最大，而输出端获得的信息量最小。{{/B}}

[FIG04] https://pic2.zhimg.com/v2-c37d3612b02b19f53d458fa866411edb_r.jpg

这真是两个很难的证明，特别是对我这种工科学生来讲。不过在整本书范围内，这甚至是显而易见的证明了。

下面，我们介绍N次拓展的离散无记忆{{B}}信道{{/B}}模型。请注意，之前我们介绍的是N次拓展的离散无记忆{{B}}信源{{/B}}。

{{B}}引理3.1{{/B}} 设信道的输入输出为  $X^N,Y^N$  ,则

1）  $H(Y^N|X^N)\leq\sum_1^NH(Y_i|X_i)$ 

{{B}}仅当信道无记忆时等式成立。{{/B}}

{{B}}Proof：{{/B}}

 $ H(Y^N \mid X^N) = \sum_{i=1}^N H(Y_i \mid Y_1 \dots Y_{i-1}, X^N) \\  \text{在给定的条件中，} X^N \text{ 包含了所有的 } X_i\text{；并且，} X^N \text{ 与 } Y_1 \dots Y_{i-1} \text{ 一起提供的关于 } Y_i \text{ 的信息，至少比单独由 } X_i \text{ 提供的信息要多（条件越多，熵越小）：} \\  H(Y_i \mid Y_1 \dots Y_{i-1}, X^N) \le H(Y_i \mid X_i) \\  \text{由于上述不等式对每一个 } i \text{ 都成立，对两边同时求和可得：} \\  \sum_{i=1}^N H(Y_i \mid Y_1 \dots Y_{i-1}, X^N) \le \sum_{i=1}^N H(Y_i \mid X_i) \\  \text{联立第一步的展开式，即证得：} \\  H(Y^N \mid X^N) \le \sum_{i=1}^N H(Y_i \mid X_i) \\  \text{等号成立的条件：} \\  \text{当且仅当对于所有的 } i\text{，有 } H(Y_i \mid Y_1 \dots Y_{i-1}, X^N) = H(Y_i \mid X_i)\text{。} \\ \text{这意味着在已知 } X_i \text{ 的情况下，} Y_i \text{ 与其他的输入 } X \text{ 以及过去的输出 } Y_1 \dots Y_{i-1} \text{ 相互独立。} \\ \text{这正是“无记忆信道（Memoryless Channel）”的定义：当前输出仅依赖于当前输入。} \\ \text{因此，仅当信道无记忆时，等式成立。}$ 



2）  $ \quad H(X^N \mid Y^N) \le \sum_{i=1}^N H(X_i \mid Y_i)$ 

证明{{B}}（注意补充）{{/B}}

[FIG05] https://pic3.zhimg.com/v2-d62e789693a3df535ba96d3321dacdde_r.jpg

{{B}}定义3.4 离散无记忆信道模型（DMC）及其N次拓展{{/B}}



[FIG06] https://pic3.zhimg.com/v2-f65a76fab30e3f5a4192729a9ec2e748_r.jpg

[FIG07] https://pic1.zhimg.com/v2-f751ddb2be7c1eb751e5c6d3804dc050_r.jpg

{{B}}定理3.4.1 {{/B}}对于离散无记忆信道，有：

 $I(X^N;Y^N)\le \sum_{i=1}^NI(X_i;Y_i)$ 

证明:P101.

其信道容量  $C^N=\max I(\vec X,\vec Y)=\max\sum I(X_i,Y_i)=\sum_{i=1}^N  C_i=NC$  ，这也是一般离散信道的拓展信道其信道容量的最大值。

{{B}}定理3.4.2 {{/B}}对于无记忆信源：  $I(X^N;Y^N)\ge \sum_{i=1}^NI(X_i;Y_i)$ 

推论：对于无记忆信道和无记忆信源，  $I(X^N;Y^N)= \sum_{i=1}^NI(X_i;Y_i)$ 

{{B}}定义3.5 信道转移矩阵{{/B}}

 $  \pi = \begin{bmatrix} \pi_{11} & \pi_{12} & \dots & \pi_{1s^N} \\ \pi_{21} & \pi_{22} & \dots & \pi_{2s^N} \\ \cdot & \cdot & \cdot & \cdot \\ \pi_{r^N1} & \pi_{r^N2} & \dots & \pi_{r^Ns^N} \end{bmatrix} \\ \text{where} \\ \pi_{kh} = P(b_{h_1}b_{h_2}\dots b_{h_N} \mid a_{k_1}a_{k_2}\dots a_{k_N}) \\ = \prod_{i=1}^{N} P(b_{h_i} \mid a_{k_i}) \\ $ 

例如BSC（二元对称信道）的二次扩展信道  $ \begin{bmatrix} \bar{p}^2 & \bar{p}p & p\bar{p} & p^2 \\ \bar{p}p & \bar{p}^2 & p^2 & p\bar{p} \\ p\bar{p} & p^2 & \bar{p}^2 & \bar{p}p \\ p^2 & p\bar{p} & \bar{p}p & \bar{p}^2 \end{bmatrix}$ 

{{B}}定义3.6{{/B}} 先验概率，后验概率

[FIG08] https://pic4.zhimg.com/v2-95e56e98c2dd0ee2c6a4c5e1c58d584f_r.jpg

{{B}}定义3.5{{/B}} 信道容量

 $C=\max_{p(x_i)}I(X;Y)$ 

平均互信息I(X;Y)是信源分布p(x)的上凸函数，是信道传递概率p(y|x)的下凸函数。对于一个固定的信道，总存在一种信源，使传输每个符号平均获得的信息量I(X;Y)最大。
信道容量C只与信道的统计特性p(y|x)有关，而与信源的分布p(x)无关。它是信道的特征参数，反应的是信道的最大的信息传输能力。

含义：
①给定信道时，对应各种信源分布，求取的最大平均互信息；
②给定信道时，理论上能传输的最大信息量，表征信道传送信息的最大能力；

{{B}}定义3.6{{/B}} 典型信道及其容量

{{B}}3.6.1 二元对称信道{{/B}}  $C=1-H(q),q=p(y=0|x=0)$ 

{{B}}3.6.2 离散无噪声信道{{/B}}  $X=(x_1,...,x_n),Y=(y_1,...,y_n)$ 

<ul>

  - 一对一信道  $(m=n)$   $C=\max H(X)=\log n=\log m$  （很简单，损失熵和噪声熵都为0）“=”在信源等概率时取到

  - 一对多信道  $(n<m)$  即信道矩阵每列只有一个非0元素，不全为0、1，同上（损失熵为0，噪声熵>0）  $C=\log n$ 

  - 确定信道（  $m<n$  ）即信道矩阵每行只有一个元素1，其他均为0,  $C =\log m$ 

  - 强对称离散信道（均匀信道）即  $n\times n $  均匀阵，每个符号正确传输的概率为  $\bar p$  ，其余情况均为  $p/(n-1)$  。直白点说吧！  $\boldsymbol{P} = \begin{bmatrix} \bar{p} & \frac{p}{n-1} & \dots & \frac{p}{n-1} \\ \frac{p}{n-1} & \bar{p} & \dots & \frac{p}{n-1} \\ \vdots & \vdots & \vdots & \vdots \\ \frac{p}{n-1} & \frac{p}{n-1} & \dots & \bar{p} \end{bmatrix}$  ，其信道容量：

[FIG09] https://pic2.zhimg.com/v2-14d51e1abf53731c4a7e2f0635aba775_r.jpg

[FIG10] https://pic1.zhimg.com/v2-35c1f92d69da664104b1f51c7c4ceb50_r.jpg

下面介绍一般性地求解离散信道容量的方法。这是很重要的，我相信它是适合考试的，而且也是有一定综合性的算法。

求离散信道容量的问题可以归咎于：

 $\text {find }p(a_i),i=1,2,3,...,n\\ \text{s.t. }\\\sum_{i=1}^np(a_i)=1 \\I=\max I(X;Y)=C$ 

有LaGrange乘子法：

 $\text{let }\phi = I(X;Y)-\lambda[\sum_{i=1}^np(a_i)-1] $ 

(...后续补充，见课本相应处)

{{B}}数据处理定理：{{/B}}

{{B}}定义3.7 串联信道{{/B}}

{{B}}例如，信宿收到数据后再进行数据处理，数据处理系统可看成一种信道，它与前面传输数据的信道构成串联信道。{{/B}}

[FIG11] https://pic2.zhimg.com/v2-e3c0a9218894863d3a5d6ca85bd26383_r.jpg

定理3.7.1 数据处理定理

{{B}}当消息经过多级处理后，随着处理器数目的增多，输入消息与输出消息之间的平均互信息量趋于变小。即{{/B}}

 $I(X;Z)≤I(X;Y)\\I(X;Z)≤I(Y;Z)$ 

证明略，见课本

当信源与信道连接时，若信息传输率达到信道容量，则称此信源与信道达到{{B}}匹配{{/B}}，否则，认为信道有剩余。

[FIG12] https://picx.zhimg.com/v2-1d107911cfd436a5f063bc58d019a1b1_r.jpg

{{B}}定义3.8{{/B}} 并联信道及其容量（P104，略）


### 第四章 波形信源及其信道

{{B}}波形信源是一个随机过程，其信道即为波形信道。{{/B}}

我已经花了很大篇幅考虑随机过程用于描述信源的方法。

现在，让我们直奔主题。

定义4.1 连续信源的表示

 $\begin{pmatrix}\mathbb R \\p(x)\end{pmatrix}\text{ where }\int_{\mathbb R}p(x)\text{d}x= 1$ 

定义4.2 连续信源的熵

 $H_c(x)=-\int_R p(x)\log p(x)\text d x$ 

连续信源熵并不是实际信源输出的绝对熵；

连续信源的绝对熵还有一项正的无限大量因为连续信源的可能取值数有无限多；连续信源熵已不能代表信源的平均不确定度，也不能代表连续信源输出的信息量。

定义4.3 连续信源的联合熵和条件熵

[FIG13] https://pic4.zhimg.com/v2-e876e1e57003b9d64bcd5bd8bf815f93_r.jpg

经典连续信源的熵：

<ol>

  - 均匀分布的连续信源的熵

  - 高斯分布的连续信源的熵

  - 指数分布的连续信源的熵

性质4.3.1 可加性  $H_c(XY)=H_c(X)+H_c(Y|X)$ 

Proof:从联合熵的定义式中用  $p(xy)=p(x)p(y|x)$  可得。

性质4.3.2 上凸性

性质4.3.3 最大连续熵定理

(1) 限峰值功率的最大熵定理
(2) 限平均功率的最大熵定理
(3) 均值受限条件下的最大熵定理

性质4.3.4 坐标变换后的差熵变换

assume  $Y_i=f_i(X_1,...X_N)$  ,the Jacobian determination of  $Y/X$  is

 $J(\frac YX)=\frac{\partial (Y_1...Y_N)}{\partial (X_1...X_N)}=  \left |\begin{array}{cccc} \frac{\partial f_1}{\partial X_1} & \cdots & \frac{\partial f_N}{\partial X_1}\\\vdots &\vdots & \vdots\\\frac{\partial f_1}{\partial X_N }&\cdots&\frac{\partial f_N}{\partial X_N} \end{array}\right|  $ 

 $\Rightarrow H_c(Y)=H_c(x)+E_x[\log \lvert J(\frac{Y}{X})\rvert]$ 

特别地，当  $Y=AX$  ,上式化为  $J=\det(A)$  ,  $H_c(Y)=H_c(X)+\log|\det(A)|$ 

定义4.4 熵功率

假定限定的平均功率为  $P$  ,记某连续信源的熵为  $H(X)$  ,则与它具有相同熵的高斯信源的平均功率  $\overline{P}=\overline{\sigma_{X}^{2}}=\frac{1}{2\pi e}e^{2H(X)}$  称为熵功率；  $P \geq \overline{P}$ 

两者之间的差距反映了实际熵和最大熵（高斯熵）之间的距离。即信息变差或冗余的程度。

具体表达式为：  $I_{p,q} = H_c[p(x), X] - H_c[q(x), X_{\bar{P}}] = \frac{1}{2} \log_2 2\pi e P - \frac{1}{2} \log_2 2\pi e \bar{P} = \frac{1}{2} \log_2 \frac{P}{\bar{P}}$ 

你可能感到疑惑，或者你沉迷于公式中以至于忘记疑惑：什么是一个“信息变差的程度”？

在刚才的表达式中，我们用两个信源概率分布下熵的差定义为信息差。信源的概率分布函数转变，其信息量自然改变。{{B}}信息变差可理解为在某些限制条件下，确切测定概率密度{{/B}}  $q(x)$  {{B}}所获得的信息量。{{/B}}

{{B}}定义4.5 {{/B}}连续信道的平均互信息

 $I(X;Y)=H(X_n)-H(X_n|Y_n)=H(X)-H(X|Y)\text{ (why?)}$ 

连续信道的信息传输率  $R=I(X;Y)$ 

性质4.5.1 平均互信息的非负性

性质4.5.2 信息不增性

[FIG14] https://pica.zhimg.com/v2-14f709400a8538c3ce9cd62079cfa56a_r.jpg

定义4.6 连续信道的信道容量

类似离散信道，定义  $C=\max_{p(x)}\{I(X;Y)\}$ 

这一般是很难算出来的。我们考虑最简单的加性连续信道，噪声为连续随机变量  $N$  ，与  $X$  统计独立，即  $Y=X+N$ 

性质4.6.1 连续加性信道的信道容量。此时，

 $p(xy)=p(xn)\vert J(\frac{(x,n)}{(x,y)})\vert=p(xn)\\ p(y|x)=\frac{p(xy)}{p(x)}=\frac{p(xn)}{p(x)}=\frac{p(x)p(n)}{p(x)}=p(n)$ 

 $\text{ } \text{ } \text{ } \text{ } \text{ } \text{ } H_c(Y|X)\\=-\iint_{XY}p(x)p(y|x)\log p(y|x)\text d x\text dy\\=-\iint_{XN}p(x)\cdot p(n)\log p(n)dxdn\\=-\int_N p(n)\log p(n)dn\{\int_Xp(x)dx\}\\=-\int_N p(n)\log p(n)dn=H_c(N)$ 

对于加性连续信道，其容量

 $C=\max\{I(X;Y)\}=\max_{p(x)}\{H_c(Y)\}-H_c(N)$ 

加性连续信道容量取决于噪声N（即信道）的统计特性和输入随机变量X所受的限制条件。

其中，有一种常见信道即

{{B}}定义4.7 高斯加性连续信道（AWGN）{{/B}}

颤抖吧！你们将在这里见到香农公式最常见的形态。

在加性连续信道的基础上，  $\text{let }p(y|x)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp[\frac{-(y-x)^2}{2\sigma^2}]=\frac{1}{\sqrt{2\pi\sigma^2}}\exp[\frac{-n^2}{2\sigma^2}]=p(n)$ 

又由性质4.6.1，

[FIG15] https://picx.zhimg.com/v2-f58a6985471f1a7452ff562f72c60e0f_r.jpg

{{B}}定理4.7.1 AWGN香农公式{{/B}}

 $C=W\log(1+\frac{P_X}{N_0W}) \text{ ,for Additive White Gaussian Noise}$ 

上式中，  $W$  带宽，  $P_X$  发送信号 X 的平均功率，  $N_0$  噪声的{{B}}单边功率谱密度.{{/B}}

推论4.7.1.1 香农限

{{B}}当需信道频带宽度不受限制时，实现极限信息传输率所需最低的信噪比是-1.6dB（证明略）{{/B}}


### {{B}}第五章 无失真信源编码定理{{/B}}

我们将要讨论信源编码。信源编码的目的是实现无差错的数字编码，以达到无失真传输。

定义5.1 信源编码。信源编码由编码器完成，离散信源输出的信息是由一个个离散符号组成的随机序列  $X=(X_1X_2...X_L),X_l\in\{x_1,x_2,...,x_n\}$  ,信源编码是将信源输出的随机符号序列变成码序列  $Y=(Y_1Y_2...Y_K),y_k\in\{y_1,y_2,...,y_m\}$ 

编码器的输入是信源符号，输出为编码符号，本质上是从心愿符号到码符号的一一映射。

一些其他定义：

[FIG16] https://pic3.zhimg.com/v2-3e5cd7eb7186c7c29406750a5c34db76_r.jpg

性质5.1.1 若等长码是非奇异码，则它的任意有限长N次扩展码一定也 是非奇异码，等长非奇异码是唯一可译码。
性质5.1.2 若对信源S的N次拓展信源进行等长编码，择信源符号集必须满足  $q^ N\le r^l,\text{q for the number of symbols,l for code length. }$ 

或者等价表示为  $\frac{l}{N}\ge\frac{\lg q}{\lg r}\\$ 例如：英文电报有32个符号（26个英文字母加上6个字符）， 即q=32。若r=2,N=1（即对信源S的逐个符号进行二元 编码），可得：  $l\ge N\frac{\lg q}{\lg r}=\lg 32 =5\\$ {{B}}定理5.1.1 等长编码定理。{{/B}}

设离散无记忆信源的信源熵  $H(S)$  ，对长度  $N$  的信源符号序列进行等长编码，设码字从  $r$  个符号的符号集合中选取  $l$  个码元组成。  $\forall \epsilon\gt 0$  ，译码误差可以任意小的条件为  $\frac{l}{N}\ge\frac{H(S)+\epsilon}{\log_2 r}$ 

这个式子怎么理解呢？实际上我们已经知道熵具有极值：  $H(S)\le \log q$  ,所以我们知道性质5.1.2的要求更强，儿定理5.1.1的结论更强。

物理意义：只要码字传输的信息量大于信源携带的信息量 ，总可实现几乎无失真编码

为了引入这个定理的证明，我们定义

{{B}}定义5.2 典型序列。{{/B}}令  $H(S)$  为一个离散无记忆信源的熵，

 $A_\epsilon^{(L)}(S)=\{u^L:|-\frac{1}{L}\log_2 p(s^L)-H(S)|\},\text{where }s^L\in S^L$  称为信源输出长度为L的  $\epsilon$  典型列集合。

{{B}}性质5.2.1渐近等分{{/B}}

[FIG17] https://pic1.zhimg.com/v2-3503dfee067f27a90321e956a12ef8ec_r.jpg

下面对等长信源编码定理给出证明：对典型序列  $-\frac{1}{n}\log_2 p(x_1,x_2,...x_n)\approx H(X)$  其数量约为  $2^{NH(S)}$  个，仅对于典型序列编码，可以证明误码率  $P_E$  满足渐进等分性质：（你可以理解为一种类似中心极限定理的存在：即{{B}}当序列长度 n 足够大时，一个随机序列“不是典型序列”的概率的上界会趋近于 0。{{/B}}）

 $P_E\le\text{P}\{\text{not typical}\}=\text{P}\{|\frac{1}{n}I(x_1,...,x_n)|\gt\epsilon\}=\text{P}\{|I-nH(X)|^2\gt n^2\epsilon^2\}\\$ 对于非负随机变量  $Y，P(Y>a)\le\frac{E(Y)}{a},\text{ here let }Y=|I-nH(X)|^2,a=n^2\epsilon^2(\text{ Markov's ineq.}),$ 

 $\text{right}\le\frac{\mathbb E[|I(x_1,x_2,...,x_n)-nH(X)|^2]}{n^2\epsilon^2}\\$ 序列的自信息量是各个变量自信息量的和：  $I(x_1,x_2,...,x_n)=\sum_{i=1}^n I(x_i)$ 

同时  $nH(X)=\sum_{i=1}^n H(X)$ 

对于独立同分布，  $|I(x_i)-H(X)|$  彼此相互独立，均值为0.在求平方的期望时，交叉项的期望为0，只剩下各项的方差/平方期望的和，共n项，故上式  $\text{...}=\frac{\mathbb E[|I(x_1)-H(X)|^2]n}{n^2\epsilon^2}\\$ 

仅对典型序列编码，  $P_E\le\frac{D[I(S)]}{N\epsilon ^2},D[I(S)]为平均自信息的方差。$ 

[FIG18] https://pic4.zhimg.com/v2-853eb509cbd3a334d429ba52f16a5c2d_r.jpg

[FIG19] https://pic4.zhimg.com/v2-2419856e7c9e78f0eb26c26312b71cf1_r.jpg

定义5.3 编码效率  $\eta = \frac{H(S)}{\frac{l}{N}\log_2 r}\le 1\\$  最佳编码为：编码时对无限长的信源符号进行统一编码（  $N\to ∞$  ），此时  $1-\eta$  可以任意小

{{B}}推广：{{/B}}定长编码定理是在平稳无记忆离散信源的条 件下论证的，但它同样适用于平稳有记忆信源，只 是要求有记忆信源的极限熵和极限方差存在即可。 对于平稳有记忆信源，定理中的熵应改为极限熵。

推论5.1.1.1平稳有记忆信源，若极限熵和极限方差存在，则应当满足  $\frac{l}{N} \ge\frac{H_∞(S)+\epsilon}{\log r}\\$ {{B}} 一道计算题：{{/B}}

[FIG20] https://picx.zhimg.com/v2-0473bc7aa8981340b492cfa2485cf539_r.jpg

下面讨论变长编码。

不等长编码的优越性是总体上减少码字的长度。 不等长编码的特殊问题 ：

{{B}}唯一可译性，或者叫做可识别性。{{/B}}对于一个码，如果存在一种译码方法，使任意若干个码字所组成的字母串只能 唯一地被翻译成这几个码字所对应的事件序列。这个码就被称为是唯一可译的

{{B}}平均码字长度。{{/B}}设信源随机变量  $U$  的概率分布 为  $\{a_k,p(a_k),k=1,...,K\}$  事件  $a_k$  对应的码字长度 为  $n_k$  ，则平均码字长度为  $\bar n =\sum n_k p(a_k)$  希望越小越好。

{{B}}实时译码和（码字资源）容量限制。{{/B}}

定义5.4 逗点码和异字头码。

[FIG21] https://pica.zhimg.com/v2-a66a053926ad1bc472837ee5e21fbe06_r.jpg

[FIG22] https://pica.zhimg.com/v2-a9e93185e57747a54b5af18a3366ddda_r.jpg

这里我花了一些时间理解。实际上，什么样的码是唯一可译码的呢？

定义5.5 唯一可译码。如果任意两个不同的信源符号序列，编码后拼接得到的码流都{{B}}不相同{{/B}}；或者说，任意一个合法的码流只有{{B}}唯一一种{{/B}}切分方式还原成信源序列，这种编码就叫{{B}}唯一可译码{{/B}}。

简单的排查方式：1.首先看是否为逗点或异字头码（充分，用于判定）2.其次排查Kraft-McMillan 不等式。3.使用Sardinas-Patterson算法严格判定。我们会在后续进行详细讲解。

[FIG23] https://pic3.zhimg.com/v2-293f063cd4aae88caad21b41e0dba164_r.jpg

为了引入Kraft's Ineq.，我们首先得理解树状数据结构。（此处不做赘述，在数据结构课程已经被折磨过。）

[FIG24] https://pic2.zhimg.com/v2-cdae6792143b94fc21b1cf03c22907db_r.jpg

[FIG25] https://picx.zhimg.com/v2-82be241a541d229a37d31f699256adf9_r.jpg



下面引入

{{B}}定理5.5.1 Kraft's Ineq.{{/B}}

 $m $  元码元长度为  $k_i$  的异前置码存在，当且仅当  $\sum_{i=1}^n m^{-k_i}\le 1.$ 

 $$$ \begin{aligned} &\text{证明（}m\text{ 叉树展开法）：}\\ &\textbf{必要性（}\Longrightarrow\text{）：}\text{设存在码长为 }k_1,\dots,k_n\text{ 的 }m\text{ 元异前置码，令 }K=\max_i k_i.\\ &\text{构造深度为 }K\text{ 的满 }m\text{ 叉树，叶子总数为 }m^K.\\ &\text{由于是异前置码，各码字互不为前缀，对应节点互不为祖先与后代，因此向下展开到深度 }K\text{ 的叶子集合两两不交。}\\ &\text{长度为 }k_i\text{ 的码字占据 }m^{K-k_i}\text{ 个叶子，故 }\sum_{i=1}^{n} m^{K-k_i}\le m^K.\\ &\text{两边同除以 }m^K\text{，得 }\sum_{i=1}^{n} m^{-k_i}\le 1.\\ &\textbf{充分性（}\Longleftarrow\text{）：}\text{设 }\sum_{i=1}^{n} m^{-k_i}\le 1\text{，并将码长排序为 }k_1\le k_2\le\dots\le k_n.\\ &\text{在满 }m\text{ 叉树中依次选节点：对第 }i\text{ 个码字，前 }i-1\text{ 个码字在深度 }k_i\text{ 处共占 }\sum_{j=1}^{i-1}m^{k_i-k_j}\text{ 个节点。}\\ &\text{深度 }k_i\text{ 的剩余可用节点数为 }m^{k_i}-\sum_{j=1}^{i-1}m^{k_i-k_j}=m^{k_i}\left(1-\sum_{j=1}^{i-1}m^{-k_j}\right).\\ &\text{由条件及 }m^{-k_i}>0\text{，有 }1-\sum_{j=1}^{i-1}m^{-k_j}\ge m^{-k_i}\text{，从而剩余节点数 }\ge m^{k_i}\cdot m^{-k_i}=1.\\ &\text{故深度 }k_i\text{ 处至少存在一个可用节点，选作第 }i\text{ 个码字并删去其后代。依次构造至 }i=n\text{，即得异前置码。} \end{aligned} $$$ 

满足克拉夫特不等式，不一定唯一可译。

例题：

[FIG26] https://pic3.zhimg.com/v2-869c7fa34947781f6392031373199d8e_r.jpg

[FIG27] https://picx.zhimg.com/v2-93a96cd0305b34210caf7531627e3735_r.jpg

[FIG28] https://pic4.zhimg.com/v2-eaebca6f1a350f981f64fa87ab587d11_r.jpg

{{B}}定理5.6 变长编码定理。{{/B}}

对离散无记忆信源  $S$  ，设平均符号熵  $H(S)$  .有  $r$  个码元的码符号集，一定存在一种无失真编码方法，其码字的平均长度满足

 $\frac{H(S)}{\log_2 r} \le \overline{L} < 1 + \frac{H(S)}{\log_2 r}\\$ 证明方法：

下界——  $H(S)-\bar L\log r =-\sum_{i=1}^q P(s_i)\log P(s_i)-\log r\sum_{i=1}^q P(s_i)l_i\\=\sum_{i=1}^q P(s_i)\log \frac{r^{-l_i}}{P(s_i)}\le\log(\sum_{i=1}^qP(s_i)\frac{r^{-l_i}}{P(s_i)})=\log(\sum_{i=1}^qr^{-l_i})\le\log 1=0\\$ 上界——

构造一个唯一可译码： $\begin{aligned} &\text{令 } l_i = \left\lceil \log_r \frac{1}{P(s_i)} \right\rceil \text{，则} \\ &\quad \sum_{i} r^{-l_i} \le \sum_{i} r^{-\log_r \frac{1}{P(s_i)}} = 1 \\ &\text{因 } \{l_i\} \text{ 满足克拉夫特不等式，故存在码长为 } \{l_i\} \text{ 的唯一可译码。对于该唯一可译码，显然有} \\ &\quad \overline{L} = \sum_{i} P(s_i)l_i \le \sum_{i} P(s_i)\left(\log_r \frac{1}{P(s_i)} + 1\right) = \frac{H(S)}{\log r} + 1 \end{aligned}\\$  推论5.6.1 多符号情况

[FIG29] https://pic1.zhimg.com/v2-6c7178d1cab74946e5102e252590f1d4_r.jpg

[FIG30] https://pic3.zhimg.com/v2-5546e7213e1452196f15b782f2fc7d36_r.jpg

[FIG31] https://pic1.zhimg.com/v2-5033ff7e0818e6fb0b89b9705f60802e_r.jpg

定理5.7 Shannon's 1st Theorom.

设  $S^N$  为  $q$  元离散无记忆信源  $S$  的  $N $  次拓展信源。若  $X=\{x_1,...,x_r\}$  是对扩展信源进行编码的码符号集，则总可以找到一种编码方法构成唯一可译码，使得信源  $S$  中的每一个符号所需的平均编码长度满足  $\frac{H(S)}{\log_2 r}+\frac{1}{N}\gt\frac{\bar L_N}{N}\ge\frac{H(S)}{\log_2 r}$ 


### 第六章 有噪声信道编码定理

上一章节的主要内容有两条：

等长信源编码定理：离散无记忆信源，当  $\frac{l}{N}\ge\frac{H(X)+\epsilon}{\log r}$  ,  $N $  足够大时，可以使得译码差错任意小

变长信源编码定理：离散无记忆信源，一定存在一种无失真编码，其平均码长  $1+\frac{H(S)}{\log_2 r}\gt\bar L\ge\frac{H(S)}{\log_2 r}$ 

我们最后给出了Shannon的第一定理。这一章，我们讨论的问题是：一般信道存在噪声和干扰，那么在有噪信道中进行无错 传输可以达到的最大信息传输率是多少呢？这个问题的答案被称为香农第二定理。

定义6.1 译码准则。

译码准则就是一个输出符号集到输入符号集的函数。即  $F(b_j)=a_i$ 

译码准则设计的自然依据就是：使得平均错误概率最小。为了设计这样的译码准则，我们首先介绍

定义6.2 错误概率——误码率

 $P(e|b_j)=1-P(F(b_j)|b_j)$ 

平均误码率  $P_e=\sum_{j=1}^sp(b_j)(1-P(F(b_j)|b_j))$ 

为了让误码率最小，先让要在收到一个符号以后译成具有最大后验概率的 那个输入符号。这种译码准则称为“最大后验概率准则” 或“最小错误概率准则”。此时译码函数  $F(b_j)=a_j^*$  满足  $P(a^*_j|b_j)\ge P(a_i|b_j),a_i\ne a_j^*\\$  根绝Bayers定律，上式可以写作  $\frac{P(b_j \mid a_j^*)P(a_j^*)}{P(b_j)} \ge \frac{P(b_j \mid a_i)P(a_i)}{P(b_j)}\\$ 当信源等概率分布，上式写为  $P(b_j \mid a_j^*)\ge P(b_j \mid a_i)$  这称为最大似然译码准则，方法是收到一个  $b_j$ 后，在信道矩阵的第j列，选择最大的值所对应的输入符号作为 译码输出

平均错误译码概率为：  $\begin{aligned} P_E &= \sum_j P(b_j)P(e \mid b_j) = \sum_j \left[1 - P(F(b_j) \mid b_j)\right]P(b_j) \\ &= 1 - \sum_j P(F(b_j), b_j) = \sum_{i,j} P(a_i, b_j) - \sum_j P(F(b_j), b_j) \\ &= \sum_{i,j} P(a_i, b_j) - \sum_j P(a_j^*, b_j) = \sum_{j, i: a_i \neq a_j^*} P(a_i, b_j) \end{aligned}$ 

例题：

[FIG32] https://pic2.zhimg.com/v2-881012eca6602b7f5da141e9dda0ebab_r.jpg

由上述讨论可以知道，平均错误概率和译码规则有关。我们给出费诺不等式：

{{B}}定理6.1.1 费诺不等式：信道疑义度与平均错误概率的关系。{{/B}}  $H(X\mid Y)\le H(P_E)+P_E\log(r-1)$ 

Proof:  $\begin{aligned} \quad & H(P_E) + P_E\log(r-1) = P_E\log\frac{1}{P_E} + (1-P_E)\log\frac{1}{1-P_E} + P_E\log(r-1) \\ &= \sum_{j,i: a_i \neq a_j^*} p(a_i, b_j)\log\frac{r-1}{P_E} + \sum_j p(a_j^*, b_j)\log\frac{1-P_E}{P_E} \\[1ex] \text{条件熵}\quad & H(X \mid Y) = \sum_{i,j} p(a_i, b_j)\log\frac{1}{p(a_i \mid b_j)} \\ &= \sum_{j,i: a_i \neq a_j^*} p(a_i, b_j)\log\frac{1}{p(a_i \mid b_j)} + \sum_j p(a_j^*, b_j)\log\frac{1}{p(a_j^* \mid b_j)} \\[1ex] \text{故有}\quad & H(X \mid Y) - H(P_E) - P_E\log(r-1) \\ &= \sum_{j,i: a_i \neq a_j^*} p(a_i, b_j)\log\frac{P_E}{(r-1)p(a_i \mid b_j)} + \sum_j p(a_j^*, b_j)\log\frac{1-P_E}{p(a_j^* \mid b_j)} \\[1ex] \text{应用不等式}\quad & \log x \le x - 1 \quad \text{得} \\ & H(X \mid Y) - H(P_E) - P_E\log(r-1) \\ &\le \sum_{j,i: a_i \neq a_j^*} p(a_i, b_j)\left[\frac{P_E}{(r-1)p(a_i \mid b_j)} - 1\right] + \sum_j p(a_j^*, b_j)\left[\frac{1-P_E}{p(a_j^* \mid b_j)} - 1\right] \\ &= \frac{P_E}{r-1}\sum_{j,i: a_i \neq a_j^*} p(b_j) - \sum_{j,i: a_i \neq a_j^*} p(a_i, b_j) + (1-P_E)\sum_j p(b_j) - \sum_j p(a_j^*, b_j) \\ &= P_E - P_E + (1-P_E) - (1-P_E) = 0 \quad \text{移项证得费诺不等式} \end{aligned}$ 

fuck，这个证明看了半天懵懵懂懂的。。。

我们直接从结论出发，看看费诺不等式的物理意义。收到Y后产生的对X的平均不确定性分为两个部分。

（1）是否产生  $P_E$  错误的不确定性  $H(P_E)$ 

（2）输入符号发送而产生的最大不确定性  $P_E\log(r-1)$ 

 $\begin{aligned} H(X \mid Y) &\le H(X, E \mid Y) = H(E \mid Y) + H(X \mid E, Y) \\ &= H(E \mid Y) + P_E H(X \mid E=1, Y) + (1-P_E)H(X \mid E=0, Y) \\ &\le H(E) + P_E \log(|X|-1) + (1-P_E)\cdot 0 \end{aligned}$ 

[FIG33] https://picx.zhimg.com/v2-f79c760fe0c2eeccb717283d7c09e1b9_r.jpg

下面讨论如何通过编码方法来降低错误概率。不妨考虑一个二元对称信道  $\{0,1\}\to\{0,1\},p=0.01,\bar p =0.99$ 

[FIG34] https://pica.zhimg.com/v2-aa4d342aa0d38782dea418affefa0024_r.jpg

设输入等概率。如何提高信道传输的正确率呢？可以尝试用下面的方法

[FIG35] https://pic4.zhimg.com/v2-bcd4cd6be4f0987967cd192730471151_r.jpg

此时译码端采用择多译码，即根据接受序列中0和1谁多进行判断。这种编码可以纠正码字中的一位码元出错。

重复的次数  $n$  很大时，可以使得  $P_E$  很小，但信息传输率却很低。。利用简单重复编码来减少平均错误概率是以降低信 39 息传输率R作为代价的,即“牺牲有效性，换取可靠性” 。信息传输率  $R={\log M\over n}$  .这其实就像通信原理里面学的纠错码，例如7，4-汉明码或循环码这些。

还存在另外一个问题，M=4时，有70种选取方法，而选取方法不同，错误率也不同。我们比较下面两种选取方法：

第一种： 000 011 101 110

第二种： 000 001 010 100

可以计算得第一种方法的错误率为  $2\times 10^{-2}$ 

第二种方法的错误率为  $2.28\times 10^{-2}$ 

第一种方法好：在第一种方法中，如果000有一位出错，就可以判定出错了；而在第二种方法中，如果000中任何一位出错，就变成了其他的合法的码字，无法判断是否出错。原因是，第二种方法中，码字之间太“象”了，或者说太“近”了。

我们再讨论一个例子。

[FIG36] https://pica.zhimg.com/v2-60798f1808b1cb40a4982bb06911c47a_r.jpg

（所谓最大似然译码准则，就是：比较接收码和可用码组的各个码的Hamming distance（定义6.2），选择相同位数最多的可用码作为译码结果。）

[FIG37] https://picx.zhimg.com/v2-dec00e568e2576c8222babfd2fbc4619_r.jpg

我们当然可以用通信原理刚刚考完（是笔者刚刚考完）的知识看看这里。对于输入序列，其信息位为  $(a_1,a_2)$  ，显然它是一个（5，2）线性分组码。容易写出其监督矩阵  $H=\begin{bmatrix} 1 & 1 & 1 & 0 & 0\\ 1 & 0 & 0 & 1 & 0\\ 1 & 1 & 0 & 0 & 1 \end{bmatrix}$  ，生成矩阵  $G=\begin{bmatrix} 1 & 0 & 1 & 1 & 1\\ 0 & 1 & 1 & 0 & 1 \end{bmatrix}$  根据汉明距离和纠错检错的关系 $d_{min}\ge e+1,d_{min}\ge 2t+1,d_{min}\ge e+t+1.$  当然它可以纠错2位。

然而在这份笔记中我还没有介绍

定义6.2 Hamming Distance。

对于一个CodeBook中任意两个码字  $\alpha,\beta$  ，定义  $D(\alpha,\beta)=\sum_{k=1}^n \alpha_k +\beta_k$  ,其中下标k标识第k位。注意这个加法是在伽罗瓦域内定义的，对于n元码，其对应在  $\text{GF}(q)$  上。对于二元码，  $\text{GF}(2)$  上的加法为异或（模2加），上式化为  $D(\alpha,\beta)=\sum_{k=1}^n \alpha_k \oplus\beta_k$ 

显然  $d_{min}\uparrow ,P_E\downarrow$ 

关于Galois Fields，(13 封私信) 信道编码系列(三)：伽罗华域(Galois Fields) - 知乎这篇文字讲的比较详细。

定义6.3 最小距离译码准则。它等价于最大似然译码准则， 也就是收到一个码字后，把它译成与它汉明距离最近的输入码字，这样可以使平均错误率最小。

定理6.4 Shannon's 2nd Theorom.有噪信道编码定理。

表述：设有离散无记忆信道其信道容量  $C$  .当信息传输率  $R={\log_2 M\over n}(M:消息数量，n：码长)$  满足  $R\lt C$  ，只要码长  $n$  足够长，总可以在输入  $X^n$  符号集中找到  $M=2^{nR}$ 个码字组成的一组码和对应的译码准则，使得输出端的平均译码错误概率  $P_E\to0$  ，可以任意小。

Proof：略。

逆定理：

[FIG38] https://pic4.zhimg.com/v2-fcdaee05db23ea1aa54847f1ecbaf8ed_r.jpg

[FIG39] https://pic1.zhimg.com/v2-b9f22154de98fd476ba522178060953a_r.jpg

定理6.5 对于AWGN带限信号，设噪声功率为  $P_n$  ，带宽为  $W$  ，信号平均功率受限为  $P_s$  ，则：

（1）当  $R\le C=W\log_2(1+\frac{P_s}{P_n})$  ，总可以找到一种信道编码在信道中以信息传输率  $R$  传输信息，使得平均错误概率任意小。

（2）当  $R\gt C$  找不到任何信道编码可以在信道中以  $R $  传输信息，而使平均错误概率任意小。

对于离散无记忆信道，  $P_E$  趋于零的速度是与码长n成指数关系，即当  $R\lt C$  时，平均错误概率为  $P_E\le \text{exp}[-nE_r(R)]$  ,其中  $E_r(R)$  为随机编码函数。

[FIG40] https://pic4.zhimg.com/v2-fca3ad744b81c4ef5c24963d1b288887_r.jpg

定理6.6 联合信源信道编码定理。

{{B}}（信源—信道编码定理）{{/B}} 若  $S^n = (S_1, S_2, \cdots, S_n)$  是有限符号集的随机序列并满足渐进分割性（APE），且 信源S极限熵  $H_\infty < C$  ，则存在信源-信道编码，其  $P_E \to 0$  。 反之，对于任意平稳随机序列，若极限熵  $H_\infty > C$ ， 则错误概率远离零，即不可能在信道中以任意小的错误概率发送这随机序列。


### 第七章 保真度准则下的信源编码

定义7.1 失真度的测量：失真度。

设信源变量  $U_r$  其概率分布为  $P(u_i)$  ，接收端变量为  $V$  。对于一对  $(u_i,v_j)$  ,我们定义非负的  $d(u_i,v_j)$  为单个符号的失真度，用来表征信源发出一个符号  $u_i$  而在接收端再现成  $v_j$  所引起的误差或失真。可以将 所有失真函数排列成  $D = \begin{bmatrix} d(u_1, v_1) & d(u_1, v_2) & \dots & d(u_1, v_s) \\ d(u_2, v_1) & d(u_2, v_2) & \dots & d(u_2, v_s) \\ \dots \\ d(u_r, v_1) & d(u_r, v_2) & \dots & d(u_r, v_s) \end{bmatrix}$  ，称为失真矩阵。

失真函数是失真度的单调增函数。特别地，对离散信源  $(r=s)$  定义汉明失真为  $d(u_i,v_j)=\begin{cases}0,u_i=v_j\\1,u_i\ne v_j\end{cases}.$  失真矩阵为

 $D = \begin{bmatrix} 0 & 1 & \dots & 1 \\ 1 & 0 & \dots & 1 \\ \dots \\ 1 & 1 & \dots & 0 \end{bmatrix}$ 

对删除信源，接收变量大于信源变量的情况，定义单个符号失真函数为  $d(u_i,v_j)=\begin{cases}1,i\ne j(\text{except }j = s\text{ cases})\\0,i=j\\1/2,j=s(\text{for all }i)\end{cases}\\$  对对称信源  $r=s$  ，定义  $d=(v_j-u_i)^2$  ...
定义7.2 平均失真度。

 $\bar{D} = \sum_{U,V} P(u,v)d(u,v) = \sum_{i=1}^{r} \sum_{j=1}^{s} P(u_i)P(v_j/u_i)d(u_i,v_j) = E[d(u_i, v_j)]\\$  定义7.3 保真度准则。其实就是给定  $D$   $，\text{s.t. } \bar D\le D$ 

for N-dimensional situation, it's  $\bar D(N)\le ND$ 

凡满足保真度准则的这些试验信道称为D失真许可的试 验信道。把所有D失真许可的试验信道组成一个集合，用符号  $B_D$  表示。

当信源和失真函数给定后，我们总希望在满足保真度准 则下寻找再现信源消息所必须获得的最低平均信息量，即寻 找平均互信息的最小值。

定义7.4 信息率失真函数。

 $I(U;V)$  是  $P(v_j|u_i) $  的U型凸函数。故总可以在  $B_D$  中找到某试验信道，使得  $R=I(U;V)$  达到最小值。这个最小值为率失真函数  $R_D=\min_{B_D}\{I(U;V)\}$  。其物理意义是在  $\bar D\le D$  的前提下，信宿必须获得的平均信息量的最小值，是信源必须输出的最小信息率。引入R(D)，是为了解决在允许失真度D条件下，信源编码 到底能压缩到什么程度的问题，它给出了保真度条件下信源 信息率可被压缩的最低限度。

性质7.4.1有界性。  $R(D)$  的定义域为  $(0,D_{max})$ 