由于 (8)，这个引理给出了 \(\overline{\lim}_{k\to\infty}\iint_{\{|\zeta-z_0|<r\}} u_k(\zeta)d\sigma \leqslant A\pi r^2\)；因此对任意 \(\varepsilon > 0\) 可以找到 \(k_0\) 使得对所有 \(k \geqslant k_0\) 有

$$
\iint_ {\{| \zeta - z _ {0} | <  r \}} u _ {k} (\zeta) d \sigma \leqslant \left(A + \frac {\varepsilon}{2}\right) \pi r ^ {2}. \tag{11}
$$

现在设 \(z\) 为圆盘 \(\{|z - z_0| < \delta\}\) 中任一点，其中 \(\delta < r\)。因为圆盘 \(\{|\zeta - z| < r + \delta\} \in D\)，故根据次调和函数的性质有

$$
\pi (r + \delta) ^ {2} u _ {k} (z) \leqslant \iint_ {\{| \zeta - z _ {0} | <  r + \delta \}} u _ {k} (\zeta) d \sigma ,
$$

而因为这个圆盘包含了 \(\{y = -20 < x\}\)，并且有 \(y_{k} \leqslant 0\)，由（11）则得到

$$
\pi (r + \delta) ^ {2} u _ {k} (z) \leqslant \iint_ {\{| \zeta - z _ {0} | \leqslant r \}} u _ {k} (\zeta) d \sigma \leqslant \pi r ^ {2} \left(A + \frac {\varepsilon}{2}\right).
$$

选取 \(\delta\) (在固定的 \(A, r\) 和 \(\varepsilon\) 下) 充分小, 我们得到, 对于所有的 \(z \in \{|z - z_0| < \delta\}\) 及所有的 \(k \geqslant k_0\) 有 \(u_k(z) \leqslant A + \varepsilon\). 应用海涅-博雷尔 (Heine-Borel) 引理便得到定理的断言. \(\square\)

最后，我们注意到，与次调和性平行的也可以考虑上调和函数：这是上凸函数的二维类比。这是个在区域 \(D\) 中下半连续的函数 \(u^{\textcircled{1}}: D \to (-\infty, \infty]\)，使得对于任意的圆盘 \(U \Subset D\) 和任意在 \(U\) 调和并在 \(\overline{U}\) 连续的函数 \(h\)，在 \(\partial U\) 上的不等式 \(u \geqslant h\) 蕴含了在 \(U\) 上成立同样的不等式。对这种函数的研究化成了对于次调和函数的研究，这是因为函数 \(u\) 为上调和的充分必要条件是函数 \(-u\) 为次调和。

如果将两个(实)变量的调和函数换成 \(n\) 个变量的这样的函数, 则就可以考虑在空间 \(\mathbb{R}^n\) 中的区域上的上调和与次调和函数.

## 习题

1. 举出函数 \(\varphi\) 为例，使其在圆盘 \(U = \{x^2 + y^2 < x\}\) 调和，在 \(\overline{U} \setminus \{0\}\) 连续，而在 \(\partial U \setminus \{0\}\) 处处等于零但不恒等于零。（这个例子表明只要有一个边界点背离了条件就会导致了狄利克雷问题阶的非唯一性。）

(答案: \(\varphi = 1 - \mathrm{Re}1 / z.\))

2. 如果 \(\gamma\) 为光滑曲线，而函数 \(\mu\) 在 \(\gamma\) 上连续，则称实函数

$$
\varphi (z) = \int_ {\gamma} \mu (\zeta) \ln | \zeta - z | d \zeta
$$

为具密度 \(\mu\) 的对数位势. 证明, (a) \(\varphi\) 在 \(\gamma\) 外为调和; (b) 如果 \(\gamma\) 为圆 \(\{|z| = r\}\), 且 \(\mu \equiv 1\), 则 \(\varphi\) 在圆盘 \(\{|z| < r\}\) 中为常数.

3. 设 \(\varphi\) 在上半平面 \(\{\operatorname{Im} z > r\}\) 调和，并在 \(x\) 轴上处处等于零。证明 \(\varphi = \alpha y\)，其中 \(\alpha\) 为非负常数（参照第四章的习题 12）。

4. 设函数 \(u\) 在区域 \(D\) 调和，而 \(D\) 相对于实轴 \(\mathbb{R}\) 对称。证明如果在 \(D \cap \mathbb{R}\) 上 \(u = 0\)，则 \(u(z) \equiv -u(\bar{z})\)。
