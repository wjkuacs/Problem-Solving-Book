且仅有 \(2n\) 个互异的根，且没有虚根.

## （二）

1. 计算积分：

(1) 

$$
\int_ {C: | z | = 2} \frac {z}{\frac {1}{2} - \sin^ {2} z} \mathrm{d} z
$$

(2) \(\int_{C:|z|=2}\frac{z}{z^4 - 1} \mathrm{d}z\);

(3) 

$$
\int_ {C _ {2} [ z ] = 2} \frac {\mathrm{d} z}{(z + \mathrm{i}) ^ {1 0} (z - 1) (z - 3)};
$$

(4) 

$$
\int_ {0} ^ {\frac {\pi}{2}} \frac {\mathrm{d} x}{a + \sin^ {2} x} (a > 0)
$$

(5) \(\int_{0}^{+\infty}\frac{x\sin ax}{x^2 + b^2}\mathrm{d}x\quad (a > 0,b > 0)\).

2. 设 \(C\) 是 \(z\) 平面上一条不经过点 \(z = 0\) 和 \(z = 1\) 的正向简单闭曲线，试就 \(C\) 的各种情况计算积分 \(\int_{C} \frac{\cos z}{z^3 (z - 1)} \mathrm{d}z\).

3. 设 \(a, b, c\) 都是正常数，求

$$
I = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {a \cos b x} \sin (a \sin b x) \frac {x \mathrm{d} x}{x ^ {2} + c ^ {2}}
$$

的值.

4. 用多种方法求 \( f(z) = \frac{5z - 2}{z(z - 1)} \) 的留数.

5. 试证含点 \(\infty\) 的区域的留数定理（在例 6.20 中列出并引用过）.

6. 证明若 \(F(z) = \mathrm{e}^{\mathrm{i}mz}f(z), m > 0\)，且满足：

(1) 在上半平面仅有有限个奇点 \(a_{k}(k=1,2,\cdots,n)\);

(2) 除一阶极点 \(x_{k}(k=1,2,\cdots,m)\) 外，在实轴上解析；

(3) 当 \(\operatorname{Im} z \geqslant 0, z \to \infty\) 时，有 \(f(z) \to 0\)，则

$$
\int_ {- \infty} ^ {+ \infty} F (x) \mathrm{d} x = 2 \pi \left[ \sum_ {k = 1} ^ {n} \operatorname{Res} _ {z = a _ {k}} F (z) + \frac {1}{2} \sum_ {k = 1} ^ {n} \operatorname{Res} _ {z = x _ {k}} F (z) \right].
$$

这里，积分（对所有 \(x_{k}\) 及 \(\infty\)）取主值，即

$$
\int_ {- \infty} ^ {+ \infty} F (x) \mathrm{d} x = \lim _ {R \rightarrow + \infty} \left\{\lim _ {r \rightarrow 0} \left[ \int_ {- R} ^ {x _ {1} - r} F (x) \mathrm{d} x + \int_ {x _ {1} - r} ^ {x _ {2} - r} F (x) \mathrm{d} x + \dots + \int_ {x _ {m} - r} ^ {R} F (x) \mathrm{d} x \right] \right\},
$$

7. 设函数 \(f(z)\) 在 \(|z| \leqslant r\) 上解析，在 \(|z| = r\) 上 \(f(z) \neq 0\)。试证在 \(|z| = r\) 上，

$$
\operatorname{Re} \left[ z \frac {f ^ {\prime} (z)}{f (z)} \right]
$$

的最大值至少等于 \(f(z)\) 在 \(|z| < r\) 内的零点个数.

## 提示 应用定理 6.9.

8. 设 C 是一条周线，且设

(1) \(f(z)\) 符合定理 6.1 的条件 \((a, b \neq 1, 2, \cdots, p)\) 为零点，在 \(C\) 内应为不同的零点，其阶相应为 \(n_k, b_j, j = 1, 2, \cdots, q\) 的函数，\(a, b\) 在 \(C\) 内部的不同的极点，其阶应为 \(m_j\)。

(2) \( \varphi(z) \) 在闭域 \( \overline{I(C)} \) 上解析.

试证

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \sum_ {k = 1} ^ {p} n _ {k} \varphi (a _ {k}) - \sum_ {j = 1} ^ {q} m _ {j} \varphi (b _ {j}).
$$

(这是定理 6.9 的推广, \(\varphi(z)=1\) 时就是定理 6.9).

9. 设 \(C\) 是一条周线，且设