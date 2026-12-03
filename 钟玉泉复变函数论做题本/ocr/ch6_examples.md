<!-- CROP: ex_6_01 -->
留数.

例 6.1 计算积分 \(\int_{|z|=2} \frac{5z-2}{z(z-1)^2} dz\).

解 显然，被积函数 \(f(z)=\frac{5z-2}{z(z-1)^2}\) 在圆周 \(|z|=2\) 的内部只有一阶极点 \(z=0\) 及二阶极点 \(z=1\).

由推论6.3，

$$
\operatorname{Res} _ {z = 0} f (z) = \frac {5 z - 2}{(z - 1) ^ {2}} \Bigg | _ {z = 0} = - 2;
$$

<!-- CROP: ex_6_02 -->
第六章 留数理论及其应用

例 6.2 计算积分 \(\int_{|z|=n} \tan \pi z \, dz\) (\(n\) 为正整数).

解 \(\tan \pi z = \frac{\sin \pi z}{\cos \pi z}\) 只以 \(z = k + \frac{1}{2}\) (\(k = 0, \pm 1, \pm 2, \cdots\)) 为一阶极点. 由定理 6.5 得

\(\operatorname{Res}_{|z|=1} (\tan \pi z) = \left. \frac{\sin \pi z}{(\cos \pi z)'} \right|_{z = k + \frac{1}{2}} = -\frac{1}{\pi}\quad (k = 0, \pm 1, \pm 2, \cdots)\).

<!-- CROP: ex_6_03 -->
于是，由苗数定理得

$$
\begin{array}{l} \int_ {| z | = n} \tan \pi z \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {\substack {| k + \frac {1}{2} | <  n \\ \varepsilon = k + \frac {1}{2}}} \operatorname{Res} (\tan \pi z) \\ = 2 \pi \mathrm{i} \left(- \frac {2 n}{\pi}\right) = - 4 n \mathrm{i}. \end{array}
$$

例 6.3 计算积分 \(\int_{|z|=1} \frac{\cos z}{z^3} dz\).

解 \(f(z) = \frac{\cos z}{z^3}\) 只以 \(z = 0\) 为三阶极点.由定理6.2得

<!-- CROP: ex_6_04 -->
解 \(f(z)=\frac{1}{z^{3}}\) 只取 \(z=0\) 的极点，由定理得

\(\operatorname{Res}_{z=0} f(z)=\frac{1}{2}\left[\cos z\right]_{z=0}^{\prime\prime}=-\frac{1}{2},\)

故由留数定理得 \(\int_{|z|=1}\frac{\cos z}{z^{3}} \mathrm{d}z=2 \pi \mathrm{i}\left(-\frac{1}{2}\right)=-\pi \mathrm{i}.\)

*例6. 计算积分 \(\int_{|z|=1}\frac{z \sin z}{(1-\mathrm{e}^{z})^{3}} \mathrm{d}z.\)

解法一 被积函数在单位圆周 \(|z|=1\) 内部只有 \(z=0\) 一个奇点，但其进一步的性质粗略一看还不明显，故我们先采用洛朗展式求留数的一般方法.

<!-- CROP: ex_6_05 -->
所以

$$
\begin{array}{r l} \operatorname * {R e s} _ {z = 0} f (z) & = \varphi (0) = \lim _ {z \to 0} \varphi (z) = \lim _ {z \to 0} \frac {z ^ {2} \sin z}{(1 - \mathrm{e} ^ {z}) ^ {3}} \\ & = \lim _ {z \to 0} \frac {\sin z}{z} \cdot \frac {z ^ {3}}{(1 - \mathrm{e} ^ {z}) ^ {3}} = \left(\lim _ {z \to 0} \frac {z}{1 - \mathrm{e} ^ {z}}\right) ^ {3} \\ & = \left(\lim _ {z \to 0} \frac {1}{- \mathrm{e} ^ {z}}\right) ^ {3} = (- 1) ^ {3} = - 1. \end{array}
$$

故由留数定理，原积分等于 \(-2\pi i\)

例6.5 计算积分 \(\int e^{\frac{1}{z^2}} dz\)

<!-- CROP: ex_6_06 -->
$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma^ {-}} f (z) \mathrm{d} z = - \frac {1}{2 \pi \mathrm{i}} \int_ {\gamma} f \left(\frac {1}{t}\right) \frac {1}{t ^ {2}} \mathrm{d} t.
$$

所以

$$
\operatorname{Res}_{z=\infty} f(z) = - \operatorname{Res}_{t=0} \left[ f\left(\frac{1}{t}\right) \frac{1}{t^2} \right]. \tag{6.7}
$$

例6.6 计算积分

$$
I = \int_ {| z | = 4} \frac {z ^ {1 5}}{(z ^ {2} + 1) ^ {2} (z ^ {4} + 2) ^ {3}} \mathrm{d} z.
$$

解 被积函数一共有七个奇点： \( z=\pm i,z=\sqrt[4]{2}e^{\frac{\pi+2k\pi}{4}}(k=0,1,2,3) \) 以及 \( z=\infty \) .前六个奇点均含在 \( |z|=4 \) 内部.

2. 以等分法法法法法法法法法法

<!-- CROP: ex_6_07 -->
$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{1 - 2 p \cos \theta + p ^ {2}}
$$

之值为何？

例6.8 计算积分

$$
I = \int_ {0} ^ {2 \pi} \frac {\sin^ {2} \theta}{a + b \cos \theta} \mathrm{d} \theta (a > b > 0).
$$

解 令 \(z = \mathrm{e}^{\mathrm{i}\theta}\)，则

$$
I = \int_ {| z | = 1} \left[ \frac {- (z ^ {2} - 1) ^ {2}}{4 z ^ {2}} \right] \cdot \frac {1}{a + b \left(z ^ {2} + 1 / 2 z\right)} \cdot \frac {d z}{i z}
$$

$$
i \quad f \quad (x ^ {2} - 1) ^ {2}
$$

<!-- CROP: ex_6_08 -->
$$
\begin{array}{l} I = \int_ {| z | = 1} \left[ \frac {- (z ^ {2} - 1)}{4 z ^ {2}} \right] \cdot \frac {1}{a + b \left(\frac {z ^ {2} + 1}{z ^ {2}}\right)} \cdot \frac {\mathrm{d} z}{\mathrm{i} z} \\ = \frac {\mathrm{i}}{2 b} \int_ {| z | = 1} \frac {(z ^ {2} - 1) ^ {2}}{z ^ {2} \left(z ^ {2} + \frac {2 a}{b} z + 1\right)} \mathrm{d} z \\ = \frac {\mathrm{i}}{2 b} \int_ {| z | = 1} \frac {(z ^ {2} - 1) ^ {2}}{z ^ {2} (z - a) (z - \beta)} \mathrm{d} z, \\ \alpha = - \frac {- a + \sqrt {a ^ {2} - b ^ {2}}}{b}, \quad \beta = \frac {- a - \sqrt {a ^ {2} - b ^ {2}}}{b} \end{array}
$$

其中

<!-- CROP: ex_6_09 -->
$$
= \frac {(\alpha - \beta) ^ {2}}{\alpha - \beta} = \alpha - \beta = \frac {2 \sqrt {a ^ {2} - b ^ {2}}}{b},
$$

由留数定理得

$$
I = \frac {\mathrm{i}}{2 b} \cdot 2 \pi \mathrm{i} \left(- \frac {2 a}{b} + \frac {2 \sqrt {a ^ {2} - b ^ {2}}}{b}\right) = \frac {2 \pi}{b ^ {2}} (a - \sqrt {a ^ {2} - b ^ {2}}).
$$

例6.9 计算积分

$$
I = \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{1 + \cos^ {2} \theta}.
$$

解 令 \(z = \mathrm{e}^{\mathrm{i}\theta}\)，则

$$
c \quad A x d x
$$

<!-- CROP: ex_6_10 -->
分析问题及处理

$$
I = \frac {4}{\mathrm{i}} \cdot 2 \pi \mathrm{i} \cdot \frac {1}{4 \sqrt {2}} = \sqrt {2} \pi .
$$

若 \(R(\cos \theta, \sin \theta)\) 为 \(\theta\) 的偶函数，则 \(\int_{0}^{\pi} R(\cos \theta, \sin \theta) \, d\theta\) 的值亦可由上述方法求之。因此，

\(\int_{0}^{\pi} R(\cos \theta, \sin \theta) \, d\theta = \frac{1}{2} \int_{-\pi}^{\pi} R(\cos \theta, \sin \theta) \, d\theta\)

仍令 \(z = e^{\theta}\)，与前同法，我们可将 \(\int_{-\pi}^{\pi} R(\cos \theta, \sin \theta) \, d\theta\) 化为单位圆上的积分。

<!-- CROP: ex_6_11 -->
$$
= \left| \frac {z ^ {m + 1}}{z ^ {n}} \right| \left| \frac {c _ {0} + \cdots + \frac {z ^ {m}}{z ^ {m}}}{b _ {0} + \cdots + \frac {b _ {n}}{z ^ {n}}} \right|,
$$

$$
= \left| \frac {z ^ {m + 1}}{z ^ {n}} \right| \left| \frac {c _ {0} + \cdots + \frac {c _ {m}}{z ^ {m}}}{b _ {0} + \cdots + \frac {b _ {n}}{z ^ {n}}} \right|,
$$

由假设条件(1)知 \(n - m - 1 \geqslant 1\)，故沿 \(\Gamma_{R}\) 上，就有

$$
| z f (z) | \rightarrow 0 \quad (R \rightarrow + \infty).
$$

在等式(6.12)中令 \(R \to +\infty\)，并根据引理 6.1，知(6.12)中第二项的积分之极限为零，这就证明了(6.11).

例 6.11 设 \(a > 0\)，计算积分

<!-- CROP: ex_6_12 -->
$$
z = a _ {k} \quad 4 z ^ {3} | _ {z = a _ {k}} \quad 4 a _ {k} ^ {3} \quad 4 a _ {k} ^ {4} \quad 4 a ^ {4}
$$

(这里用到了 \(a_{k}^{4}+a^{4}=0\)). \(f(z)\) 在上半平面内只有两个极点 \(a_{0}\) 及 \(a_{1}\)，于是

$$
\begin{array}{l} \int_ {0} ^ {+ \infty} \frac {\mathrm {d} x}{x ^ {4} + a ^ {4}} = - \pi \mathrm {i} \frac {1}{4 a ^ {4}} \left(a \mathrm {e} ^ {\frac {\pi}{4} \mathrm {i}} + a \mathrm {e} ^ {\frac {3 \pi}{4} \mathrm {i}}\right) \\ = - \pi \mathrm {i} \frac {1}{4 a ^ {3}} \left(\mathrm {e} ^ {\frac {\pi}{4} \mathrm {i}} - \mathrm {e} ^ {- \frac {\pi \mathrm {i}}{4}}\right) = \frac {\pi}{2 a ^ {3}} \sin \frac {\pi}{4} = \frac {\pi}{2 \sqrt {2} a ^ {3}}. \\ \end{array}
$$

例6.12 计算积分

$$
\int_ {- \infty} ^ {+ \infty} \frac {x ^ {4} \mathrm{d} x}{(2 + 3 x ^ {2}) ^ {4}}.
$$

<!-- CROP: ex_6_13 -->
2919

$$
\int_ {- \infty} ^ {+ \infty} g (x) \mathrm{e} ^ {\mathrm{i} m x} \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {\operatorname{Im} a _ {k} > 0} \operatorname{Res} [ g (z) \mathrm{e} ^ {\mathrm{i} m z} ]. \tag{6.14}
$$

特别说来，就(6.14)分开实虚部，就可以得到形如

$$
\int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \cos m x \mathrm{d} x \text {及} \int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \sin m x \mathrm{d} x
$$

的积分.由数学分析的结论,可知上面两个反常积分都存在,其值就等于其柯西主值.

例 6.13 计算积分 \(\int_{0}^{+\infty}\frac{\cos mx}{1+x^2}\mathrm{d}x(m>0)\).

解 被积函数为偶函数，故

<!-- CROP: ex_6_14 -->
$$
\int_ {0} \frac {}{1 + x ^ {2}} \mathrm{d} x = \frac {}{2} \int_ {- \infty} \frac {}{1 + x ^ {2}} \mathrm{d} x.
$$

根据定理6.8得

$$
\int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} m x}}{1 + x ^ {2}} \mathrm{d} x = 2 \pi \mathrm{i} \operatorname{Res} _ {z = \mathrm{i}} \left(\frac {\mathrm{e} ^ {\mathrm{i} m z}}{1 + z ^ {2}}\right) = 2 \pi \mathrm{i} \frac {\mathrm{e} ^ {- m}}{2 \mathrm{i}} = \pi \mathrm{e} ^ {- m}.
$$

于是有

$$
\int_ {- \infty} ^ {+ \infty} \frac {\cos m x}{1 + x ^ {2}} \mathrm{d} x = \pi \mathrm{e} ^ {- m},
$$

$$
\int_ {0} ^ {+ \infty} \frac {\cos m x}{1 + x ^ {2}} \mathrm{d} x = \frac {\pi}{2} \mathrm{e} ^ {- m}.
$$

$$
c + m = m a + d
$$

<!-- CROP: ex_6_15 -->
$$
\lim _ {r \rightarrow 0} (z - a) f (z) = \lambda
$$

于 \(S_{r}\) 上一致成立，则有

$$
\lim _ {r \rightarrow 0} \int_ {S _ {r}} f (z) \mathrm{d} z = \mathrm{i} (\theta_ {2} - \theta_ {1}) \lambda .
$$

证 因为 \(\mathrm{i}(\theta_2 - \theta_1)\lambda = \lambda \int_{S_r} \frac{\mathrm{d}z}{z - a}\)，于是有

$$
\left| \int_ {S _ {r}} f (z) \mathrm{d} z - \mathrm{i} (\theta_ {2} - \theta_ {1}) \lambda \right| = \left| \int_ {S _ {r}} \frac {(z - a) f (z) - \lambda}{z - a} \mathrm{d} z \right|.
$$

与引理 6.1 的证明相仿，得知上式在 \(r\) 充分小时，其值不超过任意给定的正数 \(\varepsilon\).

例 6.15 计算积分 \(\int_{0}^{+\infty}\frac{\sin x}{x}\mathrm{d}x.\)

<!-- CROP: ex_6_16 -->
由引理6.3知

$$
\lim _ {r \rightarrow 0} \int_ {C _ {r}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{z} \mathrm{d} z = \mathrm{i} \pi .
$$

在(6.15)中，令 \(r \to 0, R \to +\infty\) 取极限即得 \(\int_{-\infty}^{+\infty} \frac{\mathrm{e}^{\mathrm{i}x}}{x} \mathrm{d}x\) 的主值

P.V. \(\int_{-\infty}^{+\infty} \frac{\mathrm{e}^{\mathrm{i}x}}{x} \mathrm{d}x = \mathrm{i}\pi.\)

所以

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {1}{2} \mathrm{P.V.} \int_ {- \infty} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}.
$$

5. 杂例

<!-- CROP: ex_6_17 -->
故当 \(R \to +\infty\) 时，

$$
\left| \int_ {\Gamma_ {R}} \mathrm{e} ^ {- z ^ {2}} \mathrm{d} z \right| \rightarrow 0.
$$

于是当 \(R \to +\infty\) 时，(6.17)变成

$$
\frac {1 + \mathrm{i}}{\sqrt {2}} \int_ {0} ^ {+ \infty} (\cos x ^ {2} - \mathrm{i} \sin x ^ {2}) \mathrm{d} x = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} x \stackrel {(6. 1 6)} {=} \frac {\sqrt {\pi}}{2}.
$$

即

$$
\int_ {0} ^ {+ \infty} (\cos x ^ {2} - \mathrm{i} \sin x ^ {2}) \mathrm{d} x = \frac {1}{2} \sqrt {\frac {\pi}{2}} (1 - \mathrm{i}).
$$

<!-- CROP: ex_6_18 -->
及一条相应的辅助闭路(周线)，从而把定积分的计算化成沿闭路的复积分的计算，除了一些标准模式外，辅助函数尤其是辅助闭路的选择很不规则。一般说来，辅助函数 \( F(z) \) 总要选得使当 \( z = x \) 时，\( F(x) = f(x)(f(x) \) 是原定积分中的被积函数)或 \( \operatorname{Re} F(z) = f(x) \) 或 \( \operatorname{Im} F(z) = f(x) \)。辅助闭路的选择原则是：使添加的路线上的积分能够通过一定的办法（包括用我们给出的几个引理）估计出来，或者是能够转化为原来的定积分。但具体选取时，形状则是多种多样，有半圆周周线、长方形周线、扇形周线、三角形周线，等等；此外，周线上有奇点还要绕过去。

## 6. 应用多值函数的积分

被积函数或辅助函数是多值解析函数的情形，一定要适当割开平面，使其能分出单值解析分支，才能应用柯西积分定理或柯西留数定理来求出给定的积分的值。

<!-- CROP: ex_6_19a -->
$$
\int_ {0} ^ {+ \infty} \frac {\ln x}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x + \int_ {0} ^ {+ \infty} \frac {\ln x + \mathrm{i} \pi}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x = - \frac {\pi}{2} + \frac {\pi^ {2}}{4} \mathrm{i}.
$$

比较两端的实部，得

$$
2 \int_ {0} ^ {+ \infty} \frac {\ln x}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x = - \frac {\pi}{2},
$$

故

$$
\int_ {0} ^ {+ \infty} \frac {\ln x}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x = - \frac {\pi}{4}.
$$

例6.19 计算积分

<!-- CROP: ex_6_19b -->
$$
I = \int_ {- 1} ^ {1} \frac {\mathrm{d} x}{\sqrt [ 3 ]{(1 - x) (1 + x) ^ {2}}}.
$$

解 考虑辅助函数

$$
f (z) = \sqrt [ 3 ]{(1 - z) (1 + z) ^ {2}},
$$

<!-- CROP: ex_6_20 -->
$$
\begin{array}{l} = - \operatorname {R e s} _ {t = 0} \left[ \frac {1}{t \cdot \sqrt [ 3 ]{(t - 1) (t + 1) ^ {2}}} \right] \quad (t = 0 \text {为一阶极点}) \\ = - \frac {1}{\sqrt [ 3 ]{(t - 1) (t + 1) ^ {2}}} \Bigg | _ {t = 0} = - \frac {1}{\sqrt [ 3 ]{- 1}} \\ \stackrel {(6. 2 4)} {=} \frac {1}{\mathrm {e} ^ {- \frac {\pi}{3} \mathrm {i}}} = - \mathrm {e} ^ {\frac {\pi}{3} \mathrm {i}}. \\ \left(1 - \mathrm {e} ^ {\frac {2 \pi}{3} \mathrm {i}}\right) I \stackrel {(6. 2 3)} {=} - \mathrm {e} ^ {\frac {\pi}{3} \mathrm {i}} \cdot 2 \pi \mathrm {i}. \\ \end{array}
$$

因此，

由此，最后得到

<!-- CROP: ex_6_21 -->
第六章 留数理论及其应用

$$
N (f, C) = \frac {\Delta_ {C} \arg f (z)}{2 \pi}. \tag{6.28}
$$

例 6.21 设 \(f(z)=(z-1)(z-2)^{2}(z-4)\)，\(C:|z|=3\)，试验证辐角原理.

证 \(f(z)\) 在 \(z\) 平面上解析，在 \(C\) 上无零点，且在 \(C\) 的内部只有一阶零点 \(z = 1\) 及二阶零点 \(z = 2\). 所以，一方面有

$$
N (f, C) = 1 + 2 = 3.
$$

另一方面，当 \(z\) 沿正方向绕 \(C\) 一周时，有

$$
a = c ( ) + a = ( 1 ) + a = ( 0 ) ^ { 2 } + a = ( )
$$

<!-- CROP: ex_6_22 -->
描用原理(9.2.2)将判定当P/2 < C内即解得时，(9.2.3)成

事实上，首先取一条全含于 \(C\) 内部的周线 \(C'\)，使 \(C'\) 的内部包含 \(C\) 内部的全部零点和极点，则对此周线 \(C'\)，根据定理 6.9，有

$$
N (f, C) - P (f, C) = N (f, C ^ {\prime}) - P (f, C ^ {\prime}) = \frac {\Delta_ {C ^ {\prime}} \arg f (z)}{2 \pi},
$$

然后过渡到极限 \(C^{\prime} \to C\)，利用函数 \(f(x)\) 的连续性即得.

例 6.22 设 n 次多项式

$$
P (z) = a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \dots + a _ {n} \quad (a _ {0} \neq 0)
$$

在虚轴上没有零点，试证明它的零点全在左半平面 \(\mathrm{Re}z < 0\) 内的充要条件是

$$
\Delta_ {y (- \infty / + \infty)} \arg P (\mathrm{i} y) = n \pi .
$$

即当点 \(z\) 自下而上沿虚轴从 \(-\infty\) 走向 \(+\infty\) 的过程中，\(P(z)\) 绕

<!-- CROP: ex_6_23 -->
$$
[ f (z) ]
$$

根据条件(2)，当 \(z\) 沿 \(C\) 变动时 \(|\varphi(z)/f(z)|<1\). 借助函数 \(\eta=1+\frac{\varphi(z)}{f(z)}\) 将 \(z\) 平面上的周线 \(C\) 变成 \(\eta\) 平面上的闭曲线 \(\Gamma\). 于是 \(\Gamma\) 全在圆周 \(|\eta-1|=1\) 的内部（图 6.19），而原点 \(\eta=0\) 又不在此圆周的内部. 即是说，点 \(\eta\) 不会围着原点 \(\eta=0\) 绕行. 故

$$
\Delta_ {C} \arg \left[ 1 + \frac {\varphi (z)}{f (z)} \right] = 0,
$$

由(6.31)即知(6.30)为真.

例 6.23 设 n 次多项式

$$
p (z) = a _ {0} z ^ {n} + \dots + a _ {t} z ^ {n - t} + \dots + a _ {n} \quad (a _ {0} \neq 0)
$$

<!-- CROP: ex_6_24 -->
$$
\varphi (z) = a _ {0} z + \dots + a _ {t - 1} z + a _ {t + 1} z + \dots + a _ {n} z.
$$

易于验证在单位圆周 \(|z| = 1\) 上，有

$$
| f (z) | > | \varphi (z) |.
$$

依鲁歇定理知，\(p(z)=f(z)+\varphi(z)\)在单位圆\(|z|<1\)内的零点，与\(f(z)=a_{t}z^{n-t}\)在单位圆\(|z|<1\)内的零点一样多，即\(n-t\)个.

据此，一望而知：

方程 \(z^8 - 5z^5 - 2z + 1 = 0\) 在单位圆内有 5 个根；

方程 \(z^{7}-5z^{4}+z^{2}-2=0\) 在单位圆内有 4 个根；

方程 \(z^4 - 5z + 1 = 0\) 在单位圆内有1个根；

<!-- CROP: ex_6_25 -->
例 6.24 试证当 \(|a| > e\) 时，方程 \(e^{z} - az^{n} = 0\) 在单位圆 \(|z| < 1\) 内有 \(n\) 个根.

证 在单位圆周 \(|z|=1\) 上，有

$$
\left| - a z ^ {n} \right| = | a | > \mathrm{e},
$$

$$
\mid \mathrm{e} ^ {z} \mid = \mathrm{e} ^ {\operatorname{Re} z} \leqslant \mathrm{e} ^ {| z |} = \mathrm{e},
$$

即有

$$
\left| - a z ^ {n} \right| > \left| e ^ {z} \right|,
$$

而函数 \(e^z\) 及 \(-az^n\) 均在单位闭圆 \(|z|\leqslant 1\) 上解析.故由鲁歇定理，

$$
N \left(\mathrm{e} ^ {z} - a z ^ {n}, | z | = 1\right) = N \left(- a z ^ {n}, | z | = 1\right) = n.
$$

即方程 \(e^z - az^n = 0\) 在单根圆 \(|z| < 1\) 内有 \(n\) 个根.

例 6.25 应用鲁歇定理证明代数学基本定理：任一 \(n\) 次方程

<!-- CROP: ex_6_26 -->
有且只有 \(n\) 个根.

例6.26 试证方程

$$
z ^ {7} - z ^ {3} + 1 2 = 0 \tag{6.32}
$$

的根全在圆环 \(1 < |z| < 2\) 内.

证 由例6.23知方程(6.32)在圆周 \(|z|=1\) 的内部无根.

又在圆周 \(|z| = 2\) 上

$$
\mid 1 2 - z ^ {3} \mid \leqslant 1 2 + \mid z \mid^ {3} = 1 2 + 8 = 2 0 <  1 2 8 = 2 ^ {7} = \mid z ^ {7} \mid
$$

故由鲁歇定理，方程(6.32)的7个根全在

$$
1 \leqslant | z | <  2
$$

上但当 \(x = -1\) 时

