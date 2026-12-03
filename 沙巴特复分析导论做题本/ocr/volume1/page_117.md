## 联合 (14') 和 (14'') 我们得到了最终结果

$$
\varphi (t) = \int_ {- \infty} ^ {\infty} \frac {e ^ {i t x}}{1 + x ^ {2}} d x = \pi e ^ {- | t |}. \tag{15}
$$

以后我们将多次利用留数来计算各种不同的积分. 我们最后证明一个在这些计算中有用的引理.

引理（若尔当）①．设函数 \(f\) 在 \(\{\operatorname{Im} z \geqslant 0\}\) 中除去孤立奇点外处处全纯，并且在半圆 \(\gamma_R = \{|z| = R, \operatorname{Im} z \geqslant 0\}\) 上当 \(R \to \infty\) 时 \(M(R) = \max |f(z)|\) 趋向于零（或者有子序列 \(R_n \to \infty\) 使得 \(\gamma_{R_n}\) 不包含 \(f\) 的奇点）. 于是对任意 \(\lambda > 0\)，

$$
\int_ {\gamma_ {R}} f (z) e ^ {i \lambda z} d z \tag{16}
$$

当 \(R \to \infty\) 时趋向于零 (或者按照相应的序列 \(R_{n} \to \infty\)).

(引理的意义在于，\(M(R)\) 趋向于零会如此慢，以致于 \(f\) 沿 \(\gamma_{R}\) 不一定会趋向零，而乘以指数因子 \(e^{i\lambda z}\) 则加快了趋向于零的速度.)

证明. 以 \(\gamma_{R}^{\prime} = \{z = Re^{i\varphi}: 0 \leqslant \varphi \leqslant \pi/2\}\) 表示 \(\gamma_{R}\) 的右边半个. 由于当 \(\varphi \in [0, \pi/2]\) 时正弦曲线的凸性, 我们有 \(\sin \varphi \geqslant \frac{2}{\pi} \varphi\), 从而表明在 \(\gamma_{R}^{\prime}\) 上有估值 \(|e^{i\lambda z}| = e^{-\lambda R \sin \varphi} \leqslant e^{-2\lambda R \varphi/\pi}\). 因此

$$
\left| \int_ {\gamma_ {R} ^ {\prime}} f (z) e ^ {i \lambda z} d z \right| \leqslant M (R) \int_ {0} ^ {\pi / 2} e ^ {- 2 \lambda R \varphi / \pi} R d \varphi = M (R) \frac {\pi}{2 \lambda} (1 - e ^ {- \lambda R}),
$$

从而沿 \(\gamma_{R}^{\prime}\) 的积分当 \(R \to \infty\) 时趋向于零. 对于 \(\gamma_{R}^{\prime\prime} = \gamma_{R} \setminus \gamma_{R}^{\prime}\) 的估值可类似进行. \(\square\)

从这个证明中可看出，在此引再中全纯条件并不是本质的。

## 习题

## 1. 称形如

$$
F (z) = \frac {1}{2 \pi i} \int_ {\gamma} \frac {f (\zeta) d \zeta}{\zeta - z},
$$

其中 \(\gamma\) 是光滑 (或可求长) 的曲线, \(f\) 是在 \(\gamma\) 上连续 (或可积) 的函数, 为柯西型积分. 证明 \(F\) 为在 \(\overline{\mathbb{C}} \setminus \gamma\) 上的全纯函数, 并在无穷远点等于零.

2. 设 \(\gamma\) 为光滑的闭若尔当曲线，\(D\) 为那样的区域使 \(\partial D = \gamma\) 及 \(f \in C^{1}(\gamma)\)。证明，当穿越 \(\gamma\) 时柯西型积分所产生的跳跃等于 \(f\) 在穿越点的值。更准确地说，如果 \(\zeta_{0} \in \gamma\)，且 \(z \to \zeta_{0}\) 分别保持在 \(D\) 的内部或外部，则 \(F(z)\) 具有极限值 \(F^{+}(\zeta_{0})\) 和 \(F^{-}(\zeta_{0})\)，并有

$$
F ^ {+} (\zeta_ {0}) - F ^ {-} (\zeta_ {0}) = f (\zeta_ {0})
$$

(索霍茨基公式)[提示：将 \(F(z)\) 表示为

$$
F (z) = \frac {1}{2 \pi i} \int_ {\gamma} \frac {f (\zeta) - f (\zeta_ {0})}{\zeta - z} d \zeta + \frac {f (\zeta_ {0})}{2 \pi i} \int_ {\gamma} \frac {d \zeta}{\zeta - z}. ]
$$

①该引理出现在1894年的法国数学家若尔当(C.Jordan,1838—1922)的分析教科书中。
