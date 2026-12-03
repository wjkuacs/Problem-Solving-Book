9. 设给出了任意收敛的无穷远点的点序列 \(a_{n} \in \mathbb{C}\)，证明，对于任意数的序列 \(b_{n} \in \mathbb{C}\)，可以找到整数 \(f\)，使得对于所有 \(n = 1, 2, \cdots\) 有 \(f(a_{n}) = b_{n}\).

10. 设 \(D\) 为 \(\mathbb{C}\) 中区域，且它的点序列 \(a_{n}\) 在 \(D\) 内部没有极限点。证明对于任意复数序列 \(b_{n}\) 以及整数 \(k_{n} > 0\) 可以找到在 \(D\) 全纯的函数 \(f\)，使得对于每个 \(n\) 函数 \(f(z) - b_{n}\) 在点 \(a_{n}\) 具有 \(k_{n}\) 阶零点。

11. 设函数 \(f\) 在右半平面全纯且有界，证明，如果当 \(x \to \infty\) 时它沿实轴趋向于零，则当 \(z \to \infty, |\arg z| < \pi/2 - \delta, \delta > 0\) 为任意时有 \(f(z) \to 0\)（林德勒夫定理）.

12. 证明，如果函数 \(f\) 有 \(f(\text{平面} 0\)，则 1 有界，并且 \(n = a = 1, f = 0\)，有 \(f(n) = 0\)，则 \(f \equiv 0\)。

13.

## (a) 证明

$$
\int_ {0} ^ {n} \left(1 - \frac {t}{n}\right) ^ {n} t ^ {z - 1} d t = \frac {n !}{z (z - 1) \cdots (z + n)}.
$$

[提示：做变量替换 \(t = n\pi\) 并进行分部积分.]

(b) 证明, 当 \(0 \leqslant t \leqslant n\) 时有 \(0 \leqslant e^{-t} - \left(1 - \frac{t}{n}\right)^n \leqslant \frac{t^2}{2n}\), 并由此推出, (a) 中的积分当 \(n \to \infty\) 时在半平面 \(\{\operatorname{Re} z > 0\}\) 收敛于 \(\Gamma\) 函数 \(\Gamma(z)\).

## (c) 证明

$$
\frac {1}{\Gamma (z)} = z e ^ {\gamma z} \prod_ {n = 1} ^ {\infty} \left(1 + \frac {z}{n}\right) e ^ {- z / n},
$$

其中 \(\gamma = \lim_{n \to \infty} \left(1 + \frac{1}{2} + \cdots + \frac{1}{n} - \ln n\right)\) 为欧拉常数（由此得到 \(\frac{1}{\Gamma(z)}\) 为整函数，这便是它的魏尔斯特拉斯展式）.

(d) 证明恒等式 \(\Gamma(z)\Gamma(1-z)=\pi/\sin\pi z\).

14.

(a) 证明由 53 小节的公式 (7) 定义的贝塞尔函数 \(J_{n}(\lambda)\)，对任意整数 \(n\) 是整函数.

(b) 验证, 当 n=0 时这个函数满足 51 小节的方程 (8).

15. 设函数 \(g\) 包含了 \(x\) 轴的一个区域中全纯且有界，且 \(g(z) = \sum_{n=0}^{\infty} c_n z^n\) 为它在原点邻域中的泰勒展式。证明，在正 \(\lambda\) 半轴上成立渐近展开

$$
\int_ {- \infty} ^ {\infty} g (t) e ^ {- \lambda t ^ {2} / 2} \sim \sqrt {\frac {2 \pi}{\lambda}} \sum_ {n = 0} ^ {\infty} \frac {1 \cdot 3 \cdots (2 n - 1) c _ {2 n}}{\lambda^ {n}}.
$$

## 16. 求在 \(\lambda\) 为大的正值时的积分

$$
f (\lambda) = \int_ {0} ^ {\pi} e ^ {i \lambda \cos t} \cos^ {2} t d t
$$

的渐近公式.
