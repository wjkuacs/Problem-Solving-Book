(2) \(|f(z)| \leqslant M (z \in \overline{D})\). 则除 \(f(z)\) 为常数的情形外，\(|f(z)| < M (z \in D)\).

注（1）在柯西不等式中的 \(M(R)=\max_{|z-a|=R}|f(z)|\)，现在也可以理解为 \(M(R)=\max_{|z-a|\leqslant R}|f(z)|\).

(2) 读者可以应用本书第七章定理7.1的保域定理来作出最大模原理的几何解释.

(3) 最大模原理说明了解析函数在区域边界上的最大模可以限制区域内的最大模.这也是解析函数特有的性质.

例 4.19 试用最大模原理证明例 3.16. 即证：设 \(f(z)\) 在闭圆 \(|z| \leqslant R\) 上解析，如果存在 \(a > 0\)，使当 \(|z| = R\) 时，

$$
\vert f (z) \vert > a;
$$

且

$$
\vert f (0) \vert <  a,
$$

则在圆 \(|z| < R\) 内，\(f(z)\) 至少有一个零点.

证 如果在 \(|z|<R\) 内，\(f(z)\) 无零点，而由题设在 \(|z|=R\) 上 \(|f(z)|>a>0\)，且 \(f(z)\) 在 \(|z|\leqslant R\) 上解析。故

$$
\varphi (z) = \frac {1}{f (z)}
$$

在 \(|z|\leqslant R\) 上解析.此时

$$
| \varphi (0) | = \left| \frac {1}{f (0)} \right| > \frac {1}{a},
$$

且在 \(|z| = R\) 上，

$$
| \varphi (z) | = \left| \frac {1}{f (z)} \right| <  \frac {1}{a},
$$

于是 \(\varphi(z)\) 必非常数，在 \(|z|=R\) 上

$$
| \varphi (z) | <  | \varphi (0) |.
$$

由最大模原理，这就得到矛盾。

## 第四章习题

(一)

1. 判断下列级数的敛散性：

(1) \(\sum_{n=1}^{\infty}\frac{\mathrm{i}^{n}}{n}\); (2) \(\sum_{n=1}^{\infty}\frac{(3+5\mathrm{i})^{n}}{n!}\); (3) \(\sum_{n=1}^{\infty}\left(\frac{1+5\mathrm{i}}{2}\right)^{n}\).

2. 试确定下列幂级数的收敛半径：

(1) \(\sum_{n=0}^{\infty} \frac{z^n}{n}\); (2) \(\sum_{n=0}^{\infty} \frac{n z^n}{2^n}\); (3) \(\sum_{n=1}^{\infty} n^n z^n\).

3. 如果 \(\lim_{n\to \infty}\frac{c_{n + 1}}{c_n}\) 存在 \((\neq +\infty)\)，试证下列三个幂级数有相同的收敛半径：