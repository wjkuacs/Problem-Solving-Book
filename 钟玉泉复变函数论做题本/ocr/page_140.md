14. 设 \(D\) 是周线 \(C\) 的内部，函数 \(f(z)\) 在区域 \(D\) 内解析，在闭域 \(\overline{D} = D + C\) 上连续，其模 \(|f(z)|\) 在 \(C\) 上为常数。试证若 \(f(z)\) 不恒等于一个常数，则 \(f(z)\) 在 \(D\) 内至少有一个零点。

15. 设 \(D\) 是复平面上的一区域(不一定有界)，并且 \(f(z)\) 在 \(D\) 内解析. 设 \(\exists M > 0, \forall a \in \partial_{\infty} D\), \(\lim_{z \to a} |f(z)| \leqslant M (z \in D)\), 试证 \(\forall z \in D, |f(z)| \leqslant M\). 其中当 \(D\) 是有界区域时, \(\partial_{\infty} D = \partial D\); 当 \(D\) 是无界区域时, \(\partial_{\infty} D = \partial D \cup \{\infty\}\).

## （二）

1. 试分析复函数项级数 \(\sum_{n=1}^{\infty} \frac{1}{n^z}\) 的收敛性.

2. 试证在单位圆 \(|z| < 1\) 内，级数

$$
z + (z ^ {2} - z) + \dots + (z ^ {n} - z ^ {n - 1}) + \dots
$$

收敛于函数 \(f(z) \equiv 0\)，但它并非一致收敛的.

## 3. 试证

(1) 如果 \(\sum_{n=1}^{\infty} \overline{v_n} = \delta\) 绝对收敛，则

$$
| \delta | \leqslant | v _ {1} | + | v _ {2} | + \dots + | v _ {n} | + \dots ;
$$

(2) 对任一复数 z，

$$
\left| \mathrm{e} ^ {z} - 1 \right| \leqslant \mathrm{e} ^ {| z |} - 1 \leqslant | z | \mathrm{e} ^ {| z |};
$$

(3) 当 \(0 < |z| < 1\) 时，

$$
\frac {1}{4} | z | <  | e ^ {z} - 1 | <  \frac {7}{4} | z |.
$$

4. 设 \(f(z) = \sum_{n=0}^{\infty} a_n z^n (a_0 \neq 0)\) 的收敛半径 \(R > 0\)，且

$$
M = \max _ {| z | \leqslant \rho} | f (z) | \quad (\rho <  R).
$$

试证在圆

$$
| z | <  \frac {| a _ {0} |}{| a _ {0} | + M} \rho
$$

内 \(f(z)\) 无零点.

提示 由柯西不等式 \(|a_n| \leqslant \frac{M}{\rho^n}\)，在圆 \(|z| < \rho\) 内可证 \(|f(z) - a_0| \leqslant M \frac{|z|}{\rho - |z|}\)，从而在题设的圆内可证 \(|f(z)| > 0\)。

5. 设在 \(|z| < R\) 内解析的函数 \(f(z)\) 有泰勒展式

$$
f (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {n} z ^ {n} + \dots ,
$$

试证当 \(0 \leqslant r < R\) 时，

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {2} d \theta = \sum_ {n = 0} ^ {\infty} | a _ {n} | ^ {2} r ^ {2 n}.
$$

提示 \( |f(z)|^2 = f(z) \cdot \overline{f(z)} \).

6. 设 \(f(z)\) 是一个整函数，且假定存在着一个非负整数 \(n\)，以及两个正数 \(R\) 与 \(M\)，使当 \(|z| \geqslant R\) 时，\(|f(z)| \leqslant M |z|^n\)。试证 \(f(z)\) 是一个至多 \(n\) 次的多项式常数。

提示 估计 \(f(z)\) 的积分形式的泰勒系数.

注 当 \(n = 0\) 时，这就是通常的刘维尔定理，故本题是刘维尔定理的推广。

## 7. 试证黎曼函数