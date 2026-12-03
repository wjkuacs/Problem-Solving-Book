<!-- CROP: ex_3_01 -->
$$
z = z (t) - x (t) + 1 y (t) \quad (\alpha \leqslant t \leqslant \beta),
$$

这就表示 \(z'(t)\) 在 \([\alpha, \beta]\) 上连续且有不为零的导数 \(z'(t) = x'(t) + \mathrm{i}y'(t)\). 又设 \(f(z)\) 沿 \(C\) 连续. 令

$$
\begin{array}{r l} f [ z (t) ] & = u [ x (t), y (t) ] + \mathrm{i} v [ x (t), y (t) ] \\ & = u (t) + \mathrm{i} v (t), \end{array}
$$

由公式(3.1)我们有

$$
\begin{array}{l} \int_ {C} f (z) \mathrm {d} z = \int_ {C} u \mathrm {d} x - v \mathrm {d} y + \mathrm {i} \int_ {C} u \mathrm {d} y + v \mathrm {d} x \\ = \int_ {a} ^ {p} [ u (t) x ^ {\prime} (t) - v (t) y ^ {\prime} (t) ] \mathrm {d} t + \mathrm {i} \int_ {a} ^ {p} [ u (t) y ^ {\prime} (t) + v (t) x ^ {\prime} (t) ] \mathrm {d} t, \\ \end{array}
$$

即

$$
\int f (z) \mathrm{d} z = \int^ {\beta} f [ z (t) ] z ^ {\prime} (t) \mathrm{d} t, \tag{3.2}
$$

<!-- CROP: ex_3_02a -->
$$
\int C \quad \int a
$$

或

$$
\int_ {C} f (z) \mathrm{d} z = \int_ {a} ^ {\beta} \operatorname{Re} \left\{f [ z (t) ] z ^ {\prime} (t) \right\} \mathrm{d} t + \mathrm{i} \int_ {a} ^ {\beta} \operatorname{Im} \left\{f [ z (t) ] z ^ {\prime} (t) \right\} \mathrm{d} t. \tag{3.3}
$$

用公式(3.2)或(3.3)计算复变函数的积分，是从积分路径 \(C\) 的参数方程着手的，称为参数方程法.(3.2)或(3.3)称为复积分的变量代换公式.

例3.2(一个重要的常用的积分)试证

<!-- CROP: ex_3_02b -->
## 第三章 复变函数的积分

$$
\int_ {C} \frac {\mathrm{d} z}{(z - a) ^ {n}} = \left\{ \begin{array}{l l} 2 \pi \mathrm{i} & (n = 1), \\ 0 & (n \neq 1, \text {且为整} \end{array} \right.
$$

这里 \(C\) 表示以 \(a\) 为圆心，\(\rho\) 为半径的圆周。（注意：积分值与 \(a, \rho\) 均无关，\(a\) 可为 0.）

证 \(C\) 的参数方程为 \(z - a = \rho \mathrm{e}^{\mathrm{i}\theta}, 0 \leqslant \theta \leqslant 2\pi\). 故

$$
\int_ {C} \frac {\mathrm{d} z}{z - a} \stackrel {(3. 2)} {=} \int_ {0} ^ {2 \pi} \frac {\mathrm{i} \rho \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta}{\rho \mathrm{e} ^ {\mathrm{i} \theta}} = \mathrm{i} \int_ {0} ^ {2 \pi} \mathrm{d} \theta = 2 \pi \mathrm{i};
$$

<!-- CROP: ex_3_03 -->
$$
\left| \int_ {C} f (z) \mathrm{d} z \right| \leqslant M L.
$$

证一由不等式

$$
\left| \sum_ {k = 1} ^ {n} f (\zeta_ {k}) \Delta z _ {k} \right| \leqslant M \sum_ {k = 1} ^ {n} | \Delta z _ {k} | \leqslant M L,
$$

取极限即得证.

例 3.3 试证  \( \left|\int_{C}\frac{dz}{z^{2}}\right| \leqslant 2 \) . 积分路径 C 是连接 i 和  \( 2+i \)  的直线段.

<!-- CROP: ex_3_04 -->
证 C 的参数性为

即

$$
\begin{array}{l} z = (1 - t) \mathrm{i} + t (2 + \mathrm{i}) \quad (0 \leqslant t \leqslant 1), \\ z = 2 t + \mathrm{i} \quad (0 \leqslant t \leqslant 1), \end{array}
$$

沿 \(C, \frac{1}{z^2}\) 连续，且

$$
\left| \frac {1}{z ^ {2}} \right| = \frac {1}{| z | ^ {2}} = \frac {1}{4 t ^ {2} + 1} \leqslant 1.
$$

而 \(C\) 之长为 2. 故由定理 3.2，\(\left|\int_{C} \frac{\mathrm{d}z}{z^2}\right| \leqslant 2.\)

例3.4 试证

$$
\int d z < 2 \pi r (\lambda > 0, | z | < 1)
$$

<!-- CROP: ex_3_05 -->
证 若 \(a=0\)，则 \(\int_{|z|=r} \frac{1}{z^2}=0\)（例 3.2），不等式成立；若 \(a \neq 0\)，则由复积分的基本性质(5)，

$$
\begin{array}{l} \left| \int_ {| z | = r} \frac {\mathrm{d} z}{(z - a) (z + a)} \right| \leqslant \int_ {| z | = r} \frac {- | | \mathrm{d} z |}{| z ^ {2} - a ^ {2} |} \\ <  \int_ {| z | = r} \frac {| \mathrm{d} z |}{| r ^ {2} - | a | ^ {2} |} = \frac {2 \pi r}{| r ^ {2} - | a | ^ {2} |}. \end{array}
$$

注 数学分析中实变函数的积分中值定理，不能直接推广到复积分上来。因由

$$
\int_ {0} ^ {2 \pi} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \cos \theta \mathrm{d} \theta + \mathrm{i} \int_ {0} ^ {2 \pi} \sin \theta \mathrm{d} \theta = 0,
$$

而 \(e^{i\theta}(2\pi-0)\neq0\)，即可看出.

例3.5 计算积分

<!-- CROP: ex_3_06 -->
$$
\int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta = \Phi (z) - \Phi (z _ {0}) \quad (z, z _ {0} \in D). \tag{3.12}
$$

例 3.6 在单连通区域 \(D: -\pi < \arg z < \pi\) 内，函数 \(\ln z\) 是 \(f(z) = \frac{1}{z}\) 的一个原函数，而 \(f(z) = \frac{1}{z}\) 在 \(D\) 内解析，故由定理3.8 有

$$
\int_ {1} ^ {z} \frac {\mathrm{d} \zeta}{\zeta} = \ln z - \ln 1 = \ln z (z \in D).
$$

<!-- CROP: ex_3_07 -->
数，而 \(f(z) = \frac{1}{z}\) 在 \(D\) 内解析，故由定理3.8有

$$
\int_ {1} ^ {z} \frac {\mathrm{d} \zeta}{\zeta} = \ln z - \ln 1 = \ln z (z \in D).
$$

例3.7 求 \(\int_{0}^{\pi} z\cos z^{2}\mathrm{d}z\) 的值.

解 \(\int_{0}^{\pi i}z\cos z^{2}\mathrm{d}z = \frac{1}{2}\int_{0}^{\pi i}\cos z^{2}\mathrm{d}z^{2} = \frac{1}{2}\sin z^{2}\bigg|_{0}^{\pi i} = \frac{1}{2}\sin (-\pi^{2})\)

<!-- CROP: ex_3_08 -->
$$
\int_ {0} ^ {\infty} z \cos z ^ {2} d z = \frac {1}{2} \int_ {0} ^ {\infty} \cos z ^ {2} d z = \frac {1}{2} \sin z ^ {2} \Big | _ {0} = \frac {1}{2} \sin (- \pi) = - \frac {1}{2} \sin \pi^ {2} (\text {使用了分析学中的“凑微分法”}).
$$

例 3.8 求  \( \int_{0}^{1} z \cos z \, dz \)  的值.

解

$$
\begin{array}{r l} \int_ {0} ^ {i} z \cos z d z & = \int_ {0} ^ {i} z d (\sin z) = z \sin z \left| _ {0} ^ {i} - \int_ {0} ^ {i} \sin z d z = (z \sin z + \cos z) \right| _ {0} ^ {i} \\ & = i \sin i + \cos i - 1 = i \frac {e ^ {- 1} - e}{2} + \frac {e ^ {- 1} + e}{2} - 1 \end{array}
$$

<!-- CROP: ex_3_09 -->
$$
\begin{array}{l} = \mathrm{i} \sin \mathrm{i} + \cos \mathrm{i} - 1 = \mathrm{i} \frac {\mathrm{e} ^ {- 1} - \mathrm{e}}{2 \mathrm{i}} + \frac {\mathrm{e} ^ {- 1} + \mathrm{e}}{2} - 1 \\ = \mathrm{e} ^ {- 1} - 1 \quad (\text {使用了微积分中的“分部积分法”}). \end{array}
$$

例 3.9 试沿区域 \(\operatorname{Im} z \geqslant 0, \operatorname{Re} z \geqslant 0\) 内的圆弧 \(|z| = 1\)，求

$$
\int_ {1} ^ {i} \frac {\ln (z + 1)}{z + 1} \mathrm{d} z
$$

的值.

解 函数 \(\frac{\ln(z+1)}{z+1}\) 在所设区域内解析，它的一个原函数为 \(\frac{\ln^{2}(z+1)}{2}\)，

<!-- CROP: ex_3_10 -->
理3.3知 \(\int_{C_n}f(z)\mathrm{d}z = 0.\) 我们希望取极限而得出所要的结论.这种想法提供了证明本定理的一个线索，但严格的证明①②都比较麻烦，故这里从略不证.

例3.10 计算下列积分：

(1) \(\int_{|z|=r}\ln (1+z)\mathrm{d}z\quad (0<r<1)\).

(2) \(\int_{C} \frac{1}{z^2} dz\)，其中 \(C\) 为右半圆周：\(|z| = 3\)，\(\operatorname{Re} z \geqslant 0\)，起点为 \(-3i\)，终点为 \(3i\).

(3) \(\int_{|z - 1| = 1}\sqrt{z} \, dz\)，其中\(\sqrt{z}\)取\(\sqrt{1} = -1\)那一支.

解 （1）因为 \(\ln(1+z)\) 的支点为 \(-1, \infty\)，所以它在闭圆 \(|z| \leqslant r (0 < r < 1)\) 上单值解析。于是由柯西积分定理 3.9，

$$
\int_ {| z | = r} \ln (1 + z) d z = 0.
$$

<!-- CROP: ex_3_11 -->
## 第二单 交叉回数的权力

次，在相加的过程中互相抵消。于是，由复积分的基本性质(3)就得到

$$
\int_ {C} f (z) \mathrm{d} z = 0.
$$

从而有(3.13)和(3.14).

例 3.11 设 \(a\) 为周线 \(C\) 内部一点，则

$$
\int_ {C} \frac {\mathrm{d} z}{(z - a) ^ {n}} = \left\{ \begin{array}{l l} 2 \pi \mathrm{i} & (n = 1), \\ 0 & (n \neq 1, \text {且为整数} \end{array} \right.
$$

证 以 \(a\) 为圆心画圆周 \(C'\)，使 \(C'\) 全含于 \(C\) 的内部，则由(3.14)，

$$
c = 1, \quad a = 1
$$

<!-- CROP: ex_3_12 -->
$$
\int_ {C} \frac {d z}{(z - a) ^ {n}} = \left\{ \begin{array}{l l} n (n - 1), \\ 0 & (n \neq 1, \text {且为整数}). \end{array} \right.
$$

证 以 \(a\) 为圆心画圆周 \(C'\)，使 \(C'\) 全含于 \(C\) 的内部，则由(3.14)，

$$
\int_ {C} \frac {\mathrm{d} z}{(z - a) ^ {n}} = \int_ {C ^ {\prime}} \frac {\mathrm{d} z}{(z - a) ^ {n}},
$$

再由例3.2即得要证明的结论.

注 例 3.11 是例 3.2 更普遍的形式.

例 3.12 计算积分 \(\int_{\Gamma} \frac{2z - 1}{z^2 - z} \, dz\)，\(\Gamma\) 为包含圆周 \(|z| = 1\) 在内的任何正向简单闭曲线.

<!-- CROP: ex_3_13 -->
\(z=0, C_{2}\) 只包含奇点 \(z=1\). 根据定理 3.10，

$$
\begin{array}{r l} \int_ {T} \frac {2 z - 1}{z ^ {2} - z} \mathrm{d} z & = \int_ {C _ {1}} \frac {2 z - 1}{z ^ {2} - z} \mathrm{d} z + \int_ {C _ {2}} \frac {z - 1}{z ^ {2} - z} \mathrm{d} z \\ & = \int_ {C _ {1}} \frac {1}{z} \mathrm{d} z + \int_ {C _ {1}} \frac {1}{z} \mathrm{d} z + \int_ {C _ {2}} \frac {1}{z - 1} \mathrm{d} z + \int_ {C _ {2}} \frac {1}{z} \mathrm{d} z \\ & = 0 + 2 \pi \mathrm{i} + 2 \pi \mathrm{i} + 0 = 4 \pi \mathrm{i}. \end{array}
$$

例 3.13(多连通区域内的不定积分或变上限积分) 试证

$$
\int_ {1} ^ {z} \frac {\mathrm{d} \zeta}{\zeta} = \operatorname{Ln} z (z \in G: z \neq 0, \infty),
$$

其中积分路径是不过原点，且连接点 \(z_{0}=1\) 和点 \(z\) 的任意逐段光滑曲线.

<!-- CROP: ex_3_14 -->
由定理 3.2 知(3.18)不超过 \(\frac{1}{2\pi\rho} \cdot 2\pi\rho = \varepsilon\)，于是证明了(3.17).定理得证.

定义3.4 在定理3.11的条件下，

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\zeta)}{\zeta - z} \mathrm{d} \zeta (z \notin C)
$$

称为柯西积分.

思考题 在定理3.11的条件下，如果 \(z \notin \overline{D}\)，则柯西积分 \(\frac{1}{2\pi i} \int_{C} \frac{f(\zeta)}{\zeta - z} \mathrm{d}\zeta\) 之值如何？柯西积分公式(3.16)可以改写成

$$
\int_ {C} \frac {f (\zeta)}{\zeta - z} \mathrm{d} \zeta = 2 \pi \mathrm{i} f (z) ^ {- 1} (z \in D). \tag{(3.16)'}
$$

借此公式可以计算某些周线积分(指路径是周线的积分).

<!-- CROP: ex_3_15 -->
$$
\int_ {C} \zeta - z ^ {- 3}
$$

借此公式可以计算某些周线积分(指路径是周线的积分).

例 3.14 设 C 为圆周  \( |\zeta|=2 \) ，则按  \( (3.16)^{\prime} \) ，

$$
\int_ {C} \frac {\zeta}{(9 - \zeta^ {2}) (\zeta + \mathrm{i})} \mathrm{d} \zeta = \int_ {C} \frac {\frac {\zeta}{9 - \zeta^ {2}}}{\zeta - (- \mathrm{i})} \mathrm{d} \zeta = 2 \pi \mathrm{i} \cdot \left. \frac {\zeta}{9 - \zeta^ {2}} \right| _ {\zeta = - \mathrm{i}} = \frac {\pi}{5}.
$$

注意到 \(f(\zeta)=\frac{\zeta}{9-\zeta^{2}}\) 在闭圆 \(|\zeta| \leqslant 2\) 上解析，定理 3.11 的条件满足，故公式 (3.16) 可以应用，因而上面的计算是正确的.

1

<!-- CROP: ex_3_16 -->
$$
F (\zeta) = \frac {f (\zeta)}{\zeta - z}
$$

在 \(C\) 内部的惟一奇点，如果给定积分的被积函数 \(F(\zeta)\) 在 \(C\) 内部有两个以上的奇点，就不能直接应用柯西积分公式.

定理 3.11 的特殊情形，有如下的解析函数的平均值定理. 在下一章，我们将应用它来证明解析函数的最大模原理.

定理 3.12 如果函数 \(f(z)\) 在圆 \(\left|\zeta - z_{0}\right| < R\) 内解析，在闭圆 \(\left|\zeta - z_{0}\right| \leqslant R\) 上连续，则

$$
f (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + R e ^ {i \varphi}) d \varphi ,
$$

即 \(f(z)\) 在圆心 \(z_0\) 的值等于它在圆周上的值的算术平均数

<!-- CROP: ex_3_17 -->
$$
\overline {{2 \pi i}} \int_ {C} \overline {{(\zeta - z) ^ {k + 2}}} d \zeta
$$

为极限.方法和证明 \(n = 1\) 的情形类似，不过稍微复杂些，就不重复了.

公式(3.20)可改写成

$$
\int_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {n + 1}} \mathrm{d} \zeta = \frac {2 \pi \mathrm{i}}{n !} f ^ {(n)} (z) \quad (z \in D, n = 1, 2, \dots). \tag{(3.20)'}
$$

注 （1）应用(3.20)'可以计算一些周线积分.

(2) 在(3.20)及(3.20)'中，\(\zeta = z\) 是被积函数 \(F(\zeta)\) 在 \(C\) 内部的惟一奇点，如果 \(F(\zeta)\) 在 \(C\) 内部有两个以上的奇点，就不能直接应用它们.

例3.17 计算积分

<!-- CROP: ex_3_18 -->
例3.17 计算积分

$$
\int_ {C} \frac {\cos z}{(z - \mathrm{i}) ^ {3}} \mathrm{d} z,
$$

其中 C 是绕 i 一周的周线.

解 因为 \(\cos z\) 在 \(z\) 平面上解析，应用公式 \((3.20)^{\prime}\) 于 \(f(z)=\cos z\)，我们得

$$
\int_ {C} \frac {\cos z}{(z - \mathrm{i}) ^ {3}} \mathrm{d} z = \frac {2 \pi \mathrm{i}}{2 !} (\cos z) ^ {\prime \prime} \Bigg | _ {z = \mathrm{i}} = - \pi \mathrm{i} \cos \mathrm{i} = - \pi \frac {\mathrm{e} ^ {- 1} + \mathrm{e}}{2} \mathrm{i}.
$$

例 3.18 计算积分 \(\int_{C} \frac{e^{z}}{(z^{2}+1)^{2}} dz\)，其中 \(C\) 为正向圆周：\(|z|=r>1\).

<!-- CROP: ex_3_19 -->
证 必要性可由柯西积分定理3.3导出.至于充分性，我们可在 \(G\) 内任一点 \(z_0\) 的一个邻域 \(K:|\zeta - z_0| < \rho\) 内来应用定理3.16，只要 \(\rho\) 充分小，就知道 \(f(z)\) 在圆 \(K\) 内解析.特别说来，在 \(z_0\) 解析，因为 \(z_0\) 可在 \(G\) 内任意取，故 \(f(z)\) 在 \(G\) 内解析.

例 3.19 如果函数  \( f(z) \)  为一整函数，且有使

$$
\operatorname{Re} f (z) <  M
$$

的实数 \(M\) 存在，试证 \(f(z)\) 为常数.

证 令 \(F(z)=\mathrm{e}^{f(z)}\)，则 \(F(z)\) 为整函数。又在 \(z\) 平面上，

$$
\left| F (z) \right| = \mathrm{e} ^ {\operatorname{Re} f (z)} <  \mathrm{e} ^ {M},
$$

故有界，由刘维尔定理可见 \(F(z)\) 是常数. 因此 \(f(z)\) 也是常数.

例3.20 设 \(f(z)\) 是整函数，\(n\) 为正整数.试证，当

<!-- CROP: ex_3_20 -->
故有界，由刘维尔定理可见 \(F(z)\) 是常数. 因此 \(f(z)\) 也是常数.

例3.20 设 \(f(z)\) 是整函数，\(n\) 为正整数.试证，当

$$
\lim _ {z \to \infty} \frac {f (z)}{z ^ {n}} = 0
$$

时，\(f(z)\)至多是n-1次多项式.

证 由第二章习题(一)6(2)及定理3.8，只需证得对任何的 \(z, f^{(n)}(z) = 0.\)

由

$$
\lim _ {z \to \infty} \frac {f (z)}{z ^ {n}} = 0
$$

可知，对任给的 \(\varepsilon > 0\)，存在 \(R > 0\)，只要 \(|z| > R\)，就有

<!-- CROP: ex_3_21 -->
注 （1）刻画解析函数的又一等价定理：

\(f(z) = u(x,y) + iv(x,y)\) 在区域 \(D\) 内解析

定理3.18

$\Longleftrightarrow$ 在区域 $D$ 内 $v(x,y)$ 是 $u(x,y)$ 的共轭调和函数.

定理3.19

(2) 任一个二元调和函数都可作为一个解析函数 \(f(z)\) 的实部 \(u(x,y)\)（或虚部 \(v(x,y)\)），而虚部 \(v(x,y)\)（或实部 \(u(x,y)\)）可由 C.-R. 方程确定. 于是由于解析函数 \(f(z)=u+iv\) 的任意阶导数仍然是解析的，可知，任一个二元调和函数的任意阶偏导数也是调和函数.

例3.21 验证 \(u(x,y) = x^3 - 3xy^2\) 是 \(z\) 平面上的 \(y \uparrow\)

<!-- CROP: ex_3_22 -->
改

$$
0 \quad 3 a y y + \varphi (x).
$$

再由C.-R.方程中的另一个得

$$
v _ {x} = 6 x y + \varphi^ {\prime} (x) = - u _ {y} = 6 x y,
$$

故

$$
\varphi^ {\prime} (x) = 0,
$$

即

$$
\varphi (x) = C,
$$

因此

$$
v (x, y) = 3 x ^ {2} y - y ^ {3} + C.
$$

下同解法一.

注 这两个方法都可以根据公式前括号内的形式推导进行，不必强记公式。两个方法的共同点是都要引用 C.-R. 方程。

例3.22 验证 \((x_{n}) = \sin x + \cos x^{2} (x > 0)\) 在右半平面中是调和函数，并求以此

<!-- CROP: ex_3_23 -->
即

$$
\psi_ {x} \mathrm{d} x + \psi_ {y} \mathrm{d} y = 0.
$$

而 \(\psi(x, y)\) 为调和函数，我们有 \(\psi_{yx} = \psi_{xy}\)，于是

$$
\mathrm{d} \psi (x, y) = 0,
$$

所以 \(\psi(x,y)=k\) 就是流线方程的积分曲线.

流线与势线在流速不为零的点处互相正交(根据例2.12).

我们用复势来刻画流动比用复速度方便。因为由复势求复速度只用到求导数，反之则要用积分。另一方面，由复势容易求流线和势线，这样就可以了解流动的概况。

例 3.23 考察复势为  \( f(z)=az \)  的流动情况.

<!-- CROP: ex_3_24 -->
例 3.23 考察复势为  \( f(z)=az \)  的流动情况.

解 设 \(a > 0\)，则势函数和流函数分别为

$$
\varphi (x, y) = a x, \quad \psi (x, y) = a y,
$$

故势线是 \(x = C_{1}\)，流线是 \(y = C_{2}\) (\(C_{1}, C_{2}\) 均为实常数). 这种流动称为均匀常流 (图 3.19).

当 \(a\) 为复数时，情况相仿，势线和流线也是直线，只是方向有了改变。这时的速度为 \(\overline{a}\).

例 3.24 设复势为 \(f(z)=z^{2}\)，试确定其流线、势线和速度.

解 热函数和流函数分别为

