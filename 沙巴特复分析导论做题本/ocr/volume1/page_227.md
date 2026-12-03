积分 (1) 的渐近展开的主要项由公式

$$
\int_ {\gamma} \varphi (z) e ^ {i \lambda f (z)} d z \approx \varphi (z _ {0}) e ^ {i \theta} \cdot e ^ {\lambda f (z _ {0})} \sqrt {\frac {2 \pi}{\lambda | f ^ {\prime \prime} (z _ {0}) |}} \tag{6}
$$

给出，其中 \(e^{i\theta}\) 是具鞍点的最速降方向.

## 例. \(n\) 阶的贝塞尔函数由积分

$$
J _ {z} (\lambda) = \frac {1}{2 \pi i} \int_ {| z | = 1} e ^ {\frac {\lambda}{2} (z - \frac {1}{z})} \frac {d z}{z ^ {n + 1}} \tag{7}
$$

定义. 在这里, \(f(z) = \frac{1}{2}\left(z - \frac{1}{z}\right)\) 而临界点为 \(\pm i\); Re \(f\) 的水平线在这些点相同 (等于 0), 因此应该两者都算. 线 Re \(f = 0\) 的临界水平线由圆 \(\{|z| = 1\}\) 和虚轴构成, 而最速降方向在点 \(z = i\) 为 \(\theta = -\frac{\pi}{4}\), 在点 \(-i\) 为 \(\theta = \frac{\pi}{4}\) (图 86). 根据公式 (6) 我们得到

图86

$$
\begin{array}{l} J _ {n} (\lambda) \approx \frac {1}{2 \pi i} \left(\frac {e ^ {- \frac {i \pi}{4}}}{e ^ {\frac {n \pi i}{2}}} e ^ {\lambda i} \sqrt {\frac {2 \pi}{\lambda}} - \frac {e ^ {\frac {i \pi}{4}}}{e ^ {- \frac {n \pi i}{2}}} e ^ {- \lambda i} \sqrt {\frac {2 \pi}{\lambda}}\right) \\ = \sqrt {\frac {2}{\pi \lambda}} \cos \left(\lambda - n \frac {\pi}{2} - \frac {\pi}{4}\right) \end{array} \tag{8}
$$

(在 \(n = 0\) 时可与第51小节的公式(11)相比较).

## 习题

1. (阿达马的三圆盘定理). 证明, 如果 \(f\) 在 \(\{r_1 \leqslant |z| \leqslant r_2\}\) 全纯, 且 \(M_f(r) = \max_{|z|=r} |f(z)|\), 则 \(\ln M_f(r)\) 是 \(\rho = \ln r\) 的凸函数, 即对于任意 \(r \in (r_1, r_2)\) 成立

$$
\ln M _ {f} (r) \leqslant \frac {\rho - \rho_ {1}}{\rho_ {2} - \rho_ {1}} \ln M _ {f} (r _ {2}) + \frac {\rho_ {2} - \rho}{\rho_ {2} - \rho_ {1}} \ln M _ {f} (r _ {1}),
$$

其中 \(\rho_{i}=\ln r_{i}, i=1,2\). [提示：选取 \(\alpha\) 使得 \(r_{1}^{\alpha}M_{f}(r_{1})=r_{2}^{\alpha}M_{f}(r_{2})\)，并对具单值模的多值函数 \(z^{\alpha}f(z)\) 应用最大模原理.]

2. 设 \(f\) 为整函数，\(\alpha \in (0,1)\) 固定的数。证明，\(\lim_{r \to \infty} \frac{M_f(\alpha r)}{M_f(r)}\) 当 \(f\) 为超越函数时等于 0，而当 \(f\) 为 \(n\) 次多项式时等于 \(\alpha^n\)。

3. 设 \(\tau\) 和 \(\tau'\) 为不同时在通过点 \(z = 0\) 的一条直线上的两个点。证明级数 \(\frac{1}{z^2} + \sum_{t \in T \setminus \{0\}} \left\{ \frac{1}{(z - t)^2} - \frac{1}{t^2} \right\}\) 在第 45 小节的意义下在整个平面上收敛于亚纯函数，其中 \(T = \{t = m\tau + n\tau': m, n\) 为整数\}（它是椭圆函数，称为魏尔斯特拉斯 \(\gamma\)-函数）。

4. 证明无穷乘积 \(\prod_{n=1}^{\infty}(1+z^{2n})\) 在 \(|z|<1\) 时收敛于 \((1-z)^{-1}\).

5. 找出在圆盘 \(\{|z|<1\}\) 全纯并以点 \(1-\frac{1}{n}, n=1,2,\cdots\) 且只以它们为零点的全纯函数.

6. 设 \(\lambda \neq 0\) 为复数，且 \(p(z) \neq 0\) 为多项式。证明整函数 \(e^{\lambda z} - p(z)\) 有无穷多个零点。[提示：设若相反，\(e^{\lambda z} - p(z) \equiv e^{az + b}Q(z)\)，其中 \(Q\) 为多项式；那么当 \(a = \lambda\) 此恒等式不可能成立。]

7. 证明方程 \(\sin z = z\) 具有无穷多个根.

## 8. 利用 48 小节的阿达马定理解第四章的习题 21.
