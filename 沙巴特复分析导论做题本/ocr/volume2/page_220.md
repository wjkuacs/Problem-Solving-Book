其中 \(\theta\) 为任意, 由此当 \(|z_{\nu}| < r\) 时 \(\frac{\partial^2 g}{\partial z_{\nu} \partial \overline{z}_{\nu}} \equiv 0\). 让 \(\rho^2\) 前的系数等于 (将其考虑在内) 零我们得到

$$
e ^ {2 i \theta} \frac {\partial \overline {{{{g}}}}}{\partial \overline {{{{z}}}} _ {\nu}} \frac {\partial \overline {{{{g}}}}}{\partial z _ {\nu}} + e ^ {- 2 i \theta} \frac {\partial g}{\partial z _ {\nu}} \frac {\partial g}{\partial \overline {{{{z}}}} _ {\nu}} = 0
$$

对任意 \(\theta\) 成立，因此对 \(|z_{\nu}| < r, \frac{\partial g}{\partial z_{\nu}} \frac{\partial g}{\partial \overline{z}_{\nu}} \equiv 0.\)

于是，在圆盘 \(\{|z_{\nu}|<r\}\) 中每个点上或者 \(\frac{\partial g}{\partial z_{\nu}}=0\) 或者 \(\frac{\partial g}{\partial z_{\nu}}=0\)。为了排除第一种可能性，以函数 \(f(z_{\nu},z_{n}+z_{\nu})\) 代替 \(f(z_{\nu},z_{n})\)（我们将不写出对其他变量 \(z_{\mu},\mu\neq\nu,\mu\neq n\) 的依赖关系）。它满足定理的所有假设条件，而它的奇点曲面方程由 \(z_{n}=g(z_{\nu})\) 换作 \(z_{n}=g(z_{\nu})-z_{\nu}\)，故而，重复我们的讨论。我们对在 \(z_{\nu}=0\) 的邻域中的 \(g\) 发现条件 \(\frac{\partial g}{\partial z_{\nu}}=0\) 和 \(\frac{\partial g}{\partial z_{\nu}}-1=0\) 中的一个能够被满足。考虑到先前得到的结果我们得到在 \(z_{\nu}=0\) 的邻域中 \(\frac{\partial g}{\partial z_{\nu}}\equiv 0\)。□

成立更一般的定理.

定理 3 (哈托分析). 每个 \(a \in \mathbb{C}^n\) 为且对 \(f\) 的 \(z, z\) 且对每个 \(z, \|z - a\| < \varepsilon\), 在多圆盘 \(U(a, \varepsilon)\) 中存在有限个点 \((z, zn^i)\), 它们是这个函数的奇点. 于是在 \(a\) 的某个邻域中 \(f\) 的奇点构成一个解析集, 其定义方程为

$$
(z _ {n} - a _ {n}) ^ {k} + c _ {1} (^ {\prime} z) (z _ {n} - a _ {n}) ^ {k - 1} + \dots + c _ {k} (^ {\prime} z) = 0, \tag{9}
$$

其中的函数 \(c_{\nu}\) 在点 'a 全纯.

## 问题

1. 所谓区域 \(D \subset \mathbb{C}\) 中的亚纯曲线是指映射 \(f: D \to \overline{\mathbb{C}}^n\)，它的分量是 \(D\) 中的亚纯函数。称点 \(\zeta_0 \in D\) 为 \(f\) 的零点是说在其上所有的 \(f_\nu(\zeta_0) = 0; f_\nu(\nu = 1, \cdots, n)\) 的零点阶数最低的那个被称做 \(f\) 的零点阶数。称点 \(\zeta_0 \in D\) 为曲线 \(f\) 的一个极点是说，在此点至少有一个 \(f_\nu(\zeta_0) = \infty\)；在此点 \(f_\nu\) 的极点阶数中最高的被称做 \(f\) 在此极点的阶。证明，对于亚纯曲线的下列类似的辐角原理：

$$
N - P = \frac {1}{2 \pi i} \int_ {\partial D} \frac {(f ^ {\prime} , f)}{(f , f)} d \zeta + \frac {1}{2 \pi i} \iint_ {D} \frac {\partial}{\partial \overline {{{{\zeta}}}}} \frac {(f ^ {\prime} , f)}{(f , f)} d \zeta \wedge d \overline {{{{\zeta}}}}
$$

(在这里假设 \(\partial D\) 为光滑曲线, \(f\) 全纯地延拓到 \(\partial D\) 中 \(f \neq 0\) 的地方; \(N\) 和 \(P\) 为 \(f\) 在 \(D\) 中的零点和极点个数, 包括它们的重数; \((z, w)\) 为埃尔米特内积). 这时右端的第二项为非正与为零当且仅当曲线 \(f\) 位于通过 \(0 \in \mathbb{C}^n\) 的直线.
