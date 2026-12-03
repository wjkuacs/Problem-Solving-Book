则

$$
\lim _ {z \to \infty} f (z) = c _ {0} \neq \infty ,
$$

$$
\frac {1}{2 \pi i} \int_ {C -} f (z) d z = - c _ {- 1},
$$

这里 \(c_{0}\) 及 \(c_{-1}\) 是 \(f(z)\) 在无穷远点去心邻域内的洛朗展式的系数.试证之.

提示 设 \(R\) 充分大，使 \(C\) 及其内部全含于圆周 \(\Gamma: |z| = R\) 的内部

(图5.7).其次,证明

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma^ {-}} f (z) \mathrm{d} z = - c _ {- 1}.
$$

再应用复周线的柯西积分定理，就会得证。

注 第9题中的区域 \(D\) 和边界 \(C\) 可代以更一般的形式：设 \(D\) 是扩充 \(z\) 平面上包含点 \(\infty\) 的区域，其边界 \(C\) 由有限条互不包含且互不相交的周线 \(C_{1}, C_{2}, \cdots, C_{m}\) 组成，即

图5.7

$$
C = C _ {1} + C _ {2} + \dots + C _ {m}.
$$

10. 若 \(f(z)\) 在任何一个包含单位圆周 \(z = \mathrm{e}^{\mathrm{i}\theta} (0 \leqslant \theta \leqslant 2\pi)\) 的以 \(z = 0\) 为圆心的圆环域上解析，将 \(f(z) = f(\mathrm{e}^{\mathrm{i}\theta})\) 视为 \(\theta\) 的函数时，证明：\(f(z)\) 的洛朗级数是 \(f(\mathrm{e}^{\mathrm{i}\theta})\) 作为 \(\theta\) 的函数的傅里叶级数.

11. 计算积分

$$
I = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 9 9} \frac {\mathrm{d} z}{(z - 2) (z - 4) (z - 6) \cdots (z - 9 8) (z - 1 0 0)}.
$$

12. 设解析函数 \( f(z) \) 在扩充 \( z \) 平面上只有孤立奇点，则奇点的个数必为有限个。试证之。

13. 求在扩充 \(z\) 平面上只有 \(n\) 个一阶极点的解析函数的一般形式.

14. 设(1) \(C\) 是一条周线，\(f(x)\) 在 \(C\) 的内部是亚纯的，且连续到 \(C\)；

(2) \(f(z)\) 沿 C 不为零.

试证函数 \(f(z)\) 在 \(C\) 的内部至多只有有限个零点和极点.

15. 在施瓦茨引理的假设条件下，如果原点是 \(f(z)\) 的 \(\lambda\) 阶零点，求证

$$
\left| \frac {f ^ {\lambda} (0)}{\lambda !} \right| \leqslant 1.
$$

要想这里的等号成立，必需 \(f(z)=\mathrm{e}^{\mathrm{i}\alpha}z^{\lambda}\) (\(\alpha\) 为实数，\(|z|<1\)).

16. 若 \(f(z)\) 在圆 \(|z|<R\) 内解析，\(f(0)=0\)，\(|f(z)| \leqslant M<+\infty\)，试证

(1) \( |f(z)| \leqslant \frac{M}{R} |z|, |z| < R \), 且有 \( |f'(0)| \leqslant \frac{M}{R} \);

(2) 若在圆内有一点 \(z (0 < |z| < R)\) 使

$$
\mid f (z) \mid = \frac {M}{R} \mid z \mid ,
$$

就有

$$
f (z) = \frac {M}{R} \mathrm{e} ^ {\mathrm{i} \alpha} z \quad (\alpha \text {为实数，} | z | <  R).
$$

注（1）当 \(R = 1, M = 1\) 时，本题就是我们前面证明过的施瓦茨引理，故本题为其更一般的形式。

(2) 本题的结果也有，如果一个简是 \(f(z)\)，我们保留本 \(z = 0\) 假设条件的下，如果 \(z = 0\) 是 \(f(z)\) 的 \(\lambda\) 阶零点，则

$$
\left| f (z) \right| \leqslant \frac {M}{R} | z | ^ {\lambda} \left(| z | <  R\right), \text {且有} \left| \frac {f ^ {(\lambda)} (0)}{\lambda !} \right| \leqslant \frac {M}{R}.
$$

如果这些关系中，有一个取等号，这只有

$$
f (z) = \frac {M}{R} \mathrm{e} ^ {\mathrm{i} \alpha} z ^ {\lambda} \quad (\alpha \text {为实数}, | z | <  R).
$$

（当 \(\lambda = 1\) 时，这些就是本题的结果。）