<!-- CROP: ex_2_01 -->
证 该定是信息固定的态，我们有

$$
\lim _ {\Delta z \rightarrow 0} \frac {(z + \Delta z) ^ {n} - z ^ {n}}{\Delta z} = \lim _ {\Delta z \rightarrow 0} \left[ n z ^ {n - 1} + \frac {n (n - 1)}{2} z ^ {n - 2} \Delta z + \dots + (\Delta z) ^ {n - 1} \right] = n z ^ {n - 1}.
$$

如函数 \(f(x)\) 在区域 \(D\) 内处处可微，则称 \(f(x)\) 在区域 \(D\) 内可微

<!-- CROP: ex_2_02 -->
如函数 \(f(z)\) 在区域 \(D\) 内处处可微，则称 \(f(z)\) 在区域 \(D\) 内可微.

## 2. 解析函数及其简单性质

定义 2.2 如果函数 \(w=f(z)\) 在区域 D 内可微，则称 \(f(z)\) 为区域 D 内的解析函数，或称 \(f(z)\) 在区域 D 内解析.

解析函数这一重要概念，是与相伴区域密切联系的。以后，我们也说函数 \(f(z)\) 在某点解析，其意义是指 \(f(z)\) 在该点的某一邻域内解析；说函数 \(f(z)\) 在闭域 \(\overline{D}\) 上解析，其意义是指 \(f(z)\) 在包含 \(\overline{D}\) 的某区域内解析.

<!-- CROP: ex_2_03 -->
$$
\begin{array}{l} \left[ f _ {1} (z) f _ {2} (z) \right] ^ {\prime} = f _ {1} ^ {\prime} (z) f _ {2} (z) + f _ {1} (z) f _ {2} ^ {\prime} (z), \\ \left[ \frac {f _ {1} (z)}{f _ {2} (z)} \right] ^ {\prime} = \frac {f _ {1} ^ {\prime} (z) f _ {2} (z) - f _ {1} (z) \frac {f _ {2} (z)}{f _ {2}}}{\left[ f _ {2} (z) \right] ^ {2}} \quad (f _ {2} (z) \neq 0). \end{array}
$$

(2) （复合函数的求导法则）设函数 \(\xi = f(z)\) 在区域 \(D\) 内解析，函数 \(w = g(\xi)\) 在区域 \(G\) 内解析。若对于 \(D\) 内每一点 \(z\)，函数 \(f(z)\) 的值 \(\xi\) 均属于 \(G\)，则 \(w = g[f(z)]\) 在 \(D\) 内解析，且

$$
\frac {\mathrm{d} g [ f (z) ]}{\mathrm{d} z} = \frac {\mathrm{d} g (\xi)}{\mathrm{d} \xi} \cdot \frac {\mathrm{d} f (z)}{\mathrm{d} z}.
$$

例 2.3 设多项式 \(P(z)=a_{0}z^{n}+a_{1}z^{n-1}+\cdots+a_{n}(a_{0}\neq0)\)，由例 2.2 及上述求导

<!-- CROP: ex_2_04 -->
域 \(G\) 内解析. 若对于 \(D\) 内每一点 \(z\), 函数 \(f(z)\) 的值 \(\xi\) 均属于 \(G\), 则 \(w = g[f(z)]\) 在 \(D\) 内解析, 且

$$
\frac {\mathrm{d} g [ f (z) ]}{\mathrm{d} z} = \frac {\mathrm{d} g (\xi)}{\mathrm{d} \xi} \cdot \frac {\mathrm{d} f (z)}{\mathrm{d} z}.
$$

例 2.3 设多项式 \(P(z)=a_{0}z^{n}+a_{1}z^{n-1}+\cdots+a_{n}(a_{0}\neq0)\)，由例 2.2 及上述求导法则(1)知，\(P(z)\) 在 \(z\) 平面上解析，且

$$
P ^ {\prime} (z) = n a _ {0} z ^ {n - 1} + (n - 1) a _ {1} a ^ {n - 2} + \dots + 2 a _ {n - 2} z + a _ {n - 1}.
$$

例2.4 设有理分式函数

$$
\frac {P (z)}{} - \frac {a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \cdots + a _ {n}}{} \quad (a \neq 0, b \neq 0)
$$

<!-- CROP: ex_2_05 -->
$$
P ^ {\prime} (z) = n a _ {0} z ^ {n - 1} + (n - 1) a _ {1} z ^ {n - 2} + \dots + 2 a _ {n - 2} z + a _ {n - 1}.
$$

例2.4 设有理分式函数

$$
\frac {P (z)}{Q (z)} = \frac {a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \cdots + a _ {n}}{b _ {0} z ^ {m} + b _ {1} z ^ {m - 1} + \cdots + b _ {m}} \quad (a _ {0} \neq 0, b _ {0} \neq 0),
$$

由例 2.3 及上述求导法则(1)知，此函数在 z 平面上除使分母  \( Q(z)=0 \)  的各点外解析，而使  \( Q(z)=0 \)  的各点就是此有理分式函数的奇点.

例 2.5 设函数 \(f(z)=(3z^{2}-4z+5)^{11}\)，则由例 2.2 及上述复合函数的求导法则，有

<!-- CROP: ex_2_06 -->
C. -R.).

注 灵活应用(2.5)及(2.6)这两个公式，计算 \(f(z)\) 的实部 \(u(x,y)\) 及虚部 \(v(x,y)\) 在点 \((x_{0},y_{0})\) 的偏导数，是比较方便的.

总结以上探讨，即得下述定理：

定理 2.1(可微的必要条件) 设函数

$$
f (z) = u (x, y) + \mathrm{i} v (x, y)
$$

在区域 \(D\) 内有定义，且在 \(D\) 内一点 \(z = x + iy\) 可微，则必有

(1) 偏导数 \(u_{x}, u_{y}, v_{x}, v_{y}\) 在点 \((x, y)\) 存在.

(2) \(u(x,y),v(x,y)\) 在点 \((x,y)\) 满足 C-R 方程

<!-- CROP: ex_2_07 -->
(2) \(u(x,y),v(x,y)\) 在 \(D\) 内满足 C.-R. 方程.

此时 \(f'(z)\) 可由公式(2.7)给出.

从以上几个定理，我们可以看出：C.-R.方程是判断复变函数在一点可微或在一区域内解析的主要条件，在哪一点不满足它，函数在那一点就不可微；在哪个区域内不满足它，函数在那个区域内就不解析.定理2.4或定理2.5既提供了判别函数解析性的方法，又指出了求导数的公式(2.7).而用它求导数，可避免计算极限(2.1)所带来的困难.

例 2.7 讨论函数 \(f(z)=|z|^{2}\) 的解析性.

解 因 \(u(x,y)=x^{2}+y^{2},v(x,y)\equiv0\)，故

$$
u _ {x} = 2 x, \quad u _ {y} = 2 y, \quad v _ {x} = v _ {y} = 0.
$$

<!-- CROP: ex_2_08 -->
解 因 \(u(x,y)=x^{2}+y^{2},v(x,y)\equiv0\)，故

$$
u _ {x} = 2 x, \quad u _ {y} = 2 y, \quad v _ {x} = v _ {y} = 0.
$$

这四个偏导数在 \(z\) 平面上处处连续，但只在 \(z = 0\) 处满足 C.-R. 方程. 故函数 \(f(z)\) 只在 \(z = 0\) 可微，从而，此函数在 \(z\) 平面上处处不解析. 并且 \(f'(0) = (u_x + \mathrm{i}v_x)|_{(0,0)} = 0\).

例 2.8 讨论函数 \(f(z)=x^{2}-iy\) 的可微性和解析性.

解 因 \(u(x,y)=x^{2},v(x,y)=-y\)，故

$$
u _ {x} = 2 x, \quad u _ {y} = 0, \quad v _ {x} = 0, \quad v _ {y} = - 1,
$$

所以

$$
u _ {v} = 0 = - v _ {x}.
$$

<!-- CROP: ex_2_09 -->
导数连续.从而仅在直线 \(x = -\frac{1}{2}\) 上 \(f(z)\) 可微，但在 \(z\) 平面上，\(f(z)\) 却处处不解析，并且

$$
f ^ {\prime} (z) \Big | _ {x = - \frac {1}{2}} = (u _ {x} + \mathrm{i} v _ {x}) \Big | _ {x = - \frac {1}{2}} = (2 x + \mathrm{i} \cdot 0) \Big | _ {x = - \frac {1}{2}} = - 1.
$$

注 在上述两例中，由于函数 \(f(z)\) 只在一个孤立点或只在一条直线上可微，各点都未形成由可微点构成的圆形邻域，故 \(f(z)\) 在其上都不解析，从而在 \(z\) 平面上处处不解析.

例 2.9 设 \(f(z)=x^{2}+axy+by^{2}+i(cx^{2}+dxy+y^{2})\). 问常数 \(a, b, c, d\) 取何值

<!-- CROP: ex_2_10 -->
时，\(f(z)\)在复平面内处处解析？

时，\(f(z)\)在复平面内处处解析？

解

$$
\frac {\partial u}{\partial x} = 2 x + a y, \quad \frac {\partial u}{\partial y} = a x + 2 b y,
$$

$$
\frac {\partial v}{\partial x} = 2 c x + d y, \quad \frac {\partial v}{\partial y} = a x + 2 y.
$$

根据定理2.5，欲使 \(\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}\)，可得

$$
2 x + a y = d x + 2 y, \quad - 2 c x - d y = a x + 2 b y
$$

所求 \(a = 2, b = -1, c = -1, d = 2\)

<!-- CROP: ex_2_11 -->
## 第二章 解析函数

$$
f ^ {\prime} (z) = u _ {x} + \mathrm{i} v _ {x} = \mathrm{e} ^ {x} \cos y + \mathrm{i} \mathrm{e} ^ {x} \sin y = f (z).
$$

例2.11 设 \(f(z)=u(x,y)+v(x,y)\) 在区域 \(D\) 内解析，并且 \(v=u^{2}\)，求 \(f(z)\).

解

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = 2 u \frac {\partial u}{\partial y}, \tag{2.9}
$$

$$
\frac {\partial u}{\partial x} = - \frac {\partial v}{\partial y} = - 2 u \frac {\partial u}{\partial x} \tag{2.10}
$$

<!-- CROP: ex_2_12 -->
$$
\frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - 2 u \frac {\partial u}{\partial x}. \tag{2.10}
$$

将(2.10)代入(2.9)得

$$
\frac {\partial u}{\partial x} (4 u ^ {2} + 1) = 0.
$$

由 \((4u^{2}+1)\neq0\Rightarrow\frac{\partial u}{\partial x}=0\)，由(2.10)得 \(\frac{\partial u}{\partial y}=0\)，所以 \(u=c\)（常数），于是 \(f(z)=c+\mathrm{i}c^{2}\).

例 2.12 若函数 \(f(z)=u(x,y)+\mathrm{i}v(x,y)\) 在区域 \(D\) 内解析，且 \(f'(z)\neq0(z\in D)\)，试证

$$
u (x, y) = c _ {1}, \quad v (x, y) = c _ {2}
$$

( )为常数)是D中两组交曲线族

<!-- CROP: ex_2_13 -->
(5) 虽然在 \(z\) 平面上，\(\mathrm{e}^{z}=\mathrm{e}^{z+2k\pi i}\) (\(k\) 为整数)，但

$$
(\mathrm{e} ^ {z}) ^ {\prime} = \mathrm{e} ^ {z} \neq 0,
$$

即不满足罗尔(Rolle)定理，故数学分析中的微分中值定理不能直接推广到复平面上来。不过，洛必达(L'Hospital)法则在复平面上却是成立的。

(6) \( \mathrm{e}^{z_{1}}=\mathrm{e}^{z_{2}}\Leftrightarrow z_{1}=z_{2}+2k\pi\mathrm{i}(k=0,\pm1,\cdots). \)

例 2.13 试证对任意的复数 \(z\)，若 \(e^{z+\omega}=e^z\)，则必有

$$
\omega = 2 k \pi \mathrm{i} (k \text {为整数}).
$$

证 由假设，对 \(z=0, \omega=a+ib\)，就有

<!-- CROP: ex_2_14 -->
同理可推得 \(\cos z\) 的零点.

(6) 在复数域内不能再断言

$$
| \sin z | \leqslant 1, \quad | \cos z | \leqslant 1.
$$

例如，取 \(z = iy (y > 0)\)，则

$$
\cos (\mathrm{i} y) = \frac {\mathrm{e} ^ {\mathrm{i} (\mathrm{i} y)} + \mathrm{e} ^ {- \mathrm{i} (\mathrm{i} y)}}{2} = \frac {\mathrm{e} ^ {- y} + \mathrm{e} ^ {y}}{2} > \frac {\mathrm{e} ^ {y}}{2},
$$

只要 \(y\) 充分大，\(\cos(iy)\) 就可大于任一预先给定的正数.

例 2.14 求  \( \sin(1+2i) \)  的值.

解： \((1 + 2i) = e^{i(1 + 2i)} - e^{-i(1 + 2i)} - \frac{e^{-2 + i} - e^{2 - i}}{}\)

<!-- CROP: ex_2_15 -->
$$
= \cosh 2 \sin 1 + i \sinh 2 \cos 1.
$$

例 2.15 试证对任意的复数 \(z\)，若 \(\sin(z+\omega)=\sin z\)，则必有 \(\omega=2k\pi\) （\(k\) 为整数）.

证 由假设，有 \(\sin(z+\omega)-\sin z=0\)，因而

$$
\sin \frac {\omega}{2} \cos \left(z + \frac {\omega}{2}\right) = 0,
$$

故必

\(\omega = 2k\pi\) （\(k\) 为整数）.

<!-- CROP: ex_2_16 -->
$$
(\sec z) ^ {\prime} = \sec z \cdot \tan z, (\csc z) ^ {\prime} = - \csc z \cdot \cot z.
$$

正切函数和余切函数的周期为 \(\pi\)，正割函数及余割函数的周期为 \(2\pi\)。例如，就函数 \(\tan z\) 来说，它在 \(z \neq \left(n + \frac{1}{2}\right)\pi (n = 0, \pm 1, \pm 2, \cdots)\) 的各点处解析，且有 \(\tan(z + \pi) = \tan z\)，因为

$$
\tan (z + \pi) = \frac {\sin (z + \pi)}{\cos (z + \pi)} = \frac {- \sin z}{- \cos z} = \frac {\sin z}{\cos z} = \tan z.
$$

- 例 2.16 试证对任意的复数 \(z\)，若 \(\tan(z+\omega)=\tan z\)，则必有

$$
\omega = k \pi (k \text {为整数}).
$$

<!-- CROP: ex_2_17 -->
显然，区域 \(D\) 到区域 \(G\) 的单叶满变换 \(w = f(z)\) 就是 \(D\) 到 \(G\) 的一一变换。由于函数多值性源于辐角函数的多值性，我们首先介绍辐角函数。

## 1. 辐角函数

我们知道，任意一个复数 \(z(z \neq 0)\) 都有无穷多个辐角。因此，辐角函数 \(w = \operatorname{Arg} z\) 是一个多值函数。它的定义域是 \(\mathbf{C} \setminus \{0\}\)（在 \(z = 0\) 处辐角无意义）。

设 \(L\) 是 \(\mathbf{C} \setminus \{0\}\) 内一条简单曲线，\(z_0\) 是 \(L\) 的起点，\(z_1\) 是 \(L\) 的终点。当 \(z\) 沿 \(L\) 从 \(z_0\) 连续变动到 \(z_1\) 时，\(\overrightarrow{Oz}\) 所旋转的角称作 \(\operatorname{Arg} z\) 在 \(L\) 上的改变量，简称辐角改变量，记作 \(\Delta_L \operatorname{Arg} z\)。

例15 对图8.8中的两条具有相同起点和终点的双曲线，左

<!-- CROP: ex_2_18 -->
例 2.18 设 \(w=\sqrt[3]{z}\) 确定在从原点 \(z=0\) 起沿负实轴割破了的 \(z\) 平面上，并且 \(w(i)=-i\)。试求 \(w(-i)\) 之值。

解 设 \(z = r\mathrm{e}^{\mathrm{i}\theta}\)，则

$$
w _ {k} = \sqrt [ 3 ]{r (z)} \mathrm{e} ^ {\mathrm{i} \frac {\theta (z) + 2 k \pi}{3}}, \quad k = 0, 1, 2,
$$

这里 \(z \in G: -\pi < \theta < \pi\)，且必有 \(r(z) = |z| > 0\).

<!-- CROP: ex_2_19 -->
其主值就是通常的实对数 \(\ln a\)。

$$
\mathrm{Ln} (- a) = \ln a + (2 k + 1) \pi \mathrm{i} \quad (k = 0, \pm 1, \pm 2, \dots);
$$

特别，

$$
\ln (- a) = \ln a + \pi \mathrm{i};
$$

$$
\ln (- 1) = \ln 1 + \pi \mathrm{i} = \pi \mathrm{i};
$$

$$
\mathrm{Ln} (- 1) = (2 k + 1) \pi \mathrm{i} \quad (k = 0, \pm 1, \pm 2, \dots).
$$

此例说明：复对数是实对数在复数域内的推广；在实数域内“负数无对数”的说法，在复数域内是不成立的。但可修改成“负数无实对数，且正实数的复对数也是无穷多值的”。

$$
\pi \quad \pi
$$

<!-- CROP: ex_2_20 -->
例 2.20 \(\ln i = \ln |i| + \frac{\pi}{2} i = \frac{\pi}{2} i;\)

$$
\mathrm{Ln} \mathrm{i} = \frac {\pi}{2} \mathrm{i} + 2 k \pi \mathrm{i} = \left(\frac {1 + 4 k}{2}\right) \pi \mathrm{i} (k = 0, \pm 1, \pm 2, \dots).
$$

例 2.21 \(\ln(3+4i)=\ln5+i\arctan\frac{4}{3}+2k\pi i\) (\(k=0,\pm1,\pm2,\cdots\)).

（ii）对数函数的基本性质.

$$
\mathrm{Ln} (z _ {1} z _ {2}) = \mathrm{Ln} z _ {1} + \mathrm{Ln} z _ {2}, \Bigg \downarrow (z _ {1}, z _ {2} \neq 0, \infty) \tag{224}
$$

<!-- CROP: ex_2_21 -->
例 2.21 \(\ln(3+4i)=\ln5+i\arctan\frac{i}{3}+2k\pi i\) (\(k=0,\pm1,\pm2,\cdots\)).

（ii）对数函数的基本性质.

$$
\begin{array}{l} \mathrm{Ln} (z _ {1} z _ {2}) = \mathrm{Ln} z _ {1} + \mathrm{Ln} z _ {2}, \\ \mathrm{Ln} \frac {z _ {1}}{z _ {2}} = \mathrm{Ln} z _ {1} - \mathrm{Ln} z _ {2} \end{array} \left\{ \begin{array}{l} (z _ {1}, z _ {2} \neq 0, \infty). \end{array} \right. \tag{2.24}
$$

可以像在实数域中一样证明它们在复数域中成立。例如证明前一个。根据指数函数的加法定理，由恒等式

<!-- CROP: ex_2_22 -->
出来.

例2.22 求子

解 \(i = e^{i \ln i} = e^{i\left(\frac{\pi}{2}i + 2k\pi i\right)} = e^{-\frac{\pi}{2} - 2k\pi}\quad (k=0, \pm1, \pm2, \cdots)\)，且 \(i\) 的主值为 \(e^{-\frac{\pi}{2}}\).

例 2.23 求 \(2^{1+i}\).

<!-- CROP: ex_2_23 -->
例2.22求1.

解 \(i = e^{i \ln i} = e^{i\left(\frac{\pi}{2}i + 2k\pi i\right)} = e^{-\frac{\pi}{2} - 2k\pi}\quad (k=0, \pm1, \pm2, \cdots)\)，且 \(i\) 的主值为 \(e^{-\frac{\pi}{2}}\).

例 2.23 求 \(2^{1+i}\).

解 \(2^{1+i} = e^{(1+i)\ln 2} = e^{(1+i)(\ln 2 + \frac{1}{2k})} = e^{(\ln 2 - 2k\pi) + i(\ln 2 + \frac{1}{2k})}\)

\(= e^{(1 + \frac{1}{2k\pi})}(\cos \ln 2 + i\sin \ln 2), (k=0, \pm 1, \pm 2, \cdots)\),

且 \(2^{1+i}\) 的主值为 \(e^{2}(\cos \ln 2 + i\sin \ln 2)\).

## 5. 具有多个有限支点的情形

<!-- CROP: ex_2_24 -->
割线为边界的区域 \(G\) 内就能分出该函数的单值解析分支.因为，在 \(G\) 内变点 \(z\) 不能穿过支割线，也就不能单独绕任一个支点转一整周，函数就不可能在 \(G\) 内同一点取不同的值了.

（十）讨论函数

$$
w = f (z) = \sqrt [ n ]{P (z)} \tag{2.27}
$$

的支点，其中 \(P(z)\) 是任意的 \(N\) 次多项式，

$$
P (z) = A \left(z - a _ {1}\right) ^ {a _ {1}} \dots \left(z - a _ {m}\right) ^ {a _ {m}},
$$

\(a_{1}, a_{2}, \cdots, a_{m}\) 是 \(P(z)\) 的一切相异零点. \(\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}\) 分别是它们的重数，满足

$$
\alpha_ {1} + \alpha_ {2} + \dots + \alpha_ {m} = N.
$$

<!-- CROP: ex_2_25 -->
$$
f (z _ {2}) = | f (z _ {2}) | \mathrm{e} ^ {\mathrm{i} \arg f (z _ {2})} = | f (z _ {2}) | \mathrm{e} ^ {\mathrm{i} [ \arg f (z _ {2}) - \arg f (z _ {1}) + \arg f (z _ {1}) ]},
$$

即

$$
f (z _ {2}) = | f (z _ {2}) | \mathrm{e} ^ {\mathrm{i} \Delta_ {C} \arg f (z)} \cdot \mathrm{e} ^ {\mathrm{i} \arg f (z _ {1})}, \tag{2.28}
$$

其中 \(\Delta_{C}\arg f(z)\) 与 \(\arg f(z_{1})\) 的取值无关，\(\arg f(z_{1})\) 可以相差 \(2\pi\) 的整倍数.

当初值 \(f(z_{1})\) 取定时，(2.28)就是终点(或动点)\(z_{2}\)的单值函数，故(2.28)就是此单值解析分支的表达式.

例 2.25 试证 \(f(z)=\sqrt[3]{z(1-z)}\) 在将 \(z\) 平面适当割开后能分出三个单值解析分支，并求出在点 \(z=2\) 取负值的那个分支在 \(z=i\) 的值.

解 （1）由例 2.24，我们已经知道 \(f(z)\) 的支点是 \(0,1,\infty\).

收，平而没无定轨从0到1制开，再没色虚轨制开(如图2.14)，这样就保证了变点

<!-- CROP: ex_2_26 -->
即

$$
\ln f (z _ {2}) = \ln | f (z _ {2}) | + \mathrm{i} \Delta_ {C} \arg f (z) + \mathrm{i} \arg f (z _ {1}), \tag{2.29}
$$

其中 \(C\) 是一条连接起点 \(z_{1}\) 和终点 \(z_{2}\) 且不穿过支割线的简单曲线；\(\arg f(z_{1})\) 表示符合条件的那一支在起点 \(z_{1}\) 之值

$$
\ln f (z _ {1}) = \ln | f (z _ {1}) | + \mathrm{i} \arg f (z _ {1})
$$

的虚部，是一个确定的值.

(2.29)就是此单值解析分支的表达式(当视 \(x_{2}\) 为 \(G\) 内的动点时).

例 2.26 试证  \( \mathrm{Ln}(1-z^{2}) \)  在割去“从 -1 到 i 的直线段”“从 i 到 1 的直线段”与射线“x=0 且  \( y \geqslant 1 \) ”的 z 平面内能分出单值解析分支，并求 z=0 时等于零的那一支在 z=2 的值。

解 (1) \( \ln(1-x^{2}) \) 的支点为 \( x=\pm1 \) 及 \( \infty \)

<!-- CROP: ex_2_27 -->
于是

$$
\operatorname{Arcosh} z = \mathrm{Ln} (z + \sqrt {z ^ {2} - 1}). \tag{2.33}
$$

同理，可得

$$
\operatorname{Arsinh} z = \operatorname{Ln} (z + \sqrt {z ^ {2} + 1}) \tag{2.34}
$$

和

$$
\operatorname{Artanh} z = \frac {1}{2} \mathrm{Ln} \frac {1 + z}{1 - z}. \tag{2.35}
$$

公式(2.33)、(2.34)和(2.35)都是无穷多值的，且公式(2.33)和(2.34)中的根式是二值的.

所有这些函数分成单值解析分支的方法，与前面所用的讨论方法是类似的，也要

<!-- CROP: ex_2_28 -->
例 2.27 求 Arcsin 2.

解 由公式(2.31)，

$$
\begin{array}{l} \arcsin 2 = - i \ln (2 i \pm \sqrt {3} i) = - i \ln \left[ 2 \pm \sqrt {3} i \right] \\ = - i \left[ \ln (2 \pm \sqrt {3}) + \frac {\pi}{2} i + 2 k \pi i \right] \\ = \frac {\pi}{2} - i \ln (2 \pm \sqrt {3}) + 2 k \pi \\ = \left(\frac {1}{2} + 2 k\right) \pi - i \ln (2 \pm \sqrt {3}) (k = 0, \pm 1, \pm 2, \dots). \\ \end{array}
$$

