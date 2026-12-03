<!-- CROP: ex_4_01 -->
例 4.1 考察级数 \(\sum_{n=1}^{\infty}\left(\frac{1}{n}+\frac{\mathrm{i}}{2^{n}}\right)\) 的敛散性.

解 因 \(\sum_{n=1}^{\infty}\frac{1}{n}\) 发散，故虽 \(\sum_{n=1}^{\infty}\frac{1}{2^{n}}\) 收敛，我们仍断定原级数发散.

由柯西收敛准则(第一章习题(一)第18题)立得

<!-- CROP: ex_4_02 -->
$$
1 + z + z + \dots + z + \dots
$$

在闭圆 \(|z|\leqslant r(r < 1)\) 上一致收敛.

事实上，所述级数有收敛的优级数 \(\sum_{n=0}^{\infty} r^{n}\).

下述两个定理也和数学分析中相应的定理平行.

定理 4.6 设级数 \(\sum_{n=1}^{\infty} f_n(z)\) 的各项在点集 \(E\) 上连续，并且一致收敛于 \(f(z)\)，则和函数

$$
f (z) = \sum_ {n = 1} ^ {\infty} f _ {n} (z)
$$

<!-- CROP: ex_4_03 -->
故 \(\sum_{n=0} c_n (z-a)^n\) 在 \(\overline{K}_{\rho}\) 上有 \(\overline{x}\) 的优级

$$
\sum_ {n = 0} ^ {\infty} M \left(\frac {\rho}{| z _ {1} - a |}\right) ^ {n},
$$

因而它在 \(\overline{K}_{\rho}\) 上绝对且一致收敛. 再由定理 4.8, 此级数必在圆 \(K\) 内绝对且内闭一致收敛.

推论 4.12 若幂级数(4.4)在某点 \(z_{2}(\neq a)\) 发散，则它在以 \(a\) 为圆心并通过 \(z_{2}\) 的圆周外部发散.

证 用反证法，证明留给读者。

对于一个形如(4,4)的复级数 \(r = a\) 这一点总是收敛的 \(r \neq a\) 时，可能有下述三种

<!-- CROP: ex_4_04 -->
因周升部散。

证 用反证法，证明留给读者。

对于一个形如(4.4)的幂级数，\(z=a\) 这一点总是收敛的.\(z\neq a\) 时，可能有下述三种情况.

第一种 对于任意的 \(z \neq a\)，级数 \(\sum_{n=0}^{\infty} c_n (z - a)^n\) 均发散.

例4.3 级数

$$
1 + z + 2 ^ {2} z ^ {2} + \dots + n ^ {n} z ^ {n} + \dots ,
$$

当 \(z \neq 0\) 时，通项不趋于零，故发散.

第二种 对于任意的 \(\alpha\) 级数 \(\sum_{n=0}^{\infty} c_n (\alpha - a)^n\) 均收敛

<!-- CROP: ex_4_05a -->
则幂级数 \(\sum_{n=0}^{\infty} c_n (z-a)^n\) 的收敛半径①

$$
R = \left\{ \begin{array}{l l} \frac {1}{l}, & l \neq 0, l \neq + \infty ; \\ 0, & l = + \infty ; \\ + \infty , & l = 0. \end{array} \right. \tag{4.5}
$$

例 4.5 试求下列各幂级数的收敛半径 R.

<!-- CROP: ex_4_05b -->
(1) \(\sum_{n=1}^{\infty} \frac{z^n}{n^2}\). (2) \(\sum_{n=0}^{\infty} \cos(in)(z-1)^n\).

(3) \(\sum_{n=0}^{\infty} n! z^n\). (4) \(\sum_{n=0}^{\infty} (3 + 4\mathrm{i})^n (z - \mathrm{i})^{2n}\).

解 (1) \(R = \lim_{n\to \infty}\left|\frac{c_n}{c_{n + 1}}\right| = \lim_{n\to \infty}\left(\frac{n + 1}{n}\right)^2 = 1.\)

(2) 因

$$
c _ {n} = \cos (\mathrm{i} n) = \frac {\mathrm{e} ^ {n} + \mathrm{e} ^ {- n}}{2},
$$

$$
\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {\mathrm{e} ^ {n + 1} + \mathrm{e} ^ {- n - 1}}{\mathrm{e} ^ {n} + \mathrm{e} ^ {- n}} \right| = \mathrm{e},
$$

<!-- CROP: ex_4_06 -->
中解析函数展开为泰勒级数，两者的条件作一比较.

(2) 试列举在区域 D 内解析的函数的种种等价刻画（包括定义 2.2）.

幂级数在它的收敛圆内绝对收敛.因此两个幂级数在收敛半径较小的那个圆域(两圆心相同)内,不但可作加法、减法,还可作乘法.至于除法,我们将通过乘法及待定系数法来解决.

## 3. 一些初等函数的泰勒展式

一些初等函数的泰勒展开方法，一般不采取计算泰勒系数(4.10)的直接法；而是常采取借用一些已知展式来计算要求展式的间接法。下面给出几个初等函数的泰勒展式，它们的形式与数学分析中大家熟知的形式是一致的。

<!-- CROP: ex_4_07 -->
常采取借用一些已知展式来计算要求展式的间接法。下面给出几个物寻函数的泰勒展式，它们的形式与数学分析中大家熟知的形式是一致的。

例 4.6 函数  \( f(z)=\mathrm{e}^{z} \)  在 z 平面上解析，它在 z=0 处的泰勒系数为

$$
c _ {n} = \frac {f ^ {(n)} (0)}{n !} = \frac {1}{n !} \quad (n = 0, 1, 2, \dots),
$$

于是有

$$
\mathrm{e} ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots (| z | <  + \infty).
$$

例 4.7 我们利用  \( e^{z} \)  的上述展式求得

$$
\cos z = \frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2} = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {(\mathrm{i} z) ^ {n}}{n !} + \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {(- \mathrm{i} z) ^ {n}}{n !}.
$$

<!-- CROP: ex_4_08 -->
例 4.8 多值函数  \( \mathrm{Ln}(1+z) \)  以  \( z=-1,\infty \)  为支点，将 z 平面沿负实轴从 -1 到  \( \infty \)  割破，在这样得到的区域 G（特别在单位圆  \( |z|<1 \) ）内， \( \mathrm{Ln}(1+z) \)  可以分出无穷多个单值解析分支。先取主值支  \( f_{0}(z)=\left[\ln(1+z)\right]_{0} \)  在单位圆内展成 z 的幂级数。为此先计算其泰勒系数。由于

$$
f _ {0} ^ {\prime} (z) = \frac {1}{1 + z}, \dots , f _ {0} ^ {(n)} (z) = (- 1) ^ {n - 1} \frac {(n - 1) !}{(1 + z) ^ {n}},
$$

<!-- CROP: ex_4_09 -->
$$
23n
$$

$$
(| z | <  1; k = 0, \pm 1, \pm 2, \dots).
$$

例 4.9 按一般幂函数的定义，

$$
(1 + z) ^ {\alpha} = \mathrm{e} ^ {\alpha \mathrm{Ln} (1 + z)} \quad (\alpha \text {为复数})
$$

的支点也是一 $-1, \infty$，故 $(1+z)^{a}$ 在 $|z|<1$ 内也能分出单值解的分支。取其主值支

$$
g (z) = (1 + z) ^ {a} = \mathrm{e} ^ {a [ \ln (1 + z) ] _ {0}}
$$

在 \(z = 0\) 处展开.我们先算泰勒系数，为此令

$$
g (z) = \mathrm{e} ^ {a f _ {0} (z)} \quad (f _ {0} (z) \text {就是上例中的} [ \ln (1 + z) ] _ {0}),
$$

按复合函数求导法则得

$$
g ^ {\prime} (z) = \mathrm{e} ^ {\alpha f _ {0} (z)} \cdot \alpha f _ {0} ^ {\prime} (z),
$$

<!-- CROP: ex_4_10 -->
利用一些基本的展式，又可导出其他一些函数的展式.

例 4.10 将 \(\frac{e^{z}}{1-z}\) 在 \(z=0\) 展开成幂级数.

解 因 \(\frac{e^z}{1 - z}\) 在 \(|z| < 1\) 内解析，故展开后的幂级数在 \(|z| < 1\) 内收敛.已经知道

$$
\mathrm{e} ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots (| z | <  + \infty),
$$

<!-- CROP: ex_4_11 -->
相来的方法可按定理4.4所指出的对用级方法。

例 4.11 求 \(\sqrt{z+i}\) \(\left(\sqrt{i}=\frac{1+i}{\sqrt{2}}\right)\) 的展式.

解 因 \(\sqrt{z + i}\) 的支点为 \(-i\) 及 \(\infty\)，故其指定分支在 \(|z| < 1\) 内单值解析.

$$
\begin{array}{r l} \sqrt {z + \mathrm{i}} & = \sqrt {\mathrm{i}} \sqrt {1 + \frac {z}{\mathrm{i}}} = \sqrt {\mathrm{i}} \left(1 + \frac {z}{\mathrm{i}}\right) ^ {\frac {1}{2}} \\ & = \frac {1 + \mathrm{i}}{\sqrt {2}} \left[ 1 + \frac {1}{2} \cdot \frac {z}{\mathrm{i}} + \frac {\frac {1}{2} \left(\frac {1}{2} - 1\right)}{2 !} \left(\frac {z}{\mathrm{i}}\right) ^ {2} + \dots \right] \\ & 1 + \mathrm{i} (\quad \mathrm{i} - 1, \dots) \end{array}
$$

<!-- CROP: ex_4_12 -->
例 4.12 将  \( e^{z}\cos z \)  及  \( e^{z}\sin z \)  展为 z 的幂级数.

解因

$$
\begin{array}{r l} \mathrm{e} ^ {z} (\cos z + \mathrm{i} \sin z) & = \mathrm{e} ^ {z} \mathrm{e} ^ {\mathrm{i} z} \\ & = \mathrm{e} ^ {(1 + \mathrm{i}) z} = \mathrm{e} ^ {\sqrt {2} \mathrm{e} ^ {\frac {\pi}{4}} z} \\ & = 1 + \sqrt {2} \mathrm{e} ^ {\frac {\pi}{4}} z + \sum_ {n = 2} ^ {\infty} \frac {(\sqrt {2}) ^ {n} \mathrm{e} ^ {\frac {n \pi}{4}} z ^ {n}}{n !}, \end{array}
$$

同理

$$
\mathrm{e} ^ {z} (\cos z - \mathrm{i} \sin z) = \mathrm{e} ^ {\sqrt {2} \mathrm{e} ^ {- \frac {\pi}{4} \mathrm{i} z}}
$$

$$
\infty < \sqrt {2} > n - \frac {n \pi}{2}, n
$$

<!-- CROP: ex_4_13 -->
$$
\begin{array}{l} \mathrm{e} ^ {z} \sin z = \sqrt {2} \left(\sin \frac {\pi}{4}\right) z + \sum_ {n = 2} ^ {\infty} \frac {(\sqrt {2}) ^ {n} \sin \frac {n \pi}{4}}{n !} z ^ {n} \\ = \sum_ {n = 1} ^ {\infty} \frac {(\sqrt {2}) ^ {n} \sin \frac {n \pi}{4}}{n !} z ^ {n}, \quad | z | <  + \infty . \end{array}
$$

例4.13 试将函数

$$
f (z) = \frac {z}{z + 2}
$$

按 \(z - 1\) 的幂展开，并指明其收敛范围.

解

$$
f (z) = \frac {z}{2} = 1 - \frac {2}{2} = 1 - \frac {2}{2}
$$

<!-- CROP: ex_4_14 -->
$$
\begin{array}{l} = 1 - \frac {2}{3} \cdot \frac {1}{1 + \frac {z - 1}{3}} = 1 - \frac {2}{3} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {z - 1}{3}\right) ^ {n} \\ = \frac {1}{3} - \frac {2}{3} \sum_ {n = 1} ^ {\infty} \left(- \frac {1}{3}\right) ^ {n} (z - 1) ^ {n} \quad (| z - 1 | <  3). \end{array}
$$

例 4.14 设 \(\frac{1}{1-z-z^{2}}=\sum_{n=0}^{\infty}c_{n}z^{n}\).

(1) 证明 \(c_{n}=c_{n-1}+c_{n-2}(n\geqslant2)\).

(2) 求出展式的前五项.

(3) 指出收敛范围.

解 （1）解法一 利用系数公式(4.10)的积分形式，有

<!-- CROP: ex_4_15 -->
% EMPTY_OCR ex_4_15

<!-- CROP: ex_4_16 -->
由

$$
f (z) = z - \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right) = z ^ {3} \left(\frac {1}{3 !} - \frac {z ^ {2}}{5 !} + \dots\right),
$$

或由

$$
f ^ {\prime} (z) = 1 - \cos z, \quad f ^ {\prime} (0) = 1 - 1 = 0,
$$

$$
f ^ {\prime \prime} (z) = \sin z, \quad f ^ {\prime \prime} (0) = 0,
$$

$$
f ^ {\prime \prime \prime} (z) = \cos z, \quad f ^ {\prime \prime \prime} (0) = 1 \neq 0,
$$

知 \(z = 0\) 为 \(f(z) = z - \sin z\) 的三阶零点.

例4.16 求\(\sin x-1\)的全零零点，并指出它们的阶.

解 \(\sin z - 1\) 在 \(z\) 平面上解析，由 \(\sin z - 1 = 0\) 得

$$
\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z} = 2 \mathrm{i},
$$

<!-- CROP: ex_4_17 -->
为 \(b\) 是 \(D\) 内任意的点，又证明了在 \(D\) 内 \(f(z) = 0\).

推论 4.22 设在区域 D 内解析的函数 \(f_{1}(z)\) 及 \(f_{2}(z)\) 在 D 内的某一子区域（或一小段弧）上相等，则它们必在区域 D 内恒等.

例 4.17 设(1) 函数 \(f(z)\) 及 \(g(z)\) 在区域 \(D\) 内解析.(2) 在 \(D\) 内, \(f(z) \cdot g(z) \equiv 0\). 试证在 \(D\) 内 \(f(z) \equiv 0\) 或 \(g(z) \equiv 0\).

证 若有 \(z_{0} \in D\) 使 \(g(z_{0}) \neq 0\). 因 \(g(z)\) 在点 \(z_{0}\) 连续，故由例 1.32 知，存在 \(z_{0}\) 的邻域 \(K \subset D\)，使 \(g(z)\) 在 \(K\) 内恒不为零. 而由题设

$$
f (z) \cdot g (z) \equiv 0 \quad (z \in K \subset D),
$$

故必有

$$
f (z) \equiv 0 \quad (z \in K \subset D).
$$

由惟一性定理(推论 4.22), \(f(z) \equiv 0 (z \in D)\).

<!-- CROP: ex_4_18 -->
从不等式(4.16)就可以看出，对于任何 \(\varphi (0\leqslant \varphi \leqslant 2\pi)\)

$$
\left| f (z _ {0} + R \mathrm{e} ^ {\mathrm{i} \varphi}) \right| = M.
$$

事实上，如果对于某一个值 \(\varphi = \varphi_0\) ，有

$$
\left| f \left(z _ {0} + R e ^ {i \varphi_ {0}}\right) \right| <  M,
$$

那么根据 \(|f(z)|\) 的连续性，不等式 \(|f(z_0 + Re^{i\varphi})| < M\) 在某个充分小的区间

$$
\varphi_ {0} - \varepsilon <  \varphi <  \varphi_ {0} + \varepsilon
$$

内成立.同时，在这个区间之外，总是

$$
\mid f (z _ {0} + R \mathrm{e} ^ {\mathrm{i} \varphi}) \mid \leqslant M.
$$

在这样的情况下，由(4.16)得

$$
M_{n} = \{ c(x, y) \mid -1 \leqslant \int_{0}^{2\pi} |c(x, y) + R_{\text{in}}(x)| \leqslant M \}
$$

<!-- CROP: ex_4_19 -->
$$
\mid f (z _ {0} + R \mathrm{e} ^ {\mathrm{i} \varphi}) \mid \leqslant M.
$$

在这样的情况下，由(4.16)得

$$
M = | f (z _ {0}) | \leqslant \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (z _ {0} + R e ^ {i \varphi}) | d \varphi <  M,
$$

矛盾.因此,我们已经证明了:在以点 \(z_{0}\) 为圆心的每一个充分小的圆周上 \(|f(z)|=M\). 换句话说,在 \(z_{0}\) 点的足够小的邻域 \(K\) 内(\(K\) 及其周界全含于 \(D\) 内)有 \(|f(z)|=M\).

(2) 由第二章习题(一)的6(4)题，必有 \( f(z) \) 在 \( K \) 内为一常数.

(3) 由惟一性定理，\(f(z)\)在D内必为一常数.

注 对于无界区域，最大模原理不一定成立。例如函数 \(f(z)=\exp(e^{z})\) 在 \(D=\)

