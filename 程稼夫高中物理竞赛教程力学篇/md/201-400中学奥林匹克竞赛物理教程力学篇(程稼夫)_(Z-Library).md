速度从零到 $v_{0}$ ，需时

$$
t ^ {\prime} = \frac {v _ {0}}{\mu g}\tag{④}
$$

从 $v_{0}$ 到 u 需时 $t''$ ，现在求 $t''$ 。

如果忽略一切能量耗损,全部用于增加汽车速度,在汽车速度达到 $v_{0}$ 后,根据动能定理,在相同时间 $t''$ 内,汽车发动机做的功 W 等于汽车动能的增量 $\Delta E_{k}$ ,有

$$
W = \Delta E _ {\mathrm{k}}
$$

即

$$
P \cdot t ^ {\prime \prime} = \frac {1}{2} m u ^ {2} - \frac {1}{2} m v _ {0} ^ {2}
$$

$$
t ^ {\prime \prime} = \frac {m}{2 P} (u ^ {2} - v _ {0} ^ {2})\tag{⑤}
$$

所以，汽车速度达 u 所需总时间 $t_{2}$ 为

$$
\begin{array}{r l} t _ {2} = & t _ {\text {总}} = t ^ {\prime} + t ^ {\prime \prime} = \frac {v _ {0}}{\mu g} + \frac {m}{2 P} (u ^ {2} - v _ {0} ^ {2}) \\ & = \frac {P}{m \mu^ {2} g ^ {2}} + \frac {m u ^ {2}}{2 P} - \frac {P}{2 m \mu^ {2} g ^ {2}} = \frac {m u ^ {2}}{2 P} + \frac {P}{2 m \mu^ {2} g ^ {2}} \end{array}
$$

其中已利用 $v_{0}=\frac{P}{\mu mg}$ 。

## 5.2 动能定理

## 5.2.1 质点动性定理

根据质点运动中满足的牛顿第二定律

$$
F = m \frac {\mathrm{d} \boldsymbol {v}}{\mathrm{d} t}
$$

两边分别点乘无限小位移 $\mathrm{d}r$ ，变为

$$
\boldsymbol {F} \cdot \mathrm{d} \boldsymbol {r} = m \frac {\mathrm{d} \boldsymbol {v}}{\mathrm{d} t} \cdot \mathrm{d} \boldsymbol {r} = m \mathrm{d} \boldsymbol {v} \cdot \boldsymbol {v}
$$

利用 $\pmb{v} \cdot \mathrm{d}\pmb{v} = \frac{1}{2}\mathrm{d}(v^2)$ ，改写为

$$
\boldsymbol {F} \cdot \mathrm{d} \boldsymbol {r} = \mathrm{d} \left(\frac {1}{2} m v ^ {2}\right)\tag{5.9}
$$

其中 F 为作用在质点上的合外力。在质点作有限位移时，合外力 F 对质点做的总功等于一路上质点增加的总动能，即

$$
A = \sum_ {l} F \cdot \mathrm{d} r = \frac {1}{2} m v ^ {2} - \frac {1}{2} m v _ {0} ^ {2} = E _ {\mathrm{k}} - E _ {\mathrm{k0}}\tag{5.10}
$$

其中 $\sum_{i}$ 表示沿着质点移动路径求和。这就是质点动能定理。

这条定理本质上是能量守恒在牛顿力学范畴内的一种表述。它告诉我们，一个质点系统如果与外界无相互作用,即既不输入能量,又不输出能量,系统(质点)必定能量(动能)不变。如果与外界有相互作用,外界将通过力对系统做功,导致向系统(质点)输入(或输出)能量,其结果必然使系统(质点)能量(动能)改变,动能的时间变化率等于外力传递给系统的功率,或者动能的增量等于外力做的功。

## 5.2.2 质点系动能定理

单质点动能定理阐明了在合外力作用下，质点沿空间某一路径运动后其动能变化的规律。这是力的空间积累效应。现把这一结论推广到一般质点系的情况。

设一个由 N 个质点组成的系统, 系统内每个质点都有一个动能定理, 作用在质点上的力, 既可以是内力, 也可以是外力。令 $f_{ij}$ 为系统内第 j 个质点对第 i 个质点的作用力, 显然 $f_{ii} = 0$ ; 又令 $F_{i}$ 为系统外其它物体对系统内第 i 个质点的合作用力。写出系统内第 i 个质点的动能定理, 即

$$
\sum_ {l _ {i}} \boldsymbol {F} _ {i} \cdot \mathrm{d} \boldsymbol {r} _ {i} + \sum_ {l _ {i}} \sum_ {j = 1} ^ {N} f _ {i j} \cdot \mathrm{d} \boldsymbol {r} _ {i} = \frac {1}{2} m _ {i} v _ {i} ^ {2} - \frac {1}{2} m _ {i} v _ {i 0} ^ {2}
$$

N 个质点，共 N 个方程， $i=1,2,\cdots,N$ 。把这 N 个方程的左、右两边分别相加，得到

$$
A ^ {\text {外}} + A ^ {\text {内}} = E _ {\mathrm{k}} - E _ {\mathrm{k0}}\tag{5.11}
$$

其中 $A^{\text{外}} = \sum_{i=1}^{N} A_i^{\text{外}}, A^{\text{内}} = \sum_{i=1}^{N} A_i^{\text{内}}$ 。

上式表示作用于质点系所有外力做功之和加上所有内力做功之和等于质点系总动能的增量。此式被称为质点系动能定理。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/80a11e7147248fc42a1e6e3bba3ef0d53c970ae0583ead80ae7170d318c5999e.jpg)


这里应特别指出：

（i）质点系的内力对质点系总动量的改变没有贡献，这是因为成对出现的作用力和反作用力大小相等、方向相反，作用时间总是相等的，故每一对作用力和反作用力的矢量和均为零，内力冲量总和为零。


图5-2


（ii）质点系中内力一般会改变系统的总动能。利用图5-2中所示的矢量图，i和j是系统内任选的一对质点，两者间的作用力

和反作用力分别为 $f_{ij}$ 和 $f_{ji}$ ，其大小相等，方向相反，即

$$
f _ {i j} = - f _ {j i}
$$

两者的位矢分别为 $r_{i}$ 、 $r_{j}$ ，系统运动中这两质点的元位移分别为 $dr_{i}$ 、 $dr_{j}$ 。写出 i、j 两质点间的作用力和反作用力的元功之和为

$$
f _ {i j} \cdot \mathrm{d} r _ {i} + f _ {j i} \cdot \mathrm{d} r _ {j} = f _ {i j} (\mathrm{d} r _ {i} - \mathrm{d} r _ {j}) = f _ {i j} \cdot \mathrm{d} r _ {i j}
$$

其中 $\mathrm{d}\pmb{r}_{ij} = \mathrm{d}\pmb{r}_i - \mathrm{d}\pmb{r}_j$ ，为 $i,j$ 两质点的相对位移。这个相对位移矢量通常有两个分量，即

$$
(\mathrm{d} \pmb {r} _ {i j}) _ {r} \pmb {e} _ {r} \quad \text {和} \quad (\mathrm{d} \pmb {r} _ {i j}) _ {\theta} \pmb {e} _ {\theta}
$$

其中 $e_r$ 为沿 $f_{ij}$ 方向的单位矢量， $e_\theta$ 为垂直于 $f_{ij}$ 方向的单位矢量。所以通常有

$$
f _ {i j} \cdot \mathrm{d} r _ {i j} = f _ {i j} (\mathrm{d} r _ {i j}) _ {r} \neq 0
$$

这表示作为作用力和反作用力的一对内力做功之和不为零，即内力做功可以改变系统动能。但有一例外，如果质点系是一个刚体，其内力做功之和必为零，内力做功不能改变系统动能。这是因为刚体在运动中，刚体内任意两点之间的距离保持不变，在上式中 $(\mathrm{d}\pmb{r}_{ij})_r = 0$ ，则沿任意两质点连线方向的一对作用力和反作用力所做元功之和为零。

【练习 5-7】如图 5-练 7(a) 所示，一物以一定初速 $v_{0}$ 沿斜面向上运动，此物在斜面上的最大位移与斜面倾角的关系由图 5-练 7(b) 中曲线给出。试求 $\theta$ 为多大时，x 值最小。设各种 $\theta$ 条件下，物体运动中的摩擦系数不变，取 g=10 米·秒 $^{-2}$ 。

分析与解 从图(b)中知, $\theta=0^{\circ}$ 时, $x_{0}=\frac{5\sqrt{3}}{4}$ 米,说明物体运动中必受摩擦阻力。设摩擦系数为 $\mu$ ,则此时摩擦力大小为 $\mu mg$ ,加速度大小为 $\mu g$ 。由运动学方程

$$
v _ {0} ^ {2} = 2 \mu g x _ {0}
$$

其中 $x_0 = \frac{5\sqrt{3}}{4}$ 米。解出摩擦系数用 $v_{0}$ 表示的表达式为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/4ba3b0c0b1ecb690994cff7cbaf9d963ad4cc0222ca1dc10dadb2f4afd91aed5.jpg)


$$
\mu = \frac {v _ {0} ^ {2}}{2 g x _ {0}}\tag{①}
$$


(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/777da52955425d09f7580c2dc868585edc253fb3acdf4926cec8bd842172cb61.jpg)



图5-练7


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1f66660ab24eee110907f686d4e0a15d3352cd253933884ad70721108ec86fb9.jpg)



(c)


从图 5-练 7(b) 中又可看出, $\theta=90^{\circ}$ 时,即竖直上抛,达高度 h=5/4 米,得

$$
v _ {0} = \sqrt {2 g h}\tag{②}
$$

联立①和②式，得

$$
\mu = \frac {h}{x _ {0}} = \frac {\sqrt {3}}{3}\tag{③}
$$

对于任意一个 $\theta$ 角，利用动能定理得对应的最大位移 $x$ 满足的关系式

$$
\frac {1}{2} m v _ {0} ^ {2} = m g x \sin \theta + \mu m g x \cos \theta
$$

解得

$$
\begin{array}{r l} x & = \frac {v _ {0} ^ {2}}{2 g (\sin \theta + \mu \cos \theta)} = \frac {h}{\sin \theta + \mu \cos \theta} \\ & = \frac {h}{\sqrt {1 + \mu^ {2}} (\sin \theta \cos \varphi + \cos \theta \sin \varphi)} = \frac {h}{\sqrt {1 + \mu^ {2}} \sin (\theta + \varphi)} \end{array}\tag{④}
$$

其中 $\varphi$ 如图5-练7(c)所示。由此式知，当 $\sin (\theta +\varphi) = 1$ 时， $x$ 取极小值（即为我们所求的最小值），即

$$
x = \frac {h}{\sqrt {1 + \mu^ {2}}} = \frac {h}{\sqrt {1 + \frac {1}{3}}} = \frac {\sqrt {3}}{2} h \approx 1. 0 8 (\text {米})
$$

对应的 $\theta$ 为

$$
\theta = \frac {\pi}{2} - \varphi = \frac {\pi}{2} - \arctan \mu = \frac {\pi}{2} - \frac {\pi}{6} = \frac {1}{3} \pi
$$

其中， $\tan \varphi = \mu$ 可由图5-练7(c)中得到。

【练习 5-8】如图 5-练 8 所示,一人手持质量为 m 的小球乘坐在热气球下的吊篮里。气球、吊篮和人总质量为 M。整个系统静止在空中。突然,人将小球急速上抛,经过时间 t 后小球又返回人手。设人手在抛接球时相对吊篮的位置不变。试求人在抛球过程中对系统做了多少功。

分析与解 设人将小球急速上抛, 小球刚被抛出的向上速度为 v, 与此同时 M 向下的速度为 V, 则人在抛球过程中对系统做的功为

$$
A = \frac {1}{2} m v ^ {2} + \frac {1}{2} M V ^ {2}\tag{①}
$$

下面分别求式①中的 v 和 V。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/e32d059470af23e43c59e9122a779d320545df91be437ae8ae24da190b89ff5a.jpg)


人将小球急速抛出后,依动量守恒定律,v 和 V 满足

$$
m v = M V\tag{②}
$$

以抛出点为坐标原点,取向上为坐标轴 y 的正向。在此坐标下,M 的初速为 -V, 受到合力 mg, 加速度为 $\frac{mg}{M}$ , 运动方程为


图5-练8


$$
Y _ {M} = - V t + \frac {1}{2} \left(\frac {m g}{M}\right) t ^ {2}\tag{③}
$$

在同样的坐标下，m 的初速为 v，受力 - mg，加速度为 - g，运动方程为

$$
Y _ {m} = v t - \frac {1}{2} g t ^ {2}\tag{④}
$$

在 $t$ 时刻，若 $Y_{M} = Y_{m} = 0$ ，就是小球返回人手的位置。所以

$$
v = \frac {1}{2} g t\tag{⑤}
$$

$$
V = \frac {1}{2} \left(\frac {m}{M}\right) g t\tag{⑥}
$$

其中 t 是题中所给的时间。代入方程①, 得到人对系统做的功为

$$
A = \frac {1}{2} m \left(\frac {1}{2} g t\right) ^ {2} + \frac {1}{2} M \left[ \frac {1}{2} \left(\frac {m}{M}\right) g t \right] ^ {2} = \frac {m (M + m)}{8 M} g ^ {2} t ^ {2}\tag{⑦}
$$

【练习 5-9】水平桌面上有一光滑小孔，一根长为 2l、质量为 2m 的均匀柔绳穿过小孔，绳的一半伸长置于桌面上，另一半穿过小孔下垂，并保持静止。然后释放，让绳经小孔下垂运动。设绳与桌面间的摩擦系数为 $\mu$ 。求绳尾到桌上小孔时，绳的速度大小。

分析与解 若初始释放后,绳能经小孔下垂运动,必须满足

$$
m g > \mu m g
$$

即

$$
\mu <   1
$$

柔绳系统在运动过程中，除重力做功 $W_{g}$ 外，还有桌面摩擦力做功 $W_{f}$ 。求出 $W_{g}$ 和 $W_{f}$ 后，可利用动能定理得到柔绳的速度 v。

重力做功可利用柔绳质心下降距离表示,即

$$
\Delta h = l - \frac {1}{4} l = \frac {3}{4} l, \quad W _ {\mathrm{g}} = 2 m g \cdot \Delta h = \frac {3}{2} m g l
$$

摩擦力做负功，摩擦力在柔绳运动过程中，随着桌面上绳长的减小而减小。设单位长柔绳质量为 $\lambda, \lambda = m/l$ 。当柔绳向下位移为 x 时，尚在桌面上的绳长为 l - x，质量为 $\lambda(l - x)$ ，水平桌面作用在柔绳上的摩擦力的大小为

$$
f = \mu \lambda (l - x) g
$$

可见 $f$ 随 $x$ 增大(即绳在桌上部分减小)而线性地减小；当 $x = 0$ 时， $f(0) = \mu mg$ ；当 $x = l$ 时， $f(l) = 0$ 。所以从 $x = 0$ 到 $x = l$ 过程中摩擦力做功为

$$
W _ {f} = - \frac {1}{2} \mu m g l
$$

依动能定理,得

$$
W _ {g} + W _ {f} = \Delta \left[ \frac {1}{2} (2 m) v ^ {2} \right] = m v ^ {2}
$$

即

$$
\frac {3}{2} m g l - \frac {1}{2} \mu m g l = m v ^ {2}
$$

解得绳的速度为

$$
v = \sqrt {\left(\frac {3}{2} - \frac {1}{2} \mu\right) g l} = \frac {1}{2} \sqrt {\frac {(3 - \mu) g l}{2}}
$$

【练习5-10】如图5-练10所示，质量为 $M$ 、长为 $L$ 的木板，在光滑水平面上向右作匀速

直线运动,速度为 $V_{0}$ 。然后,在长木块右端无初速地放上一个质量为 m 的小物块(视作质点)。设 m 和 M 之间的摩擦系数为 $\mu$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/56cdbbc9e0a57093efe1e4e699e61bc0c9e2f7b8bdc4358dce46294df18a5018.jpg)


1) 若小物块置于木板后产生相对滑动，并从木板左端滑落。求：此过程中系统损失的机械能、小物块在木板上运动的时间、小物块脱离木板时的速度大小以及 $V_{0}$ 的大小应满足的条件。

图5-练10

2) 若小物块在木板上向左滑行一段距离后,仍停留在木板上(未滑落)。求小物块在木板上滑行的距离、过程中系统损失的机械能以及木板的最小长度。

分析与解一 1) 应用动力学方程讨论。

在地面参照系中，取向右为正向。小物块和木板的加速度分别为

$$
a _ {m} = \mu g\tag{①}
$$

$$
a _ {M} = - \frac {1}{M} \mu m g\tag{②}
$$

$m$ 相对 $M$ 的相对加速度为

$$
a _ {m} ^ {\prime} = a _ {m} - a _ {M} = \mu g \left(1 + \frac {m}{M}\right)\tag{③}
$$

$m$ 相对 $M$ 的初速度为

$$
v _ {m 0} ^ {\prime} = - V _ {0}\tag{④}
$$

小物块从木板左端滑出,则 m 在 M 上的相对位移为 -L 。根据上述各量可以在木板参照系中写出运动学方程

$$
v _ {m} ^ {\prime 2} - v _ {m 0} ^ {\prime 2} = 2 a _ {m} ^ {\prime} \circ (- L)
$$

其中 $v_{m}^{\prime}$ 为小物块滑离木板时的相对速度, 方向向左, 得

$$
v _ {m} ^ {\prime} = - \sqrt {V _ {0} ^ {2} - 2 \mu g L \left(1 + \frac {m}{M}\right)}\tag{⑤}
$$

小物块在木板上滑行的时间 t 满足

$$
\begin{array}{l} v _ {m} ^ {\prime} = v _ {m 0} ^ {\prime} + a _ {m} ^ {\prime} t \\ t = \frac {v _ {m} ^ {\prime} - v _ {m 0} ^ {\prime}}{a _ {m} ^ {\prime}} = \frac {1}{\mu g (M + m)} \left[ M V _ {0} - \sqrt {M ^ {2} V _ {0} ^ {2} - 2 \mu g M L (M + m)} \right] \end{array}\tag{⑥}
$$

$M$ 在 $t$ 时刻的速度 $V$ 为

$$
V = V _ {0} + a _ {M} t = V _ {0} - \frac {m}{M (M + m)} \left[ M V _ {0} - \sqrt {M ^ {2} V _ {0} ^ {2} - 2 \mu g M L (M + m)} \right]
$$

m 在 t 时刻对地的速度(即滑离 M 时的速度) v 为

$$
v = v _ {m} ^ {\prime} + V = \frac {M V _ {0}}{M + m} - \frac {1}{M + m} \sqrt {M ^ {2} V _ {0} ^ {2} - 2 \mu g M L (M + m)}\tag{⑦}
$$

为使 $v$ 有实数解，应满足 $M^2 V_0^2 - 2\mu gML(M + m) \geqslant 0$ ，得 $V_0$ 应满足的条件

$$
V _ {0} \geqslant \sqrt {\frac {2 \mu g L (M + m)}{M}}\tag{⑧}
$$

系统损失的机械能等于一对摩擦力做的功，它等于摩擦力大小与相对位移的乘积，即

$$
\mid \Delta E \mid = \mu m g L\tag{⑨}
$$

2）设小物块在木板上向左滑行的距离为 S，当向右取为正向时，滑行的相对位移为

$$
x ^ {\prime} = - S
$$

再利用相对加速度式③、相对初速度式④，以及相对末速度为零(停在木板上)，写出 S 满足的关系式

$$
\begin{array}{l} 0 - v _ {m 0} ^ {\prime 2} = 2 a _ {m} ^ {\prime} (- S) \\ S = \frac {v _ {m 0} ^ {\prime 2}}{2 a _ {m} ^ {\prime}} = \frac {M V _ {0 , m} ^ {2}}{2 \mu g (M + m)} \end{array}\tag{⑩}
$$

这个 $S$ 等于木板的最小长度。

整个过程中损失的机械能为

$$
\mid \Delta E \mid = \mu m g S = \frac {m M V _ {0} ^ {2}}{2 (M + m)}\tag{⑪}
$$

分析与解二 这种解法只讨论第1)小题。利用系统水平动量守恒、动能定理以及小物块运动的动量定理，即

$$
M V _ {0} = M V + m v\tag{⑫}
$$

$$
- \mu m g L = \left(\frac {1}{2} M V ^ {2} + \frac {1}{2} m v ^ {2}\right) - \frac {1}{2} M V _ {0} ^ {2}\tag{⑬}
$$

$$
\mu m g t = m v\tag{⑭}
$$

其中 $V$ 和 $v$ 是小物块滑离木板时，木板和小物块的速度。由式⑬知，整个过程中系统损失的机械能为

$$
\mid \Delta E \mid = \mu m g L
$$

即式⑨,再联立式⑫和⑬,消去 V 整理得

$$
(M m + m ^ {2}) v ^ {2} - 2 m M V _ {0} v + 2 \mu m M g L = 0
$$

解出 $v$ ，得

$$
v = \frac {1}{M + m} \left[ M V _ {0} \pm \sqrt {M ^ {2} V _ {0} ^ {2} - 2 \mu g M L (M + m)} \right]
$$

小物块能够从木板滑落，v 应有实数解，所以

$$
M ^ {2} V _ {0} ^ {2} \geqslant 2 \mu g M L (M + m)
$$

$V_{0}$ 应满足条件

$$
V _ {0} \geqslant \sqrt {\frac {2 \mu g L (M + m)}{M}}
$$

又因为小物块所能达到的最大速度应为 $v_{max} = V$ ，根据方程⑫，得到

$$
v _ {\max} = \frac {M}{M + m} V _ {0}
$$

因此，在 $v$ 的实数解中，只能取

$$
v = \frac {1}{M + m} \left[ M V _ {0} - \sqrt {M ^ {2} V _ {0} ^ {2} - 2 \mu g M L (M + m)} \right]
$$

这就是小物块滑离木板时的速度。与式⑧相同。

由式⑭可得小物块在木板上滑行的时间

$$
t = \frac {1}{\mu g (M + m)} \left[ M V _ {0} - \sqrt {M ^ {2} V _ {0} ^ {2} - 2 \mu g M L (M + m)} \right]
$$

与式⑥相同。

【练习 5-11】池塘中一只青蛙停在一叶静止的、圆形荷叶中央。青蛙质量为 m，荷叶质量为 M，半径为 R。

1）若青蛙能够一次跳离荷叶，那么青蛙至少应做多少功？

2) 若青蛙从此荷叶中央起跳,正好跳落在紧挨着的另一叶完全相同的荷叶中央,随之一起向前滑动。试求机械能损失与青蛙所做功的比值。

设青蛙跳离或跳落荷叶时，荷叶均不产生竖直方向运动，荷叶只能在水面无阻力地滑动。

分析与解 1) 设青蛙起跳后瞬间相对地面的水平速度分量和竖直向上速度分量分别为 $v_{x}$ 和 $v_{y}$ , 而荷叶后退速度为 $v$ , 则跳起过程中青蛙做的功为

$$
W = \frac {1}{2} M v ^ {2} + \frac {1}{2} m \left(v _ {x} ^ {2} + v _ {y} ^ {2}\right)\tag{①}
$$

利用水平方向动量守恒定律, $v_{x}$ 和v满足关系

$$
m v _ {x} = M v\tag{②}
$$

在荷叶参照系中,青蛙跳起后的相对 x 分量速度为

$$
v _ {x} ^ {\prime} = v _ {x} + v
$$

根据题文要求,水平方向相对位移满足

$$
x ^ {\prime} \geqslant R
$$

又

$$
x ^ {\prime} = (v _ {x} + v) t = \frac {2 v _ {y}}{g} (v _ {x} + v)
$$

所以

$$
R \leqslant \frac {2 v _ {y}}{g} (v _ {x} + v) \quad \text {即} \quad v _ {y} \geqslant \frac {g R}{2 (v _ {x} + v)} = \frac {M g R}{2 v _ {x} (M + m)}\tag{③}
$$

计算中利用了可从方程②导得的结论 $v_{x} + v = \frac{M + m}{M} v_{x}$ 。联立方程①～③，得

$$
W \geqslant \frac {m (M + m)}{2 M} v _ {x} ^ {2} + \frac {m M ^ {2} g ^ {2} R ^ {2}}{8 (M + m) ^ {2} v _ {x} ^ {2}}\tag{④}
$$

利用

$$
A + B \geqslant 2 \sqrt {A B} (A, B \text {为正量})
$$

改写式④, 即

$$
W \geqslant 2 \sqrt {\frac {m (M + m)}{2 M} v _ {x} ^ {2} \cdot \frac {m M ^ {2} g ^ {2} R ^ {2}}{8 (M + m) ^ {2} v _ {x} ^ {2}}} = \frac {1}{2} \sqrt {\frac {m ^ {2} M}{M + m}} g R\tag{⑤}
$$

因此，青蛙为跳出荷叶，至少应做的功为

$$
W _ {\min} = \frac {1}{2} \sqrt {\frac {m ^ {2} M}{M + m}} g R
$$

2）为了便于处理，我们把青蛙起跳后瞬间相对地面的速度分量 $v_{x}$ 和 $v_{y}$ ，改为相对地面的速率 $v_{0}$ 和起跳方向和水平方向夹角 $\theta$ 。因此，青蛙落到 2R 处的紧邻荷叶中心，满足射程表达式

$$
2 R = \frac {2 v _ {0} ^ {2} \sin \theta \cos \theta}{g} = \frac {v _ {0} ^ {2} \sin 2 \theta}{g}
$$

可得起跳速率表达式

$$
v _ {0} = \sqrt {\frac {2 g R}{\sin 2 \theta}}\tag{⑥}
$$

依起跳前后水平方向动量守恒,荷叶后退速度 v 满足

$$
M v = m v _ {0} \mathrm{cos} \theta \quad \text {即} \quad v = \frac {m}{M} v _ {0} \mathrm{cos} \theta\tag{⑦}
$$

青蛙落到紧邻荷叶中心后，设青蛙与此荷叶的共同水平速度为 V，则再次利用水平方向动量守恒定律

$$
m v _ {0} \mathrm{cos} \theta = (M + m) V \quad \text {即} \quad V = \frac {m}{M + m} v _ {0} \mathrm{cos} \theta\tag{⑧}
$$

青蛙做功为

$$
W = \frac {1}{2} M v ^ {2} + \frac {1}{2} m v _ {0} ^ {2} = \frac {m}{2 M} v _ {0} ^ {2} (m \cos^ {2} \theta + M)\tag{⑨}
$$

损失的机械能为

$$
\Delta E = W - \frac {1}{2} M v ^ {2} - \frac {1}{2} (M + m) V ^ {2}
$$

将式⑦、⑧、⑨分别代入，得

$$
\Delta E = \frac {m v _ {0} ^ {2}}{2 (M + m)} (m \sin^ {2} \theta + M)
$$

所求比值为

$$
\frac {\Delta E}{W} \stackrel {.} {=} \frac {M (m \sin^ {2} \theta + M)}{(M + m) (m \cos^ {2} \theta + M)}\tag{⑩}
$$

因为

$$
0 <   \theta <   \frac {\pi}{2}
$$

所以

$$
\left(\frac {M}{M + m}\right) ^ {2} <   \frac {\Delta E}{W} <   1\tag{⑪}
$$

## 5.2.3 柯尼希定理和资用能

一个质点系,在不同参照系中的动能将有不同的值。此处讨论质点系在参照系 S 与另一个相对作平动运动的质心参照系 $S'$ 中动能间的关系。

## (1) 柯尼希定理

设质点系中第 $i$ 个质点在 $S$ 系和 $S'$ 系中的速度分别为 $\pmb{v}_i$ 和 $\pmb{v}_i', S'$ 系相对 $S$ 系的平动速度为 $u$ , 则按照伽利略速度变换, 有关系

$$
\boldsymbol {v} _ {i} = \boldsymbol {v} _ {i} ^ {\prime} + \boldsymbol {u}
$$

质点系在参照系 $S$ 中的动能 $E_{\mathrm{k}}$ 为

$$
\begin{array}{r l} E _ {\mathrm{k}} & = \sum_ {i} \frac {1}{2} m _ {i} v _ {i} ^ {2} = \sum_ {i} \frac {1}{2} m _ {i} \boldsymbol {v} _ {i} \cdot \boldsymbol {v} _ {i} = \sum_ {i} \frac {1}{2} m _ {i} (\boldsymbol {v} _ {i} ^ {\prime} + \boldsymbol {u}) \cdot (\boldsymbol {v} _ {i} ^ {\prime} + \boldsymbol {u}) \\ & = \sum_ {i} \frac {1}{2} m _ {i} v _ {i} ^ {\prime 2} + \sum_ {i} \frac {1}{2} m _ {i} u ^ {2} + \sum_ {i} m _ {i} \boldsymbol {v} _ {i} ^ {\prime} \cdot \boldsymbol {u} \\ & = E _ {\mathrm{k}} ^ {\prime} + \frac {1}{2} M u ^ {2} + (\sum_ {i} m _ {i} \boldsymbol {v} _ {i} ^ {\prime}) \cdot \boldsymbol {u} \end{array}\tag{5.12}
$$

我们讨论的平动参照系 $S'$ 是质心系（这是我们所关心的！），则 $\pmb{u} = \pmb{v}_{\mathrm{C}}$ （质心在 $S$ 系中的速度），又

$$
\sum m _ {i} \boldsymbol {v} _ {i} ^ {\prime} = M \boldsymbol {v} _ {\mathrm{C}} ^ {\prime} = 0
$$

这是因为质心系中质心的速度 $(\pmb{v}_{\mathrm{C}}^{\prime})$ 始终为零的缘故。于是得到

$$
E _ {\mathrm{k}} = E _ {\mathrm{k}} ^ {\prime} + \frac {1}{2} M v _ {\mathrm{C}} ^ {2} = E _ {\mathrm{k}} ^ {\prime} + E _ {\mathrm{kC}}\tag{5.13}
$$

此式表明，质点系在某参照系中的动能等于质心系中的动能 $(E_{\mathrm{k}}^{\prime})$ 加上随质心整体平动的质心动能 $E_{\mathrm{kC}}$ 。这个结论称为柯尼希定理。这条定理的正确性与质心系是不是惯性系无关。

柯尼希定理对于由两质点构成的质点系的应用具有特别的重要性，讨论如下。

设两质点相对于参照系 S 和平动质心系 $S'$ 的速度分别为

$$
\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}; \quad \boldsymbol {v} _ {1} ^ {\prime}, \boldsymbol {v} _ {2} ^ {\prime}
$$

引入相对速度(这里是质点1相对于质点2的相对速度)

$$
\boldsymbol {u} = \boldsymbol {v} _ {1 2} = \boldsymbol {v} _ {1} - \boldsymbol {v} _ {2} = \boldsymbol {v} _ {1} ^ {\prime} - \boldsymbol {v} _ {2} ^ {\prime}\tag{5.14}
$$

考虑到质心系 $S'$ 是零动量参照系(即质心系中质点系的总动量必为零),有

$$
\boldsymbol {m} _ {1} \boldsymbol {v} _ {1} ^ {\prime} + \boldsymbol {m} _ {2} \boldsymbol {v} _ {2} ^ {\prime} = 0\tag{5.15}
$$

联立解得

$$
\boldsymbol {v} _ {1} ^ {\prime} = \frac {m _ {2}}{m _ {1} + m _ {2}} \boldsymbol {u}, \quad \boldsymbol {v} _ {2} ^ {\prime} = - \frac {m _ {1}}{m _ {1} + m _ {2}} \boldsymbol {u}\tag{5.16}
$$

由此写出二质点系统相对质心系 $S^{\prime}$ 的动能 $E_{\mathrm{k}}^{\prime}$ 与相对速度 $\pmb{u}$ 的关系式

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} m _ {1} v _ {1} ^ {\prime 2} + \frac {1}{2} m _ {2} v _ {2} ^ {\prime 2} = \frac {1}{2} \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} u ^ {2} = \frac {1}{2} \mu u ^ {2}\tag{5.17}
$$

其中

$$
\mu = \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}}\tag{5.18}
$$

称为约化质量(或称折合质量)。有时,我们把二质点系统在质心系中的动能称为相对动能,记为 $E_{kr}$ 。这是因为我们可以用相对速度给予表示。应注意的是,相对动能表达式中的质量应改用折合质量 $\mu$ ,而不是两质点中的某一个质点的质量。

利用二质点质心系中动能表达式(5.17)，再加柯尼希定理，可以得结论：由两个质点构成的质点系的总动能 $E_{\mathrm{k}}$ ，等于质心作整体平动运动的动能 $Mv_{\mathrm{C}}^{2} / 2 = E_{\mathrm{kC}}$ 与两质点的相对动能 $E_{\mathrm{kr}}$ 之和，即

$$
E _ {\mathrm{k}} = E _ {\mathrm{kC}} + E _ {\mathrm{kr}} = \frac {1}{2} M v _ {\mathrm{C}} ^ {2} + \frac {1}{2} \mu u ^ {2}\tag{5.19}
$$

## (2) 资用能

近代高能物理学为了研究微观粒子的结构和相互作用及其反应机制，需要用高能粒子去轰击靶中粒子，以便印证理论结果。为了揭示深层次的信息，粒子常常需要很高的能量。然而，在实验室参照系中的质心动能，反应前后不变，不参与粒子间反应，真正有用的能量只是高能粒子与靶粒子之间的相对动能 $E_{\mathrm{kr}}$ 。这部分对粒子间反应真正有用的相对动能又称资用能。若高能粒子与靶粒子（靶粒子近乎静止）质量相等，即 $m_1 = m_2 = m_0$ ，高能粒子入射速度为 $u$ ，则资用能为

$$
E _ {\mathrm{kr}} = \frac {1}{2} \mu u ^ {2} = \frac {1}{2} \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} u ^ {2} = \frac {1}{4} m _ {0} u ^ {2}
$$

即资用能只有总能量 $(m_0u^2 /2)$ 的一半。若按相对论计算，资用能所占的比例还要小得多。

现代加速器多采用对撞机的形式，两束高能粒子相向运动，加速到很高能量后进行对撞。若两束相同的粒子，加速达到的能量相同，那么实验室系便是两粒子系统的质心系， $E_{kc}=0$ ，即质心动能为零，全部能量都是资用能。1988年建成的北京正负电子对撞机BEPC，每束粒子可加速到能量2.2GeV，两束粒子对撞的相对动能 $E_{kr}$ 为 $2\times2.2GeV$ 。用单束粒子轰击静止靶粒子，要达到同样数值的资用能，在考虑相对论情况下，单束粒子的加速能量需高达 $1.9\times10^{4}GeV$ ，比对撞机加速的粒子能量高4个数量级。1989年建成的西欧联合核子中心的正负电子对撞机LEP，每束粒子可加速到50GeV。在LEP对撞机建成后不久，就利用它产生了 $Z^{\circ}$ 粒子，它是弱相互作用的媒介粒子之一。

【练习 5-12】如图 5-练 12 所示, 长为 l 的轻质悬线, 下端系一质量为 M 的砂袋, 初始静止。一颗质量为 m 的子弹以速度 $v_{0}$ 水平射向砂袋。子弹射入砂袋后一起绕绳上端悬挂点摆动，求最大摆动角。

分析与解 这里不用通常解法,而采用柯尼希定理对二质点系统的应用做个练习。

系统包括 m 和 M 两质点, 系统总动能为

$$
E _ {\mathrm{k}} = \frac {1}{2} m v _ {0} ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/95ec852e2daa1e6e962de4da004e363910e48bff865e4664571afcf6f6fe862c.jpg)


① 

图5-练12

质心系中系统动能为

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \mu v _ {0} ^ {2}\tag{②}
$$

式②中 $v_{0}$ 被看作两质点相对速度， $\mu$ 为折合质量。系统质心动能为

$$
E _ {\mathrm{kC}} = \frac {1}{2} m v _ {0} ^ {2} - \frac {1}{2} \mu v _ {0} ^ {2} = \frac {m ^ {2}}{2 (M + m)} v _ {0} ^ {2}\tag{③}
$$

此处已利用 $\mu = \frac{Mm}{M + m}$ 。根据题意，子弹射入砂袋，损耗了 $E_{\mathrm{k}}^{\prime}$ ，只剩 $E_{\mathrm{kC}}$ 。利用机械能守恒，写出最大摆动角 $\theta_0$ 满足的关系式

$$
E _ {\mathrm{kC}} = (M + m) g l \left(1 - \cos \theta_ {0}\right)
$$

解得

$$
\cos \theta_ {0} = 1 - \frac {m ^ {2} v _ {0} ^ {2}}{2 (M + m) ^ {2} g l}
$$

【练习 5-13】如图 5-练 13 所示, 在光滑的水平桌面上, 质量为 M 的框架内有一弹簧, 一

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6b5b6d31f3489a7a6b69aebce0f550b9d10623c3fb1603ea2e642b2afa181e2b.jpg)



图5-练13


端被固定,弹性系数为 k。质量为 m 的小物体,以速度 $v_{0}$ 射向弹簧的自由端,压缩弹簧。求:弹簧的最大压缩量为多少?

分析与解 这里仍采用柯尼希定理对二体系统的应用做个练习。

系统是一个包括 $M$ 和 $m$ 的二体系统。质心系中系统的动能为

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \mu v _ {0} ^ {2} = \frac {M m}{2 (M + m)} v _ {0} ^ {2}
$$

当小物体压缩弹簧达最大压缩量 $\Delta x$ 时， $E_{k}^{\prime}$ 全部转变成弹性势能。所以

$$
E _ {k} ^ {\prime} = \frac {1}{2} k (\Delta x) ^ {2}
$$

联立得到弹簧的最大压缩量为

$$
\Delta x = \sqrt {\frac {M m}{k (M + m)}} v _ {0}
$$

【练习 5-14】在水平地面上有一个竖直放置的半径为 r、质量为 m 的匀质圆环，圆环在自身平面内沿平直轨道作纯滚动，环心作速度大小为 v 的匀速直线运动，求此运动圆环的动能。

分析与解一 圆环是一个质点系,第一种求法采用逐点求和法。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/95c5f969b36a66103cde933ee51f23936b52db8de90b04d66c816017094be6aa.jpg)


利用图 5-练 14, 给出圆环纯滚动条件, 即


图5-练14


$$
v = r \omega\tag{①}
$$

并在图中过环心 O 任作一条直径 AB，在环上 A、B 两处分别取弧元 $\Delta l_{A}$ 、 $\Delta l_{B}$ ，且 $\Delta l_{A} = \Delta l_{B} = \Delta l$ ，质量为 $\Delta m_{A} = \Delta m_{B} = \frac{\Delta l}{2\pi r} m$ ，两弧元的运动均可看成随环心平动和绕环心转动这两个分运动的叠加。两弧元的运动速度如图 5-练 14 所示，分别为 $v_{A}$ 、 $v_{B}$ ，易得

$$
v _ {A} ^ {2} = v ^ {2} + (r \omega) ^ {2} + 2 v (r \omega) \cos \theta\tag{②}
$$

$$
v _ {B} ^ {2} = v ^ {2} + (r \omega) ^ {2} - 2 v (r \omega) \cos \theta\tag{③}
$$

利用式①、②、③，写出运动圆环的动能为

$$
\begin{array}{r l} E _ {\mathrm{k}} & = \sum \left(\frac {1}{2} \triangle m _ {A} v _ {A} ^ {2} + \frac {1}{2} \triangle m _ {B} v _ {B} ^ {2}\right) \\ & = \sum \frac {1}{2} \cdot \frac {m}{2 \pi r} \Delta l \left\{\left[ v ^ {2} + (r \omega) ^ {2} + 2 v (r \omega) \cos \theta \right] + \left[ v ^ {2} + (r \omega) ^ {2} - 2 v (r \omega) \cos \theta \right] \right\} \\ & = \sum \frac {m}{4 \pi r} \Delta l \cdot 4 v ^ {2} = \frac {m v ^ {2}}{\pi r} \cdot \pi r = m v ^ {2} \end{array}
$$

分析与解二 利用柯尼希定理,直接写出作纯滚动圆环的动能为

$$
E _ {\mathrm{k}} = E _ {\mathrm{k}} ^ {\prime} + E _ {\mathrm{kC}}
$$

本题中

$$
E _ {\mathrm{kC}} = \frac {1}{2} m v ^ {2}, \quad E _ {\mathrm{k}} ^ {\prime} = \sum_ {i} \frac {1}{2} m _ {i} (r \omega) ^ {2} = \frac {1}{2} m v ^ {2}
$$

得运动圆环的总动能为

$$
E _ {\mathrm{k}} = m v ^ {2}
$$

【练习5-15】光滑水平面上有一质量为 $M$ 的小车，车里有一平台，平台上有一质量为 $m$ 

的光滑小球,一根轻质弹簧一端固定在车后壁板上,弹簧被压缩并用线捆住,小球与弹簧自由端接触,如图5-练15所示。将小车固定,烧断线后,小球被弹出,飞出的水平距离 $OA=S_{1}$ 。若小车不固定,同样条件下烧断线后,小球弹出后在车内飞出的水平距离 $S_{2}$ 为多大?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/80b7ff7dade6d4163e8dca08c66d395317bc96c4368779f737775275849061e6.jpg)


分析与解 此题不难求解。在此利用二质点系统质心系中的动能定理，解法更显简洁。


图5-练15


小车固定时,对小球施以动能定理,得

$$
\text { 弹力做功 } = \frac {1}{2} m v _ {1} ^ {2}\tag{①}
$$

其中 $v_{1}$ 为小球离开弹簧瞬时(即弹簧自然长度)小球的速度大小。

当小车不固定时,依质心系中系统的动能定理,有关系

$$
\text { 弹力做功 } = \text { 质心系中动能的增量 } = \frac {1}{2} \mu v _ {\text { 相 }} ^ {2} = \frac {M m}{2 (M + m)} v _ {\text { 相 }} ^ {2}\tag{②}
$$

其中 $v_{相}$ 为小球离开弹簧瞬时小球相对小车的相对速度大小， $\mu$ 为折合质量， $\mu=\frac{Mm}{M+m}$ 。

联立式①和②，得

$$
v _ {1} ^ {2} = \frac {M}{M + m} v _ {\text {相}} ^ {2}
$$

又由于小球下落高度相同，平抛时间相同，所以

$$
\frac {S _ {2}}{S _ {1}} = \frac {v _ {\text {相}}}{v _ {1}} = \sqrt {\frac {M + m}{M}}
$$

即，在小车不固定条件下，小球在车内飞出的水平距离

$$
S _ {2} = \sqrt {\frac {M + m}{M}} S _ {1}
$$

【练习 5-16】动能为 $E_{0}$ 的 ${}^{4}He$ 核轰击静止的 ${}^{7}Li$ 核，作完全非弹性碰撞后成为复合核 ${}^{11}B, {}^{11}B$ 进一步分裂为 ${}^{10}B$ 和中子 ${}^{1}n$ 。上述核反应过程需消耗能量 Q=2.8MeV。反应方程为

$$
{ } ^ { 4 } \mathrm{He} + { } ^ { 7 } \mathrm{Li} \longrightarrow ( { } ^ { 1 1 } \mathrm{B} ) \longrightarrow { } ^ { 1 0 } \mathrm{B} + { } ^ { 1 } \mathrm{n} - 2 . 8 \mathrm{MeV}
$$

试求:上述核反应过程所需的 $E_{0}$ 的最小值是多少? 相应的中子动能为多大?(非相对论情形)

分析与解一 本题中的核反应可以看成一个碰撞问题。凡碰撞问题我们只需关心碰前的初态和碰后的末态，中间过程产生何物，我们可以不去关心。如果说本题核反应中间产生 $^{11}$ B 有什么启示的话，最多让你注意 $^{11}$ B 是有速度的，这个速度就是系统质心速度 $v_{c}$ ，由此提醒你可以在质心系中处理。

先求出 $^{4}$ He 核碰前的速度 $v_{He}$ ，有

$$
v _ {\mathrm{He}} = \sqrt {\frac {2 E _ {0}}{m _ {\mathrm{He}}}}\tag{①}
$$

再写出系统质心速度

$$
v _ {\mathrm{C}} = \frac {m _ {\mathrm{He}} v _ {\mathrm{He}}}{m _ {\mathrm{He}} + m _ {\mathrm{Li}}} = \frac {4}{1 1} \sqrt {\frac {2 E _ {0}}{m _ {\mathrm{He}}}}\tag{②}
$$

设 $^{4}$ He、 $^{7}$ Li 在质心系中的速度分别为 $v_{He}^{\prime}$ 、 $v_{Li}^{\prime}$ ，有

$$
v _ {\mathrm{He}} ^ {\prime} = v _ {\mathrm{He}} - v _ {\mathrm{C}} = \frac {7}{1 1} \sqrt {\frac {2 E _ {0}}{m _ {\mathrm{He}}}}\tag{③}
$$

$$
v _ {\mathrm{Li}} ^ {\prime} = 0 - v _ {\mathrm{C}} = - \frac {4}{1 1} \sqrt {\frac {2 E _ {0}}{m _ {\mathrm{He}}}}\tag{④}
$$

再设核反应的产生 $^{10}$ B、 $^{1}$ n 在质心系中的速度分别为 $v_{B}^{\prime}$ 、 $v_{n}^{\prime}$ 。写出在质心系中，核反应前后的动能定理，即

$$
(A ^ {\prime}) ^ {\mathrm{外}} + (A ^ {\prime}) ^ {\mathrm{内}} = \Delta E _ {\mathrm{k}} ^ {\prime}\tag{⑤}
$$

其中 $(A')^{外}$ 为质心系中外力做功之和。本系统为孤立系统，无外力作用， $(A')^{外}=0$ ； $(A')^{内}$ 为质心系中内力做功之和，但本题给出的是实验室系中测得的因内力作用所耗散的能量Q。利用结论：对于互为作用力和反作用力的一对作用力，其做功之和与参照系无关（读者可以自己给出证明）。所以有

$$
(A ^ {\prime}) ^ {\text {内}} = - Q\tag{⑥}
$$

分别在式⑤中代入 $(A^{\prime})^{\text{外}} = 0$ 和 $(A^{\prime})^{\text{内}} = -Q$ ，得到

$$
\left(\frac {1}{2} m _ {\mathrm{B}} v _ {B} ^ {\prime 2} + \frac {1}{2} m _ {\mathrm{n}} v _ {\mathrm{n}} ^ {\prime 2}\right) - \left(\frac {1}{2} m _ {\mathrm{He}} v _ {\mathrm{He}} ^ {\prime 2} + \frac {1}{2} m _ {\mathrm{Li}} v _ {\mathrm{Li}} ^ {\prime 2}\right) = - Q\tag{⑦}
$$

核反应能进行的条件是，在质心系中产物 $^{10}$ B 和中子 $^{1}$ n 动能之和不能小于零，即

$$
\frac {1}{2} m _ {\mathrm{B}} v _ {\mathrm{B}} ^ {\prime 2} + \frac {1}{2} m _ {\mathrm{n}} v _ {\mathrm{n}} ^ {\prime 2} \geqslant 0 \quad \text {即} \quad \frac {1}{2} m _ {\mathrm{He}} v _ {\mathrm{He}} ^ {\prime 2} + \frac {1}{2} m _ {\mathrm{Li}} v _ {\mathrm{Li}} ^ {\prime 2} \geqslant Q\tag{⑧}
$$

将式③和④代入,得

$$
\frac {1}{2} m _ {\mathrm{He}} \Big (\frac {7}{1 1} \Big) ^ {2} \frac {2 E _ {0}}{m _ {\mathrm{He}}} + \frac {1}{2} m _ {\mathrm{Li}} \Big (\frac {4}{1 1} \Big) ^ {2} \frac {2 E _ {0}}{m _ {\mathrm{He}}} \geqslant Q
$$

代入 $m_{Li}/m_{He}=7/4, Q=2.8MeV$ ，得

$$
E _ {0} \geqslant \frac {1 1}{7} Q = 4. 4 \mathrm{MeV}\tag{⑨}
$$

相应的中子动能为

$$
(E _ {\mathrm{n}}) _ {\mathrm{k}} = \frac {1}{2} m _ {\mathrm{n}} \cdot v _ {\mathrm{C}} ^ {2} = \frac {1}{2} m _ {\mathrm{n}} \left(\frac {4}{1 1}\right) ^ {2} \frac {2 E _ {0}}{m _ {\mathrm{He}}} = \frac {4}{1 2 1} E _ {0} = \frac {4}{7 7} Q \approx 0. 1 4 5 (\mathrm{MeV})\tag{⑩}
$$

分析与解二 求 $E_{0}$ 的最小值。利用题中核反应的反应能所对应的质量（由爱因斯坦质能关系确定）远小于各核的质量，可以近似认为反应前后质量未变。在此设定下，本题中反应前后质心动能未变。利用反应前总动能表达式（柯尼希定理）

$$
E _ {\mathrm{k}} = E _ {\mathrm{kC}} + E _ {\mathrm{k}} ^ {\prime}
$$

其中 $E_{\mathrm{kC}}$ 为质心动能，反应前后不变，核反应所需耗能 $Q$ 只能由

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \mu v _ {\mathrm{He}} ^ {2}
$$

承担。这个二质点系统，质心系中动能写为

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \frac {m _ {\mathrm{He}} m _ {\mathrm{Li}}}{m _ {\mathrm{He}} + m _ {\mathrm{Li}}} \frac {2 E _ {0}}{m _ {\mathrm{He}}} = \frac {7}{1 1} E _ {0}
$$

核反应能进行的条件为

$$
E _ {\mathrm{k}} ^ {\prime} \geqslant Q
$$

即

$$
\frac {7}{1 1} E _ {0} \geqslant Q, \quad E _ {0} \geqslant 4. 4 \mathrm{MeV}
$$

结论与式⑨相同。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/41447abbd4e0655a28f8e7ff97700fbde176903eac4ef186da72cb5145c479d1.jpg)


【练习 5-17】两个具有相同能量和相同质量的粒子 1 和 2 作如图 5-练 17 中所示的碰撞。在某个以速度 V 运动的参照系(质心系)看, 这两粒子将作对心正碰撞。


图5-练17


1) 求质心系的速度 V;

2) 将碰前质心系中的总动能和原参照系中的总动能作比较, 将结果用速度 u 和碰撞角 $\theta$ 表示出来。

分析与解 1) 粒子 1 和 2 的速度在如图 5-练 17 所示的坐标下矢量表出为

$$
\boldsymbol {u} _ {1} = u \boldsymbol {i}, \quad \boldsymbol {u} _ {2} = - u \cos \theta \boldsymbol {i} - u \sin \theta \boldsymbol {j}
$$

利用质心定义,写出质心速度 V 的矢量表示为

$$
V = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}}
$$

利用 $m_{1} = m_{2}$ ，改写为

$$
V = \frac {1}{2} u _ {1} + \frac {1}{2} u _ {2} = \frac {1}{2} u i - \frac {1}{2} u \cos \theta i - \frac {1}{2} u \sin \theta j = \frac {1}{2} u (1 - \cos \theta) i - \frac {1}{2} u \sin \theta j
$$

其大小为

$$
V = \frac {1}{2} u \sqrt {(1 - \cos \theta) ^ {2} + \sin^ {2} \theta} = \frac {\sqrt {2}}{2} u \sqrt {1 - \cos \theta}
$$

2）质心系中二体系统的动能可以用相对运动动能给出。设两粒子相对速度为 v，利用余弦定理，得

$$
v ^ {2} = u ^ {2} + u ^ {2} + 2 u \cdot u \cos \theta = 2 u ^ {2} (1 + \cos \theta)
$$

质心系中二体系统的总动能为

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \mu v ^ {2} = \frac {1}{4} m v ^ {2}
$$

这里已利用折合质量 $\mu=\frac{mm}{m+m}=\frac{m}{2}$ 。再把 $v^{2}$ 代入，得碰前质心系中总动能 $E_{k}^{\prime}$ 和原参照系中总动能 $E_{k}$ 的关系为

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} m u ^ {2} (1 + \cos \theta) = \frac {1}{2} (1 + \cos \theta) E _ {\mathrm{k}}
$$

当 $\theta=0$ 时, 系统总动能全部为资用能(质心系中动能)。其中已利用原参照系中总动能表达式

$$
E _ {\mathrm{k}} = \frac {1}{2} m u ^ {2} + \frac {1}{2} m u ^ {2} = m u ^ {2}
$$

## 5.3 保守力和势能

## 5.3.1 保守力

我们在计算重力、弹力、万有引力做功时发现，这些力做功的大小，仅与初末位置有关，而与具体路径无关。我们把做功与路径无关、只与初末位置有关的力称为保守力。不具有这种性质的力称为非保守力。摩擦力就是非保守力，而且是一种耗散力。

## 5.3.2 质点系的势能

如果两质点间的相互作用力为保守力,当两质点间相对位置发生变化时,不管其经历的路径如何,只要相对位置的初末状态确定,则保守力做的功就被确定。这一事实充分说明系统的初末状态本身就具有某种与保守力做功能力相联系的物理量,这种由相对位置所确定的体现做功能力的物理量称为势能。保守力做的功等于保守力的势能的减少值,即

$$
A ^ {\text {保}} = \sum_ {a} ^ {b} F \cdot \mathrm{d} l = (E _ {\mathrm{p}}) _ {a} - (E _ {\mathrm{p}}) _ {b}\tag{5.20}
$$

其中 $(E_{\mathrm{p}})_{a}$ 和 $(E_{\mathrm{p}})_{b}$ 分别表示系统初态 $a$ 的势能和末态 $b$ 的势能， $A^{\text{保}}$ 为自初态到末态保守

力做的功。式(5.20)是一个由力求势能的表达式。

根据以上分析可知, 只有以保守力相互作用的两物体系统才有势能。因此, 势能是系统所有, 而不是其中一个物体所独有。通常, 在地球表面讨论某物体的重力势能时, 常常未提及地球, 事实上是与地球共有的。只是因地球质量极大, 当这部分势能转化为动能时, 几乎由此物全部占有。另外, 由式(5.20)定义的是保守力势能的差, 即由保守力做功只能确定初末状态的势能差, 而不能确定某一状态的势能值。当某一位置设定为势能零值状态后, 才能说其它位置所处状态的势能值。

## 5.3.3 几种常见保守力的势能

由前面算得的重力、弹力、万有引力做功的表达式(5.4)、(5.5)、(5.6)，以及保守力做功的普遍表达式(5.20)，分别写出势能公式

$$
E _ {\mathrm{p}} = m g h \quad (\text {重力势能})\tag{5.21}
$$

$$
E _ {\mathrm{p}} = \frac {1}{2} k x ^ {2} \quad (\text { 弹   力   势   能 })\tag{5.22}
$$

$$
E _ {\mathrm{p}} = - G \frac {M m}{r} \quad (\text { 引   力   势   能 })\tag{5.23}
$$

如果势能表达式中只有一个相对位置参量(称为一维系统)，那么势能与这个参量的关系可以在平面上用势能曲线表示。重力、弹力、引力的势能曲线分别示于图(5-2)、(5-3)、(5-4)中。

在讨论保守力做功时,我们由力通过做功求出保守力势能表达式,即

$$
E _ {\mathrm{p}} = E _ {\mathrm{p0}} - A ^ {\text {保}}\tag{5.24}
$$

当选定 $E_{\mathrm{p0}} = 0$ 时，得到

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b7f5012a89d862e35c4f20b412f19d6542950b2c82abc8c8cc0d6081a632c1bc.jpg)



图5-2


$$
E _ {\mathrm{p}} = - A ^ {\text {保}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3b18f8ed917d6d665a7511ab57a5db324950ab2f4872c6307646fa7894daf61c.jpg)



图5-3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ad8043e7bacd00a2cec5878eebaaf069ec8541092c83c37e10a1ffd63ba8dcc2.jpg)



图5-4


现在我们讨论由势能求力。为便于讨论，设两物体间的相互作用势能只需一个相对位置参量 x 描述。

令两物体在相互作用力 $F(x)$ 作用下相对位置由 $x$ 变为 $x + \Delta x$ ，则 $F(x)$ 作用下的元功满足

$$
F (x) \Delta x = E _ {\mathrm{p}} (x) - E _ {\mathrm{p}} (x + \Delta x) = - \Delta E _ {\mathrm{p}}
$$

则

$$
F (x) = - \frac {\Delta E _ {\mathrm{p}}}{\Delta x}\tag{5.25}
$$

当 $\Delta x \to 0$ 时，由此算得的力是精确的。

在各种物理书籍中,除了使用势能这个物理量以外,还常用一个新的物理量,即力势(或称势) $V(r)$ ,力势被定义为单位质量的势能。一维情况下,有

$$
E _ {\mathrm{p}} (x) = m V (x)\tag{5.26}
$$

【练习5-18】质点的势函数 $V(r)$ 即单位质量的质点在空间位置 $\pmb{r}$ 处所具有的势能。今

有一质量为 $m$ 的质点，在一维直线势场 $V(x) = A|x|$ 的作用下，在直线 $x$ 上运动， $A$ 为大于零的常量。已知质点的能量为 $E$ ，求质点运动的周期。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/126881d32966095903f08cbe576197e3c0261805c298ada48f3a62c000ebd167.jpg)


分析与解一 先画出 $V(x)$ 在 V-x 坐标中的曲线，如图5-练18所示。在质点能量为 E 的条件下，质点只能在 $-x_{0}$ 到 $x_{0}$ 之间运动。当 $x = x_{0}$ 时， $E = mV(x_{0})$ ，质点只有势能，速度为零；当 x = 0 时，质点势能为零，动能达最大值；一般情况下，有

图5-练18

$$
E = \frac {1}{2} m v ^ {2} + m V (x) = \frac {1}{2} m v ^ {2} + m A | x |\tag{①}
$$

解得速度为

$$
v = \pm \sqrt {\frac {2}{m} (E - m A | x |)} = \pm \frac {\Delta x}{\Delta t}\tag{②}
$$

由于势场的对称性,质点将在 $-x_{0}$ 和 $x_{0}$ 之间往复运动。为计算质点运动周期,可计算x=0到 $x=x_{0}$ 的四分之一个周期,在这一段中 $|x|=x,v>0$ 。所以

$$
\begin{array}{l} \Delta t = \frac {\Delta x}{\sqrt {\frac {2}{m} (E - m A x)}} \\ T = 4 \sum_ {t = 0} ^ {\frac {T}{4}} \Delta t = 4 \sqrt {\frac {m}{2}} \sum_ {x = 0} ^ {x _ {0}} \frac {\Delta x}{\sqrt {E - m A x}} \end{array}\tag{③}
$$

④ 

令 $y = \sqrt{E - mAx}$ ，则 $y^2 = E - mAx$ 。当 $x \to x + \Delta x$ 时，有 $y \to y + \Delta y$ ，此式变为

$$
(y + \Delta y) ^ {2} = E - m A (x + \Delta x)
$$

联立并略去高级小量 $(\Delta y)^2$ ，得

$$
\Delta x = - \frac {2}{m A} y \Delta y
$$

代入式④,得到

$$
T = 4 \sqrt {\frac {m}{2}} \left(- \frac {2}{m A}\right) \sum_ {x = 0} ^ {x _ {0}} \Delta \sqrt {E - m A x} = \frac {8}{m A} \sqrt {\frac {m}{2}} (\sqrt {E} - \sqrt {E - m A x _ {0}})\tag{⑤}
$$

利用 $x = x_0$ 时， $E = mV(x_0) = mAx_0$ ，代入式⑤，得质点运动的周期

$$
T = \frac {4}{A} \sqrt {\frac {2 E}{m}}\tag{⑥}
$$

分析与解二 考察质点从 $x = 0$ 到 $x = x_0$ 的四分之一个周期内的运动。设运动中质点受力为 $F(x)$ ，当质点从 $x \to x + \Delta x$ （设 $\Delta x$ 为小量）时，因 $\Delta x$ 很小， $F(x)$ 可近似认为不变。 $F(x)$ 做的元功为

$$
\Delta A = F (x) \Delta x
$$

有势力做的功等于势能的减小,则

$$
\Delta A = m V (x) - m V (x + \Delta x) = - m \Delta V
$$

所以

$$
F (x) = - \frac {m \Delta V}{\Delta x} = - \frac {m \Delta (A x)}{\Delta x} = - m A
$$

此力是一常力。负号表示指向平衡点 O 。在此常力作用下，质点自 O 点处的最大速度均匀减速到 $x_{0}$ 静止，经历的时间为

$$
t = \sqrt {\frac {2 x _ {0}}{a}} = \sqrt {\frac {2 x _ {0}}{A}}
$$

再利用 $E = mV(x_{0}) = mAx_{0}$ ，t 改写为

$$
t = \sqrt {\frac {2 E}{m A ^ {2}}}
$$

最后得质点运动的周期

$$
T = 4 t = \frac {4}{A} \sqrt {\frac {2 E}{\dot {m}}}
$$

此结论就是式⑥。

【练习 5-19】一个半径为 a、高为 h 的圆柱形容器，内装三分之二的液体。容器绕竖直对称轴以常角速度 $\omega$ 旋转。忽略任何表面张力的效应。求使液体不溢出容器边缘的最大角速度 $\omega_{max}$ 的表达式。

分析与解 （i）当容器绕竖直轴旋转时，液体表面将成一个连续、光滑的旋转自由表面。当此旋转表面最高点正好达容器边缘时，旋转表面的最低点或未达容器底部，或已达容器底部。在给出旋转表面方程时，立即便可给出判定。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0f7c7ff02aff4ce2e2c4b0d113c951619a187efea36dc7c6d44efae7d080c385.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/87aafdf5e349b502c1be7f2fe6d77fb90cc2ae23a94fa8665277661b6feaf18a.jpg)



(b)



图5-练19


（ii）求解旋转表面方程，通常采用两种方法，即液面质点受力分析法和等势面法。在许多情况下，特别是复杂系统情况，等势面法处理较方便。这里为了增加感性认识，两种方法均给出介绍。

方法一:液面质点受力分析法。当容器绕轴以角速度 $\omega$ 转动、液面呈现光滑旋转曲面时，取旋转轴为 z 轴，r 轴垂直 z 轴。令旋转曲面最低点 $(z=0, r=0)$ 为坐标原点。如图 5-练 19(a)所示,液面上 $(r,z)$ 处任取一个质量元 $\Delta m$ ,在转动参照系中受三个作用力:惯性离心力 $\Delta mr\omega^{2}$ 、重力 $\Delta mg$ 以及周围液体作用的合力 $\Delta N$ (方向垂直于 $\Delta m$ 处液面切向)。如图5-练19(b)所示,利用 $\Delta m$ 在转动系中静平衡所满足的力三角形[图5-练19(b)],得方程

$$
\tan \alpha = \frac {r \omega^ {2}}{g}
$$

再由图 5-练 19(a)，得

$$
\tan \alpha = \frac {\mathrm{d} z}{\mathrm{d} r}
$$

联立得到

$$
\sum_ {0} ^ {z} \mathrm{d} z = \sum_ {0} ^ {r} \frac {\omega^ {2}}{g} r \mathrm{d} r
$$

解得

$$
z = \frac {\omega^ {2}}{2 g} r ^ {2}\tag{①}
$$

此液面方程说明液面是一个旋转抛物面。

方法二:等势面法。在转动参照系中,容器中液体表面呈旋转曲面,利用同样的方法在液面 $(r,z)$ 处取一质量元 $\Delta m$ ,由于液面形状稳定,液体无切向流动,所以可以判定, $\Delta m$ 周围的液体对 $\Delta m$ 的作用力只有该处液面法向的作用力。这导致 $\Delta m$ 受到的惯性离心力和重力的合力方向也只能沿该处的法向。由此可知惯性离心力势能和重力势能之和在液体旋转表面上应为常量。

$$
\text {惯性离心力势能} = \sum_ {r} ^ {0} \Delta m r \omega^ {2} \mathrm{d} r = - \frac {1}{2} \Delta m \omega^ {2} r ^ {2}
$$

$$
\mathrm{重力势能} = \Delta m g z
$$

得方程

$$
- \frac {1}{2} \Delta m \omega^ {2} r ^ {2} + \Delta m g z = \text {常量}
$$

取坐标原点处 $(r = 0, z = 0)$ 势能为零，所以得方程

$$
z = \frac {\omega^ {2}}{2 g} r ^ {2} \quad (\text { 与方程 } ① \text { 相同 })
$$

（iii）如果 $z_{0}$ 是旋转抛物面最低点离容器边缘的竖直距离，当液面即将溢出时， $z_{0}$ 处 r = a，液面的全部旋转抛物面均在容器内，依题中信息，容器内空气体积等于容器体积的三分之一，得方程

$$
\frac {1}{3} \pi a ^ {2} h = \sum_ {0} ^ {z _ {0}} \pi r ^ {2} \mathrm{d} z = \sum_ {0} ^ {z _ {0}} \pi \frac {2 g z}{\omega^ {2}} \mathrm{d} z = \frac {\pi g}{\omega^ {2}} z _ {0} ^ {2}
$$

利用方程①, 得 $z_{0}=\frac{\omega^{2}a^{2}}{2g}$ , 代入解出最大旋转角速度

$$
\omega_ {\mathrm{max}} = \sqrt {\frac {4 g h}{3 a ^ {2}}}
$$

【练习 5-20】一个密度均匀的行星绕一个固定轴以角速度 $\omega$ 自转，行星的赤道半径 $R_{e}$ 略大于球的半径 R，行星两极的半径 $R_{p}$ 略小于球的半径 R。用参量 $\varepsilon = \frac{R_{e} - R_{p}}{R_{e}}$ 描述变形的大小。由于这种变形引起重力势有一增量

$$
\Delta V (R, \theta) = - \frac {2}{5} \frac {G M _ {\varepsilon} R _ {\mathrm{e}} ^ {2}}{R ^ {3}} P _ {2} (\cos \theta)
$$

其中 $\theta$ 是球坐标的极角， $P_{2}(\cos \theta) = \frac{3}{2}\cos^{2}\theta - \frac{1}{2}$ 。试由行星表面平衡条件得出 $\varepsilon$ 与 $\lambda = \frac{\omega^2 R_c}{g}$ 的关系；对地球就 $\varepsilon$ 作数值估算。已知地球： $\omega = 7.3 \times 10^{-5} \mathrm{rad/s}, g = 9.8 \mathrm{~m/s}^2, R_e = 6.378 \times 10^6 \mathrm{~m}$ 。

分析与解 这个密度均匀的行星,可以认为它是在早年形成过程中完全由于自身引力形成的、以转轴为对称轴的、偏离球体的一个旋转椭球体,表面平衡时是一个旋转椭球面。旋转轴取为 z 轴。

本题原则上可以通过作用在平衡时旋转椭球面上任一质量元的引力和惯性离心力的切向分量之和为零进行讨论,但由于引力中包含了 $\Delta V(R,\theta)$ 引起的力,它是三维空间的势,要求三维空间的力,目前计算还存在困难。即使会计算也过于繁琐。当然,本题也可以用等势面法来处理,方法较为简捷,故下面用等势面法求解。

在角速度为 $\omega$ 的转动系中，行星表面任一处（用极角 $\theta$ 表示）单位质量 $(\Delta m = 1)$ 的质元，受三个力作用：惯性离心力 $r\omega^2$ 、万有引力（球形引力与变形势引起的引力之和）以及周围介质对单位质量的合力 $\Delta n = \frac{\Delta N}{\Delta m}$ （方向指向所在表面处的法向）。因 $\Delta n$ 指向法向，所以另两力的合力也必在法向，所以旋转椭球面是一个等势面，即惯性离心力势能和引力势能之和是一个常量。单位质量势能如下：

$$
\text {惯性离心力势能} U _ {1} = - \frac {1}{2} \omega^ {2} x ^ {2} = - \frac {1}{2} \omega^ {2} R ^ {2} \sin^ {2} \theta
$$

$$
\text { 万有引力势能 } U _ {2} = - \frac {G M}{R} - \frac {2 G M \varepsilon R _ {\mathrm{e}} ^ {2}}{5 R ^ {3}} \left(\frac {3}{2} \cos^ {2} \theta - \frac {1}{2}\right)
$$

其中 x 为单位质量质元所在处离转轴的垂直距离， $\theta$ 为球坐标中极角（质元处位矢 r 与转轴交角）。

设旋转椭球面是一个势能等于 U 的等势面, 即

$$
\begin{array}{r l} U = & U _ {1} + U _ {2} = - \frac {1}{2} \omega^ {2} x ^ {2} - \frac {G M}{R} - \frac {2 G M \varepsilon R _ {\mathrm{e}} ^ {2}}{5 R ^ {3}} \left(\frac {3}{2} \cos^ {2} \theta - \frac {1}{2}\right) \\ & = - \frac {1}{2} \omega^ {2} R ^ {2} \sin^ {2} \theta - \frac {G M}{R} - \frac {2 G M \varepsilon R _ {\mathrm{e}} ^ {2}}{5 R ^ {3}} \left(\frac {3}{2} \cos^ {2} \theta - \frac {1}{2}\right) \end{array}
$$

由于行星偏离球体不大， $\varepsilon$ 是一个小量。保留 $\varepsilon$ 的一次方项，分别写出 $\theta = 0, \theta = \pi / 2$ 处的单位质量质元势能表达式：

$$
U (\theta = 0) = - \frac {G M}{R _ {\mathrm{p}}} - \frac {2 G M \varepsilon R _ {\mathrm{e}} ^ {2}}{5 R ^ {3}}
$$

$$
U (\theta = \frac {\pi}{2}) = - \frac {1}{2} \omega^ {2} R _ {\mathrm{e}} ^ {2} - \frac {G M}{R _ {\mathrm{e}}} + \frac {G M \varepsilon R _ {\mathrm{e}} ^ {2}}{5 R ^ {3}}
$$

等势得方程 $U(\theta = 0) = U(\theta = \pi /2)$ ，分别代入，得方程

$$
\frac {3 G M \varepsilon R _ {\mathrm{c}} ^ {2}}{5 R ^ {3}} = G M \left(\frac {1}{R _ {\mathrm{e}}} - \frac {1}{R _ {\mathrm{p}}}\right) + \frac {1}{2} \omega^ {2} R _ {\mathrm{c}} ^ {2} = \frac {G M}{R _ {\mathrm{p}}} \left(\frac {R _ {\mathrm{p}} - R _ {\mathrm{c}}}{R _ {\mathrm{c}}}\right) + \frac {1}{2} \omega^ {2} R _ {\mathrm{c}} ^ {2}
$$

利用 $\frac{\varepsilon R_{\mathrm{e}}^2}{R^3} = \frac{\varepsilon}{R}$ 和 $\frac{GM}{R_{\mathrm{p}}}\varepsilon = \frac{GM}{R}\varepsilon$ （取一级小量），代入得

$$
\frac {8}{5} \frac {G M}{R} \varepsilon = \frac {1}{2} \omega^ {2} R _ {\mathrm{e}} ^ {2} \cdot \text {即} \quad \varepsilon = \frac {5}{1 6} \frac {R R _ {\mathrm{e}}}{G M} \omega^ {2} R _ {\mathrm{e}} = \frac {5}{1 6} \frac {\omega^ {2} R _ {\mathrm{e}}}{g} = \frac {5}{1 6} \lambda
$$

这里的运算已利用 $g \approx \frac{GM}{R^2} \approx \frac{GM}{RR_e}$ 。

代入地球数据 $\omega, g, R_{\mathrm{e}}$ ，得

$$
\varepsilon = 1. 1 \times 1 0 ^ {- 3}
$$

## 5.4 机械能和机械能守恒定律

## 5.4.1 功能原理与机械能守恒定律

我们把质点系受到的力分成内力和外力，内力中又分成保守力和非保守力，而保守内力做的功可以用势能增量的负值表示，这样就可以把质点系动能定理式(5.11)左边做功部分写成三部分：外力做功 $A^{\text{外}}$ 、内力保守力做功 $A^{\text{内保}} = -(E_{\mathrm{p}} - E_{\mathrm{p0}})$ 、内力非保守力做功 $A^{\text{内非保}}$ ，因此，动能定理式(5.11)可改写为

$$
A ^ {\text {外}} + A ^ {\text {内非保}} = \left(E _ {\mathrm{k}} - E _ {\mathrm{k0}}\right) + \left(E _ {\mathrm{p}} - E _ {\mathrm{p0}}\right) = \left(E _ {\mathrm{k}} + E _ {\mathrm{p}}\right) - \left(E _ {\mathrm{k0}} + E _ {\mathrm{p0}}\right) = E - E _ {0}\tag{5.27}
$$

等式右边为机械能(动能和势能)的增量,它正好等于外力做功和非保守内力做功之和,式(5.27)被称为功能原理。

若质点系所受外力做的功与非保守内力做的功之和始终为零，即当

$$
A ^ {\text {外}} + A ^ {\text {内非保}} \equiv 0\tag{5.28}
$$

时，有 $E = E_0$ ，机械能为一恒量，称为机械能守恒定律。

## 5.4.2 再论能量和动量

这里对能量和动量进一步做些说明。

（1）当考虑到能量的所有表现形式(如电能、机械能、热能、核能等等)时，能量守恒定律才能确实成立。机械能守恒是能量守恒在力学范围的特殊形式。机械能守恒的结论由牛顿定律推得，说明牛顿理论与能量守恒定律不悖。

（2）在某些情况下，我们可以把例如热能说成是“隐藏”的。如果把各原子的速度平方相加，一个物体内原子的无规运动就提供了热能的一种量度，速度平方和是正的，不具有方向性。因此，物体内部热能的存在与物体是否作整体运动无关，热能被看成隐藏于物体内部。而动量是无法隐藏的。如果我们把原子运动速度相加，由于速度具有方向性，若发现其结果不为零，必然表现在整个物体在某个特定方向上的移动，这是很容易被观察到的。因为只有物体作整体运动时，才有净动量。不存在内部无规则的动量“损耗”，因此，动量作为一个力学量是无法隐藏起来的。然而，电磁场内动量是可以被隐藏起来的，这是一种相对论效应。

（3）动量是矢量，所以动量守恒定律、动量定理均为矢量关系式，都包含三个分量方程式。而能量是标量，机械能守恒只给出一个方程。

（4）动量守恒定律与机械能守恒定律通常是相互独立的两条定律，互相不能替代。一个力学过程机械能守恒，动量可以不守恒，如质点匀速圆周运动；同样，动量守恒，机械能可以不守恒，如两质点作非弹性碰撞。

（5）应该强调平动质心系(简称质心系)具有重要特性。非孤立系统的质心一般作加速运动，因此平动质心参照系可能是一个非惯性系。原则上，在非惯性系中牛顿第二定律不成立，由牛顿定律推得的动量定理和动能定理也不成立。但考虑到平动质心系中系统各质点受到的惯性力可以等价于惯性力总和作用于质心来处理，像重力场中系统各质点所受重力可以等价于重力总和作用于质心(此处就是重心)处理一样。这个总惯性力不管多大，等价作用点(质心)在质心系中无位移，做功为零。因此，在平动质心系中无需考虑惯性力，动能定理依然成立。再考虑到质心系中质心静止，系统总动量必为零，质心系为零动量参照系，这意味着在质心系中惯性力与外力之和为零。

(6) 细加考虑, 牛顿理论有一个前提, 即认为相隔一段距离的两物体的相互作用是瞬时的。事实并非如此。两个相隔一定距离的粒子, 如果其中一个粒子的位置突然移动, 而另一位置上的粒子所受影响并非瞬时的, 而是稍有推迟。这一事实给两粒子系统的动量守恒带来麻烦, 因为在一段时间内, 一个粒子受到作用力, 获得动量, 但第二个粒子不能及时受到影响, 获得动量。力的传递需要时间, 依相对论, 它需要以光速 $c$ 跨过这段距离的时间。在这段时间内, 两粒子动量是不守恒的。不过, 当考虑到除了粒子的动量之外, 还存在着场的动量, 那么动量守恒仍然成立。以上观点, 已得到证实。

【练习 5-21】如图 5-练 21 所示, 单摆上的摆锤拉至水平位置, 静止释放, 当摆锤获得的

竖直方向分速度达到最大值时，求摆锤此时的位置 $\theta$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/07dfc51fb26806460a404f14f5cdddedfc296d2eb6bc08e10473306775ebde5b.jpg)


分析与解 设此摆的摆长为 l，摆锤质量为 m。摆在运动中，摆锤的速率满足


图5-练21


$$
m g l \sin \theta = \frac {1}{2} m v ^ {2}\tag{①}
$$

绳中张力 $T$ 满足

$$
T - m g \sin \theta = m \frac {v ^ {2}}{l}\tag{②}
$$

当摆锤在水平位置静止释放后,开始阶段,随 $\theta$ 的增加,摆锤在竖直向下的分速度随之增加,这是因为此阶段竖直方向合力向下。当竖直方向速度分量达最大时,竖直方向合力为零,竖直向下分速度不再增加,达最大。此时满足关系

$$
T \sin \theta = m g\tag{③}
$$

联立方程①、②和③，解得

$$
\sin \theta = \frac {\sqrt {3}}{3} \quad \text {即} \quad \theta = \arcsin \frac {\sqrt {3}}{3}
$$

【练习 5-22】一人站在水平地面上,手握细绳一端,另一端拴一石块,并使其以手为中心在竖直面内作圆周运动。问:当石块在什么位置时,地面对人的弹力最小?设绳长为 l。

分析与解 设石块在最高点的速率为 $v_{0}$ ，为完成竖直面内的圆周运动， $v_{0}$ 必须满足关系

$$
\frac {v _ {0} ^ {2}}{l} \geqslant g \quad \text {即} \quad v _ {0} \geqslant \sqrt {g l}\tag{①}
$$

在此条件下,石块在竖直面内作圆周运动过程中,通过绳中张力与人手相互作用。当张力作用在人手上的作用力在竖直向上方向的分力最大时,地面对人的弹力最小。设此时绳与竖直方向的夹角为 $\theta$ , 如图5-练22所示, 石块速度为 v, 绳中张力为 T。写出石块运动满足的能量关系和法向动力学方程

$$
\frac {1}{2} m v ^ {2} = \frac {1}{2} m v _ {0} ^ {2} + m g l (1 - \cos \theta)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/34cad5809f5b674c44a444b30582e296bf62d60e228fade7c1a9b61c20f8ee13.jpg)


② 

$$
T + m g \cos \theta = m \frac {v ^ {2}}{l}\tag{③}
$$

图5-练22

联立式②和③,写出绳中张力在竖直向上方向的分量(此分力即为绳作用在人手上作用力在竖直向上分力的大小)

$$
\begin{array}{r l} T _ {\perp} & = T \cos \theta = \left(m \frac {v ^ {2}}{l} - m g \cos \theta\right) \cos \theta \\ & = \left[ \frac {m v _ {0} ^ {2} + 2 m g l (1 - \cos \theta)}{l} - m g \cos \theta \right] \cos \theta \\ & = - 3 m g \cos^ {2} \theta + \left(\frac {m v _ {0} ^ {2}}{l} + 2 m g\right) \cos \theta \\ & = - 3 m g \left[ \cos \theta - \left(\frac {v _ {0} ^ {2}}{6 g l} + \frac {1}{3}\right) \right] ^ {2} + \frac {3}{4} m g \left(\frac {v _ {0} ^ {2}}{3 g l} + \frac {2}{3}\right) ^ {2} \end{array}\tag{④}
$$

由此可得

(i) 若 $\frac{v_{0}^{2}}{6gl} + \frac{1}{3} < 1$ ，即 $v_{0} < 2\sqrt{gl}, T_{\perp}$ 达最大， $\theta$ 满足

$$
\cos \theta = \frac {v _ {0} ^ {2}}{6 g l} + \frac {1}{3}
$$

若结合式①, $v_{0}$ 应满足关系

$$
\sqrt {g l} \leqslant v _ {0} <   2 \sqrt {g l}
$$

(ii) 若 $\frac{v_0^2}{6gl} + \frac{1}{3} \geqslant 1$ ，即 $v_0 \geqslant 2\sqrt{gl}$ ， $T_\perp$ 达最大， $\theta$ 满足

$$
\cos \theta = 1 \quad \text {即} \quad \theta = 0
$$

当 $T_{\perp}$ 达最大时,也就是地面对人的弹力最小。

【练习 5-23】质量分别为 $m_{1}$ 和 $m_{2}$ 的两个重物系于不可伸长的细绳两端（假设 $m_{1}>m_{2}$ ），绳子绕过一个半径为 r 的滑轮，如图 5-练 23 所示。在滑轮的轴上固定了四个长为 L、分布均匀的细辐条，辐条端点各固定有质量为 m 的小球。质量为 $m_{1}$ 和 $m_{2}$ 的重物由于本身的重量作匀加速运动。求 $m_{1}$ 和 $m_{2}$ 的运动加速度。设轴的摩擦力、细辐条及滑轮质量均忽略不计，四个小球线度很小，细绳与滑轮间不发生滑动。

分析与解 系统在运动中,只有重力做功,机械能守恒。

因四根辐条分布均匀，当 $m_{1}$ 和 $m_{2}$ 两重物运动时带动四个质量均为 $m$ 的小球绕滑轮轴转动，四小球作为整体的重力势能保持不变。因此，在考虑机械能守恒时，无须计入四小球的重力势能。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0c047f5fd311dea4f3cc4e2eb86e8ac04b3495147f789fe8a1be7599ce98f122.jpg)


设初始时，系统保持静止， $m_{1}$ 和 $m_{2}$ 处在初始位置，释放 $m_{1}$ 和 $m_{2}$ ，系统开始运动。设经一段时间后， $m_{1}$ 下降高度 h；与此同时， $m_{2}$ 上升高度 h。 $m_{1}$ 和 $m_{2}$ 的速率为 v，四小球的速率为 $v'$ ，则根据机械能守恒定律，有关系式

$$
(m _ {1} - m _ {2}) g h = \frac {1}{2} (m _ {1} + m _ {2}) v ^ {2} + \frac {1}{2} (4 m) v ^ {\prime 2}\tag{①}
$$


图5-练23


由于四根辐条固定在滑轮转轴上,所以有关系

$$
v = \omega r, \quad v ^ {\prime} = \omega L\tag{②}
$$

其中 $\omega$ 为滑轮及其辐条的共同角速度。再利用匀加速运动公式

$$
h = \frac {v ^ {2}}{2 a}\tag{③}
$$

联立式①、②和③，解得 $m_{1}$ 和 $m_{2}$ 的加速度

$$
a = \frac {(m _ {1} - m _ {2}) g}{m _ {1} + m _ {2} + \frac {4 m L ^ {2}}{r ^ {2}}}\tag{④}
$$

其中 $m_{1}$ 的加速度向下， $m_{2}$ 的加速度向上。

讨论 有人提出质疑,在写出式③时,实际上已判定 $m_{1}$ 和 $m_{2}$ 的运动是匀加速运动,妥否?严格地说,利用式③确实欠严密。规范的求解方法可以用动力学方程求解。这里用另一种方法。

式①两边均作一微小变化，并除以此变化经历的极短时间，即

$$
(m _ {1} - m _ {2}) g \frac {\Delta h}{\Delta t} = \frac {1}{2} (m _ {1} + m _ {2}) \frac {\Delta (v ^ {2})}{\Delta t} + \frac {1}{2} (4 m) \frac {\Delta (v ^ {\prime 2})}{\Delta t}
$$

并利用

$$
\begin{array}{l} \frac {\Delta h}{\Delta t} = v = \omega r \\ \frac {\Delta (v ^ {2})}{\Delta t} = r ^ {2} \frac {\Delta (\omega^ {2})}{\Delta t} = 2 r ^ {2} \omega \frac {\Delta \omega}{\Delta t} \\ \frac {\Delta (v ^ {\prime 2})}{\Delta t} = L ^ {2} \frac {\Delta (\omega^ {2})}{\Delta t} = 2 L ^ {2} \omega \frac {\Delta \omega}{\Delta t} \end{array}\tag{⑤}
$$

代入式⑤,并利用角加速度 $\Delta\omega/\Delta t$ 与线加速度 a 的关系

$$
a = r \frac {\Delta \omega}{\Delta t}
$$

解得

$$
a = \frac {(m _ {1} - m _ {2}) g}{m _ {1} + m _ {2} + \frac {4 m L ^ {2}}{r ^ {2}}}
$$

与式④相同。

【练习5-24】如图5-练24所示，质量为 $M$ 的滑块可以在光滑水平导轨上无摩擦滑动，长为 l 的轻绳一端系于滑块 M 上, 另一端系一质量为 m 的小球。今将轻绳沿水平拉直, 使小球与滑块等高, 并同时释放。试问, 当轻绳与水平导轨夹角为 $\theta$ 时绳中张力 T 为多大?

分析与解 因系统在运动过程中不受水平方向外力作用,所以水平方向系统动量守恒。设小球在图中坐标下的水平方向分速度为 $v_{x}$ , 滑块在导轨上的速度大小为 u, 依水平方向动量守恒有关系式

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2917c9b730b30e14f7fb941575df3ac552b2da3f488bb43014dc3b5c73fb359e.jpg)


$$
m v _ {x} = M u\tag{①}
$$


图5-练24


又因为系统是一个保守系统(只有保守力做功),所以系统机械能守恒,有关系式

$$
m g l \sin \theta = \frac {1}{2} m \left(v _ {x} ^ {2} + v _ {y} ^ {2}\right) + \frac {1}{2} M u ^ {2}\tag{②}
$$

再在滑块参照系中， $v_{x}$ 、 $v_{y}$ 、u、 $\theta$ 有约束关系式

$$
\tan \theta = \frac {v _ {x} + u}{v _ {y}}\tag{③}
$$

若把 $\theta$ 作为参量，则式①～③联立，可解出 $v_{x}, v_{y}, u$ ：

$$
v _ {x} ^ {2} = \frac {2 M ^ {2} g l \sin^ {3} \theta}{(M + m) (m \cos^ {2} \theta + M)}\tag{④}
$$

$$
u = \frac {m}{M} v _ {x}\tag{⑤}
$$

$$
v _ {y} = \left(\frac {M + m}{M} \cot \theta\right) v _ {x}\tag{⑥}
$$

再利用滑块参照系，求绳中张力。

设小球相对于滑块的速度为 $v'$ ，则有

$$
v ^ {\prime 2} = (v _ {x} + u) ^ {2} + v _ {y} ^ {2} = \left(\frac {M + m}{M}\right) ^ {2} v _ {x} ^ {2} + \left(\frac {M + m}{M} \cot \theta\right) ^ {2} v _ {x} ^ {2} = \frac {2 (M + m) g l \sin \theta}{m \cos^ {2} \theta + M}\tag{⑦}
$$

设滑块在绳子张力 T 的水平方向分力作用下的加速度为 a，显然，滑块在导轨参照系中的动力学方程为

$$
T \cos \theta = M a\tag{⑧}
$$

在滑块参照系(非惯性系)中,小球的法向动力学方程为

$$
T + m a \cos \theta - m g \sin \theta = \frac {m v ^ {\prime 2}}{l}\tag{⑨}
$$

联立方程⑦～⑨，消去 a 和 $v'$ ，最后解得绳中张力为

$$
T = m M g \sin \theta \frac {3 M + m (2 + \cos^ {2} \theta)}{(M + m \cos^ {2} \theta) ^ {2}}
$$

【练习5-25】长为 $L$ 的细绳上端固定在天花板上并靠近墙壁的 $O$ 点，下端系一质量为 $m$ 的小球竖直悬挂起来， $A$ 点是平衡时小球的位置。现保持绳伸直，将小球在平行于墙壁的竖直面内从 $A$ 点拉到绳水平的位置 $B$ 。在 $OA$ 连线方向的墙上点 $O_1$ 固定一细长钉子。问下列两种情况下， $O_1$ 到悬点 $O$ 的距离各为多少？

1）将球释放后，绳被钉挡住，小球绕 $O_{1}$ 作圆周运动，如图5-练25(a)所示。

2) 将球释放后, 绳被钉挡住, 小球开始绕 $O_{1}$ 运动, 而后小球将击中钉子, 如图 5-练 25(b) 所示。

分析与解 1) 球自 B 点释放后, 绕 O 点运动至 A 点, 绳被阻后, 再绕钉子所在处 $O_{1}$ 完成圆周运动, 整个过程中机械能守恒。小球刚好能作圆周运动, 球达圆顶点 C 时, 绳中张力为零。 $R_{1} = \overline{O_{1}A}$ 为球绕 $O_{1}$ 完成圆周运动的最大半径。

据此，写出小球在 $C$ 点满足的机械能守恒方程和法向动力学方程

$$
m g (L - 2 R _ {1}) = \frac {1}{2} m v _ {C} ^ {2}, \quad m g = \frac {m v _ {C} ^ {2}}{R _ {1}}
$$

联立解得

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/98d83615f5a9f259618333cf470f3a4b503cddec76a68a1ac648d471324ac63c.jpg)


$$
R _ {1} = \frac {2}{5} L\tag{①}
$$


(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0cd1b3ff4a49335046591e0937ee4de57b5211b321c28c8ca7c670b10eaace97.jpg)



(b)



图5-练25


所以钉子 $O_{1}$ 到悬挂点 $O$ 的距离为

$$
\overline {{{O O _ {1}}}} = L - R _ {1} = \frac {3}{5} L\tag{②}
$$

因此，当 $\overline{OO_1} \geqslant \frac{3}{5} L$ 时，小球均可绕 $O_1$ 完成圆周运动。

2) 球自 B 点释放后，绕 O 点运动至 A 点，绳被阻后，再绕钉子所在处 $O_{1}$ 点运动，当球抵达图 5-练 25(b) 中 D 点处绳中张力为零，然后不能完成圆周运动，只能作斜上抛运动，正好击中钉子 $O_{1}$ 点。

设此种情况下， $R_{2}=O_{1}A$ 。由图5-练25(b)中知，D点位置用此处圆半径与竖直方向夹角 $\theta$ 表示。仍然利用小球在D点满足的机械能守恒方程和法向动力学方程

$$
m g (L - R _ {2} - R _ {2} \cos \theta) = \frac {1}{2} m v _ {D} ^ {2}\tag{③}
$$

$$
m g \cos \theta = \frac {m v _ {D} ^ {2}}{R _ {2}}\tag{④}
$$

上述两方程中未知参量有三个： $R_{2}$ 、 $v_{D}$ 、 $\theta$ ，还需寻找新的方程。若把抛出点 D 作为坐标原点，水平向左为 x 坐标，竖直向上为 y 坐标，则钉子坐标为

$$
x = R _ {2} \sin \theta , \quad y = - R _ {2} \cos \theta
$$

小球击中钉子的条件为

$$
R _ {2} \sin \theta = (v _ {D} \cos \theta) t\tag{⑤}
$$

$$
- R _ {2} \cos \theta = (v _ {D} \sin \theta) t - \frac {1}{2} g t ^ {2}\tag{⑥}
$$

这里引进了一个新的参量 t，但给出了两个方程。联立方程③和④，解得

$$
\cos \theta = \frac {2 (L - R _ {2})}{3 R _ {2}}\tag{⑦}
$$

联立方程④、⑤和⑥，得

$$
\cos \theta = \frac {\sqrt {3}}{3}\tag{⑧}
$$

联立方程⑦和⑧,解得

$$
R _ {2} = 2 (2 - \sqrt {3}) L
$$

因此，为使小球击中钉子，要求

$$
\overline {{{O O _ {1}}}} = L - R _ {2} = (2 \sqrt {3} - 3) L
$$

【练习 5-26】1）如图 5-练 26(a) 所示，长为 l 的轻杆，一端通过转轴与 O 点相连，另一端系一质量为 m 的质点，将杆从水平位置由静止释放。求杆运动到竖直位置 $OA'$ 时， $A'$ 处的质点的速度及转轴所受的作用力。

2) 如图 5-练 26(b) 所示, 将轻杆延长至 $2l$ 长, 杆端再系一质量为 $m$ 的质点, 两质点分别为 $A$ 和 $B$ 。求杆从水平位置运动到竖直位置, 两质点抵达 $A'$ 和 $B'$ 时的速度, 杆对两质点分别做多少功?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/46a57ffeb226b144aa0bb92096528baaa5327d67fc3441d197164132466858c8.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/da4098a2258dc8a0a86f05779c20cbed8c61750cd07ebfbea80b4c0101630792.jpg)



(b)



图5-练26


3) 接 2), 在图 5-练 26(b) 中, 若杆在水平位置时, $A, B$ 之间再系一个质量同为 $m$ 的质点 $C$ (图中未画出), 当杆抵达竖直位置时, 杆对质点 $C$ 做的功为零, 给出 $OC$ 的长度。

分析与解 1) 因为在过程中质点只受重力和杆中拉力作用, 而且拉力不做功, 所以可利用机械能守恒定律, 杆运动到竖直位置时质点速度 v 满足

$$
\frac {1}{2} m v ^ {2} = m g l
$$

解得

$$
v = \sqrt {2 g l}\tag{①}
$$

方向向左。此位置杆中拉力 F(即转轴受力)满足

$$
F - m g = \frac {m v ^ {2}}{l}
$$

解得

$$
F = 3 m g\tag{②}
$$

2）由于两质点同在一根杆上，运动中系统所受各种力，只有重力做功，因此系统机械能守恒，并注意到运动中两质点相对于 $O$ 的转动角速度恒相等，即

$$
\frac {1}{2} m v _ {A} ^ {2} + \frac {1}{2} m v _ {B} ^ {2} = m g l + 2 m g l
$$

$$
v _ {A} = \omega l, v _ {B} = 2 \omega l
$$

其中 $v_{A}, v_{B}$ 分别为杆竖直位置时 $A, B$ 质点的速度。联立解得

$$
v _ {A} = \sqrt {\frac {6 g l}{5}}, v _ {B} = 2 \sqrt {\frac {6 g l}{5}}\tag{③}
$$

若杆上只有一个质点 $A$ ，由1)中得到在竖直位置时的速度为

$$
v _ {A 1} = \sqrt {2 g l}\tag{④}
$$

若杆上只有一个质点 $B$ ，同样可得在竖直位置时的速度

$$
v _ {B 1} = \sqrt {4 g l}\tag{⑤}
$$

这说明，两质点同系于一根杆上后，由于杆的存在，对质点 $A$ 和 $B$ 做的功分别为

$$
W _ {A} = \frac {1}{2} m v _ {A} ^ {2} - \frac {1}{2} m v _ {A 1} ^ {2} = - \frac {2}{5} m g l
$$

$$
W _ {B} = \frac {1}{2} m v _ {B} ^ {2} - \frac {1}{2} m v _ {B 1} ^ {2} = \frac {2}{5} m g l
$$

说明 杆对质点 A 或 B 做的功, 是杆中垂直于杆的剪切力做的功。此剪切力减缓 A 达 $A'$ , 加快 B 达 $B'$ 。这一对力做功之和为零。同时, 还告诉我们, 两质点在重力做功下得到的能量, 因两质点固连于同一刚性杆上而使得能量有转移, 质点 A 得到能量的一部分转移到质点 B。

3) 若质点 $C$ 在 $A$ 和 $B$ 之间某一点，设 $OC = x$ ，根据2)中分析，如果重力做的功全部转变成动能，既没有增多，也没有减少，那么杆在运动中对 $C$ 做功为零。即有如下条件成立：

$$
v _ {C} = \sqrt {2 g x}
$$

又

$$
v _ {C} = \omega x = \frac {v _ {A}}{l} x = \frac {x}{l} \sqrt {\frac {6 g l}{5}}
$$

联立解得 $OC$ 的长度 $x$ 的合理解为

$$
x = \frac {5}{3} l
$$

【练习5-27】如图5-练27(a)、(b)、(c)所示， $PA_{1}, PA_{2}, PA_{3}$ 均为长 $l$ 的刚性轻杆， $P$ 为固连于杆端的、质量为 $m$ 的小球， $A_{1}, A_{2}, A_{3}$ 是轻杆下端的接触点，接触方式分别为：

$A_{1}$ 是一个固定在地面上的光滑转轴，刚杆可绕 $A_{1}$ 转动。

$A_{2}$ 是一个固定在质量为 M 的木板上的光滑转轴，轻杆可绕 $A_{2}$ 转动，M > m 。木板被置于光滑的地面上。

$A_{3}$ 是轻杆下端与地面接触点,杆与地面间有足够大的静摩擦力(静摩擦系数趋于无限大)。

开始时,小球均处在最高点,球或球与板处于静止。放开后,受扰动,m 倒下。当小球接近地面或接近板时,求小球的速度以及杆中张力。

分析与解 对图中三种情况分别讨论。

1）图5-练27(a)中情形。设小球接近地面时的速度为 $v_{1}$ ，则依机械能守恒定律 $v_{1}$ 满足

$$
\frac {1}{2} m v _ {1} ^ {2} = m g l \quad \text {即} \quad v _ {1} = \sqrt {2 g l}\tag{①}
$$

方向向下。杆中张力 $T_{1}$ 满足

$$
T _ {1} = m \frac {v _ {1} ^ {2}}{l} = 2 m g\tag{②}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/cebae80becd76c399d0fba9d5ed458338b966d8005b88cd45291deda682c263a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/9df32d03e60acb5dee6d9be6f475513469ca476f6b767f94147810ab9eab087f.jpg)



(a)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/e8aece925d93c287115ceaad68ca7e440eacb2d044d37570222d9106a3466da1.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b9bb35f8336f83d04b69dd417e614e4b14e73841997ddc7981010851c0ee4539.jpg)



(d)



图5-练27


2) 图 5-练 27(b) 中情形。当 m 倒下过程中，板与小球均有水平方向运动，但水平方向系统动量始终为零。当小球接近木板时，小球与板均没有水平方向运动分量。如若不然，由于杆长不变，板与小球的水平方向速度方向一定相同，但这破坏了系统水平方向动量为零的动量守恒规则。

但是,板与小球水平方向速度为零并不表示板或小球水平方向加速度为零。此处由于杆的长度不变,所以水平方向(即沿杆方向)的加速度完全是由杆的转动引起。小球与板的加速度方向均指向质心。

小球接近板面的速度 $v_{2}$ ，可由机械能守恒求得

$$
v _ {2} = \sqrt {2 g l}\tag{③}
$$

其方向向下。小球相对于板的加速度为 $a_{m \to M}$ ，小球加速度大小为 $a_{m}$ ，板加速度大小为 $a_{M}$ ，则

$$
a _ {m \rightarrow M} = \frac {v _ {2} ^ {2}}{l} = 2 g\tag{④}
$$

$$
a _ {m \rightarrow M} = a _ {m} + a _ {M}\tag{⑤}
$$

又设杆中张力为 $T_{2}$ ，则

$$
T _ {2} = m a _ {m}\tag{⑥}
$$

$$
T _ {2} = M a _ {M}\tag{⑦}
$$

联立式④～⑦，解得

$$
T _ {2} = \frac {2 M m}{M + m} g\tag{⑧}
$$

还可用等效一体问题(6.5节)求 $T_{2}$ 。当小球接近板面时，m相对M的动力学方程为

$$
T _ {2} = \mu \frac {v _ {2} ^ {2}}{l} = \frac {M m}{M + m} \frac {2 g l}{l} = \frac {2 M m}{M + m} g
$$

3) 图 5-练 27(c) 中情形。在 $A_{3}$ 点有摩擦存在时，由于最大静摩擦力足够大，所以杆下端不会滑动。但是，当杆中张力为零时；摩擦力也随之消失。从此时开始，小球将作斜下抛运动。由于本题要求小球接近地面时的速度以及杆中张力，易知张力 $T_{3}=0$ ，速度大小由机械能守恒得

$$
v _ {3} = \sqrt {2 g l}\tag{⑨}
$$

但是速度 $v_{3}$ 的方向, 必须找出 $A_{3}$ 处摩擦力消失时杆与竖直方向的夹角 $\theta$ , 如图 5-练 27(d) 所示。以及此时的速率 $v_{0}$ , 有关系

$$
\frac {1}{2} m v _ {0} ^ {2} = m g l (1 - \cos \theta), \quad m g \cos \theta = m \frac {v _ {0} ^ {2}}{l}
$$

联立解得

$$
\cos \theta = \frac {2}{3}, v _ {0} = \sqrt {\frac {2 g l}{3}}\tag{⑩}
$$

利用斜向下的抛体运动，接近地面时小球的水平方向速度 $v_{x}$ 和竖直方向的速度 $v_{y}$ 分别满足

$$
v _ {x} = v _ {0} \cos \theta = \frac {2}{3} \sqrt {\frac {2 g l}{3}}\tag{⑪}
$$

$$
v _ {y} ^ {2} - v _ {y 0} ^ {2} = 2 g \cdot l \cos \theta
$$

$$
v _ {y} = \sqrt {v _ {y 0} ^ {2} + 2 g l \cos \theta} = \sqrt {v _ {0} ^ {2} \sin^ {2} \theta + 2 g l \cos \theta} = \sqrt {\frac {2}{3} g l \cdot \frac {5}{9} + \frac {4}{3} g l} = \frac {2}{3} \sqrt {\frac {2 3}{6} g l}\tag{⑫}
$$

设速度与水平方向夹角为 $\varphi$ ，则

$$
\tan \varphi = \frac {v _ {y}}{v _ {x}} = \sqrt {\frac {2 3}{6}} \cdot \sqrt {\frac {3}{2}} = \frac {1}{2} \sqrt {2 3}\tag{⑬}
$$

$$
v _ {3} = \sqrt {v _ {x} ^ {2} + v _ {y} ^ {2}} = \sqrt {2 g l}
$$

与式⑨中 $v_{3}$ 相同。

【练习5-28】半径为 $R$ 、质量为 $M$ 、表面光滑的半球静置于光滑水平面上。半球顶端有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/df41822e8fc404723778d14bd7e5eb76ae21a2ccbb2a086effbe28e59e703553.jpg)



图5-练28


一质量为 m 的小滑块从静止开始下滑, 如图 5-练 28 所示。在 $\theta$ 位置处脱离半球。已知 $\cos\theta=0.7$ , 求 M/m。

分析与解 当半球顶上滑块自静止下滑时,通过滑块与半球间的相互作用,半球将向相反的水平方向移动。滑块到达 $\theta$ 位置时,由题知,滑块将离但又未离半球面,半球对滑块的支承力降为零,即此时刻滑块与半球间无相互作用,小滑块将脱离半球。设此时滑块相对半球的速度为 v,

半球水平向左速度为 V。

由于滑块与半球系统水平方向无外力作用,所以水平方向动量守恒,即满足方程

$$
m (v \cos \theta - V) = M V\tag{①}
$$

由系统机械能守恒，得

$$
m g R (1 - \cos \theta) = \frac {1}{2} m [ (v \cos \theta - V) ^ {2} + (v \sin \theta) ^ {2} ] + \frac {1}{2} M V ^ {2}\tag{②}
$$

当小滑块运动到图示位置时,滑块与半球无相互作用,此刻半球无加速度,半球参照系为惯性系,滑块的位置又在圆上,因此可写出此时半球系中的法向动力学方程

$$
m g \cos \theta = \frac {m v ^ {2}}{R}\tag{③}
$$

联立方程①、②、③，消去 v 和 V，整理得比值

$$
\frac {M}{m} = \frac {\cos^ {3} \theta - 3 \cos \theta + 2}{3 \cos \theta - 2} \approx 2. 4 3
$$

这里的运算,已利用题给条件 $\cos\theta=0.7$ 。

【练习 5-29】一质量为 M、半径为 R 的半圆环，竖直放置于水平面上（假设圆环不倒下，

也不能沿水平面滑动——水平地面足够粗糙)。一质量为 m 的小珠套在大圆环上，并静置于环的顶端。今小珠受轻微扰动向右无摩擦滑下。问小珠滑至什么位置(用图 5-练 29 中 $\theta$ 表示)可使半圆环右端 A 点与水平面间的作用力为零？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/db20e1486b4de43b3db7c531e4aa3254fcc5fc325736522145c14b6ebe52576f.jpg)



图5-练29


分析与解 小珠自环顶由静止开始下滑。初始阶段,小珠速

度小,重力在法向分力的一部分作为向心力,另一部分由环对珠的支承力抵消。当珠的高度不断下降,速度渐渐变大,在某一位置 $\theta_{0}$ 处,重力在法向分力全部作为向心力,环与珠之间无相互作用。

小珠进一步下滑,速度进一步加大,重力在法向分力已不足以维持小珠的圆周运动,为维持小珠在环上运动,还需由环对小珠施加另一部分向心力。它的反作用力就是小珠对半圆环沿环法向向外的力。此力有可能使半圆环右端 A 点抬起来。设半圆环右端 A 点与水平面间无相互作用,但环上 A 点还未离开水平地面时,小珠与环间的相互作用力大小为 N(法向力),小珠位置在 $\theta_{1}$ , 小珠速率为 $v_{1}$ 。此时, 小珠运动满足的法向动力学方程为

$$
m g \cos \theta_ {1} + N = \frac {m v _ {1} ^ {2}}{R}\tag{①}
$$

并满足机械能守恒条件

$$
m g R (1 - \cos \theta_ {1}) = \frac {1}{2} m v _ {1} ^ {2}\tag{②}
$$

与此同时，对于半圆环可以写出相对于半圆环左端点 B 的力矩平衡方程，即半圆环重力相对于 B 的力矩等于小珠在 $\theta_{1}$ 处作用在环上径向向外的力 N 对 B 点的力矩，即

$$
M g R = N R \cos \theta_ {1}\tag{③}
$$

联立方程①～③，消去 $v_{1}, N$ ，得 $\theta_{1}$ 满足的方程

$$
3 m \cos^ {2} \theta_ {1} - 2 m \cos \theta_ {1} + M = 0
$$

解得为满足题文要求,小珠将滑至 $\theta_{1}$ :

$$
\cos \theta_ {1} = \frac {1}{3} \left(1 \pm \sqrt {1 - \frac {3 M}{m}}\right)
$$

由于在小珠到达

$$
\theta_ {1} > \arccos \left[ \frac {1}{3} \left(1 + \sqrt {1 - \frac {3 M}{m}}\right) \right]
$$

时半圆环右端点已离开水平台,因此 $\theta_{1}$ 的另一个解(在假设环不动时解得)在此是非物理解。最后得

$$
\theta_ {1} = \arccos \left[ \frac {1}{3} \left(1 + \sqrt {1 - \frac {3 M}{m}}\right) \right]
$$

显然，上述解存在的条件是

$$
1 - \frac {3 M}{m} \geqslant 0 \quad \text {即} \quad m \geqslant 3 M
$$

## 5.5 碰撞

碰撞是相当广泛的一类物体间的相互作用。处理这类问题是动量守恒定律最重要的应用之一。

在碰撞问题中,一般都认为各物体在碰前或碰后均相距甚远,没有相互作用,分别作惯性运动。只有在相互接近的很短时间内才发生相互作用。相互作用可能有各种各样的形式,也可能产生各种各样的结果,可能使两个物体各自的动量和能量发生变化,也可能使两个物体结合在一起,也可能产生新的碎片或新的粒子。碰撞所研究的是碰前的自由状态与碰后的自由状态间的联系。显然碰撞的中间过程是很复杂的,一方面因为碰撞时物体之间的作用力很强,力的具体情况难以确定,另一方面因为碰撞的细节难以测量和记录。然而,对碰撞问题的研究十分重要。现代物理学所研究的碰撞问题大多是微观粒子之间的碰撞,粒子间的相互作用是非接触作用。卢瑟福在20世纪初利用著名的 $\alpha$ 散射实验建立了原子的核式结构模型,就是利用 $\alpha$ 粒子轰击金属铂薄膜,根据 $\alpha$ 粒子与铂原子碰撞后散射角的分布规律得到的结论。

在宏观现象中,碰撞意味着两个物体直接接触。根据碰前和碰后物体的性质,可以把碰撞分成弹性碰撞和非弹性碰撞。所谓弹性碰撞是指碰前碰后物体保持不变,既没有大小形状的变化,也没有内部状态的变化。如果碰后两体合并以同一速度运动,则称为完全非弹性碰撞。平常遇到的大多介于以上两者之间的非弹性碰撞,即两物体碰后形状有变,或者内部状态有变,但以不同速度分离运动。

尽管日常所遇到的碰撞现象多属非弹性碰撞,因为碰撞往往伴随物体变热或改变物体内部的状态,但是弹性碰撞仍是研究碰撞问题中的一个重要课题。原子、分子的碰撞是一种十分理想的弹性碰撞,即使这样的碰撞也不完全是弹性的,不然人们就会无法理解能量怎么会以光或热辐射的形式从气体中释放出来。在气体分子的碰撞中,偶尔会有低能红外线发射出来,这种情况非常罕见,发射的能量也很微小。所以对于大多数场合,气体中的分子碰撞仍被认为是完全弹性的。

综上所述，机械能守恒的碰撞是弹性碰撞；机械能不守恒的碰撞是非弹性碰撞。不管是何种碰撞，在不受外力作用(或外力可忽略)条件下，动量守恒定律均成立。

## 5.5.1 正碰撞

设质量分别为 $m_{1}$ 和 $m_{2}$ 的两平动物体(设作平动的小球)，碰前速度分别为 $u_{1}$ 和 $u_{2}$ ，碰后速度为 $v_{1}$ 和 $v_{2}$ 。两物体的碰撞通常在极其短暂的时间内完成，相互作用极其猛烈。在碰撞过程中，或无外力作用，或受到有限大小的外力作用，但因作用时间极短，有限外力的冲量可

以忽略不计，体系动量守恒。

如果碰前两小球速度 $u_{1}$ 和 $u_{2}$ 沿两球中心的连线，这种碰撞称为正碰撞。在正碰撞情况下，碰后两小球的运动速度方向仍沿连线方向。在正碰撞时，小球的速度只需用代数值表示其大小和方向。

在碰撞的短时间 $\Delta t$ 内，两小球首先相互接触，接着相互挤压，两球分别产生形变和试图恢复形变的力，在 $u_{1} > u_{2}$ 的阶段中， $u_{1}$ 渐小， $u_{2}$ 渐大，直至变为同一速度 w，达到最大压缩状态。这个阶段称为压缩阶段。随后，由于两小球形变逐渐恢复， $m_{1}$ 速度继续减小， $m_{2}$ 速度继续增大，两小球速度分别达到 $v_{1}$ 和 $v_{2}$ 后相互分离。这个阶段称为恢复阶段。

两小球碰撞过程动量守恒，有方程

$$
m _ {1} u _ {1} + m _ {2} u _ {2} = m _ {1} v _ {1} + m _ {2} v _ {2}\tag{5.29}
$$

如果碰撞是弹性的,还有动能守恒方程

$$
\frac {1}{2} m _ {1} u _ {1} ^ {2} + \frac {1}{2} m _ {2} u _ {2} ^ {2} = \frac {1}{2} m _ {1} v _ {1} ^ {2} + \frac {1}{2} m _ {2} v _ {2} ^ {2}\tag{5.30}
$$

由这两方程联立可得

$$
u _ {1} - u _ {2} = v _ {2} - v _ {1}\tag{5.31}
$$

即碰前接近速度等于碰后分离速度。这里应该指出：

（1）上述三个方程中两个方程是独立的。如果已知两小球的初始速度，要求两小球的末速度，就可以应用上述三个方程中的任意两个方程。但是这里稍有差别，若选择的两个方程中包括方程(5.30)，由于它是二次方程，因此解得的速度有两组解。若选择方程(5.29)和(5.31)，因为这两个方程都是一次方程，因此联立求得的碰后速度只有一组。何故？稍加审查，就会发现，在由方程(5.29)和(5.30)联立得到方程(5.31)过程中，丢失一组解

$$
v _ {1} = u _ {1}, \quad v _ {2} = u _ {2}
$$

即初始值。

(2) 由方程(5.29)和(5.30)联立解出的两组解中,一组是碰前两小球速度,另一组是碰后两小球速度。只要任意选取其中一组解为碰前初始值,则另一组解必为碰后的值。由此,可以得出结论:弹性正碰撞是一种可逆碰撞。

利用方程(5.29)和(5.31)解得两球碰后速度为

$$
v _ {1} = \frac {m _ {1} - m _ {2}}{m _ {1} + m _ {2}} u _ {1} + \frac {2 m _ {2}}{m _ {1} + m _ {2}} u _ {2}\tag{5.32}
$$

$$
v _ {2} = \frac {2 m _ {1}}{m _ {1} + m _ {2}} u _ {1} - \frac {m _ {1} - m _ {2}}{m _ {1} + m _ {2}} u _ {2}\tag{5.33}
$$

从中可以看出: 当 $m_{1}=m_{2}$ 时, 得 $v_{1}=u_{2}, v_{2}=u_{1}$ , 即两球互相交换速度。我们还可以把 $v_{1}$ 、 $v_{2}$ 的表达式(5.32)和(5.33)改写为

$$
v _ {1} = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}} - \frac {m _ {2}}{m _ {1} + m _ {2}} (u _ {1} - u _ {2})\tag{5.34}
$$

$$
v _ {2} = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}} + \frac {m _ {1}}{m _ {1} + m _ {2}} (u _ {1} - u _ {2})\tag{5.35}
$$

这两个表达式中右式第一项为两小球质心速度 $v_{C}$ ，第二项为碰后相对速度 $v_{2}-v_{1}$ （即 $u_{1}-u_{2}$ ）按质量反比的分配，以保证质心系中动量为零。碰后运动在前的 $m_{2}$ ，速度比质心速度快，第二项取正号；碰后运动在后的 $m_{1}$ ，速度比质心速度慢，第二项取负号。

在被加速了的粒子对靶粒子的碰撞实验中,常常认为靶粒子是静止不动的,即 $u_{2}=0$ 。在这种情况下有重要结论:

（i）当 $m_{1} > m_{2}$ 时， $v_{1} > 0$ ，入射粒子碰后仍向前运动。极限情形下，即 $m_{1} \gg m_{2}$ 时， $v_{1} \approx u_{1}, v_{2} \approx 2u_{1}$ ，即大球几乎保持碰前速度前进，而原静止小球以两倍于大球的速度前进。

（ii）当 $m_{1} < m_{2}$ 时， $v_{1} < 0$ ，入射粒子碰后反向运动。极限情形下，即 $m_{1} \ll m_{2}$ 时， $v_{1} \approx -u_{1}, v_{2} \approx 0$ ，即碰后大球几乎不动，小球以与碰前相等的速率返回。

（ⅲ）当 $m_{1}=m_{2}$ 时， $v_{1}=0, v_{2}=u_{1}$ ，即前面已得到过的两球交换速度。

(iv) $m_{2}$ 所得到的动能 $\Delta E_{\mathrm{k2}}$ 与碰前 $m_{1}$ 的动能 $E_{\mathrm{kl}}$ 之比为

$$
\frac {\Delta E _ {\mathrm{k} 2}}{E _ {\mathrm{k} 1}} = \frac {\frac {m _ {2} v _ {2} ^ {2}}{2}}{\frac {m _ {1} u _ {1} ^ {2}}{2}} = \frac {4 m _ {1} m _ {2}}{(m _ {1} + m _ {2}) ^ {2}} = \frac {\frac {4 m _ {1}}{m _ {2}}}{\left(1 + \frac {m _ {1}}{m _ {2}}\right) ^ {2}} = \frac {4}{\frac {m _ {1}}{m _ {2}} + 2 + \frac {m _ {2}}{m _ {1}}}\tag{5.36}
$$

结果中，当 $m_{1} = m_{2}$ 时，分母取极小， $\Delta E_{\mathrm{k2}} / E_{\mathrm{k1}}$ 取极大值。这说明，在 $u_{2} = 0$ 的条件下， $m_{2}$ 越接近 $m_{1}$ 的大小时， $m_{1}$ 丢失的动能越多。此结论提供了核反应堆中快中子减速剂选择的原则之一。通常选择重水(含氘)或石墨作为中子减速剂。

对于一般的非弹性正碰撞,动量守恒方程(5.29)成立,动能不再守恒,或者说碰后相对分离速度不再等于碰前相对接近速度。实验指出,一般非弹性碰撞的碰后相对分离速度与碰前相对接近速度满足关系

$$
v _ {2} - v _ {1} = e (u _ {1} - u _ {2})\tag{5.37}
$$

其中 e 被称为弹性恢复系数, 它仅与物体的质料(相应的弹性)有关。对于完全弹性体, e = 1, 例如象牙接近于此值; 对于完全非弹性体, e = 0, 例如黏泥; 一般非弹性体, 0 < e < 1。方程 (5.37) 被称为牛顿碰撞定律。

由方程(5.29)和(5.37)，可以解得

$$
v _ {1} = \frac {m _ {1} - e m _ {2}}{m _ {1} + m _ {2}} u _ {1} + \frac {(1 + e) m _ {2}}{m _ {1} + m _ {2}} u _ {2}\tag{5.38}
$$

$$
v _ {2} = \frac {(1 + e) m _ {1}}{m _ {1} + m _ {2}} u _ {1} - \frac {e m _ {1} - m _ {2}}{m _ {1} + m _ {2}} u _ {2}\tag{5.39}
$$

也可改写为

$$
v _ {1} = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}} - \frac {m _ {2}}{m _ {1} + m _ {2}} e (u _ {1} - u _ {2})\tag{5.40}
$$

$$
v _ {2} = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}} + \frac {m _ {1}}{m _ {1} + m _ {2}} e (u _ {1} - u _ {2})\tag{5.41}
$$

与弹性碰撞中 $v_{1}$ 和 $v_{2}$ 表达式(5.34)和(5.35)相类似，上述两表达式右式第一项为两小球质心速度 $v_{\mathrm{C}}$ ，第二项为碰后相对速度 $v_{2} - v_{1}$ [即 $e(u_{1} - u_{2})]$ 按质量反比的分配，以保证质心系中动量为零。碰撞过程中损失的动能为

$$
\Delta E = \frac {1}{2} (1 - e ^ {2}) \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} (u _ {1} - u _ {2}) ^ {2}\tag{5.42}
$$

由于质心运动部分的动能碰撞前后没有变化,损失的是相对运动动能。依方程(5.17)碰前相对运动动能 $\frac{1}{2}\mu (u_1 - u_2)^2$ 与碰后相对运动动能 $\frac{1}{2}\mu (v_{2} - v_{1})^{2}\left[\text{即}\frac{1}{2}\mu e^{2}(u_{1} - u_{2})^{2}\right]$ 之差，与表达式(5.42)相同。由此式可知，对于完全弹性碰撞， $e = 1$ ，动能守恒；对于完全非弹性碰撞， $e = 0$ ，动能损失最大。

【练习 5-30】一质量为 m 的入射粒子与一质量为 M 的原来静止的靶粒子发生正碰。若已知碰后会有定量的能量 E 转移到靶粒子的内部（即作为靶粒子内能的增值），问入射粒子至少应具有多大的初始动能？

分析与解 设入射粒子的初始速度为 $v_{0}$ ，则初动能为

$$
E _ {\mathrm{k0}} = \frac {1}{2} m v _ {0} ^ {2}
$$

m 与 M 正碰, 有动量守恒和能量守恒关系式

$$
m v _ {0} = m v + M V, \quad \frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} m v ^ {2} + \frac {1}{2} M V ^ {2} + E
$$

其中 v 和 V 分别为碰后入射粒子和靶粒子的速度。这两个方程中，v、V、 $v_{0}$ 三个量未知，联立消去 V，用 $v_{0}$ 表达 v。联立消去 V 后，整理得 v 的二次方程

$$
\left(m + \frac {m ^ {2}}{M}\right) v ^ {2} - 2 \frac {m ^ {2}}{M} v _ {0} v + \left(\frac {m ^ {2}}{M} v _ {0} ^ {2} - m v _ {0} ^ {2} + 2 E\right) = 0
$$

由于 v 必须为实数, 即 v 要求实数解, 必满足条件

$$
\left(2 \frac {m ^ {2}}{M} v _ {0}\right) ^ {2} - 4 \left(m + \frac {m ^ {2}}{M}\right) \left(\frac {m ^ {2}}{M} v _ {0} ^ {2} - m v _ {0} ^ {2} + 2 E\right) \geqslant 0
$$

解得

$$
v _ {0} \geqslant \sqrt {\frac {2 (M + m)}{M m} E}
$$

即入射粒子初始动能应满足条件为

$$
E _ {\mathrm{k0}} = \frac {1}{2} m v _ {0} ^ {2} \geqslant \frac {M + m}{M} E
$$

说明 尽管有部分能量转移到靶粒子内部,但系统动量守恒仍成立。产生这种能量转移的下限,就是把质心系中的动能(即相对运动动能)全部转变为 E,而质心动能不变。得

$$
\frac {1}{2} \mu v _ {0} ^ {2} \geqslant E \quad \left(\text {其中} \mu = \frac {M m}{M + m}\right)
$$

由此，立即得到 $E_{\mathrm{k0}}$ 。

【练习 5-31】两个匀质钢球, 质量密度相同, 下面一个的半径为 2a, 上面一个的半径为 a, 由一水平巨形钢板平面上高 h 处(按大球的球心测量)下落。如图 5-练 31 所示。假定两球球心始终在一竖直线上, 而且所有的碰撞均是弹性的。求两球下落并与钢板碰后, 上面那个球将达到的最大高度(球心到钢板平台)是多少?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3f1a71ef4930aa76f4fbe1633f18f2bfeceb3da68aacc8a09471b79ec6b44663.jpg)


分析与解 设上面小球质量为 $m_{1}$ ，下面大球质量为 $m_{2}$ ，显然， $m_{2}=8m_{1}$ 。当两球下落、大球落地时的共同速度为

图5-练31

$$
v _ {2} = \sqrt {2 g (h - 2 a)}
$$

大球同地面作弹性碰撞,弹起向上的速度仍为 $v_{2}$ , 接着大球与向下的小球作弹性碰撞, 此时, 小球向下的速度为

$$
v _ {1} = v _ {2}
$$

设大小两球碰后的速度分别为 $v_{2}^{\prime}$ 和 $v_{1}^{\prime}$ ，向上取为正方向。写出两球弹性碰撞的方程

$$
m _ {2} v _ {2} - m _ {1} v _ {1} = m _ {2} v _ {2} ^ {\prime} + m _ {1} v _ {1} ^ {\prime}, \quad v _ {2} + v _ {1} = v _ {1} ^ {\prime} - v _ {2} ^ {\prime}
$$

联立解得

$$
v _ {2} ^ {\prime} = \frac {5}{9} v _ {2} = \frac {5}{9} \sqrt {2 g (h - 2 a)}, \quad v _ {1} ^ {\prime} = \frac {2 3}{9} v _ {2} = \frac {2 3}{9} \sqrt {2 g (h - 2 a)}
$$

利用机械能守恒可以求出小球能达到的最大高度 H(由地面算起至小球球心)为

$$
H = 5 a + \frac {v _ {1} ^ {\prime 2}}{2 g} = 5 a + \frac {5 2 9}{8 1} (h - 2 a)
$$

【练习 5-32】如图 5-练 32(a) 所示，一弹子球由阶梯上逐级弹下，它击在每一步阶梯的同一位置，并且在每一步阶梯上弹起相同的高度。设该阶梯的高和宽均为 s，弹起后与弹起前在竖直方向的速度大小之比等于 e，球与阶梯相碰无摩擦。求弹子球所必需的水平速度和弹起的高度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/40ee994b67459726474c2395b570ce44f3827e3d5bdc632054fb64ce9fe095c5.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6c3d68ed0d342876f0938748ebb56cd5c4fb3b31f92663bfc5aaafb2f8b92182.jpg)



(b)



图5-练32


分析与解 图 5-练 32(b) 表示相继两级阶梯间弹子球的运动。设一级弹起后的速度为 $v_{2}$ ，下一级落地前的速度为 $v_{1}$ ，分别用分量表示：

$$
\boldsymbol {v} _ {1} = v _ {h} \boldsymbol {i} + v _ {i} \boldsymbol {j}, \quad \boldsymbol {v} _ {2} = v _ {h} \boldsymbol {i} + v _ {f} \boldsymbol {j}
$$

其中 $v_{i}, v_{f}$ 为代数值。利用碰撞关系

$$
- v _ {f} = e v _ {i}\tag{①}
$$

以及一级弹起后至下一级弹起前机械能守恒，即

$$
\frac {1}{2} m \left(v _ {h} ^ {2} + v _ {i} ^ {2}\right) = \frac {1}{2} m \left(v _ {h} ^ {2} + v _ {f} ^ {2}\right) + m g s\tag{②}
$$

联立解得

$$
v _ {i} ^ {2} = \frac {2 g s}{1 - e ^ {2}}\tag{③}
$$

利用运动学关系

$$
v _ {i} = v _ {f} + g t
$$

$$
t = \frac {v _ {i} - v _ {f}}{g} = \frac {v _ {i} (1 + e)}{g} = \frac {1 + e}{g} \sqrt {\frac {2 g s}{1 - e ^ {2}}}\tag{④}
$$

$$
s = v _ {h} t
$$

$$
v _ {h} = \frac {g s}{1 + e} \sqrt {\frac {1 - e ^ {2}}{2 g s}}\tag{⑤}
$$

最后求出弹起高度 H:

$$
\frac {1}{2} m v _ {f} ^ {2} = m g H
$$

$$
H = \frac {v _ {f} ^ {2}}{2 g} = \frac {e ^ {2}}{2 g} v _ {i} ^ {2} = \frac {e ^ {2} s}{1 - e ^ {2}}\tag{⑥}
$$

式⑤、⑥即为水平速度和弹起的高度。

【练习5-33】如图5-练33(a)所示，一截面为等腰直角三角形的棱柱 $ABC$ ，被约束在一光滑平面轨道上， $AB$ 边只能沿 $DE$ 光滑轨道运动。现有一质量与棱柱 $ABC$ 质量 $m$ 相同的光滑小球，在与 $ABC$ 同一水平内沿垂直于轨道 $DE$ 的方向，以速度 $v_0$ 与处于静止的 $ABC$ 发生完全弹性碰撞。

1）求碰后它们各自的速度；

2）设光滑小球与棱柱 ABC 碰撞时弹性恢复系数为 e，求碰后各自的速度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/57ec7a9728c4086202a34604ab6a528a9da8b0113ca5420ff6c971cefef63b39.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/4ce5d9727533f90df2f06d12c702ad3a610ae060f06c3cbda315df11603e0511.jpg)



(b)



图5-练33


分析与解 1) 分别以小球和棱柱 $ABC$ 作为研究对象, 并设碰后小球速度为 $v$ , 方向与轨道方向夹 $\theta$ 角, 棱柱的速度为 $V$ , 方向沿轨道, 如图 5-练 33(b) 所示。

小球与棱柱系统沿轨道方向动量守恒、机械能守恒，有

$$
m v \cos \theta = m V\tag{①}
$$

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} m v ^ {2} + \frac {1}{2} V ^ {2}\tag{②}
$$

以上两方程中，有三个未知量：v、V 和 $\theta$ 。还需一个方程。

以小球为对象,它与棱柱 ABC 碰撞中,受到垂直于 AC 面的水平力 N 作用。由动量定理得

$$
N \Delta t = m v - m v _ {0}
$$

此矢量式在 $AC$ 方向上的分量式为

$$
0 = m v \cos (4 5 ^ {\circ} - \theta) - m v _ {0} \cos 4 5 ^ {\circ}
$$

即

$$
v (\cos \theta + \sin \theta) = v _ {0}\tag{③}
$$

联立方程①、②、③，解得

$$
\tan \theta = \frac {1}{2}\tag{④}
$$

$$
v = \frac {\sqrt {5}}{3} v _ {0}\tag{⑤}
$$

$$
V = \frac {2}{3} v _ {0}\tag{⑥}
$$

（2）仍然以小球与棱柱 $ABC$ 作为研究对象，并对1)小题中对应的 $\pmb{v},\theta ,V,N$ 分别设为 $\pmb{v}^{\prime},\theta^{\prime},\pmb {V}^{\prime},\pmb {N}^{\prime}$ ，仍采用图5-练33(b)。

写出碰撞前后小球与棱柱系统沿轨道方向动量守恒方程、沿 AC 面法向牛顿碰撞定律以及碰撞中小球受到垂直于 AC 面方向水平力 $N'$ 作用所满足的动量定理(矢量方程)，即

$$
m v ^ {\prime} \cos \theta^ {\prime} = m V ^ {\prime}\tag{⑦}
$$

$$
V ^ {\prime} \cos 4 5 ^ {\circ} - \left[ - v ^ {\prime} \sin (4 5 ^ {\circ} - \theta^ {\prime}) \right] = e v _ {0} \sin 4 5 ^ {\circ}\tag{⑧}
$$

$$
\mathbf {N} ^ {\prime} \Delta t = m \mathbf {v} ^ {\prime} - m \mathbf {v} _ {0}\tag{⑨}
$$

化简式⑧, 得

$$
V ^ {\prime} + v ^ {\prime} \left(\cos \theta^ {\prime} - \sin \theta^ {\prime}\right) = e v _ {0}\tag{⑩}
$$

写出式⑨在 $AC$ 方向上的分量式为

$$
0 = m v ^ {\prime} \cos (4 5 ^ {\circ} - \theta^ {\prime}) - m v _ {0} \sin 4 5 ^ {\circ}
$$

即

$$
v ^ {\prime} (\cos \theta^ {\prime} + \sin \theta^ {\prime}) = v _ {0}\tag{⑪}
$$

联立方程⑦、⑩、⑪，得

$$
\tan \theta^ {\prime} = \frac {2 - e}{1 + e}, \quad v ^ {\prime} = \frac {\sqrt {1 + \tan^ {2} \theta^ {\prime}}}{1 + \tan \theta^ {\prime}} v _ {0} = \frac {v _ {0}}{3} \sqrt {(1 + e) ^ {2} + (2 - e) ^ {2}}, \quad V ^ {\prime} = \frac {1 + e}{3} v _ {0}
$$

说明: 在 2) 小题中, 有人不能正确写出牛顿碰撞定律方程⑧。其原因是棱柱被约束在光滑的平面轨道上。我们在“正碰撞”这一节中已指出, 弹性恢复系数 e 仅与相碰物体的质料有关。在测定象牙球之间的弹性恢复系数时, 只要是材质相同的象牙, 无论是做成两个小象牙球相碰撞, 还是做成两个大象牙球碰撞, 测得的 e 值是相等的, 甚至用一个象牙球与一个固定在地面的象牙板相碰所测得的 e 值也是相同的。这说明, 相碰物体受约束, 只改变碰撞时的有效质量, 不改变弹性恢复系数 e。碰撞定律仍写成: 碰后分离速度与碰前接近速度之比等于弹性恢复系数 e。

【练习 5-34】三个大小相同、质量不同的小球，并排平行地悬挂在同样长度的绳上，彼此

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/98349e2ea8352bc9557b875272ec564a94bc9f35f3071029d816fd0b22d14464.jpg)



图5-练34


互相接触。今把质量为 $m_{1}$ 的第一个小球拉开，上升到高为 h 处，再自由释放，如图 5-练 34 所示。要使第一个小球与质量为 $m_{2}$ 的第二个小球、第二个小球与质量为 $m_{3}$ 的第三个小球碰后，三球具有相同的动量，问 $m_{2}$ 和 $m_{3}$ 各为多大（用 $m_{1}$ 表示）？三球碰后各上升多高？设所有碰撞均为弹性碰撞。

分析与解 由于碰撞是弹性碰撞,满足动能守恒,在摆动中满足机械能守恒。各次碰撞逐次讨论。

$m_{1}$ 与 $m_{2}$ 的碰撞。未碰前 $m_{1}$ 的动量为 $p_{1}$ ，即

$$
p _ {1} = m _ {1} v _ {1} = m _ {1} \sqrt {2 g h}
$$

两球相碰的守恒方程

$$
p _ {1} = p _ {1} ^ {\prime} + p _ {2} ^ {\prime}, \quad \frac {p _ {1} ^ {2}}{2 m _ {1}} = \frac {p _ {1} ^ {\prime 2}}{2 m _ {1}} + \frac {p _ {2} ^ {\prime 2}}{2 m _ {2}}
$$

其中 $p_1'$ 和 $p_2'$ 为碰后 $m_1$ 和 $m_2$ 的动量。联立解得

$$
p _ {1} ^ {\prime} = \frac {m _ {1} - m _ {2}}{m _ {1} + m _ {2}} p _ {1}, \quad p _ {2} ^ {\prime} = \frac {2 m _ {2}}{m _ {1} + m _ {2}} p _ {1}
$$

$m_{2}$ 和 $m_{3}$ 的碰撞。碰撞的守恒方程

$$
p _ {2} ^ {\prime} = p _ {2} ^ {\prime \prime} + p _ {3} ^ {\prime}, \quad \frac {p _ {2} ^ {\prime 2}}{2 m _ {2}} = \frac {p _ {2} ^ {\prime \prime 2}}{2 m _ {2}} + \frac {p _ {3} ^ {\prime 2}}{2 m _ {3}}
$$

其中 $p_2^{\prime \prime}$ 和 $p_3^{\prime}$ 为碰后 $m_{2}$ 和 $m_{3}$ 的动量。联立解得

$$
p _ {2} ^ {\prime \prime} = \frac {m _ {2} - m _ {3}}{m _ {2} + m _ {3}} p _ {2} ^ {\prime} = \frac {m _ {2} - m _ {3}}{m _ {2} + m _ {3}} \cdot \frac {2 m _ {2}}{m _ {1} + m _ {2}} p _ {1}
$$

$$
p _ {3} ^ {\prime} = \frac {2 m _ {3}}{m _ {2} + m _ {3}} p _ {2} ^ {\prime} = \frac {2 m _ {3}}{m _ {2} + m _ {3}} \cdot \frac {2 m _ {2}}{m _ {1} + m _ {2}} p _ {1}
$$

为了使碰后三个小球动量相等,即

$$
p _ {1} ^ {\prime} = p _ {2} ^ {\prime \prime} = p _ {3} ^ {\prime}
$$

得到

$$
\frac {m _ {1} - m _ {2}}{m _ {1} + m _ {2}} = \frac {m _ {2} - m _ {3}}{m _ {2} + m _ {3}} \cdot \frac {2 m _ {2}}{m _ {1} + m _ {2}} = \frac {2 m _ {3}}{m _ {2} + m _ {3}} \cdot \frac {2 m _ {2}}{m _ {1} + m _ {2}}
$$

即

$$
m _ {1} - m _ {2} = \frac {4 m _ {2} m _ {3}}{m _ {2} + m _ {3}}, 2 m _ {2} (m _ {2} - m _ {3}) = 4 m _ {2} m _ {3}
$$

解得

$$
m _ {2} = \frac {1}{2} m _ {1}, \quad m _ {3} = \frac {1}{6} m _ {1}
$$

因三小球动量相等,质量 $m_{1}>m_{2}>m_{3}$ , 所以三小球各自摆向最高点。

设三个小球上升的高度分别为 $h_1, h_2, h_3$ ，且

$$
p _ {1} ^ {\prime} = p _ {2} ^ {\prime \prime} = p _ {3} ^ {\prime} = \frac {1}{3} p _ {1}, \quad h = \frac {p _ {1} ^ {2}}{2 m _ {1} ^ {2} g}
$$

利用第一个小球在无碰撞下摆动,高度 h 表示碰后三小球的高度:

$$
\frac {p _ {1} ^ {\prime 2}}{2 m _ {1}} = m _ {1} g h _ {1} \quad \text {即} \quad h _ {1} = \frac {p _ {1} ^ {\prime 2}}{2 m _ {1} ^ {2} g} = \frac {p _ {1} ^ {2}}{1 8 m _ {1} ^ {2} g} = \frac {h}{9}
$$

同理可得

$$
h _ {2} = \frac {p _ {2} ^ {\prime \prime 2}}{2 m _ {2} ^ {2} g} = \frac {4 h}{9}, \quad h _ {3} = \frac {p _ {3} ^ {\prime 2}}{2 m _ {3} ^ {2} g} = 4 h
$$

【练习5-35】如图5-练35所示，水平桌面上有一质量为 $m = 0.5$ 千克的长条形盒，运动时与桌面的摩擦系数 $\mu = 0.125$ 。在盒内左端放一个质量同为 $m$ 的小物块，物块与盒间无摩擦，在盒内的最大行程 $L = 0.5$ 米，初始时小物块与盒系统静止，且物块与盒左端内壁接触。

今在盒左端外壁突然给一向右的冲量 $I = 1$ 牛顿·秒，设物块与盒间碰撞没有机械能损失，且碰撞时间极短，则物块与盒所组成的系统从开始运动到完全停止所用时间是多少？取 $g = 10$ 

米/秒 $^{2}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/8ecaa7f4117553f8a12662d6349bdfc52a696cc506cce36c63590ba4d5fe1b0a.jpg)



图5-练35


分析与解 盒受打击,获动量 I = mv 。盒与物块相碰,因两者质量相等,盒与物块交换速度,盒停止,物块获得的速度 $v_{1}$ 为

$$
v _ {1} = \frac {I}{m} = \frac {1}{0 . 5} = 2 (\text { 米   /   秒 })
$$

在此前经历的时间略而不计。

以后的运动,从物体以速度 $v_{1}$ 在静止盒内匀速运动开始,达盒右端与盒相碰,交换速度,物静止,盒向右作匀减速运动,当盒左端与物接触(未碰)时,盒速度降为 $v_{2}$ , 盒与物相碰再次交换速度,盒静止。自此,物开始以 $v_{2}$ 匀速向右运动,重复前面的过程。最后,当物以某一速度 $v_{n}$ 向右运动,在静止盒右端两者相碰,交换速度,物静止,盒以速度 $v_{n}$ 向右运动,终于,在盒左端未与物相碰而停止为止。

从以上分析知,物在静止盒内的运动均为匀速运动,物起了传递速度的作用。盒在桌面上运动是一个匀减速运动,由于物的运动只起到传递速度的作用,因此,把盒的各段匀减速运动作为整个运动。就是一个以 $v_{1}$ 为初速、以 $a = \mu \cdot 2mg/m = 2\mu g$ 为加速度值、以末速度为零的匀减速运动。总位移

$$
l = \frac {v _ {1} ^ {2}}{2 \cdot 2 \mu g} = \frac {4}{4 \times 0 . 1 2 5 \times 1 0} = 0. 8 (\text {米}) > L
$$

经历的时间

$$
t _ {0} = \sqrt {\frac {2 l}{2 \mu g}} = \sqrt {\frac {0 . 8}{0 . 1 2 5 \times 1 0}} = 0. 8 (\text {秒})
$$

物在盒内第一次运动速度为 $v_{1}$ ，所以用时

$$
t _ {1} = \frac {L}{v _ {1}} = \frac {0 . 5}{2} = 0. 2 5 (\text {秒})
$$

物在盒内第二次运动速度为 $v_{2}$ ，这是盒以初速 $v_{1}$ ，阻力 $\mu \cdot 2mg$ 作用下经过位移 L 后的末速度，所以 $v_{2}$ 满足

$$
\begin{array}{r l} & {\frac {1}{2} m v _ {1} ^ {2} = \mu \bullet 2 m g L + \frac {1}{2} m v _ {2} ^ {2}} \\ & {v _ {2} = \sqrt {v _ {1} ^ {2} - 4 \mu g L} = \sqrt {4 - 4 \times 0 . 1 2 5 \times 1 0 \times 0 . 5} = 1. 2 2 5 (\text {米/秒})} \end{array}
$$

所以，物块在盒内第二次以速度 $v_{2}$ 作匀速运动所用时间为

$$
t _ {2} = \frac {L}{v _ {2}} = \frac {0 . 5}{1 . 2 2 5} = 0. 4 1 (\text { 秒 })
$$

此后，盒与物块碰后，位移 l-L=0.3 米后停于桌面。

最后得从初始起直到盒停止运动整个过程总共用的时间

$$
t = t _ {0} + t _ {1} + t _ {2} = 0. 8 + 0. 2 5 + 0. 4 1 = 1. 4 6 (\text {秒})
$$

【练习 5-36】在用 $^{235}$ U 作燃料的核反应堆中， $^{235}$ U 核吸收一个动能约为 0.025eV 的热中子(慢中子)后，可发生裂变反应，放出能量和 2～3 个快中子，而快中子不利于 $^{235}$ U 的裂变。为了能使裂变反应继续下去,需要将反应中放出的快中子减速。有一种减速的方法是使用石墨 $^{12}$ C)作减速剂。设中子与碳原子的碰撞是对心弹性碰撞,问一个动能为 $E_{0}=1.75MeV$ 的快中子需要与静止的碳原子碰撞多少次,才能减速成为 0.025eV 的热中子?

分析与解 设中子和碳核的质量分别为 m 和 M，碰撞前中子的速度为 $v_{0}$ ，碳核静止，碰撞后中子和碳核的速度分别为 v 和 V。因为碰撞是弹性碰撞，所以在碰撞前后，动量和动能均守恒。又因对心碰撞，故有

$$
m v _ {0} = m v + M V\tag{①}
$$

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} m v ^ {2} + \frac {1}{2} M V ^ {2}\tag{②}
$$

解得

$$
v = \frac {m - M}{m + M} v _ {0}\tag{③}
$$

因 $M = 12m$ ，代入式③得

$$
v = - \frac {1 1}{1 3} v _ {0}\tag{④}
$$

负号表示 v 的方向与 $v_{0}$ 方向相反，即与碳核碰撞后中子被反弹。因此，经过一次碰撞后中子的能量为

$$
E _ {1} = \frac {1}{2} m v ^ {2} = \frac {1}{2} m \left(- \frac {1 1}{1 3}\right) ^ {2} v _ {0} ^ {2}
$$

即

$$
E _ {1} = \left(\frac {1 1}{1 3}\right) ^ {2} E _ {0}\tag{⑤}
$$

经过 $2,3,\cdots,n$ 次碰撞后，中子的能量依次为 $E_{2},E_{3},\cdots,E_{n}$ ，有

$$
E _ {2} = \left(\frac {1 1}{1 3}\right) ^ {2} E _ {1} = \left(\frac {1 1}{1 3}\right) ^ {4} E _ {0}
$$

$$
E _ {3} = \left(\frac {1 1}{1 3}\right) ^ {6} E _ {0}
$$

$$
E _ {n} = \left(\frac {E _ {1}}{E _ {0}}\right) ^ {n} E _ {0} = \left(\frac {1 1}{1 3}\right) ^ {2 n} E _ {0}\tag{⑥}
$$

解得

$$
n = \frac {1}{2} \frac {\lg \frac {E _ {n}}{E _ {0}}}{\lg \frac {1 1}{1 3}}\tag{⑦}
$$

将已知条件 $\frac{E_n}{E_0} = \frac{0.025}{1.75 \times 10^6} = \frac{1}{7} \times 10^{-7}$ 代入式⑦，得

$$
n = \frac {\lg \left(\frac {1}{7} \times 1 0 ^ {- 7}\right)}{2 \lg \frac {1 1}{1 3}} = \frac {- 7 - \lg 7}{2 (- 0 . 0 7 2 5 5)} = \frac {7 . 8 4 5 1}{0 . 1 4 5 1} \approx 5 4\tag{⑧}
$$

因此，初能量 $E_0 = 1.75\mathrm{MeV}$ 的快中子经过近54次碰撞后，才成为能量为 $0.025\mathrm{eV}$ 的热中子。

【练习5-37】如图5-练37所示，质量为 $m$ 的长方形箱子，放在光滑的水平地面上，箱内有一质量也为 $m$ 的小滑块，滑块与箱底间无摩擦。开始时箱子静止不动，滑块以恒定的速度 $v_{0}$ 从箱子的 $A$ 壁处向 $B$ 壁处运动，后与 $B$ 壁碰撞。假定滑块与箱壁每碰撞一次，两者相对速度的大小变为该次碰撞前相对速度的 $e$ 倍， $e = 2^{-\frac{1}{4}}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/27bfdf2a26c280f99346a33855cc0c28422b9bd2119a6d94f1e6b9e9fcd90f38.jpg)


1) 要使滑块与箱子这一系统损耗的总动能不超过其初始动能的 40%, 滑块与箱壁最多可碰撞几次?


图5-练37


2）从滑块开始运动到刚完成上述次数的碰撞期间，箱子的平均速度是多少？

分析与解 这里我们采用本章所讲的思想进行处理。

1）这是一个二质点系统，而且水平方向不受外力作用。系统的初始动能为

$$
E _ {0} = \frac {1}{2} m v _ {0} ^ {2}
$$

小滑块与箱子之间的碰撞,损耗的是相对运动动能。未相碰时的相对运动速度为 $v_{0}$ ; 碰一次后相对运动速度为 $ev_{0}$ ; 碰 n 次后相对运动的速度为 $e^{n}v_{0}$ 。因此, 经 n 次碰撞后, 相对运动动能的损失为

$$
\Delta E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \mu v _ {0} ^ {2} - \frac {1}{2} \mu (e ^ {n} v _ {0}) ^ {2} = \frac {1}{2} (1 - e ^ {2 n}) \mu v _ {0} ^ {2} = \frac {1}{4} (1 - e ^ {2 n}) m v _ {0} ^ {2}
$$

其中已利用折合质量 $\mu=\frac{mm}{m+m}=\frac{1}{2}m$ 。因此，经 n 次碰撞后，系统动能损耗与原系统动能之比为

$$
\eta = \frac {\Delta E _ {\mathrm{k}} ^ {\prime}}{E _ {0}} = \frac {1}{2} (1 - e ^ {2 n})
$$

为满足题文要求 $\eta < 40\%$ ，得

$$
1 - e ^ {2 n} \leqslant 0. 8
$$

代入 $e = 2^{-\frac{1}{4}}$ ，解得

$$
n \leqslant 4. 6 4
$$

满足条件的最大正整数为 $n = 4$ 。即物块与箱壁最多可碰撞4次。

2）这里讨论的是完成第四次碰撞前箱子的平均速度。

设第1、2、3、4次碰撞的时刻为 $t_1, t_2, t_3, t_4$ ，每一段时间间隔内箱子与物块间相对位移均为 $L$ ，利用每段时间内相对速度表达式，写出每段时间的表达式

$$
\Delta t _ {0} = t _ {1} - 0 = \frac {L}{v _ {0}}, \quad \Delta t _ {1} = t _ {2} - t _ {1} = \frac {L}{e v _ {0}},
$$

$$
\Delta t _ {2} = t _ {3} - t _ {2} = \frac {L}{e ^ {2} v _ {0}}, \quad \Delta t _ {3} = t _ {4} - t _ {3} = \frac {L}{e ^ {3} v _ {0}}
$$

在表达式(5.34)和(5.35)中已告知,每段时间内箱子的速度等于质心速度和相对质心速度之和。由于系统不受水平方向外力作用,质心速度为一常量,即

$$
v _ {\mathrm{C}} = \frac {1}{2} v _ {0}
$$

本题中因箱子质量与物块质量相等,所以箱子相对质心的速度是相对速度的二分之一。应该注意的是,当箱子速度快于物块速度时,箱子速度等于质心速度加箱子相对质心的速度;当箱子速度慢于物块速度时,箱子速度等于质心速度减箱子相对于质心的速度。根据这种分析,箱子在这四段时间内的速度分别为:

$$
V _ {2} = \frac {1}{2} v _ {0} + \frac {1}{2} e v _ {0} = \frac {1}{2} v _ {0} (1 + e)
$$

$$
V _ {3} = \frac {1}{2} v _ {0} - \frac {1}{2} e ^ {2} v _ {0} = \frac {1}{2} v _ {0} (1 - e ^ {2})
$$

$$
V _ {4} = \frac {1}{2} v _ {0} + \frac {1}{2} e ^ {3} v _ {0} = \frac {1}{2} v _ {0} (1 + e ^ {3})
$$

因此，在第四次碰撞前箱子的平均速度为

$$
\bar {V} = \frac {0 \cdot \Delta t _ {0} + V _ {1} \Delta t _ {1} + V _ {2} \Delta t _ {2} + V _ {3} \Delta t _ {3}}{\Delta t _ {0} + \Delta t _ {1} + \Delta t _ {2} + \Delta t _ {3}} = \frac {v _ {0}}{2}
$$

从运算中可以发现(这里计算过程未给出)，凡偶数次碰撞 $(n=2,4,6,\cdots)$ 以前箱子的平均速度均为此值。

箱子运动的平均速度还有一个简洁的解法：

$$
\text { 箱子的平均速度 } = \frac {\text { 位移 }}{\text { 时间 }} = \frac {\text { 质心的位移 } + \text { 相对质心的位移 }}{\text { 时间 }}
$$

其中相对质心的位移为零，因为箱子相对质心的位置在初态和末态(第四次碰前瞬间)未变。而质心的位移等于质心速度与时间的乘积，因此，箱子的平均速度为 $v_{0}/2$ ，即质心速度。

由此,可以断言,箱子在第6,8,…次碰前的平均速度均为 $v_{0}/2$ ,因为相对质心的位移均为零。

说明 本题1)、2)均可用逐次碰撞进行求解。因为许多书均有这种解法，这里省略。

## 5.5.2 质心系中的正碰撞

上节讨论的是实验室系(L 系)中的正碰撞。但是,对碰撞问题的分析常采用质心系(C 系),因为质心系中两质点对质量中心的动量之和永远为零。质心系中描述碰撞,表达形式简单,物理意义清晰。

设在 L 系中，碰撞前后两质点速度分别为 $u_{1}$ 、 $u_{2}$ 和 $v_{1}$ 、 $v_{2}$ ，则质心速度为

$$
v _ {\mathrm{C}} = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}}\tag{5.43}
$$

在 C 系中，碰撞前后两质点速度分别为 $u_{1}^{\prime}$ 、 $u_{2}^{\prime}$ 和 $v_{1}^{\prime}$ 、 $v_{2}^{\prime}$ ，对应于方程(5.29)和(5.37)有

$$
m _ {1} u _ {1} ^ {\prime} + m _ {2} u _ {2} ^ {\prime} = m _ {1} v _ {1} ^ {\prime} + m _ {2} v _ {2} ^ {\prime} = 0\tag{5.44}
$$

$$
v _ {2} ^ {\prime} - v _ {1} ^ {\prime} = e \left(u _ {1} ^ {\prime} - u _ {2} ^ {\prime}\right)\tag{5.45}
$$

联立解得

$$
v _ {1} ^ {\prime} = - e u _ {1} ^ {\prime}, \quad v _ {2} ^ {\prime} = - e u _ {2} ^ {\prime}\tag{5.46}
$$

这个结果表示，在C系中每个质点碰后的速度为其碰前速度的-e倍。

在 C 系中,碰撞损失的动能为

$$
\Delta E ^ {\prime} = (1 - e ^ {2}) \cdot \frac {1}{2} (m _ {1} u _ {1} ^ {\prime 2} + m _ {2} u _ {2} ^ {\prime 2})\tag{5.47}
$$

由此可知，弹性碰撞， $e = 1$ ，动能守恒；完全非弹性碰撞， $e = 0$ ，动能全部损失，变为零。

在 C 系中,二质点系统的动能就是相对运动的动能,即

$$
E _ {\mathrm{kr}} = \frac {1}{2} \mu \left(\dot {u} _ {1} ^ {\prime} - u _ {2} ^ {\prime}\right) ^ {2} = \frac {1}{2} \left(m _ {1} u _ {1} ^ {\prime 2} + m _ {2} u _ {2} ^ {\prime 2}\right)
$$

其中折合质量 $\mu = \frac{m_1m_2}{m_1 + m_2}$ 。所以C系中碰撞损失的动能可写为

$$
\begin{array}{r l} \Delta E & = \frac {1}{2} \mu (u _ {1} ^ {\prime} - u _ {2} ^ {\prime}) ^ {2} - \frac {1}{2} \mu (v _ {2} ^ {\prime} - v _ {1} ^ {\prime}) ^ {2} = \frac {1}{2} \mu (u _ {1} ^ {\prime} - u _ {2} ^ {\prime}) ^ {2} - \frac {1}{2} \mu e ^ {2} (u _ {1} ^ {\prime} - u _ {2} ^ {\prime}) ^ {2} \\ & = (1 - e ^ {2}) \cdot \frac {1}{2} \mu (u _ {1} ^ {\prime} - u _ {2} ^ {\prime}) ^ {2} \end{array}\tag{5.48}
$$

此式与式(5.47)完全相同。

【练习5-38】质量分别为 $m_{1}$ 和 $m_{2}$ 的两个小球，系在长为 $l$ 的不可伸长的轻绳两端，放置在光滑水面桌面上。初始时绳是拉直的。在桌面上另有一质量为 $m_{3}$ 的光滑小球，以垂直于绳的速度 $u$ 与小球 $m_{1}$ 对心正碰，若恢复系数为 $e$ ，求碰后瞬时绳中的张力。如图5-练38(a)所示。

分析与解 设 $m_{3}$ 与 $m_{1}$ 碰后沿垂直于绳方向的速度分别为 $u'$ 和 $u_{1}$ ，如图 5-练 38(b) 所示。由于绳方向对 $m_{1}$ 的冲量并不影响垂直于绳方向的动量，所以可写出动量守恒方程和碰撞定律方程

$$
m _ {3} u = m _ {3} u ^ {\prime} + m _ {1} u _ {1}, \quad e u = u _ {1} - u ^ {\prime}
$$

联立并消去 $u^{\prime}$ ，解得

$$
u _ {1} = \frac {m _ {3}}{m _ {1} + m _ {3}} (1 + e) u
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/5d3ac2bfeb62b7690151fc7ed6da883c584c61fab86c3b6b85f8838cbfcffb62.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/409a49f5b65915a77283579aaecd881eead08b44e324b982649ed712e51322ff.jpg)



图5-练38


在 $m_{3}$ 与 $m_{1}$ 碰后，考察 $m_{1}$ 和 $m_{2}$ 系统，此系统既有平动，又有转动。为求绳中张力，在质心系中讨论是一种好的选择。

质心沿垂直于绳方向的速度大小为

$$
u _ {\mathrm{C}} = \frac {m _ {1} u _ {1} + m _ {2} u _ {2}}{m _ {1} + m _ {2}} = \frac {m _ {1}}{m _ {1} + m _ {2}} u _ {1}
$$

此处已利用 $u_{2} = 0$ ，小球 $m_{1}$ 离质心的距离为

$$
l _ {1} = \frac {m _ {2}}{m _ {1} + m _ {2}} l
$$

因此，绳的张力 T 满足关系式

$$
\begin{array}{r l} T & = m _ {1} \frac {(u _ {1} - u _ {c}) ^ {2}}{\frac {m _ {2} l}{m _ {1} + m _ {2}}} \\ & = \frac {m _ {1} (m _ {1} + m _ {2})}{m _ {2} l} \left(\frac {m _ {2}}{m _ {1} + m _ {2}}\right) ^ {2} \left[ \frac {m _ {3}}{m _ {1} + m _ {3}} (1 + e) u \right] ^ {2} \\ & = \frac {m _ {1} m _ {2} m _ {3} ^ {2}}{l (m _ {1} + m _ {2}) (m _ {1} + m _ {3}) ^ {2}} (1 + e) ^ {2} u ^ {2} \end{array}
$$

注意 1）请利用【练习5-27】第二种情况求解杆中张力的方法解出本题绳中张力。

2) 还可以利用 6.5 节二体问题直接得到。 $m_{1}$ 相对 $m_{2}$ 的运动方程为（此时 $m_{2}$ 有加速度）

$$
\begin{array}{r l} T = & \mu \frac {u _ {1} ^ {2}}{l} = \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} \cdot \left[ \frac {m _ {3}}{m _ {1} + m _ {3}} (1 + e) u \right] ^ {2} \cdot \frac {1}{l} \\ = & \frac {m _ {1} m _ {2} m _ {3} ^ {2}}{l (m _ {1} + m _ {2}) (m _ {1} + m _ {3}) ^ {2}} (1 + e) ^ {2} u ^ {2} \end{array}
$$

结论相同。

【练习 5-39】有三个质量相等的粒子, 粒子 1 与粒子 2 中间夹置一个被充分压缩了的轻质短弹簧, 并用轻质细线缚在一起(可视为一个小物体), 静止地放置在光滑水平面上。另一个粒子 3 沿该光滑水平面射向它们。粒子 3 和粒子 1 相碰撞并粘连在一起运动, 之后轻质细线自动绷断, 使弹簧释放, 三个粒子分成两部分: 一部分为粒子 2, 另一部分为粘在一起的粒子 1、3。已知弹簧被充分压缩时的弹性势能是 $E_{\mathrm{p}}$ 。为了使释放出的粒子 2 的散射角保持在 $30^{\circ}$ 之内, 求粒子 3 入射时的动能应满足什么条件。

提示:此处散射角是指粒子2射出后的运动方向与粒子3入射时的运动方向之间的夹角。

分析与解 当粒子3与粒子1相碰撞并粘在一起运动，而轻质细线未绷断之前，三个粒子的共同速度 $v$ 满足

$$
m v _ {0} = 3 m v \quad \text {即} \quad v = \frac {1}{3} v _ {0}\tag{①}
$$

其中 $v_{0}$ 为粒子3的入射速度， $v$ 的方向与 $v_{0}$ 相同，为入射方向。

三粒子整体经轻质细线自动绷断后，粒子2和粘在一起的粒子1、3被分开。我们可以在三粒子质心系中讨论这个过程。质心系中，分离前后系统动量均为零。设分离后，粒子2的速率为 $v_{2}^{\prime}$ ，粘在一起的粒子1、3的速率为 $v_{13}^{\prime}$ ，在质心系中它们满足动量守恒和能量守恒方程：

$$
2 m v _ {1 3} ^ {\prime} = m v _ {2} ^ {\prime}\tag{②}
$$

$$
\frac {1}{2} (2 m) v _ {1 3} ^ {\prime 2} + \frac {1}{2} \dot {m} v _ {2} ^ {\prime 2} = E _ {\mathrm{p}}\tag{③}
$$

其中 $v_{2}^{\prime}$ 和 $v_{13}^{\prime}$ 的方向相反。联立式②和③，消去 $v_{13}^{\prime}$ ，解得

$$
v _ {2} ^ {\prime} = \sqrt {\frac {4 E _ {\mathrm{p}}}{3 m}}\tag{④}
$$

粒子 2 在原参照系中的速度 $v_{2}$ 满足

$$
\boldsymbol {v} _ {2} = \boldsymbol {v} + \boldsymbol {v} _ {2} ^ {\prime}\tag{⑤}
$$

其中质心速度 v 的方向为粒子 3 的入射方向，而 $v_{2}^{\prime}$ 为粒子 2 在质心系中的速度，它有各种不同的可能方向。为了使释放出的粒子2的散射角保持在 $30^{\circ}$ 之内，用图5-练39示之。由图中可得关系式

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d220766b3b4a9cea970233d589f85808f186380781ac0b1015ce5dd938abbe91.jpg)



图5-练39


解得

$$
\sin 3 0 ^ {\circ} \geqslant \frac {v _ {2} ^ {\prime}}{v} = \frac {3}{v _ {0}} \sqrt {\frac {4 E _ {\mathrm{p}}}{3 m}}
$$

$$
v _ {0} \geqslant \frac {3}{\sin 3 0 ^ {\circ}} \sqrt {\frac {4 E _ {\mathrm{p}}}{3 m}}\tag{⑥}
$$

粒子 3 入射时的动能满足

$$
\frac {1}{2} m v _ {0} ^ {2} \geqslant \frac {1}{2} m \cdot 3 6 \cdot \frac {4 E _ {\mathrm{p}}}{3 m} = 2 4 E _ {\mathrm{p}}\tag{⑦}
$$

【练习5-40】质量为 $m$ 的滑块在质量也为 $m$ 的直角盒内可以作无摩擦运动。盒子置于

涂有薄油的桌面上，如图5-练40所示。盒子与桌面间的阻力仅与盒的速度 $v$ 有关，大小为 $f = -kv, k$ 为正常量。开始时盒静止，滑块靠盒左壁以初速度 $v_0$ 向右运动。设盒长 $L$ 比滑块大得多。问滑块与盒子发生多少次碰撞？设滑块与盒子碰撞是弹性碰撞。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f5b4a78215ce25b3af3807ef60dcd7c4e5e48766313ac79baeb48141f909e6b8.jpg)



图5-练40


分析与解 滑块自左向右运动中,不受水平方向阻力;

保持速度 $v_{0}$ 不变，直抵静止盒右端与盒第一次相碰。由于两者质量相等，弹性相碰后交换速度，滑块静止，盒以速度 $v_{0}$ 向右运动。

盒向右运动，滑块保持静止。盒运动的牛顿方程为

$$
m \frac {\mathrm{d} v}{\mathrm{d} t} = - k v\tag{①}
$$

改写 $\frac{\mathrm{d}v}{\mathrm{d}t}$ ，得

$$
\frac {\mathrm{d} v}{\mathrm{d} t} = \frac {\mathrm{d} v}{\mathrm{d} x} \frac {\mathrm{d} x}{\mathrm{d} t} = v \frac {\mathrm{d} v}{\mathrm{d} x}\tag{②}
$$

代入方程①,得

$$
\mathrm{d} v = - \frac {k}{m} \mathrm{d} x\tag{③}
$$

在盒的左端与滑块相碰前, 盒经历位移 L, 设此时盒速度为 $v_{1}$ , 则方程③对整个位移 L 过程中求和, 即

$$
\sum \mathrm{d} v = - \frac {k}{m} \sum \mathrm{d} x
$$

得

$$
v _ {1} - v _ {0} = - \frac {k}{m} L \quad \text {即} \quad v _ {1} = v _ {0} - \frac {k}{m} L\tag{④}
$$

然后，盒左端与滑块碰撞(第二次相碰)，再次交换速度，盒静止，滑块自左向右以速度 $v_{1}$ 运动。直抵盒右端与盒第三次相碰，交换速度，滑块静止，盒以速度 $v_{1}$ 向右运动，在阻力作用下，设盒左端再次与滑块碰撞前，盒的速度为 $v_{2}$ 。依上面相同分析， $v_{2}$ 满足

$$
v _ {2} - v _ {1} = - \frac {k}{m} L \text {即} v _ {2} = v _ {1} - \frac {k}{m} L = v _ {0} - 2 \left(\frac {k}{m} L\right)\tag{⑤}
$$

接着，盒左端与滑块碰撞（第四次相碰），交换速度，盒静止，滑块以速度 $v_{2}$ 右行……如此循环进行。直到盒右行中与滑块相碰前速度减为零为止。

由式④知，若 $v_{0} = \frac{k}{m} L$ ，则滑块与盒右端碰撞一次，最后盒停下时，盒左端与滑块接触而未发生碰撞。由式⑤知，若 $v_{0} = 2\left(\frac{k}{m} L\right)$ ，则碰撞三次；若 $v_{0} = n\left(\frac{k}{m} L\right)$ ，则碰撞(2n-1)次。所以有结论。

滑块与盒发生碰撞的次数：

(i) 若 $\frac{mv_{0}}{kL}=n$ (正整数)，则碰撞次数为 $\left(\frac{2mv_{0}}{kL}-1\right)$ 次；

（ii）若 $\frac{mv_0}{kL}$ 不等于正整数，则碰撞次数为 $\left(2 \cdot \left[\frac{mv_0}{kL}\right] + 1\right)$ 次，其中方括号表示取整数部分。

## 5.5.3 斜碰撞

以上讨论的正碰撞,也称对心碰撞,即碰前碰后两球的速度均处在两球中心的连线上。在一般情况下,由于碰前两球的速度不在两球中心连线上,所以碰后两球沿不同角度分离,这种碰撞被称为斜碰撞。通常,碰前速度 $u_{1}$ 、 $u_{2}$ 和碰后速度 $v_{1}$ 、 $v_{2}$ 处于两个不同的平面,所以它是一个三维问题。我们常常碰到的问题是 $u_{2}=0$ 的情况,它是一个二维问题,两球全部运动均在 $(v_{1},v_{2})$ 平面内。

以两球碰撞为例,斜碰撞可以分解成接触面法向和切向两个分量进行讨论。法向是一次正碰撞,切向运动视有无摩擦力给出讨论。我们将在具体问题中加以说明。

## 5.6 例题

【例题 5-1】一根长为 l 的轻摆线上端固定于 O 点，下端悬一小球。在 O 点下方与竖直

线偏离 $\varphi$ 角，离 O 点距离为 a 处有一颗固定的钉子 A，如图 5-例 1 所示。现将摆球在过 OA 的竖直平面内拉离平衡位置，使摆线与竖直线成 $\theta$ 角，然后静止释放。当摆线与钉子 A 接触受阻后，摆球继续运动。假设摆线受钉子阻挡时不损失机械能。试讨论摆线被钉子 A 阻挡后，A 与摆球间的摆线不弯曲， $\theta$ 角与 $\varphi$ 角间应满足什么关系？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/df1e659172a06ad0b497d2a97c855cf28aebfc3556e6efe5a1d999f0212fbe1e.jpg)


分析与解 根据题文所述, 摆线与钉子 A 接触, 必有关系

图5-例1

$$
\theta \geqslant \varphi
$$

为使摆线不弯曲,线中张力 T 有条件

$$
T \geqslant 0\tag{①}
$$

② 

小球摆下, 摆线与钉子 A 接触受阻, 小球将在半径为 l - a 的圆上运动。写出小球法向动力学方程

$$
T - m g \cos_ {\alpha} = m \frac {v ^ {2}}{l - a}\tag{③}
$$

其中 v 为摆线摆到与竖直向下成 $\alpha$ 角时小球的速度大小。根据机械能守恒定律，v 还满足

$$
m g l (1 - \cos \theta) = \frac {1}{2} m v ^ {2} + m g [ l - a \cos \varphi - (l - a) \cos \alpha ]\tag{④}
$$

方程③和④是假设小球在圆上运动时给出的。

当小球达到最高点的位置(用角 $\alpha$ 表示)满足 $\alpha \leqslant \pi/2$ 时, 且 v = 0, $T \geqslant 0$ 恒满足。将式④改写为

$$
\begin{array}{l} l (1 - \cos \theta) = l - a \cos \varphi - (l - a) \cos \alpha \\ l (1 - \cos \theta) \leqslant l - a \cos \varphi \\ l \cos \theta \geqslant a \cos \varphi \end{array}\tag{⑤}
$$

此式表示, 当初始时小球的高度不超过钉子 A 的高度时, 摆线触钉后的摆角 $\alpha \leqslant \pi/2$ , 摆线不会弯曲。

当小球达到的位置 $\alpha > \pi / 2$ ，为了使摆线不弯曲，必须达 $\alpha = \pi$ 。即，一旦 $\alpha > \pi / 2$ ，最高点位置必须达 $\alpha = \pi$ ，才能使摆线不弯曲。令小球沿圆周运动达到的顶点为 $C, v_C$ 和 $T_C$ 分别为最高点处小球的速度大小和摆线中张力。为使绳不弯曲，应有条件

$$
m g + T _ {c} = m \frac {v _ {c} ^ {2}}{l - a}
$$

$$
T _ {c} = \frac {m v _ {C} ^ {2}}{l - a} - m g \geqslant 0\tag{⑥}
$$

解得

$$
v _ {C} ^ {2} \geqslant g (l - a)\tag{⑦}
$$

将 $\alpha = \pi$ 和式⑦代入式④，可得

$$
l (1 - \cos \theta) \geqslant \frac {1}{2} (l - a) + (2 l - a - a \cos \varphi)
$$

化简整理得

$$
\cos \theta \leqslant \frac {a}{l} \cos \varphi - \frac {3 (l - a)}{2 l}\tag{⑧}
$$

因此，要求摆线不弯曲， $\theta$ 和 $\varphi$ 必须满足的关系是式⑤或式⑧。

【例题5-2】水平桌面上有一半径为 $R$ 的固定光滑圆环形轨道，在距圆心 $R / 2$ 处开有小孔 $Q$ 。轻质弹性绳一端固定在孔正下方固定点 $P$ ，绳的劲度系数为 $k$ ，绳的自由长度等于 $\overline{QP}$ 。将绳的另一端穿过小孔 $Q$ ，拉到桌面上，在端点系一质量为 $m$ 的小球，并将小球嵌在圆形轨道内，使其在轨道内可以无摩擦地运动。设初始时小球在与孔距离为 $R / 2$ 的轨道上，且初速为 $v_{0}$ ，如图5-例2(a)所示。

1）为使小球能绕圆轨道连续不断地运动，试求 $v_{0}$ 满足的条件；

2）假设所取 $v_{0}$ 值，刚好小球不能完成绕圆轨道运动（即，若稍大于此值，小球就能完成圆运动），小球将停在何处？小球受圆环形轨道的支持力 N，在何处 N>0, N=0 和 N<0？假设

N 的方向以圆环径向向外为正，小球的位置用孔 Q 至环上点的距离 r 表示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/40b942c1b40e6920872366dee0cfe0731b7389650381a5a13b9cf96c12b118ee.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/15ddf24a010bbd74c703811f725e3a38063e6c4819f83bfccf0860cd1956440a.jpg)



(b)



图5-例2


分析与解 1) 如图 5-例 2(b) 所示, 小球在圆环形轨道上运动时, 水平方向外力只有弹性力做功, 因此小球系统是一个保守系统, 机械能守恒, 有关系

$$
\frac {1}{2} m v _ {0} ^ {2} + \frac {1}{2} k \left(\frac {R}{2}\right) ^ {2} = \frac {1}{2} m v ^ {2} + \frac {1}{2} k r ^ {2}
$$

得

$$
\frac {1}{2} m v ^ {2} = \frac {1}{2} m v _ {0} ^ {2} + \frac {1}{2} k \left(\frac {R}{2}\right) ^ {2} - \frac {1}{2} k r ^ {2}\tag{①}
$$

为了使小球能绕圆轨道连续不断地运动, 当 r 取最大值时, 应有条件

$$
v > 0\tag{②}
$$

即

$$
\frac {1}{2} m v ^ {2} = \frac {1}{2} m v _ {0} ^ {2} + \frac {1}{2} k \left(\frac {R}{2}\right) ^ {2} - \frac {1}{2} k \left(\frac {3}{2} R\right) ^ {2} > 0
$$

解得

$$
v _ {0} > \sqrt {\frac {2 k}{m}} R\tag{③}
$$

2) $v_{0}$ 若取成

$$
v _ {0} = \sqrt {\frac {2 k}{m}} R\tag{④}
$$

则小球在 r=3/2R 处速度为零，在此处的法向加速度也为零，再根据系统的对称性可知，此处的切向加速度也为零。因此，小球抵达这里后，将停止不动。即小球将停在 r=3/2R 处。

在此之前,可按图 5-例 2(b),写出法向动力学方程

$$
f \cos \varphi - N = \frac {m v ^ {2}}{R}\tag{⑤}
$$

$$
f = k r\tag{⑥}
$$

联立方程①、④、⑤、⑥，有

$$
\begin{array}{r l} N & = f \cos \varphi - \frac {2}{R} \cdot \frac {1}{2} m v ^ {2} = k r \cos \varphi - \frac {2}{R} \left(\frac {1}{2} m v _ {0} ^ {2} + \frac {1}{8} k R ^ {2} - \frac {1}{2} k r ^ {2}\right) \\ & = k \left(r \cos \varphi - \frac {9}{4} R + \frac {r ^ {2}}{R}\right) \end{array}\tag{⑦}
$$

再利用三角形余弦定理，得

$$
\frac {1}{4} R ^ {2} = r ^ {2} + R ^ {2} - 2 R r \cos \varphi \quad \text {即} \quad r \cos \varphi = \frac {r ^ {2}}{2 R} + \frac {3}{8} R\tag{⑧}
$$

联立方程⑦、⑧，得

$$
N = \frac {3 k}{2 R} \left(r ^ {2} - \frac {5}{4} R ^ {2}\right)
$$

因此，当 $\frac{\sqrt{5}R}{2} < r \leqslant \frac{3R}{2}$ 时， $N > 0$ （这里把 $r = \frac{3R}{2}$ 也归纳在内）；当 $r = \frac{\sqrt{5}R}{2}$ 时， $N = 0$ ；当 $\frac{R}{2} \leqslant r < \frac{\sqrt{5}R}{2}$ 时， $N < 0$ 。

【例题5-3】质量为 $m$ 、长为 $2\pi R$ 的细柔绳，一端系在半径为 $R$ 的轻轮边缘上的 $A$ 点，绳紧绕在该轮上，正好绕满一圈，两端点交于 $A$ 点。轻轮可绕过中心 $O$ 的水平光滑轴转动。

1) 初始时，O 与 A 的连线在水平方位，由于绳的自由端 $A'$ 有一无限小段（长度可略）自由悬挂，使轻轮由静止开始转动，同时绳的自由端部分逐渐松开，如图 5-例 3(a) 所示。试求，A 点转过角 $\theta_{0}$ 时轮的角速度。

2) 若锁定 1) 中末态位形, 即 A 点转过角 $\theta_{0}$ , 并使轮保持静止不转动, 试求绳在最高点 D 处绳中张力多大?

分析与解 1) 绳在跟着轻轮转动中, 只有重力做功。在此, 利用动能定理求解。

借助于图 5-例 3(a)，可以看出，在轻轮转动 $\theta_{0}$ 的整个过程中，绳未展开部分与未转动前的对应部分位置未变。只有绳的自由端长度为 $R\theta_{0}$ 的一段柔绳，从紧贴轮缘位置下垂到竖直位置过程中，重力做了功。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ef0433343240dc12e5d4ef2fdfec433f5518ccb6bfe3e3d6c5d8450f0384db1b.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/aa7c13f9778d6b300f340ff72d47ea018f5efa0af4e3aae254b4260544e89c69.jpg)



(b)



图5-例3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1dbd2de6f3c5ac8af9c4e07283ec86602e7e1b89185ac32173b2f742b6eb0487.jpg)



(c)


重力做的功可以用重力势能的减小来表示。由于未松开部分可不予考虑，因此只需考察下垂部分柔绳。为了求出重心下降的高度，关键是求出未松开时的这段圆弧形绳的重心位置。设未松开时这段圆弧形绳的重心离 $x$ 轴距离为 $\left|y_{\mathrm{C}}\right|$ ，利用图5-例3(b)，用微元法表示，即

$$
\mid y _ {c} \mid = \frac {\sum \Delta m _ {i} g \mid y _ {i} \mid}{\sum \Delta m _ {i} g}
$$

其中 $\Delta m_{i} = \lambda \Delta l_{i}, |y_{i}| = R\sin \theta_{i}$ 。

式中 $\Delta l_{i}$ 为弧形绳的一段无限小弧长， $\lambda$ 为单位长绳的质量。所以

$$
\mid y _ {C} \mid = \frac {\sum \lambda \Delta l _ {i} \cdot g \cdot R \sin \theta_ {i}}{\sum \lambda \cdot R \Delta \theta_ {i} \cdot g} = \frac {\sum \Delta l _ {i} \cdot \sin \theta_ {i}}{\sum \Delta \theta_ {i}}
$$

$$
= \frac {1}{\theta_ {0}} \sum \Delta x _ {i} = \frac {R}{\theta_ {0}} (1 - \cos \theta_ {0})
$$

又从图 5-例 3(b) 中知, 这段圆弧下垂到 $BA'$ 位置时重心离 x 轴的距离为 $R\theta_{0}/2$ , 所以, 可以立即写出重力做功为

$$
A = \lambda R \theta_ {0} g \left[ \frac {1}{2} R \theta_ {0} - \frac {R}{\theta_ {0}} (1 - \cos \theta_ {0}) \right] = \frac {\lambda R ^ {2} g}{2} (\theta_ {0} ^ {2} + 2 \cos \theta_ {0} - 2) = \frac {m g R}{4 \pi} (\theta_ {0} ^ {2} + 2 \cos \theta_ {0} - 2)
$$

根据质点系动能定理,这个功等于体系(绳)动能的增量。

设轻绳转动角度 $\theta_0$ 时，轻轮的角速度为 $\omega$ ，则整个柔绳上每一质点的速率均为 $R\omega$ ，于是柔绳动能的增量为

$$
\Delta E _ {\mathrm{k}} = \frac {1}{2} m (R \omega) ^ {2}
$$

由动能定理得方程

$$
\frac {1}{2} m R ^ {2} \omega^ {2} = \frac {m g R}{4 \pi} \left(\theta_ {0} ^ {2} + 2 \cos \theta_ {0} - 2\right)
$$

解得轻轮的角速度为

$$
\omega = \sqrt {\frac {g}{2 \pi R} \left(\theta_ {0} ^ {2} + 2 \cos \theta_ {0} - 2\right)}
$$

2）如图5-例3(c)所示，为求 $D$ 点绳中张力，可以设想在 $D$ 处切断绳，考察DBA'部分， $D$ 端面上受到的力就是 $D$ 点左边的绳对其作用力，这个力就是所求绳中张力 $T$ 。

绳 $DBA'$ 部分除了在端点 $D$ 处受到张力 $T$ 以外，还受轮对绳各部分的法向力以及重力。由于绳处于静止，可以写出相对轮心 $O$ 的力矩平衡方程，其中轮对绳各部分的法向力的力矩为零，所以分布并不均匀的法向力将不出现在方程中。张力 $T$ 的力矩和 $BA'$ 段绳重力的力矩容易写出，困难的是求 $\widehat{DB}$ 段绳重力的力矩。

利用图 5-例 3(c)，采用微元法写出 DB 段的重力相对轮心 O 的力矩：

$$
M _ {1} = \sum \lambda \Delta l _ {i} \cdot g \cdot R \cos \alpha_ {i} = \lambda g R \sum \Delta y _ {i} = \frac {m}{2 \pi R} g R ^ {2} = \frac {m g R}{2 \pi}
$$

$BA'$ 段绳重力相对轮心 O 的力矩

$$
M _ {2} = \lambda \cdot R \theta_ {0} \cdot g R = \frac {m \theta_ {0} g R}{2 \pi}
$$

力矩平衡方程为

$$
R T = \frac {m g R}{2 \pi} (1 + \theta_ {0})
$$

得 $D$ 点处绳中张力为

$$
T = \frac {m g}{2 \pi} (1 + \theta_ {0})
$$

说明 这里求 D 点绳中张力是一个静力学问题。有一种求静力学的方法是让系统沿着所求力的方向作无限缓慢的一个小位移，做功为 $\Delta A$ 。如果系统在此小位移下，除了张力做功以外，只有保守力做功，那么这个元功一定等于系统能量的增量 $\Delta W$ 。

本题中,可以设想 D 端在张力 T 作用下,向左缓慢地作一个小位移,所做元功为

$$
\Delta A = T \Delta x
$$

其结果是 $DBA'$ 上各质量元均沿绳方向移动位移 $\Delta x$ ，等价于 $A'$ 端 $\Delta x$ 升至 $D$ 端， $DBA'$ 绳重力势能增加量为

$$
\Delta W = \lambda \Delta x g (R + R \theta_ {0})
$$

由 $\Delta A = \Delta W$ 得 $D$ 端绳中张力

$$
T = \lambda g R (1 + \theta_ {0}) = \frac {m g}{2 \pi} (1 + \theta_ {0})
$$

【例题5-4】大质量车厢在水平地面上以 $v_{0}$ 速度匀速行驶，车厢内有一半径为 $R$ 的固定光滑半圆柱面，顶部有一质量为 $m$ 的物块，开始时滑块保持相对静止，如图5-例4(a)所示，后因扰动在图示平面内下滑，直到离开圆柱面。试求在此过程中圆柱面支持力对物块所做的功 $W$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/52a624d244286949981344e49799f0ed82320b457a53e82c5a321b345645ed12.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2faaae2ee15dbfca06007afa4332a1cbfb99a9256d32a45d598db70ae2451062.jpg)



图5-例4



(b)


分析与解 若在车厢参考系(惯性系)中,物块下滑过程中,圆柱面支持力始终与物块位移方向垂直,所以支持力对物块不做功。本题在地面参考系考察物块下滑过程,圆柱面支持力将不再与物块位移保持垂直。

利用功能原理求解圆柱面支持力对物块所做的功。

在车厢参考系中,物体因受扰动下滑,直至离开圆柱面,先求在将离未离圆柱面时物块的位置 $\theta$ 和速率 $v'$ 。利用在车厢系中机械能守恒定律和物块将离未离圆柱面时物块的法向动力学方程

$$
m g R (1 - \cos \theta) = \frac {1}{2} m v ^ {\prime 2}\tag{①}
$$

$$
m g \cos \theta = \frac {m v ^ {\prime 2}}{R}\tag{②}
$$

联立解得物块刚离圆柱面的位置 $\theta$ 满足

$$
\cos \theta = \frac {2}{3}\tag{③}
$$

以及物块的相对速率

$$
v ^ {\prime} = \sqrt {\frac {2}{3} g R}
$$

（i）当物块向右下滑，物块刚离圆柱面时的速度大小 $v_{右}$ 满足

$$
v _ {\text {右}} ^ {2} = v _ {0} ^ {2} + v ^ {\prime 2} + 2 v _ {0} v ^ {\prime} \cos \theta = v _ {0} ^ {2} + \frac {2}{3} g R + \frac {4}{3} v _ {0} \sqrt {\frac {2}{3} g R}
$$

如图 5-例 4(b) 所示。利用功能原理，圆柱面支持力对物块做功为

$$
W _ {1} = \frac {1}{2} m v _ {\text {右}} ^ {2} - \frac {1}{2} m v _ {0} ^ {2} - m g R (1 - \cos \theta)
$$

$$
\begin{array}{l} = \frac {1}{2} m v _ {0} ^ {2} + \frac {1}{3} m g R + \frac {2}{3} m v _ {0} \sqrt {\frac {2}{3} g R} - \frac {1}{2} m v _ {0} ^ {2} - \frac {1}{3} m g R \\ = \frac {2}{3} \sqrt {\frac {2}{3} g R} \cdot m v _ {0} \end{array}
$$

（ii）当物块向左下滑时，物块刚离圆柱面时的速度大小 $v_{\text{左}}$ 满足

$$
v _ {\text {左}} ^ {2} = v _ {0} ^ {2} + v ^ {\prime 2} - 2 v _ {0} v ^ {\prime} \cos \theta = v _ {0} ^ {2} + \frac {2}{3} g R - \frac {4}{3} v _ {0} \sqrt {\frac {2}{3} g R}
$$

同理可得圆柱面支持力对物块做功为

$$
\begin{array}{r l} W _ {2} & = \frac {1}{2} m v _ {\text {左}} ^ {2} - \frac {1}{2} m v _ {0} ^ {2} - m g R (1 - \cos \theta) \\ & = \frac {1}{2} m v _ {0} ^ {2} + \frac {1}{3} m g R - \frac {2}{3} m v _ {0} \sqrt {\frac {2}{3} g R} - \frac {1}{2} m v _ {0} ^ {2} - \frac {1}{3} m g R \\ & = - \frac {2}{3} \sqrt {\frac {2}{3} g R} \cdot m v _ {0} \end{array}
$$

【例题5-5】水平地面上整齐堆放着三个质量分布均匀、长度相等、半径均为 $r$ 的圆柱体，如图5-例5(a)所示。设图中三个圆柱体 $A, B, C$ 的质量分别为 $m_A = 2m_B = 2m_C = 2m$ 。

1）设所有接触面的静摩擦系数均为 $\mu$ ，试确定保持图中位形所需的最小 $\mu$ 值；

2) 若 $\mu = 0$ ，即忽略所有接触面的摩擦时，从图中位形静止释放，求柱 $A$ 落地时的速度。

分析与解 1) 图 5-例 5(a) 中位形, 可认为先把柱 B 和 C 并排放置, 然后再将柱 A 放上。易知 B 和 C 有接触面无相互挤压, 即无相互作用, 因此, 受力图 5-例 5(b) 中, 只需画出 A 和 C 两圆柱即可。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a400ebc339b4e4ead307566ce5c619268b87ebbc95ad333b749a80296aa835ae.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/9cb97fbfbd35c2c6f0a0e7c0bd5fcd97d117e654dbd7387cd0bc735690f6731c.jpg)



图5-例5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f827b5391de27820ac81d3828f73cc99fae3d34cf70591b0f0bf7cd6d32a8c10.jpg)



(c)


利用柱体 $C$ 的受力图(b)，写出相对于柱心 $O_{c}$ 的力矩平衡方程得

$$
f _ {1} = f _ {2}\tag{①}
$$

再写相对于柱面 $P$ 点和 $M$ 点切线的交点 $Q$ 的力矩平衡方程得

$$
N _ {1} + m _ {c} g = N _ {2}\tag{②}
$$

有关系

$$
N _ {2} > N _ {1}\tag{③}
$$

若图5-例5(b)的位形是最小 $\mu$ 值下平衡的临界状态。则由式①和③可得

$$
\frac {f _ {1}}{N _ {1}} > \frac {f _ {2}}{N _ {2}}
$$

便知，柱 A 与 C 的接触处 P 将先达临界状态，即，一旦滑动发生，必先在 P 处发生。所以在最小 $\mu$ 值下平衡的临界状态有

$$
f _ {1} = \mu N _ {1}, f _ {2} <   \mu N _ {2}\tag{④}
$$

柱 $A$ 的平衡方程为

$$
m _ {A} g = 2 N _ {1} \cos \theta + 2 f _ {1} \sin \theta = 2 N _ {1} (\cos \theta + \mu \sin \theta)\tag{⑤}
$$

柱 $A, B, C$ 整个系统在竖直方向力平衡方程为

$$
2 N _ {2} = (m _ {A} + m _ {B} + m _ {C}) g\tag{⑥}
$$

联立式②、⑤、⑥，以及代入柱的质量和 $\theta = 30^{\circ}$ ，得

$$
\mu = 2 - \sqrt {3}\tag{⑦}
$$

2) 在不计摩擦的条件下，A 柱将下落，B 和 C 将对称地向左右水平分离，直至 A 柱着地。整个运动过程可分两个阶段：A 下落中与 B、C 保持接触阶段和 A 与 B、C 脱离接触起在重力作用下自由下落阶段。由于第二阶段的运动易处理，所以本题的关键是要确定柱 A 与 B、C 刚分离时的高度和速度。图 5-例 5(c) 为 A 与 B、C 将分离未分离时的位形图，设此时三柱体速度为 $v_{A}, v_{B}, v_{C}$ 。A 柱中心离地高度 $h_{1}$ 由柱 A、B 的中心连线与竖直方向的夹角 $\theta$ 表征，有关系

$$
h _ {1} = 2 r \cos \theta\tag{⑧}
$$

由初始位形到此位形的下落高度为

$$
h _ {2} = \sqrt {3} r - 2 r \cos \theta\tag{⑨}
$$

下面求 $v_{A}$ 和 $\theta$ 。

由水平方向动量守恒(或系统对称性)得

$$
v _ {B} = v _ {C}\tag{⑩}
$$

由系统机械能守恒得

$$
m _ {A} g h _ {2} = \frac {1}{2} m _ {A} v _ {A} ^ {2} + \frac {1}{2} m _ {B} v _ {B} ^ {2} + \frac {1}{2} m _ {C} v _ {C} ^ {2}
$$

利用式⑨、⑩和各质量关系，化简得

$$
v _ {A} ^ {2} + v _ {B} ^ {2} = 2 g r (\sqrt {3} - 2 \cos \theta)\tag{⑪}
$$

由于 A、B 仍未分离，在中心连线方向的速度分量应相等，即

$$
v _ {A} \cos \theta = v _ {B} \sin \theta\tag{⑫}
$$

又，在柱 A、B 将分离未分离瞬时，无相互作用。此时刻 B 参照系为惯性系，A 相对 B 作圆周运动，写出法向动力学方程

$$
m _ {A} g \cos \theta = m _ {A} \frac {\left(v _ {A} \sin \theta + v _ {B} \cos \theta\right) ^ {2}}{2 r}
$$

利用式⑫,并整理得到

$$
2 g r \cos \theta = \frac {v _ {A} ^ {2}}{\sin^ {2} \theta}\tag{⑬}
$$

联立式⑪、⑫，得

$$
2 g r (\sqrt {3} - 2 \cos \theta) = \frac {v _ {A} ^ {2}}{\sin^ {2} \theta}
$$

代入式⑬,得到

$$
\cos \theta = \sqrt {3} - 2 \cos \theta
$$

解得

$$
\cos \theta = \frac {\sqrt {3}}{3}, \quad \sin^ {2} \theta = \frac {2}{3}\tag{⑭}
$$

代入式⑬, 得

$$
v _ {A} ^ {2} = \frac {4 \sqrt {3}}{9} g r\tag{⑮}
$$

然后，柱 A 在重力作用下，以 $v_{A}$ 速度下落 $h_{1}$ 高度。设着地时速度为 $v_{A}^{\prime}$ ，利用机械能守恒关系式

$$
\frac {1}{2} m _ {A} v _ {A} ^ {\prime 2} = \frac {1}{2} m _ {A} v _ {A} ^ {2} + m _ {A} g \cdot 2 r \cos \theta
$$

解得

$$
v _ {A} ^ {\prime} = \frac {4}{3} \sqrt {\sqrt {3} g r} \approx 1. 7 5 \sqrt {g r}
$$

【例题 5-6】质量分别为 $m_{1}$ 和 $m_{2}$ 的两物块用橡皮绳相连放在水平台面上，橡皮绳原长

为 a，当它伸长时，如同一弹性系数为 k 的弹簧。物块与台面间的摩擦系数为 $\mu$ 。今将两物块拉开至相距 b (b > a) 静止释放，如图 5-例 6 所示。求两物块相碰时的相对速度大小。假设 $(b - a)$ 足够大，以至 $m_{1}$ 和 $m_{2}$ 碰前均未停止运动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b86a87fbef61d9919ed56d593ca347986131bba3852f83fed88bf2a098991ac6.jpg)



图5-例6


分析与解一 在台面参照系中,由于系统的机械能和动量均不守恒,无法应用守恒定律;由于两物位移无确定关系,摩擦力做功不易求得,无法应用动能定理;由于系统自释放开始至相碰为止的时间无法确定,无法应用动量定理。思考之下,在台面参照系中,只能对两物分别应用牛顿定律进行讨论。

如图5-例6中所示坐标。设 $m_{1}, m_{2}$ 的坐标分别为 $x_{1}, x_{2}$ ，则它们的牛顿方程分别为

$$
m _ {1} a _ {1} = k (x _ {2} - x _ {1} - a) - \mu m _ {1} g\tag{①}
$$

$$
m _ {2} a _ {2} = - k \left(x _ {2} - x _ {1} - a\right) + \mu m _ {2} g\tag{②}
$$

以上方程，由于弹性绳只在拉伸时有弹力，则上式中的 $k$ 有条件，即

$$
x _ {2} - x _ {1} - a > 0, \quad \text {有} k > 0\tag{③}
$$

$$
x _ {2} - x _ {1} - a \leqslant 0, \quad \text {有} k = 0\tag{④}
$$

用 $m_{1}$ 同乘式②两边，用 $m_{2}$ 同乘式①两边，新得的两式再相减，得

$$
m _ {1} m _ {2} \left(a _ {2} - a _ {1}\right) = - k \left(m _ {1} + m _ {2}\right) \left(x _ {2} - x _ {1} - a\right) + 2 \mu m _ {1} m _ {2} g\tag{⑤}
$$

令 $y = x_{2} - x_{1}$ ，则 $a_{y} = a_{2} - a_{1},y$ 为两物相对距离， $a_{y}$ 为相对加速度。又令 $\mu_m = \frac{m_1m_2}{m_1 + m_2}$ 为折合质量，改写式⑤得

$$
a _ {y} = - \frac {k}{\mu_ {m}} y + \frac {k}{\mu_ {m}} a + 2 \mu g\tag{⑥}
$$

注意这里 $\mu_{m}$ 为折合质量， $\mu$ 为摩擦系数。设两物的速度分别为 $v_{1}$ 和 $v_{2}$ ，相对速度为 $v_{y} = v_{2} - v_{1}$ ，相对加速度为

$$
a _ {y} = \frac {\Delta v _ {y}}{\Delta t} = \frac {\Delta v _ {y}}{\Delta y} \cdot \frac {\Delta y}{\Delta t} = v _ {y} \frac {\Delta v _ {y}}{\Delta y} = \frac {1}{2} \frac {\Delta \left(v _ {y} ^ {2}\right)}{\Delta y}\tag{⑦}
$$

代入式⑥,整理得

$$
\Delta \left(\frac {1}{2} v _ {y} ^ {2}\right) = - \frac {k}{\mu_ {m}} y \Delta y + \frac {k a}{\mu_ {m}} \Delta y + 2 \mu g \Delta y\tag{⑧}
$$

两边分别对整个运动过程求和，并注意到式④，即 $y \leqslant a$ 时， $k = 0$ 。得到

$$
\begin{array}{r l} \sum_ {v _ {y} = 0} ^ {v _ {\mathrm{r}}} \Delta \left(\frac {1}{2} v _ {y} ^ {2}\right) & = - \frac {1}{\mu_ {m}} \sum_ {y = b} ^ {a} k y \Delta y + \frac {a}{\mu_ {m}} \sum_ {y = b} ^ {a} k \Delta y + 2 \mu g \sum_ {y = b} ^ {0} \Delta y \\ & = - \frac {1}{\mu_ {m}} \sum_ {y = b} ^ {a} \Delta \left(\frac {1}{2} k y ^ {2}\right) + \frac {a}{\mu_ {m}} \sum_ {y = b} ^ {a} \Delta (k y) + 2 \mu g \sum_ {y = b} ^ {0} \Delta y \end{array}
$$

解得

$$
v _ {\mathrm{r}} ^ {2} = \frac {k}{\mu_ {m}} (b ^ {2} - a ^ {2}) + \frac {2 k a}{\mu_ {m}} (a - b) - 4 \mu g b = \frac {k}{\mu_ {m}} (b - a) ^ {2} - 4 \mu g b
$$

这里的 $v_{r}$ 为所求两物相碰时的相对速度, 其大小为

$$
v _ {r} = \left| v _ {1} - v _ {2} \right| = v _ {1} + \left| v _ {2} \right| = \sqrt {\frac {k \left(m _ {1} + m _ {2}\right)}{m _ {1} m _ {2}} (b - a) ^ {2} - 4 \mu g b}\tag{⑨}
$$

分析与解二 上面给出的分析中提到,在台面参照系中,既无法应用机械能守恒定律和动量守恒定律,也无法应用动能定理和动量定理。那么在两物的质心系中又如何呢?

本系统在质心系中考察就会得到简化,这是因为:

（i）质心系中动量始终为零，两物的位移具有确定关系。

（Ⅱ）作为水平外力的摩擦力，其大小和方向仅与台面的相对运动有关，本系统在两种参照系中相同，即 $m_{1}$ 受向左方向摩擦力， $m_{2}$ 受向右方向摩擦，与台面参照系中相同。

（iii）本系统质心系是非惯性系，但我们知道，由于惯性力的等效作用点在质心上，质心在质心系中无位移，所以惯性力不做功。即，在质心系中的动能定理不必考虑惯性力。

设两物相碰时,相对质心, $m_{1}$ 和 $m_{2}$ 的速率分别为 $V_{1}$ 和 $V_{2}$ ,依动能定理有

$$
\frac {1}{2} m _ {1} V _ {1} ^ {2} + \frac {1}{2} m _ {2} V _ {2} ^ {2} = \frac {1}{2} k (b - a) ^ {2} - \mu m _ {1} g l _ {1} - \mu m _ {2} g l _ {2}\tag{⑩}
$$

式中 $l_{1}$ 和 $l_{2}$ 分别为 $m_{1}$ 和 $m_{2}$ 自释放到相碰相对质心的位移。依动量守恒有

$$
m _ {1} l _ {1} = m _ {2} l _ {2}\tag{⑪}
$$

又有

$$
l _ {1} + l _ {2} = b\tag{⑫}
$$

联立式⑪和⑫，解得

$$
l _ {1} = \frac {m _ {2}}{m _ {1} + m _ {2}} b, l _ {2} = \frac {m _ {1}}{m _ {1} + m _ {2}} b\tag{⑬}
$$

再依质心系中动量守恒有

$$
m _ {1} V _ {1} = m _ {2} V _ {2} \quad \text {即} \quad V _ {2} = \frac {m _ {1}}{m _ {2}} V _ {1}\tag{⑭}
$$

把式⑬和⑭代入式⑩，解出 $V_{1}$ ，最后得两物块在质心系中的相对速率

$$
V _ {r} = V _ {1} + V _ {2} = \frac {m _ {1} + m _ {2}}{\dot {m} _ {2}} V _ {1} = \sqrt {\frac {k (m _ {1} + m _ {2})}{m _ {1} m _ {2}} (b - a) ^ {2} - 4 \mu g b}\tag{⑮}
$$

因两物相对速率与参照系无关,所以此结果 $V_{r}$ 也是台面参照系中的 $v_{r}$ 。

【例题 5-7】 N 个相同的、质量均为 m 的小滑块排成一行，静止在光滑的水平面上，各滑块间有间距。现有一质量为 $M(M > m)$ 的大滑块以速度 u 从左方沿 N 个滑块的连线射向滑块，并与之正碰。假设滑块间的碰撞皆为完全弹性碰撞，试求所有滑块的最终速度。

分析与解 先从总体上加以分析,然后写出各滑块最终速度的表达式。

设自左至右给小滑块编号: $1,2,3,\cdots,N$ 。又设大滑块 $M$ 与第一块小滑块碰后速度分别为 $V_{1},v_{1}$ 。因 $M>m$ ,有 $V_{1}>0$ ,大滑块仍向前运动。但 $v_{1}>V_{1}$ (两滑块分离),所以第一块小滑块将与第 2 块小滑块相碰,因小滑块质量均为 $m$ ,结果交换速度第 1 块小滑块静止,第 2 块小滑块将以 $v_{1}$ 前进;继而与第 3 块小滑块碰撞,第 2 块小滑块静止,第 3 块小滑块以 $v_{1}$ 速度前进……依此,把速度 $v_{1}$ 传至第 $N$ 块小滑块,而其它小滑块均恢复静止。

在上述过程中, 有可能大滑块 $M$ 已经与第 1 块小滑块再次相碰, 设碰后 $M$ 的速度为 $V_{2}$ , 第 1 块小滑块速度为 $v_{2}$ 。同样因 $M > m$ , 有 $V_{2} > 0$ , 大滑块仍向前运动, 但 $v_{2} > V_{2}$ , 因此, 可以照前面的分析, $v_{2}$ 速度将一直传给第 $N - 1$ 块小滑块。由于 $v_{2} < v_{1}$ , 第 $N - 1$ 块小滑块不会与第 $N$ 块小滑块相碰。

依次分析,大滑块 M 速度越来越小,直至变为 $V_{N}$ , 小滑块 $1,2,\cdots,N$ 的速度依次为 $v_{N}$ , $v_{N-1},\cdots,v_{1}$ 。

下面进行定量计算。

大滑块 M 与第 1 块小滑块的第 1 次碰撞中, 有关系

$$
M u = M V _ {1} + m v _ {1}, \quad u = v _ {1} - V _ {1}
$$

解得

$$
V _ {1} = \frac {M - m}{M + m} u, v _ {1} = \frac {2 M}{M + m} u
$$

其中 $v_{1}$ 一直传至第 N 块小滑块。大滑块 M 第 2 次与第 1 块小滑块碰撞时，此时后者已恢复静止，因此有关系

$$
M V _ {1} = M V _ {2} + m v _ {2}, \quad V _ {1} = v _ {2} - V _ {2}
$$

解得

$$
V _ {2} = \frac {M - m}{M + m} V _ {1} = \left(\frac {M - m}{M + m}\right) ^ {2} u, \quad v _ {2} = \frac {2 M}{M + m} V _ {1} = \frac {2 M}{M + m} \left(\frac {M - m}{M + m}\right) u
$$

同样， $v_{2}$ 一直传至第 N-1 块小滑块。可以看出第 N-1 块与第 N 块小滑块间不会再次发生碰撞，因为

$$
v _ {2} <   v _ {1}
$$

依次计算，N 块小滑块的速度分别为：

$$
v _ {1} = \frac {2 M}{M + m} u \quad (\text {第} N \text {块})
$$

$$
v _ {2} = \frac {2 M}{M + m} \Big (\frac {M - m}{M + m} \Big) u \quad (\text {第} N - 1 \text {块})
$$

$$
v _ {N} = \frac {2 M}{M + m} \left(\frac {M - m}{M + m}\right) ^ {N - 1} \cdot u \quad (\text {第} 1 \text {块})
$$

而大滑块在每次碰撞后(始终与静止的第1块滑块碰撞)速度依次减小：

$$
\begin{array}{r l} & {V _ {1} = \frac {M - m}{M + m} u \quad (\text {第} 1 \text {次碰后})} \\ & {V _ {2} = \left(\frac {M - m}{M + m}\right) ^ {2} \cdot u \quad (\text {第} 2 \text {次碰后})} \\ & {\dots \dots} \\ & {V _ {N} = \left(\frac {M - m}{M + m}\right) ^ {N} \cdot u \quad (\text {第} N \text {次碰后})} \end{array}
$$

其中 $V_{N}$ 就是 M 最终的速度。各滑块的速度大小依次为：

$$
V _ {N} <   v _ {N} <   \dots <   v _ {2} <   v _ {1}
$$

因此，各滑块各自运动，互不再碰。

【例题5-8】在足够长的平直轨道上有两个小球1和2，轨道右端有一堵与轨道垂直的竖

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/96f9beafe47a9fe00c4b6ab082edea2964b7ab2b7acd682d1fb48d9b49e10fef.jpg)



图5-例8


直墙，墙面与小球轨道垂直。如图5-例8所示。设1和2两球质量分别为 $m_{1}$ 和 $m_{2}$ ，初始时球2处于静止，球1以速度v朝球2运动，并相碰。试问两球之间能且仅能发生两次碰撞时，两球质量比 $m_{2}/m_{1}$ 的取值范围。假设球与球之间、球与墙之间的碰撞均是弹性碰撞，且球与轨道间摩擦力可略。

分析与解 取轨道向右为 x 轴正向。设碰前两球速度分别为 $v_{1}$ 、 $v_{2}$ ，碰后速度分别为 $v_{1}^{\prime}$ 、 $v_{2}^{\prime}$ ，利用动量守恒和机械能守恒，得到碰后两小球的速度表达式分别为

$$
v _ {1} ^ {\prime} = \frac {(m _ {1} - m _ {2}) v _ {1} + 2 m _ {2} v _ {2}}{m _ {1} + m _ {2}}\tag{①}
$$

$$
v _ {2} ^ {\prime} = \frac {(m _ {2} - m _ {1}) v _ {2} + 2 m _ {1} v _ {1}}{m _ {1} + m _ {2}}\tag{②}
$$

本题中，因 $v_{1} = v, v_{2} = 0$ ，即 $v_{1} > v_{2}$ ，两小球一定发生第1次碰撞。碰后两小球的速度可由式①和②得到，有

$$
v _ {1} ^ {\prime} = \frac {m _ {1} - m _ {2}}{m _ {1} + m _ {2}} v\tag{③}
$$

$$
v _ {2} ^ {\prime} = \frac {2 m _ {1}}{m _ {1} + m _ {2}} v\tag{④}
$$

若轨道右端没有墙，两球将不再发生碰撞。现在球2与墙相碰，速度变为 $-v_{2}^{\prime}$ ，两球将有可能发生第2次碰撞。

发生第2次碰撞的条件为

$$
v _ {1} ^ {\prime} > - v _ {2} ^ {\prime}
$$

代入式③和④,解得

$$
\frac {m _ {2}}{m _ {1}} <   3\tag{⑤}
$$

第2次碰前两小球速度分别为 $v_{1}^{\prime}$ 和 $-v_{2}^{\prime}$ ，代入式①和②，得第2次碰后两球速度分别为

$$
v _ {1} ^ {\prime \prime} = \frac {(m _ {1} - m _ {2}) ^ {2} - 4 m _ {1} m _ {2}}{(m _ {1} + m _ {2}) ^ {2}} v\tag{⑥}
$$

$$
v _ {2} ^ {\prime \prime} = \frac {4 m _ {1} (m _ {1} - m _ {2})}{(m _ {1} + m _ {2}) ^ {2}} v\tag{⑦}
$$

此后两球分开。如果 $m_2 / m_1$ 的值属于下列情况之一，就不会发生第3次碰撞：

（i）若 $v_{2}^{\prime \prime}\leqslant 0$ ，则球1和球2向左一前一后不再发生第3次碰撞。此种情况，两球不发生第3次碰撞的条件为

$$
m _ {2} \geqslant m _ {1} \quad \text {即} \quad {\frac {m _ {2}}{m _ {1}}} \geqslant 1\tag{⑧}
$$

（ii）若 $v_{2}^{\prime\prime}>0$ ，则球2将与墙碰，碰后球2的速度为 $-v_{2}^{\prime\prime}$ 。为了使两球不发生第3次碰撞，应有条件

$$
v _ {1} ^ {\prime \prime} <   - v _ {2} ^ {\prime \prime} \quad \text {即} \quad v _ {1} ^ {\prime \prime} + v _ {2} ^ {\prime \prime} <   0
$$

代入式⑥和⑦，得

$$
(m _ {1} - m _ {2}) ^ {2} - 4 m _ {1} m _ {2} + 4 m _ {1} (m _ {1} - m _ {2}) <   0
$$

整理得

$$
5 m _ {1} ^ {2} - 1 0 m _ {1} m _ {2} + m _ {2} ^ {2} <   0
$$

即

$$
\left[ m _ {2} - (5 + \sqrt {2 0}) m _ {1} \right] \left[ m _ {2} - (5 - \sqrt {2 0}) m _ {1} \right] <   0
$$

解得

$$
5 - \sqrt {2 0} <   \frac {m _ {2}}{m _ {1}} <   5 + \sqrt {2 0}\tag{⑨}
$$

综合(i)和(ii)，得到不发生第3次碰撞的条件为

$$
5 - \sqrt {2 0} <   \frac {m _ {2}}{m _ {1}} <   5 + \sqrt {2 0}
$$

综合式⑤、⑧、⑨，两球间能且仅能发生两次碰撞的条件为

$$
5 - 2 \sqrt {5} <   \frac {m _ {2}}{m _ {1}} <   3
$$

【例题 5-9】在一光滑水平长直轨道上,等距离地放置足够多的完全相同的长方形木块,木块质量均为 m,木块依次编排,如图 5-例 9 所示。

在木块1之前放置一个质量 $M = 4m$ 的大木块，它离木块1的间距，与各相邻小木块的间距相同，均为 $l$ 。开始，系统中各木块均静止，而后以一恒力 $\pmb{F}$ 沿轨道方向作用在大木块 $M$ 上，一路上与各木块相碰撞，设所有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/61066d7f4f86a271d6352cce4e1c8f712dae0ef91e7b83e362b3c74e43876e5c.jpg)



图5-例9


的碰撞都是完全非弹性的。问:第几块小木块被碰撞之前瞬间,大木块及与之结合的各小木块会达到整个过程中的最大速度?此速度为多大?

分析与解 这里的方法,就是逐次考虑每一次碰撞,然后得到速度与碰撞次数的关系,再

求速度的极值。物理上，这必然是最大速度。

设大木块以及与之结合的前 $k - 1$ 块小木块与第 $k$ 块木块碰撞前后的速度分别为 $v_{k}, u_{k}$ , 又已知各木块间距离 $l$ , 恒力 $F$ 。根据功能原理和动量守恒, 依次写出各木块受碰前后的关系式:

$$
\begin{array}{r l} & \left\{ \begin{array}{l} \frac {1}{2} (4 m) v _ {1} ^ {2} = \dot {F l} \\ 4 m v _ {1} = (4 + 1) m u _ {1} \end{array} \right. \\ & \left\{ \begin{array}{l} \frac {1}{2} (4 + 1) m v _ {2} ^ {2} = \frac {1}{2} (4 + 1) m u _ {1} ^ {2} + F l \\ (4 + 1) m v _ {2} = (4 + 2) m u _ {2} \end{array} \right. \\ & \dots \dots \\ & \left\{ \begin{array}{l} \frac {1}{2} (4 + k - 1) m v _ {k} ^ {2} = \frac {1}{2} (4 + k - 1) m u _ {k - 1} ^ {2} + F l \\ (4 + k - 1) m v _ {k} = (4 + k) m u _ {k} \end{array} \right. \end{array}\tag{①}
$$

② 

由方程①、②并逐次利用前面的方程，可得

$$
\begin{array}{r l} & v _ {k} ^ {2} = \frac {1}{4 + k - 1} \cdot \frac {2 F l}{m} + u _ {k - 1} ^ {2} \\ & \quad = \frac {1}{4 + k - 1} \frac {2 F l}{m} + \frac {(4 + k - 2) ^ {2}}{(4 + k - 1) ^ {2}} v _ {k - 1} ^ {2} \\ & \quad = \frac {1}{4 + k - 1} \frac {2 F l}{m} + \frac {(4 + k - 2) ^ {2}}{(4 + k - 1) ^ {2}} \left[ \frac {1}{4 + k - 2} \frac {2 F l}{m} + \frac {(4 + k - 3) ^ {2}}{(4 + k - 2) ^ {2}} v _ {k - 2} ^ {2} \right] \\ & \dots \\ & \quad = \frac {1}{4 + k - 1} \frac {2 F l}{m} + \frac {1}{4 + k - 2} \left(\frac {4 + k - 2}{4 + k - 1}\right) ^ {2} \frac {2 F l}{m} + \frac {1}{4 + k - 3} \left(\frac {4 + k - 3}{4 + k - 1}\right) ^ {2} \frac {2 F l}{m} \\ & \quad + \dots + \frac {1}{4 + 1} \left(\frac {4 + 1}{4 + k - 1}\right) ^ {2} \frac {2 F l}{m} + \frac {1}{4} \left(\frac {4}{4 + k - 1}\right) ^ {2} \frac {2 F l}{m} \\ & \quad = \frac {2 F l}{m} \frac {(4 + k - 1) + (4 + k - 2) + \cdots + (4 + 1) + 4}{(4 + k - 1) ^ {2}} \\ & \quad = \frac {F l}{m} \frac {k (k + 7)}{(k + 3) ^ {2}} \\ & \quad = \frac {F l}{m} \frac {[ (k + 3) - 3 ] [ (k + 3) + 4 ]}{(k + 3) ^ {2}} \\ & \quad = \frac {F l}{m} \frac {(k + 3) ^ {2} + (k + 3) - 1 2}{(k + 3) ^ {2}} \end{array}
$$

令 $\frac{1}{k + 3} = x$ ，则

$$
v _ {k} ^ {2} = \frac {F l}{m} (- 1 2 x ^ {2} + x + 1) = \frac {F l}{m} \left\{(- 1 2) \left[ \left(x - \frac {1}{2 4}\right) ^ {2} - \frac {1}{1 2} - \left(\frac {1}{2 4}\right) ^ {2} \right] \right\}
$$

当 $x = 1 / 24$ 时，即 $k = 21$ 时， $v_{k}$ 取最大值，此时

$$
v _ {2 1} = \sqrt {\frac {F l}{m} \cdot \frac {4 9}{4 8}}
$$

说明:为求 $v_{k}$ 最大值, 只需求 $f(k)=\frac{k(k+7)}{(k+3)^{2}}$ 的极大值。这里给出了用初等数学知识求极大值的方法。你也可用导数方法求极大值, 结果相同。

【例题5-10】如图5-例10所示，在光滑水平地面上有一长为 $L = 1.0$ 米的箱子 $A$ ，箱内有一物块 $B$ （长度不计）， $A$ 和 $B$ 质量相等。初始时箱 $A$ 静止，物块 $B$ 位于 $A$ 的正中以速度 $v_{0} = 5.0$ 米/秒向右运动， $A$ 和 $B$ 间的摩擦系数 $\mu = 0.05$ 。假设 $B$ 与 $A$ 的左右两壁的碰撞都是弹性碰撞，试问：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b14efbc8db7c17ab7ce94b7f12b4cc8183a38477800738b94cf4aa0b64928665.jpg)


1) 物块 $B$ 与 $A$ 的箱壁发生多少次碰撞？


图5-例10


2) 从开始起, 到物块 B 在箱内刚达相对静止的全部时间内, 箱子 A 在水平地面上的位移是多少? (取 g = 10 米/秒 $^{4}$ )

分析与解 1) 设箱 A 和物 B 的质量均为 m。由于系统不受水平方向外力作用，因此系统水平方向动量守恒。系统动量为 $2mv_{c}$ ，其中质心速度 $v_{c}$ 等于箱 A 和物 B 相对静止时的共同速度。由动量守恒可求得

$$
v _ {\mathrm{C}} = \frac {1}{2} v _ {0}\tag{①}
$$

A 和 B 间的相对运动分析: 第一阶段, B 从 A 中央右行, B 受摩擦减速, A 受摩擦加速, B 快于 A; 第二阶段, B 与 A 右壁互碰, 交换速度(弹性碰撞, A 和 B 质量又相等), A 以 B 碰前的速度运动, 并受摩擦减速, B 以 A 碰前的速度运动, 并受摩擦加速。就此, 可以认为 B 由第一阶段的减速运动, 在第二阶段中被 A 取代。如此继续下去, 直至 A 和 B 相对静止, 以共同的质心速度向右前进。

从以上分析, 就 B 相对 A 运动的相对路程可以等价地看成 B 在足够长的 A 内运动, 直至相对静止为止, 设所经历的路程为 $S_{相}$ 。

因为作为作用力和反作用力的一对摩擦力做功的大小,等于摩擦力与相对路程的乘积,即

$$
A _ {f} = - \mu m g S _ {\text {相}}\tag{②}
$$

利用动能定理,得

$$
A _ {f} = \frac {1}{2} (2 m) v _ {\mathrm{C}} ^ {2} - \frac {1}{2} m v _ {0} ^ {2}
$$

代入式①和②，得

$$
- \mu m g S _ {\text {相}} = - \frac {1}{4} m v _ {0} ^ {2}
$$

解出相对位移

$$
S _ {\text { 相 }} = \frac {v _ {0} ^ {2}}{4 \mu g} = 1 2. 5 (\text { 米 })
$$

由于 $S_{相}$ 是 B 相对 A 运动的相对路程, 所以 B 可与 A 碰撞 12 次 (L = 1.0 米), 最后停在箱 A 与右壁接触处(只接触, 不碰撞)。

2）为考察从 B 开始运动到 A 和 B 相对静止经历的时间，仍然采用上面的等价看法，即 B

在足够长的 A 内运动。

在这种等价看法下,以物体 B 为研究对象,采用动量定理,求出 A 和 B 相对运动经历的时间 t,即

$$
- \mu m g t = m v _ {\mathrm{C}} - m v _ {0}
$$

代入式①, 得时间

$$
t = \frac {v _ {0}}{2 \mu g} = 5 (\text {秒})
$$

因过程中系统质心速度 $v_{\mathrm{C}}$ 不变，质心位移 $x_{\mathrm{C}}$ 为

$$
x _ {\mathrm{C}} = v _ {\mathrm{C}} t = \frac {1}{2} v _ {0} t = 1 2. 5 (\text {米})
$$

又因初态时质心在箱 A 中央, 末态时易求质心在箱 A 中央前 0.25 米处, 所以箱 A 的位移(以箱 A 中央处为代表)为

$$
x _ {A} = x _ {\mathrm{C}} - 0. 2 5 = 1 2. 2 5 (\text { 米 })
$$

【例题 5-11】有一个质量及线度足够大的水平板, 它绕垂直于水平板的竖直轴以匀角速度 $\omega$ 旋转。在板的上方 h 处有一群相同的小球(视为质点), 它们以板的转轴为中心、R 为半径均匀地在水平面内排成一个圆周(以单位长度内小球的个数表示其数线密度)。现让这些小球同时从静止状态开始自由落下, 设每个球与平板发生碰撞的时间非常短; 而且碰撞前后小球在竖直方向上速度的大小不变, 仅是方向反向; 而在水平方向则会产生滑动摩擦, 摩擦系数为 $\mu$ 。

1）试求这群小球第2次和第1次与平板碰撞时小球数线密度比值 $\upsilon_{1}$ 

2) 如果 $R < \mu g / \omega^2$ (g 为重力加速度), 且 $\upsilon_1 = 1 / \sqrt{2}$ , 试求这群小球第 3 次和第 1 次与平板碰撞时的小球数线密度之比值 $\upsilon_2$ 。

分析与解 1) 设小球总数为 $n$ 个, 则第 1 次碰撞时小球数线密度在 $h$ 高水平面内相同, 为

$$
\lambda = \frac {n}{2 \pi R}
$$

由于每个小球与平板碰撞情况相同,第二次与平板碰撞时仍排成一个圆周,小球数线密度将由这个新圆的半径决定。而这个半径的长短又取决于每个小球第一次与平板碰撞的情况。题中只告诉小球与平板相碰将存在滑动摩擦力,而没有告诉碰后小球沿圆切线方向的水平速度是否与平板碰撞点的速度相同。因此,即使碰撞时间非常短,还需分别加以讨论。

任取一个小球进行研究。这个小球与平板第1次碰撞前竖直向下的速率为

$$
v _ {0} = \sqrt {2 g h}\tag{①}
$$

设碰撞过程历时 $\Delta t$ ，平均法向作用力为 $\bar{N}$ ，依题中假设，碰后小球竖直向上的速率仍为 $v_{0}$ ，由动量定理有

$$
\bar {N} \Delta t = 2 m v _ {0}\tag{②}
$$

其中 $m$ 为小球质量。由于小球与平板刚接触时无水平方向速度，而平板被碰点切向速度大小为

$$
u _ {1} = \omega R\tag{③}
$$

相对滑动使小球受到沿 $u_{1}$ 方向的摩擦力

$$
f = \mu N\tag{④}
$$

致使小球在 $\Delta t$ 时间内获得沿 $u_{1}$ 方向的速度 $v_{1}$ ，显然

$$
v _ {1} \leqslant u _ {1}\tag{⑤}
$$

因为一旦 $v_{1}$ 达到 $u_{1}$ 值，相对运动不再存在，滑动摩擦力随之消失。下面就 $v_{1}$ 是否能达到 $u_{1}$ 的值分别讨论如下。

（i）在 $\Delta t$ 末尾时刻 $v_{1}$ 仍小于 $u_{1}$ ，即在 $\Delta t$ 时间内相对滑动始终存在，则应有

$$
\bar {f} = \mu \bar {N}\tag{⑥}
$$

$$
\bar {f} \Delta t = m v _ {1}\tag{⑦}
$$

这里的 $\bar{f}, \bar{N}$ 都是对整个 $\Delta t$ 内取 f, N 的平均。由方程①、②、⑥、⑦可得

$$
v _ {1} = 2 \mu v _ {0} = 2 \mu \sqrt {2 g h}\tag{⑧}
$$

此式只有在 $2\mu \sqrt{2gh} < \omega R$ 时才成立。

（Ⅱ）在 $\Delta t$ 末尾或更早一些时刻 $v_{1}$ 已达 $u_{1}$ 值，即小球与平板间已无相对滑动，则

$$
\bar {f} \leqslant \mu \overline {{{N}}}\tag{⑨}
$$

$$
v _ {1} = u _ {1} = \omega R\tag{⑩}
$$

但由于式⑨, $\bar{f}$ 所能提供的 $v_{1}$ 不能超过 $\bar{f} = \mu \overline{N}$ 时所能提供的 $2\mu \sqrt{2gh}$ 值, 因此式⑩只能在 $2\mu \sqrt{2gh} \geqslant \omega R$ 的情况下发生。

根据以上分析,第1次碰后小球将以 $v_{0}$ 为竖直向上速度, $v_{1}$ 为水平方向速度做抛体运动,算得水平射程为

$$
L _ {1} = 2 v _ {1} \sqrt {\frac {2 h}{g}} = \left\{ \begin{array}{l l} 8 \mu h, & \text {当} 2 \mu \sqrt {2 g h} <   \omega R \text {时} \\ 2 \omega R \sqrt {\frac {2 h}{g}}, & \text {当} 2 \mu \sqrt {2 g h} \geqslant \omega R \text {时} \end{array} \right.\tag{⑪}
$$

⑫ 

所有小球在第 2 次落到平板上构成的圆半径为：

$$
R _ {1} = \sqrt {R ^ {2} + L _ {1} ^ {2}} = \left\{ \begin{array}{l l} {\sqrt {R ^ {2} + (8 \mu h) ^ {2}},} & {\text {当} 2 \mu \sqrt {2 g h} <   \omega R \text {时}} \\ {R \sqrt {1 + \frac {8 \omega^ {2} h}{g}},} & {\text {当} 2 \mu \sqrt {2 g h} \geqslant \omega R \text {时}} \end{array} \right.\tag{⑬}
$$

⑭ 

小球仍是均匀分布,此时小球数线密度为

$$
\lambda_ {1} = \frac {n}{2 \pi R _ {1}}
$$

所求比值 $\upsilon_{1}$ 为

$$
\nu_ {1} = \frac {\lambda_ {1}}{\lambda} = \frac {R}{R _ {1}} = \left\{ \begin{array}{l l} \frac {1}{\sqrt {1 + \left(\frac {8 \mu h}{R}\right) ^ {2}}}, & \text {当} 2 \mu \sqrt {2 g h} <   \omega R \text {时} \\ \frac {1}{\sqrt {1 + \frac {8 \omega^ {2} h}{g}}}, & \text {当} 2 \mu \sqrt {2 g h} \geqslant \omega R \text {时} \end{array} \right.\tag{⑮}
$$

⑯ 

2）题中要求 $R < \mu g / \omega^2, \upsilon_1 = 1 / \sqrt{2}$ 。对于式⑮代入 $\upsilon_1$ ，得关系 $h = R / (8\mu)$ ，再由 $2\mu \sqrt{2gh} < \omega R$ 得到： $R > \mu g / \omega^2$ ，这与题要求不符。

对于式⑯，用 $\upsilon_{1} = 1 / \sqrt{2}$ 代入，有 $h = g / (8\omega^{2})$ ，再由 $2\mu \sqrt{2gh} \geqslant \omega R$ ，可得 $R \leqslant \mu g / \omega^{2}$ ，与题要求符合，只要式⑯取条件 $2\mu \sqrt{2gh} > \omega R, h = g / (8\omega^{2})$ 。将这个 $h$ 值代入 $L_{1}$ 表达式⑫和 $R_{1}$ 表达式⑭，得到

$$
L _ {1} = 2 \omega R \sqrt {\frac {2 h}{g}} = R\tag{⑰}
$$

$$
R _ {1} = \sqrt {2} R\tag{⑱}
$$

第3次小球落在平板离转轴的距离，将取决于第2次碰后小球的水平速度。第2次碰撞过程中，每个小球在垂直方向上仍有 $\overline{N}\Delta t = 2mv_0$ 。碰撞开始时，小球水平方向速度即第1次碰后的速度 $v_{1}$ ，平板被碰点的速度 $u_{2}$ 示于图5-例11(a)中，小球相对于平板被碰点的相对速度 $u_{2}^{\prime} = v_{1} - u_{2}$ ，其大小为

$$
u _ {2} ^ {\prime} = \sqrt {u _ {2} ^ {2} + v _ {1} ^ {2} - 2 u _ {2} v _ {1} \cos \varphi} = \sqrt {2 v _ {1} ^ {2} + v _ {1} ^ {2} - 2 \sqrt {2} v _ {1} ^ {2} \cdot \frac {\sqrt {2}}{2}} = v _ {1} = \omega R\tag{⑲}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/75810781cbdf579a57ae8792df7cc32218c6d6355b1be60bb2102a8ebc7aa7dd.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1c01a62f7268cfb3bd3fa2aafb8fa026d326348fb4182dde493d6dac1f4d67c1.jpg)



(b)



图5-例11


其中已利用 $u_{2} = \sqrt{2} v_{1}$ 。既然相对速度大小也为 $\omega R$ ，那么在 $2\mu \sqrt{2gh} >\omega R$ 的条件下，由1)中讨论知，平板为小球提供的摩擦力必与 $u_2^{\prime}$ 反方向，而且能使小球与平板被碰点在 $\Delta t$ 结束前已处于相对静止状态。因此第2次碰后小球水平速度为

$$
\boldsymbol {v} _ {2} = \boldsymbol {u} _ {2}, \quad v _ {2} = \omega R _ {1} = \sqrt {2} v _ {1}\tag{⑳}
$$

水平射程为

$$
L _ {2} = 2 v _ {2} \sqrt {\frac {2 h}{g}} = 2 \sqrt {2} v _ {1} \sqrt {\frac {2 h}{g}} = \sqrt {2} L _ {1} = R _ {1}\tag{②1}
$$

于是第三次相碰时这群小球对应的半径如图 5-例 11(b) 所示, 为

$$
R _ {2} = \sqrt {2} R _ {1} = 2 R\tag{②2}
$$

小球数线密度为 $\lambda_{2} = n / (2\pi R_{2})$ ，所求比值为

$$
\upsilon_ {2} = \frac {\lambda_ {2}}{\lambda} = \frac {R}{R _ {2}} = \frac {1}{2}
$$

【例题5-12】如图5-例12(a)所示，内外半径几乎同为 $R$ 、质量为 $M$ 的匀质圆环，静止地平放在水平大桌面上，环内某直径的两端各有一个质量同为 $m$ 的静止小球。令从 $t = 0$ 开始，用一个恒定的水平向右的力 $\pmb{F}$ 拉环， $\pmb{F}$ 方向线通过环心且与上述直径垂直。设系统处处无摩擦，小球间将要发生的碰撞都是弹性的。

1) 设 $t = t_{1}$ 时刻两小球第1次相碰。

(1.1) 计算 $t_{1}$ 前瞬间两小球相对速度大小 $v_{1}$ ;

(1.2) 计算 $t_{1}$ 前瞬间圆环相对桌面的加速 $a_{M}$ 。

2) 设 $t = T_{1}$ 时刻两小球相对圆环第1次回到初始（即 $t = 0$ 时刻）位置，且此时圆环相对桌面速度大小为 $u_{1}$ 。

(2.1) 试求两小球相对圆环第 $k \geqslant 2$ 次回到初始位置的时刻 $T_{k}$ ，以及该时刻圆环相对桌面的速度大小 $u_{k}$ ;

(2.2) 再求两小球第 $k \geqslant 2$ 次相碰时刻 $t_{k}$ ，以及 $t_{k}$ 前瞬间两小球相对速度大小 $v_{k}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a6122b3fe7c6870691c3e20969bd75f07f07617cfc217f90362e70fe9fe11ac5.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0f065be9d82ce4a2eed6535cc188a75e1707c6483cec987a4dfbc4c27a59d754.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b587e7cac0c18d472f9e359519c0b28ef9a0c06da40346fbae68e09f1a2642ae.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/192aaf19ee3c1463aa5fd257b198919e0bec56347b68b324be7ce649c29d57b4.jpg)



(d)



图5-例12


分析与解 本题系统是由一个圆环、两个环内小球组成的一个质点系，考虑到在桌面系中利用动量定理、动能定理、牛顿方程均不易求解。因此，改用质心系处理。在质心系中处理的优点是：质心系是一个零动量系统，质心系中动能定理不必考虑惯性力。

1) 开始时系统质心 $C$ 位于圆环中心 $O$ 处, 两小球相碰前瞬间质心 $C$ 的位置与圆环中心 $O$ 相距

$$
l = \frac {2 m}{M + 2 m} R\tag{①}
$$

如图 5-例 12(b) 所示。

(1.1) 利用质心系中的动能定理。系统所受的外力为 F，所受的内力是小球与圆环管内壁间的相互作用力。F 的作用点位移为 l，做功为

$$
W = F l = \frac {2 m}{M + 2 m} F R\tag{②}
$$

由于运动中小球与圆环管内壁间的作用力始终与相对位移垂直，系统内力不做功。

再看系统在质心系中动能的增量。设两小球碰前瞬间在 F 作用线垂直方向各以速率 u 相对运动；而在沿 F 方向，圆环中心 O 与两小球碰前瞬间距离 R 是一个常量，因此，两小球在 F 方向上的速度必须与环心速度相同，又因为质心系是一个零动量系，这个沿 F 方向的速度必须为零。因此本系统在质心系中的动能定理可以写为

$$
W = \Delta E _ {\mathrm{k}} = 2 \times \frac {1}{2} m u ^ {2}\tag{③}
$$

联立式②和③，求得两小球碰前瞬间相对速度大小为

$$
v _ {1} = 2 u = 2 \sqrt {\frac {2 F R}{M + 2 m}}\tag{④}
$$

(1.2) 如图 5-例 12(c) 所示, 桌面参照系中写出圆环动力学方程

$$
F - 2 N = M a _ {M}\tag{⑤}
$$

为了求出 $a_{M}$ ，还需写出一个小球的动力学方程。稍加考虑会发现小球的动力学方程想在桌面系中写出有困难。因为写出动力学方程，既需要知道受力，还需要知道运动。现在小球在桌面系中的运动情况不清楚，无法写出加速度，也就无法写出方程。改用圆环参照系，虽然受力中应加上由于环的加速运动带来的惯性力，但是小球相对环的运动是圆周运动，是明确的。下面写出圆环系中的小球动力学方程

$$
N - m a _ {M} = \dot {m} \frac {u ^ {2}}{R}\tag{⑥}
$$

联立方程⑤、⑥，消去 N，解得

$$
a _ {M} = \frac {M - 2 m}{(M + 2 m) ^ {2}} F\tag{⑦}
$$

2) $t = T_{1}$ 时刻, 系统如图5-例12(d)所示, 质心 $C$ 与圆环中心 $O$ 重合, 质心系中力 $\pmb{F}$ 的作用点位移为零。再次利用质心系中的动能定理

$$
W = \Delta E _ {\mathrm{k}} = 0
$$

即小球、圆环相对质心动能均应为零，所以小球、圆环相对质心又处于静止状态，共同具有水平向右的速度（为题文中给出的 $u_{1}$ ）。

$T_{1}$ 时刻，改取相对桌面以 $u_{1}$ 匀速向右运动的惯性系 $S_{1}, t = T_{1}$ 时刻系统在 $S_{1}$ 中状态与t = 0时刻系统在地面系中的初始状态完全相同。尔后在 $t = T_{1}$ 到 $t = 2T_{1}$ 时间段内，系统相对 $S_{1}$ 系的运动过程，同于t = 0到 $t = T_{1}$ 时间段内系统相对地面系的运动过程。在 $t = 2T_{1}$ 时刻，小球、圆环再次相对静止，系统相对 $S_{1}$ 系整体向右速度为 $u_{1}$ ，相对地面速度为 $2u_{1}$ 。接着再改取相对 $S_{1}$ 系以 $u_{1}$ 匀速向右运动的惯性系 $S_{2}$ 。如此不断继续，可直接得到下述结果：

(2.1) $T_{k} = kT_{1}, u_{k} = ku_{1}$ ; 

$$
t _ {k} = (k - 1) T _ {1} + t _ {1}, u _ {k} = v _ {1} = 2 \sqrt {\frac {2 F R}{M + 2 m}}. \tag {2.2}
$$

【例题 5-13】 当能量不小于 1.88MeV 的质子轰击锂靶时可以发生如下核反应：

$$
{ } _ { 3 } ^ { 7 } \mathrm{Li} + \mathrm{p} \longrightarrow { } _ { 4 } ^ { 7 } \mathrm{Be} + \mathrm{n}
$$

当质子能量为多少时,反应中生成的中子可以离开锂靶向后飞去?

分析与解 （1）（i）题中所指质子“能量”不小于 1.88MeV 轰击锂靶，它远小于质子或中子的静能，说明这里的“能量”指的是动能。

（ii）又，质子轰击锂靶的动能，使题中核反应能进行，其最小值是1.88MeV（称阈能）。虽说题中提及质子能量不小于1.88MeV，但不能过大，否则反应将会变化，就不再是题中所给的反应了。因此，下面讨论中所指的能量均应理解成动能，这样便于处理。

(2) 写出本系统核反应满足的能量、动量守恒定律：

$$
E _ {\mathrm{p}} = E _ {\mathrm{Be}} + E _ {\mathrm{n}} + Q\tag{①}
$$

$$
\boldsymbol {p} _ {\mathrm{p}} = \boldsymbol {p} _ {\mathrm{Be}} + \boldsymbol {p} _ {\mathrm{n}}\tag{②}
$$

（i）当质子动能 $E_{\mathrm{p}} = E_0 = 1.88\mathrm{MeV}$ 时，便是题中核反应可以发生的最小质子动能时，反应产物铍核和中子的动能之和 $E$ 达最小值。为了求出方程①中的耗能大小 $Q$ ，先求 $E$ 。

方法一:选择质子、锂核系统质心参照系来讨论。由于质子以阈能 $E_{0}$ 轰击锂靶,核反应

的产物动能之和必为零，即铍核和中子在质心系中静止。

再回到实验室系(即锂靶静止参照系), 铍核与中子作为整体一起以系统质心速度运动, 其动能便是上面提及的 E 。此时, 能量守恒定律、动量守恒定律分别为

$$
E _ {0} = E + Q\tag{③}
$$

$$
\boldsymbol {p} _ {0} = \boldsymbol {p}\tag{④}
$$

其中 $p_{0}$ 为具有动能 $E_{0}$ 的质子的动量，p 为铍核和中子作为一个粒子整体的动量。考虑到粒子动量与动能的关系，改写方程④为

$$
\sqrt {2 m E _ {0}} = \sqrt {2 (m + M) E}\tag{⑤}
$$

式中 m 表示质子或中子的质量, M 表示锂核或铍核的质量。由式⑤解得

$$
E = \frac {m}{m + M} E _ {0}\tag{⑥}
$$

代入方程③, 得

$$
Q = \frac {M}{m + M} E _ {0}\tag{⑦}
$$

方法二:设质子轰击锂靶的速度为 $V_{0}$ ，则反应前质子的动能为

$$
E _ {0} = \frac {1}{2} m V _ {0} ^ {2}
$$

两粒子(质子、锂核)相对动能为

$$
E _ {\mathrm{k}} ^ {\prime} = E _ {\mathrm{kr}} = \frac {1}{2} \mu V _ {0} ^ {2} = \frac {1}{2} \frac {M m}{M + m} V _ {0} ^ {2} = \frac {M}{M + m} E _ {0} = Q
$$

（ii）当初始质子动能 $E_{\mathrm{p}} > E_0$ 时，能量守恒方程①写为

$$
E _ {\mathrm{p}} = E _ {\mathrm{Be}} + E _ {\mathrm{n}} + \frac {M}{m + M} E _ {0}\tag{⑧}
$$

当反应生成的中子离开锂靶向后飞时，动量守恒定律②写成

$$
p _ {\mathrm{p}} = p _ {\mathrm{Be}} - p _ {\mathrm{n}}\tag{⑨}
$$

利用动量与动能的关系,改写方程⑨为

$$
\sqrt {2 m E _ {\mathrm{p}}} = \sqrt {2 M E _ {\mathrm{Be}}} - \sqrt {2 m E _ {\mathrm{n}}}\tag{⑩}
$$

从中解得

$$
E _ {\mathrm{Be}} = \frac {m}{M} (E _ {\mathrm{p}} + E _ {\mathrm{n}} + 2 \sqrt {E _ {\mathrm{p}} E _ {\mathrm{n}}})\tag{⑪}
$$

将式⑪代入式⑧,得

$$
E _ {\mathrm{p}} = E _ {\mathrm{n}} + \frac {m}{M} \left(E _ {\mathrm{p}} + E _ {\mathrm{n}} + 2 \sqrt {E _ {\mathrm{p}} E _ {\mathrm{n}}}\right) + \frac {M}{m + M} E _ {0}
$$

由此可知，当 $E_{\mathfrak{n}} = 0$ 时， $E_{\mathfrak{p}}$ 最小，有

$$
E _ {\mathrm{p}} = \frac {M ^ {2}}{M ^ {2} - m ^ {2}} E _ {0} \approx 1. 9 2 \mathrm{MeV}
$$

所以，当 $E_{p} \approx 1.92MeV$ 时，反应所生成的中子静止。当 $E_{p} > 1.92MeV$ 时，中子可以离开锂靶向后飞去。

## 习题5

5-1 边长为 $a$ 的正立方形木块静浮于杯内水面上。杯的横截面积 $S = 4a^2$ ，杯内水深 $h = 2a$ 。已知水的密度为 $\rho_0$ ，木块的密度为 $\rho_0 / 2$ 。将木块非常缓慢地压至杯底。求此过程中外力所做的功。设水的阻力作用可忽略。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3bb67aff85a460f4b65faade658748d497090f22e9d82cb3a678c4f158cdaa36.jpg)



图5-习2


5-2 滑块的质量 m=1 千克，在绳子的拉力作用下，由光滑水平槽内 A 点静止开始滑动，如图 5-习 2 所示，在 A 处弹簧具有的初始拉力为 2.5 牛顿，倔强系数 k 为 0.5 牛顿/厘米，滑块到达 B 点时的速度为 1 米/秒，A、B、C 三点的几何关系如图中所示，求自 A 点至 B 点拉力对滑块所做的功。

5-3 将放在桌面上的长而均匀的木条绕其一端转动角 $\alpha$ ，求水平力需要做的最小功。木条长为 L，质量为 M，木条与桌面间的动摩擦系数为 $\mu$ 。

5-4 如图 5-习 4 所示, 水平传送带以恒定速度 v 水平送砂子, 砂子经一竖直的静止料斗落到皮带上。忽略机件各部分的摩擦及皮带另一端的一切影响。若每秒有 20 千克的砂子落到皮带上, 要维持皮带以恒定速率 v = 1.5 米/秒运动, 需功率多大? 通过皮带提供的能量中, 有多少转化为砂子的动能?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6c5a9aa11780b860adee582db58a497f9f9ee71def266720260780c3ed566dcf.jpg)



图5-习4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/17291e7745c36c3d1e02911852a3800abccaaacceb0f23d92d89d85474d76eb1.jpg)



图5-习5


5-5 如图 5-习 5 所示, 倾角为 $\alpha$ 的传送带在动力带动下以不变速度 $v_{0}$ 运动, 传送带上一物体质量为 m, 被一上端固定的绳拉住, 不能随传送带一起运动。设物体与传送带间摩擦系数为 $\mu$ 。问:

1) 若把绳剪断, 物体再经多少时间与传送带速度相同;

2）在此过程中摩擦力做了多少功？

5-6 放在水平面上质量为 $m$ 的物体, 与水平面间的滑动摩擦系数为 $\mu$ , 物体在水平恒力 $F_{1}$ 的作用下作匀速直线运动, 位移为 $S$ 。今若再对物体施加一大小与力 $F_{1}$ 相等的恒力 $F_{2}$ , 物体在水平面上作直线运动的位移仍为 $S$ , 要使合外力对物体做的功最大, 则力 $F_{2}$ 的方向满足什么条件?

5-7 总质量为 M 的列车在平直的轨道上匀速行驶, 运动阻力与重量成正比, 机车的牵引力为恒力。列车行驶途中, 某时刻质量为 m 的末节车厢脱节。问:

1）设末节车厢脱节时，列车速度为 $v_{0}$ ，当脱节的车厢刚刚停下的瞬间，前面部分机车的速度多大？

2）如果在末节车厢脱节后，前面机车行进了路程 $L$ ，司机才关闭气门，除去牵引力。当两

部分都停下来时,它们相隔多远?

5-8 一列火车由静止开始运动,机车的牵引力等于常数 P,阻力等于常数 f。当列车达到速度 V 时,改变牵引力,但机车功率不变,证明在以后的运动中,速度由下式给出:

$$
v ^ {2} = 2 \frac {P V t - f x}{M} - \frac {P V ^ {2}}{P - f}
$$

式中 $M$ 为列车总质量， $x$ 和 $t$ 分别是列车由静止开始所行驶的距离及所经过的时间。

5-9 锤子每次从同一高度自由落下打击木桩,每次有 80% 的能量传给木桩,且木桩所受阻力 f 与插入地面深度 x 成正比。试求木桩每次打入的深度之比。

5-10 如图 5-习 10 所示, 光滑无摩擦的桌面上, 两个质量均为 M 的冰球被一根无质量的细弦连在一起, 用一常力 F 垂直地拉细弦中心, 直到两球发生非弹性碰撞(粘在一起)。解出有多少机械能因碰撞而损失了。设初始时弦是伸直的, 弦长为 2l。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/5eab1ef6a6d65b9b7c023c1764eef90fa3f1d098a35ba5e382cbb9394dfb914d.jpg)



图5-习10



图5-习11


5-11 如图 5-习 11 所示,有一长度 $l_{2} = 20$ 厘米的圆筒绕着与筒长度方向垂直的轴 $OO'$ 以恒定的转速 $n = 100$ 转/分旋转。筒的近轴端离轴距离为 $l_{1} = 10$ 厘米。筒内装满高度黏稠、密度 $\rho = 1.2$ 克/厘米³ 的液体。有一颗质量 $m = 1.0$ 毫克、密度 $\rho' = 1.5$ 克/厘米³ 的粒子从圆筒正中释放(释放时粒子相对圆筒静止),试求该粒子到达筒端的过程中克服液体的黏滞阻力所做的功。

又问,若粒子的密度 $\rho^{\prime\prime}=1.0$ 克/厘米 $^{3}$ ,其它条件均不变,则粒子在到达筒端的过程中克服黏滞阻力所做的功又是多少?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/fa7a9b82311ccd35c6c4fc58f10c0f1b38aabb6308e9121e01ce71bc6e209765.jpg)


5-12 如图 5-习 12 所示, 质量分别为 $M_{1}$ 和 $M_{2}$ 的两个物块由一倔强系数为 $k$ 的轻弹簧相连, 竖直地放在水平桌面上。另有一质量为 $m$ 的物体从高于 $M_{1}$ 为 $h$ 的地方由静止开始自由落下, $m$ 与 $M_{1}$ 发生完全非弹性碰撞, 并黏合在一起。试问 $h$ 至少多大, 才能使弹簧反弹起后 $M_{2}$ 与桌面互相脱离?

图5-习12

5-13 某人在地面上立定跳高可使重心升高 H，现在让他和质

量同为 m 的另一个人分别站在轻质、轴处无摩擦的定滑轮两边托盘中，盘质量均为 M，原立定跳高者在盘中若以同样的能力起跳，则其重心将升高多少？

5-14 如图 5-习 14 所示, 在光滑水平冰面上, 有两座可以在冰面上滑动的小冰山 A 和 B, 它们的质量都是 M。质量为 m 的物体由 A 的 H 高度处由静止滑下 (下滑前 A、B 静止), 后又滑到 B 上去, 若不计一切摩擦, 求 m 能滑上 B 的高度 $H'$ 为多大?

5-15 如图 5-习 15 所示,有一均质钢板 AB 重 4 千克,两端分别吊在两根不可伸长的轻绳上,绳子另外两头经过两只定滑轮各拴一 2 千克的砝码。今有一个 2 千克的钢球在距钢板重心上方 $h = 20$ 厘米高处自由落下，与钢板发生弹性碰撞，取 $g = 10$ 米/秒²。问：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/4c7db72b7e0732e4af714e62093a9177ec0fbf80b420f6e474b9ca493a56e56e.jpg)



图5-习14


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d04fae39ca00b368b4f6f8267f604c5da405ef3538968f32a15a8c2637d11264.jpg)



图5-习15


1) 碰撞后钢球能上升多高?

2) 碰撞后钢板运动 10 厘米用多少时间？

3）在碰撞过程中钢球对钢板做了多少功？

5-16 质量相等的重物 A 和 B 用绕过小而轻的定滑轮 M 和 N 的细绳连接在一起, 重物 A 和 B 处于静止状态。现将质量与 A 和 B 相同的物体 C 挂于滑轮 M 和 N 间细绳的中点, 如图 5-习 16 所示, 设滑轮 M 和 N 间的距离为 2a, 两滑轮处在同一水平线上, 求:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/edd620bbb3c7bf93c951f2337e7396417effd5a38b180a34a5b145096ac4a5ba.jpg)



图5-习16


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/c799aba34b2d25449d663cd9c772907b3534da597d1366a32480e790d808a8a1.jpg)



图5-习17


1) $C$ 下落的最大位移是多少？

2）C 获得最大速度时，小定滑轮 M 与绳上 C 悬挂点的一段细绳与竖直方向夹角 $\alpha$ 满足的方程。

5-17 如图 5-习 17 所示, 在倾角为 $\theta$ 的光滑房顶上, 放一条长为 $L$ 的均匀铁链。链沿房檐下垂的部分长度为 $a$ , 并从静止释放, 求链刚好全部滑离房檐时的速率多大?

5-18 如图 5-习 18 所示, 一质量为 m 的小球, 从质量为 M 且静止于光滑水平面上的半圆槽边缘开始下滑, 圆弧半径为 R, 圆槽面光滑。求:

1) m 滑到圆槽最低点时, 圆槽对 m 的作用力;

2） $m$ 从初始下滑直到圆槽最低点的过程中，小球对半圆槽的作用力做了多少功？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/83903c282e281fe4bc12c954cd63e8187cf37a144e3c2975a541d4be7f38fb96.jpg)



图5-习18


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1ef98470f78fa9b6ab4eaf215b2aef9344bfb7c4eb14ab7df76d920168c7e60a.jpg)



图5-习19


5-19 如图 5-习 19 所示, 在光滑水平面上放有质量均为 m 的物体 A 和 B, 两者彼此接触, 物体 A 的上表面是半径为 R 的半圆形轨道, 轨道顶端距水平面的高度为 h。现有一质量也为 m 的小物体 C 从轨道顶端由静止状态下滑。已知在运动过程中，A、C 始终保持接触。试求：

1) 物体 A 和 B 刚分离时, 物体 B 的速度;

2) 物体 A 和 B 分离后, 物体 C 所能达到距水平面的最大高度。

5-20 如图 5-习 20 所示,一个小物体处在一个光滑、半径为 R 的半球形拱上(用手按住,使暂不滑下)。圆拱顶部有一个不大的孔,此物可以进入其中。已知,初始时小物所在位置的半径与竖直方向夹角为 $\theta$ 。问,为使小物体掉入孔里,需要给这个小物体的最小切向速度多大?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b8ae5646662c000ca190ac0f2935bfc691fd28da1c31c3fade7ffffcfe8dac41.jpg)



图5-习20


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/06ec0b6a7c8021d3f253b8235237baf6a22f31010951af64f546d5f763bdb580.jpg)



图5-习21


5-21 系统如图 5-习 21 所示, 车厢右行加速度 $a = g / \sqrt{3}$ , 小球开始静止在固定于车厢内的光滑半圆柱面顶点, 而后自由滑下, 在图中 $\theta$ 角方位离开半圆柱面。试求 $\theta$ 值, 要求精确到 $0.1^{\circ}$ 。

5-22 如图 5-习 22 所示,一光滑圆环,半径为 R,用细线悬挂在支点 P 上。环上串有质量均为 m 的两颗珠子。让珠子从环顶同时静止释放向两侧下滑。

1) 若圆环质量 $M = 0$ ，问两珠滑到何处（用 $\theta$ 表示）时，环将上升？

2）若圆环质量 $m \neq 0$ ，两小珠下滑中圆环会上升，试求 $M$ 与 $m$ 之比的允许取值。

5-23 在光滑半球形碗底静放着一质量 m=50 克的光滑小球 B，另一与 B 完全相同的小球 A 从高为 h=5.0 厘米的碗内壁处由静止滑下。若 A、B 的碰撞为非弹性碰撞，恢复系数 e=0.6，求 B 球被碰后能升到多高？

5-24 一半球形薄玻璃高脚杯, 其半径为 R = 0.05 米, 能承受的正压力达 2 牛顿。如果有一个 0.1 千克钢球自杯的边缘由静止释放后沿杯的内侧滑下, 问球将在杯上的哪一点打破杯子? 忽略球的半径, 忽略摩擦。

5-25 质量为 $m$ 的物体系在长为 $l$ 的无质量刚性杆的一端，杆的另一端 $O$ 与无摩擦的水平销轴相连，如图5-习25所示。杆在与竖直方向成偏角 $\alpha_0 (< \pi / 2)$ 的位置由静止释放。问在多大角 $\alpha$ 时杆内的力由压缩转向拉伸？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a2db43e39e0c28c3abf1203885b22fa154362b5f7ee79cbf5ff4de6879a80140.jpg)



图5-习22


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2b942420c301e6f66a70a8ca6bfcbf896c029a7808c77055ef59d2395d22c1e3.jpg)



图5-习25


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f075bdcf87b4ce93f70c9ac6a972aadd106e388c83874e74729b255f5044b676.jpg)


5-26 滑块 P 质量为 M，在半径为 R 的光滑圆周上无摩擦地滑动，此圆周在铅直平面内。滑块 P 上系有一轻质弹性绳 POA，绳穿过光滑固定环 O，并固结在 A 点，如图 5-习 26 所示。已知绳无张力时的长度为 $\overline{OA}$ ，绳单位长伸长需力 K。开始时滑块 P 在圆最高点 B 处，受扰动沿圆下滑。试求滑块下滑速度 v、圆环支承力 N 的大小。用滑块的位置 $\theta$ 角表示。


图5-习26


5-27 如图 5-习 27 所示, 质量为 $m(\mathrm{kg})$ 的小滑块用弹簧连接到 P 点, 弹簧松弛时的长度可忽略, 弹簧的弹性系数为 $k(\mathrm{N}/\mathrm{m})$ 。P 点的位置可以在直径 AB 上调节, 但一次调好后固定。滑块能够在半径为 R, 位于竖直平面内的圆环外表面上无摩擦地自由运动。令 $\overline{OP} = d$ , 如果

滑块从圆环顶 A 点从静止状态开始下滑,而且当它通过最低点 B 时,即将与圆环脱离接触,求 d。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1a2707993ea836065bd96d1cdaeff82b9e26e85163ab1d99eb020ae2b789ed7e.jpg)



图5-习27


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/aa9c8c634277cea0117e74b7a5c8815758da12405fffd46a5b560fabee2157d9.jpg)



图5-习28


5-28 如图 5-习 28 所示, 设车由 A 点释放(无初速)沿路径 AEDBCE 运动, DBC 段为圆的缺口, $\angle BOC = \angle BOD = \alpha$ 。设圆半径为 a, 不计摩擦。问:

1) 高度 $h$ 应为多少才能使小车越过缺口循上述路径运动？

2) 如欲使 $h$ 值最小, $\alpha$ 角应为多大?

5-29 将一摆长为 $l$ 的单摆拉至水平位置, 放手让其自由摆下, 当摆到竖直位置时, 在悬点 $O$ 的正下方距 $O$ 点距离为 $d$ 的 $D$ 点处有一细钉挡着摆线。当 $d$ 为多少时, 摆球将正好击中钉子?

5-30 如图 5-习 30 所示, 质量为 m 的物体从光滑轨道的顶端 A 点由静止开始沿斜道滑下, 在半径为 R 的竖直圆环部分的最低点 B 与另一质量为 M 的静止物体发生弹性碰撞, 碰后 M 沿圆环上升, 并在高度为 $h_{0}$ 处脱离圆环, 而 m 则沿斜道上升后又滑下, 并在 M 脱离点脱离圆环。试求:

1) $m$ 与 $M$ 之比；

2) A 点的高度 h。

5-31 如图 5-习 31 所示, 一质量为 $m = 0.10$ 千克的小球, 系在绳一端, 放在倾角为 $\alpha = 30^{\circ}$ 的光滑斜面上, 绳的另一端固定在斜面上的 $O$ 点, 绳长 $l = 0.2$ 米。当小球在最低点 $A$ 处, 若在垂直于绳的方向给小球初速度 $\pmb{v}_{0}(\pmb{v}_{0}$ 与斜面的水平底边 $MN$ 平行), 使小球刚好可以完成圆周运动。

1) 问 $v_{0}$ 至少等于多大？

2）在最高点 B 处，小球的速度和加速度多大？

3) 求出小球在任一位置 C 时绳子的张力 $T_{C}$ (位置 $\theta$ );

4）如将一根同样长度轻质细棒替代绳子，其它条件都仍如上述，问 $v_{0}$ 至少等于多大才可能使小球刚好完成圆周运动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/289c71904680503d1101aa5a51a4ec21eab07a777d9e1d0c316c8b9440479ba6.jpg)



图5-习30


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/7fdfaac03d6b9901738d6523a7504c2b78fd5d64050eeed5981edb3f07810254.jpg)



图5-习31


5-32 一质量为 M 的车上装有一根杆，用一细绳将质量为 $\mu$ 的球挂在杆顶上 P 点，车和球的初速度为 V，这辆车撞到另一辆质量为 m 的静止车上并且和它粘在一起，如图 5-习 32 所示。若细绳的长度为 l, l < 杆长，未撞时，小球竖直悬挂无摆动。试求能使球绕 P 点转圆圈的车 M 的最小初速度 V。忽略摩擦并假定 M、 $m \gg \mu$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/74cc4f7b676c3f6dda1cf4812fee7e61edff75a9ffe17626d50019f63826fd83.jpg)



图5-习32


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/617b5f2088b9d2d37c2ad9f498d78fd916cfd6be4c324d7c365895018ac74cfb.jpg)



图5-习33


5-33 水平地面上有一质量很大的车厢以 $v_{0}$ 匀速向右行驶，车厢内的单摆开始时相对车厢静止，摆线与竖直线夹角为 $\theta_{0}$ ，其方向如图 5-习 33 所示。设摆线长为 l，摆球质量为 m，试求：

1) 摆球从初始位置第 1 次到达最低位置的过程中, 绳张力对摆球所做的功 $W_{1}$ ;

2）摆球从初始位置第2次到达最低位置的过程中，绳张力对摆球所做的功 $W_{2}$ 。

5-34 质量为 M、开始时静止放在光滑水平面上的滑块内有长度均为 l 且相连通的光滑直轨道，其中两条斜轨道与水平轨道间的夹角均为 $\alpha = 60^{\circ}$ ，如图 5-习 34 所示，设在左侧斜轨道上端点有一质量为 m 的光滑小球，于 t = 0 时刻自静止开始沿轨道自由下滑。试求：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3655244d5a86313ab40cd9204ec8f39f9dfcda5a1c57ca4fe93f6c7bfb8f70a3.jpg)



图5-习34


1）小球下滑到该轨道下端点的时刻 $t_{1}$ ;

2）小球在水平轨道运动时相对滑块的速度 $v'$ ;

3) 小球从直轨道进入右侧轨道, 到了最高点再下滑, 最后重新返回到原左侧出发点的时刻 $t_{2}$ 。

设斜、直轨道之间的“拐弯”处有小圆弧，小球经过小圆弧的时间可忽略。

5-35 一块长为 l，质量为 M 的木板静置于光滑的水平桌面上，在板的左端有一质量为

m 的小物体(大小可略)以 $v_{0}$ 的初速相对板向右滑动, 当它滑至板右端时相对板静止。试求:

1）物体与板间的摩擦系数；

2）在此过程中板的位移。

5-36 如图 5-习 36 所示, 质量为 M、宽度为 l 的木块静置于光滑水平台面上, 质量为 m 的子弹以速度 $v_{0}$ 水平地射入木块, 以速度 v 自木块穿出, 求从子弹进入木块到离开木块的整个过程中木块行进的距离 L。设子弹在木块中受到的摩擦阻力为常力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/456a68790e905db2a976e80cb424590db172355a6e8c1507f6df7f240417684c.jpg)


5-37 如图 5-习 37 所示, 三块完全相同的木块, 长均为 $l$ , 第 1、2 两块木块静止叠放在光滑水平桌面上, 第 3 块木块以速度 $v_{0}$ 在光滑水平桌面上运动, 并与木块 2 作完全非弹性碰撞。若碰后木块 1 恰好移到木块 3 的正上方, 首尾对齐, 问第 3 块木块碰前的速度 $v_{0}$ 应有多大? 设木块之间的滑动摩擦系数为 $\mu$ 。

5-38 长为 $2a$ 的轻绳两端各系有一质量为 $m$ 的小球，中点系有质量为 $M$ 的小球，三球排成一直线静置于光滑水平台面，绳恰被拉直。对小球 $M$ 施以冲力，使其获得与绳垂直的初速度 $V_{0}$ ，求

1) 当两小球 m 相碰前瞬时, 各球的速率;

2）当两小球 m 相碰前瞬时，绳中张力；

3) 若从 $M$ 起动到两球 $m$ 相碰历时 $T$ , 而在此期间 $M$ 行进的距离为 $x$ , 试证明:

$$
(M + 2 m) x = M V _ {0} T + 2 m a
$$

5-39 1932 年, 查德维克用碰撞法测量了中子的质量。由于中子不带电, 它的速度和质量都不易测定。查德维克通过中子分别与氢核与氮核的碰撞, 在电离室内测量碰后氢核和氮核的最大速度 $v_{\mathrm{H}}$ 和 $v_{\mathrm{N}}$ , 求得中子的质量 $m$ 。他测得的 $v_{\mathrm{H}} = 3.3 \times 10^{9}$ 厘米/秒, $v_{\mathrm{N}} = 0.47 \times 10^{9}$ 厘米/秒, 已知氢核的质量 $m_{\mathrm{H}} = 1$ 原子质量单位, 氮核质量 $m_{\mathrm{N}} = 14$ 原子质量单位, 试计算中子质量。

5-40 小球 A、B 在光滑水平面上沿同一直线相向运动，A 球质量大于 B 球质量 $(m_{A} = \gamma m_{B}, \gamma > 1)$ 。设碰前两球动能相等，碰后 A 静止，B 速度不为零。试求：A、B 两球质量之比 $\gamma$ 的取值范围。

5-41 有三个完全弹性的小球, 质量分别为 $m_{1}, m_{2}$ 和 $m_{3}$ , 依次静止在一直线上, 今于第一球上加 $v_{1}$ 的速度, 沿此直线指向 $m_{2}$ 运动。设 $m_{1}, m_{3}$ 和 $v_{1}$ 为已知, 求第二球的质量 $m_{2}$ 应为何值, 才能使第三球于碰后所得的速度最大?

5-42 有五个质量相同、大小不计的小物块 1、2、3、4、5 等距离地依次放在倾角 $\theta = 30^{\circ}$ 的斜面上（如图 5-习 42 所示）。斜面在木块 2 以上的部分光滑，以下部分粗糙，5 个木块与斜面粗糙部分之间的静摩擦系数和滑动摩擦系数都是 $\mu$ 。开始时用手扶着木块 1，其余各木块都静止在斜面上。现在放手使木块 1 自由下滑并与木块 2 发生碰撞，接着陆续发生其它碰撞。假设各木块间的碰撞都是完全非弹性的。求： $\mu$ 取何值时能撞到木块 4 而不能撞到木块 5。

5-43 如图 5-习 43 所示, 弹簧的一端固定在一墙上, 另一端连在一质量为 M 的小车上。

小车置于光滑水平面上。当弹簧未发生形变时小车位于 O 处。今使小车从 O 点左边距离 O 为 $l_{0}$ 处开始释放，小车每经过 O 一次时，从 O 上方滴入一质量为 m 的水滴。求滴到车中 n 滴水后小车运动距 O 点的最远距离。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/bfc2a56291a6f426dc2158b283ea45c939fd480682db8a42249690b01f7d0cb4.jpg)



图5-习42


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ffa31adf910da2a6f3233a26bcc0f215cb0efa200c3cc486bdffcf969b9ef7ae.jpg)



图5-习43


5-44 如图 5-习 44 所示, 质量 M=0.4kg 的靶盒位于光滑水平的导轨上, 连接靶盒的弹簧的一端与墙壁固定, 弹簧的倔强系数 k=200N/m, 当弹簧处于自然长度时, 靶盒位于 O 点。P 是一固定的发射器, 它可根据需要瞄准靶盒, 每次发射出一颗水平速度 $v_{0}=50m/s$ 、质量 m=0.10kg 的球形子弹。当子弹打入靶盒后, 便留在盒内 (假定子弹与盒发生完全非弹性碰撞)。开始时靶盒静止。今约定, 每当靶盒停在或到达 O 点时, 都有一颗子弹进入靶盒内。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d8695559ce71760354211b36963e012b508c48d2d35806b6ee3866333299b3d7.jpg)



图5-习44


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/172cd236d19c94708af670ac04764c6c9b8838a45aede478017b041282204199.jpg)



图5-习45


1) 若相继有 6 颗子弹进入了靶盒, 问每一颗子弹进入靶盒后, 靶盒离开 O 点的最大距离各为多少? 它从离开 O 点到回到 O 点经历的时间各为多少?

2) 若 P 点到 O 点的距离为 S = 0.25m，问至少应发射几颗子弹后停止射击，方能使靶盒来回运动而又不会碰到发射器。

5-45 如图 5-习 45 所示, 在水平桌面上放有长木板 C, C 上右端是固定挡板 P, 在 C 上左端和中点处各放有小物块 A 和 B, A、B 的尺寸以及 P 的厚度皆可忽略不计, A、B 之间和 B、P 之间的距离皆为 L。设木板 C 与桌面之间无摩擦, A、C 之间和 B、C 之间的静摩擦系数及滑动摩擦系数均为 $\mu$ ; A、B、C (连同挡板 P) 的质量相同。开始时, B 和 C 静止, A 以某一初速度向右运动。试问下列情况是否能发生? 要求定量求出能发生这些情况时物块 A 的初速度 $v_{0}$ 应满足的条件, 或定量说明不能发生的理由。

1) 物块 $A$ 与 $B$ 发生碰撞；

2) 物块 A 与 B 发生碰撞(设为弹性碰撞)后, 物块 B 与挡板 P 发生碰撞;

3) 物块 B 与挡板 P 发生碰撞(设为弹性碰撞)后, 物块 B 与 A 在木板 C 上再发生碰撞;

4) 物块 A 从木板 C 上掉下来；

5) 物块 B 从木板 C 上掉下来。

5-46 一气体分子具有 300 米/秒的速率与另一个静止的相同质量的气体分子发生弹性碰撞, 碰后, 第一个分子沿着和最初运动路径成 $60^{\circ}$ 的方向运动, 试分别求出两个分子碰撞后的速率以及靶分子的反冲方向(用与入射分子入射方向的夹角表示)。

5-47 质量为 $m_{1}$ 、速度为 $v_{0}$ 的小球与质量为 $m_{2}$ 的静止小球作弹性无摩擦的斜碰，碰后 $m_{1}$ 与 $m_{2}$ 的运动方向与 $v_{0}$ 所成的角各为 $\theta_{1}$ 和 $\theta_{2}$ ，试证碰后 $m_{1}$ 和 $m_{2}$ 的速度大小 $v_{1}$ 和 $v_{2}$ 可表示为

$$
v _ {1} = \frac {v _ {0}}{m _ {1} + m _ {2}} \sqrt {m _ {1} ^ {2} + m _ {2} ^ {2} - 2 m _ {1} m _ {2} \cos 2 \theta_ {2}}, v _ {2} = \frac {2 m _ {1} v _ {0} \cos \theta_ {2}}{m _ {1} + m _ {2}}
$$

5-48 1）质量不为零的 $\omega$ 介子静止时衰变为三个质量相同的 $\pi$ 介子，即 $\omega \longrightarrow 3\pi$ 。讨论每次衰变产生的三个 $\pi$ 介子的动能 $T_{1}, T_{2}, T_{3}$ 可能取的全部值。

通常表示每一组动能值 $(T_{1}, T_{2}, T_{3})$ 的方法如下: 作一个等边三角形 $A_{1}A_{2}A_{3}$ , 取其高 $Q$ 为三个 $\pi$ 介子的动能之和 $Q = T_{1} + T_{2} + T_{2}$ 。在三角形内取一点 $P$ , 令 $P$ 点到顶点 $A_{i}$ 的对边的距离为 $T_{i} (i = 1,2,3)$ , 每一点对应一组动能值, 可以用 $P$ 点可能存在的区域来表示。这个区域称为运动学允许区。试在 $\Delta A_{1}A_{2}A_{3}$ 中找 $\omega \longrightarrow 3\pi$ 的运动学允许区 (设衰变后 $\pi$ 介子的速度比光速小得多)。

2) 正电子素是由一个电子与一个正电子组成的束缚态粒子, 记为 $P_{s}$ 。它在静止时可以衰变为 3 个光子, 即 $P_{s} \longrightarrow 3\gamma$ 。试在 $\Delta A_{1}A_{2}A_{3}$ 中找出三个光子的运动学允许区。

5-49 三个半径同为 R、质量相同的匀质光滑小球放在光滑水平桌面上，相互接触。用手扶住三个小球，保持相互接触，将一个同样的光滑小球置于三个小球中间正上方。然后同时释放，求上面的小球碰到桌面时的速度为多大？

5-50 设地球是一个半径为 R、质量为 M、静止的匀质球体。现在要把地球彻底拆散，求外力需做多少功？

5-51 一个理想的弹性水平圆台绕通过其中心 O 的竖直轴以恒定角速度转动，一小物块自圆台上方某处自由下落，落在圆台上的 A 点，弹起后再次下落，落点正好在圆台上 B 点。已知：O、A、B 在同一半径上，且 OA = AB = R，物块与圆台间摩擦系数为 $\mu$ 。设物块可以视为质点，不计空气阻力。求圆台角速度的最小值。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a4cbfabbd356dde5970d7c9d99e3619c309932800dc1c0919986bbe483f1c171.jpg)



图5-习51


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b66bdaf2f30970196091788c07d6fe1e86fc838128ee93ec26a536a46bad0a66.jpg)



图5-习52


5-52 质量分别为 $M = 3.6\mathrm{kg}$ 和 $m = 1.8\mathrm{kg}$ 的两物块 $A, B$ ，连接在原长 $l_0 = 0.300\mathrm{m}$ 、劲度系数 $k = 24.0\mathrm{N / m}$ 的弹性绳的两端，并放置在水平桌面上，如图5-习52所示。已知两物与桌面间的摩擦系数均为 $\mu = 0.300$ 。现将两物拉开至相距 $l = 1.200\mathrm{m}$ ，由静止释放。试求：

1）两物相碰时的速度 $V_{A}$ 和 $V_{B}$ ;

2）从释放到相碰所经历的时间。

5-53 一个大而重的水平圆台，绕过圆台中心的竖直轴作匀角速度转动，角速度为 $\omega$ 。在离转轴距离为 R、离板上方高 h 处有一小球(视为质点)，静止释放，自由下落。设小球与平板间发生的碰撞使小球在竖直方向速度大小不变、方向改变 $180^{\circ}$ ，而在水平方向产生滑动摩擦，摩擦系数为 $\mu$ 。

1）试求小球第2次与圆台碰撞点离转轴的距离 $R_{2}$ 。

2) 如果 $R < \frac{\mu g}{\omega^2}$ , 且 $R_2$ 满足 1) 小题中结论, 求小球第 3 次与圆台碰撞点离转轴的距离 $R_3$ 。

## 第6章 角动量

## 6.1 二维平面内转动

## 6.1.1 力矩

我们这里讨论物体的转动运动,物体上每个质点的运动仍然遵守牛顿定律。一般物体的运动不仅有转动,还会有移动和变形。为了简化讨论,考察一个质点在某一平面上绕一固定点的转动。例如刚体定轴转动时,刚体上任一点在垂直于转轴平面内作圆周运动。此质点的位置可以由离固定点的距离 r 以及在轴外此质点角位置 $\theta$ 确定。

设考察的质点(如刚体上一点)绕定轴(z 轴)转动,某一时刻的角速度为 $\omega$ ,所处位置在

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/acb68b860e404cf444739be362abf9454ef80085285f85c0a68efa573b903e2c.jpg)


$P(x,y)$ ，如图6-1所示。经过无限小时间间隔 $\Delta t$ 后，质点转过角 $\Delta\theta$ ，达Q点，则坐标x和y的变化为


图6-1


$$
\begin{array}{l} \Delta x = - \overline {{P Q}} \sin \theta = - r \Delta \theta \sin \theta = - y \Delta \theta \\ \Delta y = \overline {{P Q}} \cos \theta = r \Delta \theta \cos \theta = x \Delta \theta \end{array}
$$

则 $P$ 点的速度分量分别为

$$
v _ {x} = - y \omega , \quad v _ {y} = x \omega\tag{6.1}
$$

$$
v = \sqrt {v _ {x} ^ {2} + v _ {y} ^ {2}} = \omega \sqrt {x ^ {2} + y ^ {2}} = \omega r\tag{6.2}
$$

这个结论是显然的。

在讨论转动动力学时,我们要引进像质点直线运动动力学

中与力相应的新概念,称为力矩。在直线运动中,力作用下物体通过一定位移表示力做了多少功,对应于在力矩作用下质点绕轴转了一定角位移也应表示力矩做了一定量的功。为了使直线运动和转动运动的各个量之间保持对应关系,使功的计算完全相同,我们这样定义力矩:力乘位移和力矩乘角位移都等于功。

设图 6-1 中质点 $P(x,y)$ 受作用力 $F=(F_{x},F_{y},F_{z})$ ，在以角速度 $\omega$ 转过 $\Delta\theta$ 的运动中所做功为

$$
\Delta A = F _ {x} \Delta x + F _ {y} \Delta y = (x F _ {y} - y F _ {x}) \Delta \theta\tag{6.3}
$$

这个表达式右边括号中力和位置坐标的组合就是这种二维平面内转动下的力矩，记为

$$
\tau_ {z} = x F _ {y} - y F _ {x}\tag{6.4}
$$

显然,如果有几个力同时作用时,总功应等于各个不同的作用力产生的力矩之和与 $\Delta\theta$ 的乘积。在单质点的特例中,各力合力的力矩等于各力力矩之和。式(6.4)也表示两个转动效果相反的合力的力矩之和。

上面以功的概念引入了力矩。下面以单个力为例，在二维平面内转动下写出力矩的另两种常用的表达形式：

(1) 作用在 $P$ 点的力 $\mathbf{F}$ (与轴平行的力分量对绕此轴转动无贡献) 在质点转过小角度 $\Delta \theta$ 

时，做功等于力在位移方向的分量 $F_{\mathrm{t}}$ （力的切向分量）与位移的乘积，即

$$
\Delta A = F _ {\mathrm{t}} \circ r \Delta \theta
$$

所以力矩写为

$$
\tau_ {z} = F _ {t} \circ r\tag{6.5}
$$

即力矩大小分别与径向距离和力的切向分量成正比。

(2) 由于力的切向分量可以写为(图 6-1 所示)

$$
F _ {\mathrm{t}} = F \sin \alpha
$$

所以力矩可以改写为

$$
\tau_ {z} = F r \sin \alpha = F \cdot \overline {{{O S}}}\tag{6.6}
$$

其中 $\overline{OS}$ 为转轴至力的延长线的距离，称为力臂。即，力矩等于力乘力臂。

## 6.1.2 质点角动量和转动定律

下面讨论质点在二维平面内转动情况下力矩的另一个性质:作用在质点上的力矩 $\tau_{z}$ 等于此质点角动量 $l_{z}$ 的时间变化率。正如作用在质点上的外力等于此质点动量 p 的时间变化率一样。显然力矩是在定轴转动下导得的,但力矩的表达式的正确性已不限于此。

考察一个质量为 m 的质点。由于讨论二维平面内转动，假设此质点在 xOy 平面内运动，同时在此平面内受力 F 作用，过 O 点的轴垂直此平面（这个质点可以不绕 O 点作圆周运动）。由方程(6.4)给出力矩表达式，同时此质点满足牛顿方程，所以

$$
\tau_ {z} = x F _ {y} - y F _ {x} = x m \frac {\Delta v _ {y}}{\Delta t} - y m \frac {\Delta v _ {x}}{\Delta t}
$$

利用数学表达式

$$
\frac {\Delta (x v _ {y})}{\Delta t} = \frac {\Delta x}{\Delta t} v _ {y} + x \frac {\Delta v _ {y}}{\Delta t} = v _ {x} v _ {y} + x \frac {\Delta v _ {y}}{\Delta t}
$$

$$
\frac {\Delta (y v _ {x})}{\Delta t} = \frac {\Delta y}{\Delta t} v _ {x} + y \frac {\Delta v _ {x}}{\Delta t} = v _ {x} v _ {y} + y \frac {\Delta v _ {x}}{\Delta t}
$$

可得

$$
\frac {\Delta (x m v _ {y} - y m v _ {x})}{\Delta t} = x m \frac {\Delta v _ {y}}{\Delta t} - y m \frac {\Delta v _ {x}}{\Delta t}
$$

所以

$$
\tau_ {z} = \frac {\Delta (x p _ {y} - y p _ {x})}{\Delta t}
$$

令 $l_{z} = xp_{y} - yp_{x}$ ，并称 $l_{z}$ 为质点在二维平面内运动时相对转轴 $O$ 的角动量，简称角动量。上述方程改写为

$$
\tau_ {z} = \frac {\Delta l _ {z}}{\Delta t}\tag{6.7}
$$

此式中 $\Delta t \to 0$ ，这里已省去极限符号。方程(6.7)称为质点在二维平面内运动的转动定律。由于转动方程(6.7)的推导中用到了牛顿定律，所以转动定律只适用于惯性系。

与力矩的两种常用形式(6.5)、(6.6)类似，角动量也有两种常用形式：

$$
l _ {z} = r p _ {\mathrm{t}} = r \cdot m v _ {\theta}\tag{6.8}
$$

$$
l _ {z} = p \circ \text { 动量臂 }\tag{6.9}
$$

式(6.8)中 $v_{\theta}$ 为横向速度值。角动量又称动量矩。

如果质点在运动中,对于某确定轴的力矩始终为零,那么相对于此轴的角动量守恒。作为一个应用,我们考察行星绕太阳运动,行星受太阳引力,指向太阳,若在太阳处取轴,力矩为零,行星运动角动量 $l_{z}$ 守恒。此角动量等于行星运动中任一位置处的角动量,有

$$
l _ {z} = r p _ {t} = r \cdot m v _ {0} = m r ^ {2} \omega
$$

行星角动量守恒同时表示行星矢径在单位时间内扫过的面积 $\left(\frac{r^{2}\omega}{2}\right)$ 为常量,这就是开普勒第二定律的结论。

显然，行星在运动中动量并不守恒，因为动量守恒要求没有外力作用（或合外力恒为零）。而角动量守恒要求外力矩为零。此例中就是有外力而无外力矩的情况。

## 6.2 三维空间中转动

## 6.2.1 力矩矢量和质点角动量定理

质点在二维平面内转动的讨论中，确定力矩 $\tau_{z}$ 时，质点受的力不一定在 xOy 平面内，可以为三维空间中的力；在确定角动量 $l_{z}$ 时，质点的速度也不一定在 xOy 平面内，可以为三维空间中的速度。因此，对于三维空间中的转动，在二维平面中转动导得的结论仍然是正确的。即 $\tau_{z}=xF_{y}-yF_{x}$ 仍是力矩，它是相对 z 轴的力矩，等于相对 z 轴角动量的时间变化率。由此，对于其它两根轴通过其它两个二维平面内的转动的同样讨论，得到同样的结论。因此，在三维空间转动情况下，可以得到三个转动方程：

$$
\tau_ {x} = \frac {\mathrm{d} l _ {x}}{\mathrm{d} t}, \quad \tau_ {y} = \frac {\mathrm{d} l _ {y}}{\mathrm{d} t}, \quad \tau_ {z} = \frac {\mathrm{d} l _ {z}}{\mathrm{d} t}\tag{6.10}
$$

其中

$$
\tau_ {x} = y F _ {z} - z F _ {y}, \quad \tau_ {y} = z F _ {x} - x F _ {z}, \quad \tau_ {z} = x F _ {y} - y F _ {x}\tag{6.11}
$$

$$
l _ {x} = y P _ {z} - z P _ {y}, \quad l _ {y} = z P _ {x} - x P _ {z}, \quad l _ {z} = x P _ {y} - y P _ {x}\tag{6.12}
$$

把转动定律方程(6.10)的分量形式统一成矢量形式,则

$$
\tau = \frac {\mathrm{d} l}{\mathrm{d} t}\tag{6.13}
$$

力矩是矢量的证明，此处从略。方程(6.13)就是单质点转动定律。它与质点牛顿定律

$$
\boldsymbol {F} = \frac {\mathrm{d} \boldsymbol {p}}{\mathrm{d} t}
$$

相对应。角动量与动量相对应，力矩与力相对应。

## 6.2.2 冲量矩和角动量守恒

质点转动定律方程(6.13)是描述质量受到的力矩与角动量时间变化率的瞬时关系,改写成

$$
\tau \mathrm{d} t = \mathrm{d} l\tag{6.14}
$$

此式表示，合力矩与极短作用时间间隔 $\mathrm{dt}$ 的乘积等于系统在该时间间隔内角动量的增量。若在一段有限时间间隔内 $(t_0\rightarrow t)$ ，可得

$$
\sum_ {t = t _ {0}} ^ {t} \tau \mathrm{d} t = l (t) - l \left(t _ {0}\right) = l - l _ {0}\tag{6.15}
$$

左式称为作用在质点上的冲量矩。式(6.15)表示在一确定时间间隔内作用在质点的冲量矩等于同一时间间隔内质点角动量的增量。此式称为角动量定理。

应该强调：

（1）角动量定理是一个矢量方程，可以写成三个分量方程。由于运动的独立性原理，各分量方程可以独立成立。在绕 $z$ 轴转动下的角动量定理为

$$
\sum_ {t = t _ {0}} ^ {t} \tau_ {z} \mathrm{d} t = l _ {z} - l _ {z 0}\tag{6.16}
$$

(2) 角动量定理是力矩的时间积累效应的规律。

（3）当作用在质点上的合外力力矩(或冲量矩)始终为零时,质点角动量守恒。角动量守恒方程也有三个分量方程,某一个冲量矩分量始终为零,则对应的角动量分量守恒。

（4）通常把转动定律方程(6.13)称作角动量定理的瞬时关系式(微分形式)，把角动量定理式(6.15)称作角动量定理的积分形式。

【练习 6-1】考虑一质量为 m 的质点以不变速度 v 作匀速直线运动。点 O 与运动直线距离为 x，如图 6-练 1 所示。求质点 m 相对于 O 点的角动量。

分析与解 选择 O 点与运动直线构成的平面, 质点在此平面内运动, 所以质点相对于 O 点的角动量只有垂直于此平面的分量。

再利用式(6.9)，写出质点运动角动量

$$
l = p \circ \text { 动量臂 } = m v \circ x
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/97947460910fbe15e6c633dc3363a8c461221da171bf78775e66e0f548da4c1a.jpg)


说明 1) 角动量的大小和方向与所选点 O 的位置有关。若 O 点与运动直线组成的平面不变，x 取不同值，角动量数值将不同（角动量方向不变）；若 O 点与运动直线的距离不变，但处在过运动直线的不同平面内，则角动量的方向改变（角动量大小未变）。

图6-练1

2）质点在运动中所受合外力为零，作匀速直线运动，合外力矩必为零。在 O 点选定条件下，角动量是一个守恒量。

【练习6-2】一个圆锥摆，长为 $L$ 的绳的一端悬挂在 $B$ 点，另一端系一质量为 $M$ 的摆球（作为质点），摆球以匀角速度 $\omega$ 作稳定的水平圆周运动。设圆周运动半径为 $r$ ，圆心为 $A$ 点。如图6-练2(a)所示。试求：

1）相对于 A 点和 B 点的角动量；

2）相对于 A 点和 B 点的力矩。

分析与解 1) 因小球绕 $A$ 点作速度大小 $v = r\omega$ 不变的匀速圆周运动，并注意到 $A$ 点与质点运动速度始终处于同一平面内，因此，角动量方向始终只有垂直于圆平面的分量，即方向保持不变。以逆时针转动方向为正向，并用右手法则确定由 $A$ 指向 $B$ 为正方。角动量大小依式(6.9)为

$$
l _ {A} = M v r = M r ^ {2} \omega
$$

小球在运动中 $l_{A}$ 大小也保持不变，则小球的运动相对于 $A$ 点角动量守恒。

相对于 B 点, 由于 B 点与小球的速度组成的平面不断变化, 所以相对于 B 点的角动量方向也不断变化。如图 6-练 2(b) 所示, 设绳在 $L_{1}$ 位置, 小球速度指向纸面内, 相对于 B 点的转动效应按右手法则角动量所指方向为 $l_{B1}$ 。同理绳在 $L_{2}$ 位置, 小球速度指向纸面外, 相对于 B 点的转动效应按右手法则角动量所指方向为 $l_{B2}$ 。小球作一个圆周运动, 角动量正好画出一个锥面, 如图 6-练 2(c) 所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/80657d979ff7f7f22186f9fa1f81822a41f59d2038c7a8b6664d59edca573e79.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6252adeaf0e388beb05ba0765dd209232f2aaa0ee277b0ae3f50dae81213a52b.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/78a055d25603924e2336ac2f203542fdd4d5277a903b1193ca3070e958246a89.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/e61b690f1d3dcdf59663a34def0ef84eed8cb502168df49b61874d9becf33f94.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/676c2fbbb5d86ebf865b6568eda0df0d8b7e56d50d866d0d6ee161a5f14f2b39.jpg)



(e)



图6-练2


小球运动相对于 B 点的角动量大小为

$$
l _ {B} = p \cdot \text { 动量臂 } = M v L = M L r \omega
$$

2) 小球在运动中受到的力有重力 $Mg$ 和绳中张力 $T$ , 由于小球在水平面内作圆运动, 所以竖直方向合力为零, 即

$$
T \cos \theta = M g
$$

且合力指向圆心 $A$ 。因此，相对于 $A$ 点的力矩为零，如图6-练2(d)所示。这与小球运动相对于 $A$ 角动量守恒相符。

相对于 B 点,由于小球受到的合力 F 指向 A 点,且

$$
F = T \sin \theta = M g \tan \theta
$$

力 $F$ 相对于 $B$ 点的力矩大小为

$$
\tau = F \cdot \text { 力臂 } = M g \tan \theta \cdot L \cos \theta = M g L \sin \theta
$$

其方向必垂直于 F 与 B 点组成的平面(因为只有垂直于此平面的力矩分量), 如图 6-练 2(e) 所示。

【练习6-3】如图6-练3(a)所示，一个质量为 $m$ 的小球，在内壁光滑的旋转抛物面内侧表面作半径为 $2a$ 的水平圆周运动。旋转抛物面方程为

$$
x ^ {2} + y ^ {2} = 4 a z
$$

z 轴竖直向上。突然小球在沿着子午线方向受到一个冲击，得到沿子午线方向的速度分量 $v = \sqrt{ga}$ 。试证明，小球以后在旋转抛物面内侧的运动正好将被限制在两个水平面之间，并求出两水平面的 z 坐标。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/626038537f4f63f5e2b324b514950afa173a8e957dd4ed4ae6e781a15e6e4fe2.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/99384f86d81ef4758f498615fdc163cf27bf2c826b5aa6952639eb3678071368.jpg)



(b)



图6-练3


分析与解（i）小球在未受冲击前在旋转抛物内侧表面上作半径为 $2a$ 的圆周运动，利用旋转抛物面方程，这个圆平面的 $z$ 坐标为

$$
z = a
$$

设作圆周运动时，小球的速度为 $u$ 。再令 $x^{2} + y^{2} = \rho^{2}$ ，改写旋转抛物面方程为

$$
\rho^ {2} = 4 a z\tag{①}
$$

小球达任一位置时,通过小球与 z 轴平面如图 6-练 3(b) 所示,写出其动力学方程,求解 u:

$$
N \cos \varphi = m g\tag{②}
$$

$$
N \sin \varphi = m \frac {u ^ {2}}{2 a}\tag{③}
$$

联立方程②、③，得

$$
\tan \varphi \Big | _ {\rho = 2 a} = \frac {u ^ {2}}{2 g a}\tag{④}
$$

利用改写后的曲面方程①,得

$$
2 \rho \mathrm{d} \rho = 4 a \mathrm{d} z
$$

$$
\tan \varphi \Big | _ {\rho = 2 a} = \frac {\mathrm{d} z}{\mathrm{d} \rho} \Big | _ {\rho = 2 a} = \frac {2 \rho}{4 a} \Big | _ {\rho = 2 a} = 1.\tag{⑤}
$$

代入方程④,解得

$$
u = \sqrt {2 g a}\tag{⑥}
$$

（ii）本题系统是小球在曲面上的运动，自由度为2，应由两个动力学分量方程求解。如果系统存在守恒方程，便可代替动力学方程，守恒方程比动力学方程更容易求解(少计算一次积分)，所以通常有“首先守恒”的原则。

本系统小球运动中受力有:重力 mg、曲面光滑内壁法向支承力 N 以及沿子午线方向的冲击力。

由于这三个力对于 $z$ 轴，或力矩为零，或冲量矩为零，所以小球在受冲击前后其角动量的 $z$ 分量 $l_{z}$ 守恒。 $l_{z}$ 的大小可以用受冲击前的量写出，有

$$
l _ {z} = m \cdot 2 a \cdot u = 2 m a \sqrt {2 g a}\tag{⑦}
$$

又因为重力 mg 是保守力, 支承力 N 在小球运动中不做功, 所以小球在受冲击之后机械能守恒。机械能 E 的大小可以用小球受冲击后瞬间的量写出, 有

$$
E = \frac {1}{2} m (u ^ {2} + v ^ {2}) + m g a = \frac {5}{2} m g a\tag{⑧}
$$

设小球在以后运动中任一时刻的状态为:所在位置高度为 z, 速度为 $(\rho\dot{\theta}, w)$ , 其中 w 为沿子午线方向分速度。分别写出角动量 z 分量守恒方程和机械能守恒方程

$$
l _ {z} = 2 m a \sqrt {2 g a} = m \rho^ {2} \dot {\theta}\tag{⑨}
$$

$$
E = \frac {5}{2} m g a = \frac {1}{2} m (\rho^ {2} \dot {\theta} ^ {2} + w ^ {2}) + m g z ⑩
$$

联立方程⑨、⑩，利用

$$
\rho^ {2} \dot {\theta} ^ {2} = \frac {\rho^ {4} \dot {\theta} ^ {2}}{\rho^ {2}} = \frac {(2 a \sqrt {2 g a}) ^ {2}}{4 a z} = \frac {2 g a ^ {2}}{z}
$$

代入方程⑩,得

$$
\frac {5}{2} m g a = \frac {1}{2} m \left(\frac {2 g a ^ {2}}{z} + w ^ {2}\right) + m g z
$$

我们要求的是, 小球正好被限制在的两个平面的 $z$ 坐标, 即小球既能达到这两平面, 又不能超越这两平面。小球在这两个平面上必有条件 $w = 0$ 。代入此条件, 易得所求的两平面的 $z$ 值满足的方程为

$$
\frac {5}{2} m g a = \frac {1}{2} m \cdot \frac {2 g a ^ {2}}{z} + m g z
$$

化简为

$$
z ^ {2} - \frac {5}{2} a z + a ^ {2} = 0
$$

从中解得

$$
z _ {1} = 2 a, \quad z _ {2} = \frac {1}{2} a\tag{⑪}
$$

所以小球以后在旋转抛物面内侧表面运动时, 将被限制在两水平面之间, 这两平面的 $z$ 坐标由式⑪给出。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b30efadb0153f93108c7d09fd62a16b7cdc2dfbf728c049c1c3022f2e3f30483.jpg)


【练习 6-4】球面摆。质量为 m 的重质点，用一根长为 l 的轻杆悬挂在固定点 O 上（此为铰链，无大小，无质量，无摩擦）。重质点并不限制在某个竖直面内运动，所以重质点的运动是一个球面摆。


图6-练4


1) 若重质点作水平圆周运动时, 细杆与竖直向下方向成不变角度 $\theta_{0}$ , 则称为圆锥摆。求此时重质点的角速度 $\omega_{0}$ 和线速度 $v_{0}$ 。

2) 若重质点沿子午线方向受到一个微小的冲击, 求重质点在 $\theta_{0}$ 附近作小振动的频率。

3) 接小题 1), 令重质点沿水平圆周运动的切线方向速度突然由 $v_{0}$ 增加到 $2v_{0}$ , 求重质点可以达到的最高水平面对应的 $\theta = \theta_{1}$ 角。

分析与解 1) 利用图 6-练 4, 写出圆锥摆质量为 $m$ 的重质点作水平圆周运动的动力学

方程

$$
T \cos \theta_ {0} = \mathrm{mg}\tag{①}
$$

$$
T \sin \theta_ {0} = m (l \sin \theta_ {0}) \omega_ {0} ^ {2}\tag{②}
$$

联立得

$$
\frac {\sin \theta_ {0}}{\cos \theta_ {0}} = \frac {l \omega_ {0} ^ {2} \sin \theta_ {0}}{g}\tag{③}
$$

从中得到

$$
\omega_ {0} = \sqrt {\frac {g}{l \cos \theta_ {0}}} \quad \text {和} \quad v _ {0} = \omega_ {0} \cdot l \sin \theta_ {0} = \sin \theta_ {0} \sqrt {\frac {g l}{\cos \theta_ {0}}}\tag{④}
$$

2) 令质点在 $\theta_0$ 处作圆周运动, 给予质点一个沿子午线方向的微小扰动, 使质点在 $\theta_0$ 附近作小振动。

本系统质点受力有重力、轻杆支承力以及微小的冲击力，因对 O 点竖直轴的力矩和冲量矩全为零，所以系统在受冲击前后角动量的竖直分量守恒。又由于重力为保守力，轻杆中支承力不做功，所以系统在受冲击以后机械能守恒。

写出守恒方程

$$
E = \frac {1}{2} (m l ^ {2}) (\dot {\theta} ^ {2} + \dot {\varphi} ^ {2} \sin^ {2} \theta) - m g l \cos \theta\tag{⑤}
$$

$$
L _ {z} = m (l \sin \theta_ {0}) ^ {2} \omega_ {0} = m (l \sin \theta) ^ {2} \dot {\varphi}\tag{⑥}
$$

联立消去 $\dot{\varphi}$ , 利用

$$
\dot {\varphi} ^ {2} \sin^ {2} \theta = \frac {(m l ^ {2}) ^ {2} \dot {\varphi} ^ {2} \sin^ {4} \theta}{(m l ^ {2}) ^ {2} \sin^ {2} \theta} = \frac {L _ {z} ^ {2}}{m ^ {2} l ^ {4} \sin^ {2} \theta}
$$

代入方程⑤, 得

$$
E = \frac {1}{2} m l ^ {2} \dot {\theta} ^ {2} + \frac {L _ {z} ^ {2}}{2 m l ^ {2} \sin^ {2} \theta} - m g l \cos \theta = \frac {1}{2} m l ^ {2} \dot {\theta} ^ {2} + V _ {\mathrm{eff}} (\theta)\tag{⑦}
$$

其中

$$
V _ {\mathrm{eff}} (\theta) = \frac {L _ {z} ^ {2}}{2 m l ^ {2} \sin^ {2} \theta} - m g l \cos \theta
$$

为有效势能。式⑦中动能是转动动能。

$$
\begin{array}{r l} V _ {\text { eff }} ^ {\prime} (\theta) & = \frac {L _ {z} ^ {2}}{2 m l ^ {2}} \frac {\mathrm{d}}{\mathrm{d} \sin \theta} \left(\frac {1}{\sin^ {2} \theta}\right) \cdot \frac {\mathrm{d} \sin \theta}{\mathrm{d} \theta} - m g l \frac {\mathrm{d} \cos \theta}{\mathrm{d} \theta} \\ & = - \frac {L _ {z} ^ {2}}{m l ^ {2}} \cdot \frac {\cos \theta}{\sin^ {3} \theta} + m g l \sin \theta \end{array}
$$

因为平衡位置 $\theta = \theta_0$ ，所以有

⑧ 

$$
\begin{array}{r l} \frac {L _ {z} ^ {2}}{m l ^ {2}} \frac {\cos \theta_ {0}}{\sin^ {3} \theta_ {0}} & = m g l \sin \theta_ {0} \\ V _ {\text {eff}} ^ {\prime \prime} (\theta_ {0}) & = \left[ - \frac {L _ {z} ^ {2}}{m l ^ {2}} \frac {- \sin \theta (\sin^ {3} \theta) - \cos \theta \cdot 3 \sin^ {2} \theta \cos \theta}{\sin^ {6} \theta} + m g l \cos \theta \right] _ {\theta = \theta_ {0}} \\ & = \left(\frac {L _ {z} ^ {2}}{m l ^ {2}} \frac {1 + 2 \cos^ {2} \theta}{\sin^ {4} \theta} + m g l \cos \theta\right) _ {\theta = \theta_ {0}} \end{array}\tag{⑨}
$$

利用式⑧,从中得

$$
L _ {z} ^ {2} = = m ^ {2} l ^ {4} \sin^ {4} \theta_ {0} \frac {g}{l \cos \theta_ {0}}
$$

再代入式⑨, 得

$$
V _ {\text { eff }} ^ {\prime \prime} (\theta_ {0}) = m g l \left(\frac {1 + 2 \cos^ {2} \theta_ {0}}{\cos \theta_ {0}} + \cos \theta_ {0}\right) = m g l \frac {1 + 3 \cos^ {2} \theta_ {0}}{\cos \theta_ {0}}\tag{⑩}
$$

由此得重质点在 $\theta_0$ 附近作小振动的圆频率为

$$
\Omega = \sqrt {\frac {V _ {\text {eff}} ^ {\prime \prime} (\theta_ {0})}{m l ^ {2}}} = \sqrt {\frac {g}{l} \frac {1 + 3 \cos^ {2} \theta_ {0}}{\cos \theta_ {0}}}\tag{⑪}
$$

3) 接 1) 小题, 当圆锥摆(重质点)在 $\theta_0$ 处水平速率由 $v_0$ 突然增加到 $2v_0$ 时, 设重质点可以达到的最高位置 $\theta = \theta_1$ , 相应的水平速度大小为 $v_1$ (此处沿子午线速度分量 $v_{\perp} = 0$ )。联立 $\theta_0, \theta_1$ 两位置的角动量竖直分量守恒方程和机械能守恒方程

$$
m (l \sin \theta_ {0}) \cdot 2 v _ {0} = m (l \sin \theta_ {1}) v _ {1}\tag{⑫}
$$

$$
\frac {1}{2} m \left(2 v _ {0}\right) ^ {2} - m g l \cos \theta_ {0} = \frac {1}{2} m v _ {1} ^ {2} - m g l \cos \theta_ {1}\tag{⑬}
$$

由式⑫得

$$
v _ {1} = \left(\frac {\sin \theta_ {0}}{\sin \theta_ {1}}\right) 2 v _ {0}\tag{⑭}
$$

此结果说明， $\theta_{1}$ 不可能为0或 $\pi$ ，否则 $v_{1}$ 将趋于 $\infty$ ，与能量守恒方程矛盾。

将式⑭代入式⑬,并令 $\alpha=\frac{2v_{0}^{2}}{gl}$ , 得到

$$
\cos^ {3} \theta_ {1} + (\alpha - \cos \theta_ {0}) \cos^ {2} \theta_ {1} - \cos \theta_ {1} + \cos \theta_ {0} (1 - \alpha \cos \theta_ {0}) = 0\tag{⑮}
$$

由于初始时 $v_{\perp}=0$ ，所以这个 $\cos\theta_{1}$ 的三次方程必被 $(\cos\theta_{1}-\cos\theta_{0})$ 整除，改写式⑮得

$$
\left(\cos \theta_ {1} - \cos \theta_ {0}\right) \left[ \cos^ {2} \theta_ {1} + \alpha \cos \theta_ {1} + (\alpha \cos \theta_ {0} - 1) \right] = 0
$$

本题所求 $\theta_{1}$ 的方程为

$$
\cos^ {2} \theta_ {1} + \alpha \cos \theta_ {1} - (1 - \alpha \cos \theta_ {0}) = 0\tag{⑯}
$$

其解为

$$
\cos \theta_ {1} = \frac {1}{2} \left[ - \alpha \pm \sqrt {\alpha^ {2} + 4 (1 - \alpha \cos \theta_ {0})} \right]\tag{⑰}
$$

应从中选取合理解。

若在式⑰中取“+”，则为使 $-1 < \cos \theta_{1} < 1$ ，应分别讨论。

(i) $\cos\theta_{1}<1$ , 需满足

$$
\begin{array}{r l} & \text {   足   } \\ & - \alpha + \sqrt {\alpha^ {2} + 4 (1 - \alpha \cos \theta_ {0})} <   2 \\ \Rightarrow & \alpha^ {2} + 4 (1 - \alpha \cos \theta_ {0}) <   \alpha^ {2} + 4 + 4 \alpha \\ \Rightarrow & - \cos \theta_ {0} <   1 \\ \Rightarrow & \cos \theta_ {0} > - 1 \end{array}
$$

这个结果,取 $0<\theta_{0}<\pi$ 是可以满足的。

(ii) $\cos \theta_{1} > -1$ ，需满足

$$
- \alpha + \sqrt {\alpha^ {2} + 4 (1 - \alpha \cos \theta_ {0})} > - 2
$$

$$
\begin{array}{r l} \Rightarrow & \alpha^ {2} + 4 (1 - \alpha \cos \theta_ {0}) > \alpha^ {2} + 4 - 4 \alpha \\ \Rightarrow & \cos \theta_ {0} <   1 \end{array}
$$

这个结果， $\theta_0$ 也能满足，综上分析式⑰中取“+”的解是合理解。

对式⑰中取“-”可以同样分析,所得结果是式⑰中取“-”所得结果是不合理解,最终得所求的 $\theta_{1}$ 为

$$
\cos \theta_ {1} = \frac {1}{2} \left[ - \alpha + \sqrt {\alpha^ {2} + 4 (1 - \alpha \cos \theta_ {0})} \right]
$$

其中 $\alpha=\frac{2v_{0}^{2}}{gl}$ 。

## 6.3 质点系角动量定理和角动量守恒定律

## 6.3.1 角动量定理和角动量守恒定律

考察由 N 个质点组成的质点系。设其中第 i 个质点受到的作用力有来自系统外的外力和系统内其它质点间作用的内力，对于某固定点的力矩分别为 $\tau_{i}^{外}$ 和 $\tau_{i}^{内}$ ，相对于同一固定点的角动量为 $l_{i}$ ，则根据单质点转动定律方程(6.13)，写为

$$
\tau_ {i} ^ {\text {外}} + \tau_ {i} ^ {\text {内}} = \frac {\mathrm{d} l _ {i}}{\mathrm{d} t} (i = 1, 2, \dots , N)
$$

对所有 $N$ 个方程左右式分别相加得

$$
\sum_ {i = 1} ^ {N} \tau_ {i} ^ {\text {外}} + \sum_ {i = 1} ^ {N} \tau_ {i} ^ {\text {内}} = \frac {\mathrm{d} (\sum l _ {i})}{\mathrm{d} t}
$$

考虑到牛顿第三定律,作用力和反作用力大小相等、方向相反、作用在同一直线上,那么系统中每一对内力的力矩之和必为零。因此方程改写为

$$
M ^ {\text {外}} = \frac {\mathrm{d} L}{\mathrm{d} t}\tag{6.17}
$$

其中

$$
\pmb {M} ^ {\text {外}} = \sum_ {i = 1} ^ {N} \pmb {\tau} _ {i} ^ {\text {外}}, \qquad \pmb {L} = \sum_ {i = 1} ^ {N} \pmb {l} _ {i}\tag{6.18}
$$

方程(6.17)告诉我们:相对于惯性系中任一定点的总角动量的时间变化率等于相对于同一点的外力矩之和。这称为质点系的角动量定理。方程(6.17)是此定理的微分形式,此定理的积分形式(在不致混淆时,用 M 代替 $M^{外}$ )为

$$
\sum_ {t = t _ {0}} ^ {t} M \mathrm{d} t = L - L _ {0}\tag{6.19}
$$

此式左边求和表达式称为合外力矩的总冲量矩，简称总冲量矩。方程(6.19)指出，体系对某定点角动量的增量等于外力对同一点的总冲量矩。

如果一个质点系不受外力矩作用,或者外力矩之和恒为零,系统角动量将保持不变。这称为质点系角动量守恒定律。与单质点情况相同,如果外力矩之和在某个方向的分量恒为零,则系统角动量在此方向的分量守恒。

## 6.3.2 质心系中的角动量定理

角动量定理是由牛顿方程推导而来的，所以适用于惯性系。但是我们常常采用质心（平动）系去考察质点系的动力学性质，那么，如果采用质心参照系，并取质心为参考点时，质点系相对质心的角动量随时间的变化规律又将如何呢？如果质点系是一个孤立系统，质心将作匀速直线运动，质心参照系仍然是一个惯性系。显然，这种情况下角动量定理形式不变，如果质点系不是孤立系统，受到的合外力不为零，质心有加速度，那么，原则上只要加上惯性力，牛顿定律仍然成立。因此在质心系中只要加上惯性力的力矩，角动量定理仍然适用。

设 $L^{\prime}$ 为质心系中各质点相对质心的总角动量， $(M^{\prime})^{\text{外}}$ 为外力相对质心的力矩之和， $(M^{\prime})^{\text{惯}}$ 为惯性力相对质心的力矩之和，则

$$
(M ^ {\prime}) ^ {\text {外}} + (M ^ {\prime}) ^ {\text {惯}} = \frac {\mathrm{d} L ^ {\prime}}{\mathrm{d} t}\tag{6.20}
$$

由于质心(平动)系中,作用在各质点上的惯性力与各质点质量成正比,方向与质心加速度相反,相对质心的力矩为

$$
\begin{array}{r l} (M ^ {\prime}) ^ {\text {惯}} & = \sum r _ {i} ^ {\prime} \times (F ^ {\prime}) _ {\text {惯}} = \sum r _ {i} ^ {\prime} \times (- m _ {i} a _ {\mathrm{C}}) \\ & = - \sum m _ {i} r _ {i} ^ {\prime} \times a _ {\mathrm{C}} = - (\sum m _ {i}) r _ {\mathrm{C}} ^ {\prime} \times a _ {\mathrm{C}} \end{array}
$$

其中 $r_{\mathrm{C}}^{\prime}$ 为质心系中质心位矢，它必为零，所以

$$
(M ^ {\prime}) ^ {\text {惯}} = 0\tag{6.21}
$$

因此方程(6,20)可写为

$$
(M ^ {\prime}) ^ {\text {外}} = M ^ {\prime} = \frac {\mathrm{d} L ^ {\prime}}{\mathrm{d} t}\tag{6.22}
$$

即质点系相对质心的角动量的时间变化率等于外力相对质心的外力矩总和。其形式与方程(6.17)相同[这里与方程(6.17)一样，把 $(M^{\prime})^{\text{外}}$ 写成 $M^{\prime}$ ]。这是因为惯性力对质心的力矩总和在质心系中一定为零，或者说，惯性力的总效果此处可以用合惯性力作用在质心上等效（与重力场中的重力相似），显然这个合惯性力对质心的力矩必为零。

## 6.3.3 角动量定理在刚体动力学中的简单应用

## 1. 刚体的动能表达式

刚体是多质点系统,它的动能等于各质点动能之和,即

$$
E _ {\mathrm{k}} = \sum_ {i} \frac {1}{2} m _ {i} v _ {i} ^ {2}\tag{6.23}
$$

又, 刚体的运动总可以分解为随着某基点的平动和绕此基点的转动, 而且基点是可以任意选取的。自然会问: 动能[式(6.23)]是否也可以分解成平动动能和转动动能呢? 回答是肯定的, 但是必须有条件, 即只有当选取刚体的质心 $C$ 作为基点时, 才可以把动能进行这种分解。其道理可以从柯尼希定理

$$
E _ {\mathrm{k}} = E _ {\mathrm{kC}} + E _ {\mathrm{k}} ^ {\prime}
$$

中看出。在 5.2.3(1) 小节的推导中，在基点不选质心时，动能表达式中除了基点的动能和系统相对基点的动能外，还有不为零的第三项。在质心为基点的条件下，平动能及相对质心的转

动能分别为

$$
E _ {\mathrm{kC}} = \frac {1}{2} (\sum m _ {i}) v _ {\mathrm{C}} ^ {2}
$$

$$
E _ {\mathrm{k}} ^ {\prime} = E _ {\text {转}} = \frac {1}{2} \sum m _ {i} v _ {i} ^ {\prime 2} = \frac {1}{2} (\sum m _ {i} r _ {i} ^ {2}) \omega^ {2} = \frac {1}{2} I _ {\mathrm{C}} \omega^ {2}
$$

其中 $\omega$ 为此刻刚体转动角速度， $v_{i}^{\prime} = r_{i}\omega, r_{i}$ 是第 $i$ 个质点与转动轴的垂直距离。式中

$$
I _ {\mathrm{C}} = \sum_ {i} m _ {i} r _ {i} ^ {2}
$$

是该刚体相对于过质心的轴的转动惯量(后面再作简单介绍)。所以刚体动能的最终表达式为

$$
E _ {\mathrm{k}} = \frac {1}{2} m v _ {\mathrm{C}} ^ {2} + \frac {1}{2} I _ {\mathrm{C}} \omega^ {2}\tag{6.24}
$$

其中 $m = \sum_{i} m_{i}$ 。

再次强调, 只有选择质心作为分解平动及转动的基点时, 此表达式才适用。质心在此再一次显示其独有的特性。

## 2. 定轴转动动力学

(1) 定轴转动方程和转动惯量

应用质点系角动量定理,写出绕 z 轴转动的定轴转动方程

$$
M _ {z} = \frac {\mathrm{d} L _ {z}}{\mathrm{d} t}
$$

省去下标，改写为

$$
M = \frac {\mathrm{d} L}{\mathrm{d} t}\tag{6.25}
$$

其中 M 为外力对转轴的力矩之和，L 为刚体对转轴的角动量，即

$$
L = \sum m _ {i} r _ {i} v _ {i} = \sum m _ {i} r _ {i} ^ {2} \omega = I \omega\tag{6.26}
$$

其中 I 是关于定轴的转动惯量, 它取决于刚体质量及其相对定轴的分布, $r_{i}$ 为质量元 $m_{i}$ 离轴的垂直距离。定轴转动方程可改写为

$$
M = \frac {\mathrm{d} L}{\mathrm{d} t} = I \frac {\mathrm{d} \omega}{\mathrm{d} t} = I \beta\tag{6.27}
$$

这个形式与质点直线运动的动力学方程 F = ma 相似，只是质量换成转动惯量、线加速度换成角加速度、力换成力矩。这个方程是研究定轴转动的基本方程。质量是物体平动惯性的量度，转动惯量是物体转动惯性的量度。

我们居住的太阳系具有盘状结构，宇宙中银河系也具有盘状结构，众多河外星系都具有盘状结构。在万有引力作用下之所以不会聚成一团的原因是角动量守恒。若把某个层次的天体系统看成是不受外力的孤立系统，在形成盘状结构之初，原始的气云弥漫在很大的空间范围，具有初始角动量。在从原始气云开始收缩直到形成盘状结构，角动量一直是守恒的，在垂直于角动量的盘平面中，随着系统收缩，盘内旋转速度增大，当离心力与引力平衡时，不再收缩。在垂直于盘的方向将不受此限制继续收缩，逐渐形成盘状结构。太阳系中各行星在太阳引力作用下不会掉到太阳上，也是因为各行星对太阳的角动量不为零的缘故。

固体星球在不受外力矩作用的情况下具有恒定的自转周期，这是角动量守恒的又一个实

际例子。地球如此，月球也如此，还有一种称为“脉冲星”的星球也是如此。

脉冲星是一种射电源,它发出的电磁波具有方向性,随着自转一起运动。20世纪60年代地球上首次接收并检测到随时间周期变化的辐射电磁波及其强度,称为电磁脉冲。这种脉冲的周期极其精确。

【练习6-5】蟹状星云中心的脉冲星PS0531的电磁脉冲周期为0.0331秒，即每秒约30次。若设想这是周期星体自转的周期，那么这样一个庞大的星球如此快地转动，离心力不会把它撕裂吗？设白矮星的密度 $\rho_{1} \leqslant 10^{8}$ 克/厘米³，中子星的密度 $\rho_{2} \approx 10^{14}$ 克/厘米³，不被撕裂的条件下，这颗脉冲星更可能是白矮星，还是中子星？

分析与解 阻止星球瓦解的力只有万有引力,不瓦解的条件是在赤道表面物质满足

$$
\frac {G M}{R ^ {2}} > R \omega^ {2}
$$

代入

$$
M = \frac {4}{3} \pi R ^ {3} \rho .
$$

写出密度表达式

$$
\rho > \frac {3 \omega^ {2}}{4 \pi G}
$$

其中 $\omega = 2\pi f = 2\pi \times 30(\text{秒}^{-1})$ 。解得密度的下限

$$
\rho_ {0} = \frac {3 \omega^ {2}}{4 \pi G} \approx 1. 3 \times 1 0 ^ {1 1} (\text {克/厘米} ^ {3})
$$

此结果有

$$
\rho_ {0} > \rho_ {1}, \quad \rho_ {0} <   \rho_ {2}
$$

所以此不被撕裂的脉冲星不可能是白矮星，只能是中子星。经证实脉冲星就是高速旋转的中子星。

【练习6-6】如图6-练6(a)所示，CD、EF为长度等于2l的轻质刚性杆，其端点均固连一质量为m的质点。CE、DF为长度等于l的不可伸长的细线。CD杆中点B用一细线悬于天花板A点。突然剪断细线DF，求剪断后瞬时，细线AB中的张力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3c9b90526fef695fcecf2a8d127637201011c76a5ee210c3a06dfce0bae3de85.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/179b235ab00040b0ab6161cbebebf78fa01b67528522561b745927fbcd14b711.jpg)



(b)



图6-练6


分析与解 剪断线 $DF$ 后瞬间, 设绳 $AB$ 中张力 $T'$ , 绳 $CE$ 中张力 $T$ , 如图 6-练 6(b) 所示。

刚剪断 $DF$ ，杆 $EF$ 对质点 $E$ 无竖直作用力，所以质点 $E$ 在竖直方向的动力学方程写为（竖直向下为正）

$$
m g - T = m a\tag{①}
$$

其中 $a$ 为质点 $E$ 的竖直向下加速度。

再以 CD 杆作为研究对象。在刚剪断 DF 时，CD 杆绕 B 点转动，相对于过 B 点垂直纸面的轴， $T'$ 的力矩为零，作用在质点 C 上的张力 T 对 B 轴的力矩为

$$
M = T l
$$

此力矩等于由质点 $C$ 和 $D$ 组成的系统的总角动量的时间变化率(即质点系角动量定律)，即

$$
T l = \frac {\Delta (m l v + m l v)}{\Delta t} = 2 m l a\tag{②}
$$

联立式①和②，解得

$$
T = \frac {2}{3} m g
$$

再利用 $C$ 和 $D$ 两质点系统在竖直方向的质心静止，即方程

$$
T ^ {\prime} = T + 2 m g = \frac {8}{3} m g
$$

这就是绳 $AB$ 中的张力。

【练习6-7】质量均为 $m$ 的三个小球置于光滑水平桌面上，并用长为 $l$ 的轻质刚性杆 $AB, BC$ 光滑连接， $\angle ABC = \pi - \alpha$ ，其中 $\alpha < \pi / 2$ 。已知整个系统在桌面上以速度 $V$ 沿 $AB$ 方向运动，如图6-练7(a)所示。当小球 $C$ 与桌上垂直于 $AB$ 的竖直、光滑、完全非弹性固定壁相碰时，此壁将受到一个冲量。试证此冲量值为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ebb40969e791855112c4a4d7e9ce085d446f401672b9f2ffb8fea68d17681925.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/69561edbc478605f800acab7eb2629eda69a6880c76d409b135479c10e8b2688.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/c59db0594f7f2d5eecc16f7f104794efe6315f11c7f2b579573af9a919ce9627.jpg)



(b)



图6-练7


分析与解 设此系统与固定壁相碰后瞬时三个小球的速度示于图6-练7(b)中，设壁受到的冲量值为 $I$ ，则壁对系统的反作用冲量值也为 $I$ 。分别写出垂直于壁面和平行于壁面两方向系统满足的动量定理，即

$$
I = - m (u + u) - m (- V - V - V) = m (3 V - 2 u), \quad m v _ {1} = m v _ {2}
$$

A 和 B 两质点运动中距离不变, 已在图 6-练 7(b) 中设定 AB 方向速度为 u 而得到满足。B 和 C 两质点运动中距离保持不变, 有关系

$$
v _ {2} \sin \alpha = u \cos \alpha - v _ {1} \sin \alpha
$$

上述三个方程，有四个未知量 $I, u, v_{1}, v_{2}$ 。再找一个方程。

由于碰撞中壁对系统的冲量作用点在 C 点, 所以碰撞中相对于过 C 点的轴的冲量矩为零。因此, 碰撞前后, 系统相对于 C 轴(过 C 点垂直桌面) 角动量守恒, 即

$$
2 m u \cdot l \sin \alpha + m v _ {1} l \cos \alpha = 2 m V l \sin \alpha
$$

联立上述四个方程，消去 $u, v_{1}, v_{2}$ ，解得

$$
I = m V \frac {3 + \sin^ {2} \alpha}{1 + 3 \sin^ {2} \alpha}
$$

下面讨论刚体对定轴的转动惯量。转动惯量定义为

$$
I = \sum m _ {i} r _ {i} ^ {2} = \sum m _ {i} (x _ {i} ^ {2} + y _ {i} ^ {2})\tag{6.28}
$$

这里 $r_i$ 是刚体上第 $i$ 个质点相对于定轴的垂直距离。此式表示，转动惯量等于每个质点质量乘以它离轴距离的平方 $(x_i^2 + y_i^2)$ ，再求和。

举一个例子。一根质量均匀分布的细棒，质量为 M、长为 L。求对于过其一端垂直棒的轴的转动惯量。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/7c8007cc023b7a0678f13743b5e394496a3c9223ee0a232f36e2fbdb5ae15884.jpg)


如图 6-2 所示, 取 x 轴, 转动惯量应等于所有质量元与 x 距离平方乘积之和, 即 $x^{2}$ 与小质量元的乘积, 再求和。小质量元


图6-2


$$
\mathrm{d} m = \frac {M}{L} \mathrm{d} x
$$

于是转动惯量为

$$
I = \sum_ {0} ^ {L} x ^ {2} \cdot \frac {M \mathrm{d} x}{L} = \frac {1}{3} M L ^ {2}\tag{6.29}
$$

转动惯量的量纲是质量乘长度的平方。因此，这里真正需要的是求出因子1/3。

如果转轴取在棒的中心,可以重做一次求和,x 的范围取为从 -L/2 到 +L/2,便可得到结论。但是,注意到转动惯量的特点,可以把这根棒设想成两根短棒,每根棒的质量为 M/2,长度为 L/2,则棒相对于过中心垂直轴的转动惯量等于两短棒均相对于过端点垂直轴的转动惯量之和,即

$$
I = 2 \times \frac {1}{3} \times \frac {M}{2} \times \left(\frac {L}{2}\right) ^ {2} = \frac {1}{1 2} M L ^ {2}\tag{6.30}
$$

由此可知。对于同一根细棒，绕过中心垂直轴的转动要比绕过端点垂直轴的转动容易些。因为转动惯量是转动惯性的量度，I小则易转动。还可看出，总的转动惯量等于各部分转动惯量之和，即转动惯量具有可加性。

再举一例。质量为 M，半径为 R 的匀质球，计算其相对过球心的轴的转动惯量。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ad72c542c83db6abbe81fe8eadd9157121dfe5a3ee5887ab954ff2e1b022316b.jpg)


利用球坐标(2.8节【例题2-3】中已介绍过球坐标)写出质量元：

$$
\mathrm{d} m = \rho \mathrm{d} V = \rho r ^ {2} \sin \theta \mathrm{d} r \mathrm{d} \theta \mathrm{d} \varphi
$$

图6-3

再用求和公式求转动惯量，有

$$
\begin{array}{r l} I & = \sum_ {V} r ^ {2} \sin^ {2} \theta \mathrm{d} m = \rho \sum_ {V} r ^ {4} \sin^ {3} \theta \mathrm{d} r \mathrm{d} \theta \mathrm{d} \varphi \\ & = \rho \sum_ {0} ^ {R} r ^ {4} \mathrm{d} r \sum_ {0} ^ {\pi} \sin^ {3} \theta \mathrm{d} \theta \sum_ {0} ^ {2 \pi} \mathrm{d} \varphi = \frac {8}{1 5} \pi \rho R ^ {5} = \frac {2}{5} M R ^ {2} \end{array}\tag{6.31}
$$

我们还可以计算各种其它物体的转动惯量,原则上仅仅是计算

$$
I = \sum_ {V} r ^ {2} \mathrm{d} m = \sum_ {V} \rho r ^ {2} \mathrm{d} v = \sum_ {V} (x ^ {2} + y ^ {2}) \rho \mathrm{d} V\tag{6.32}
$$

的练习而已。质量均匀分布的几种简单几何形状刚体的转动惯量列于表 6-1 中(表中已设物

体质量均为 $m$ )。


表6-1


<table><tr><td>匀质几何体</td><td>相对的轴</td><td>转动惯量</td></tr><tr><td>半径为r的细圆环</td><td>过环心垂直环面的轴线</td><td><eq>I = mr^{2}</eq></td></tr><tr><td>长为L的细棒</td><td>过细棒中心垂直于棒的轴线</td><td><eq>I = \frac{1}{12} mL^{2}</eq></td></tr><tr><td>半径为r的匀质圆柱体</td><td>柱对称轴</td><td><eq>I = \frac{1}{2} mr^{2}</eq></td></tr><tr><td>内外半径分别为r1和r2的圆筒</td><td>圆筒对称轴线</td><td><eq>I = \frac{1}{2} m(r_{1}^{2} + r_{2}^{2})</eq></td></tr><tr><td>半径为r的球体</td><td>过球心的直径</td><td><eq>I = \frac{2}{5} mr^{2}</eq></td></tr></table>

由转动惯量的定义式(6.28)可以看出,任何转动惯量总可以写成总质量与某个长度平方的乘积,即

$$
I = m k ^ {2}\tag{6.33}
$$

式中 $k$ 称为回转半径。如表6-1中所列各转动惯量，细圆环、细棒、圆柱、圆筒和圆球的回转半径分别为 $r\sqrt{\frac{1}{12}} L\sqrt{\frac{1}{2}} r\sqrt{\frac{1}{2}(r_1^2 + r_2^2)}$ 和 $\sqrt{\frac{2}{5}} r$ 。在相同质量条件下，回转半径 $k$ 越大，转动惯量越大。

## (2) 平行轴定理和垂直轴定理

为了简化转动惯量的计算。这里介绍两个相关定理。

## 定理1 平行轴定理

刚体相对某一条轴线的转动惯量 $I_{0}$ 必等于相对通过质心并与之平行的轴的转动惯量 $I_{c}$ 加上总质量 M 与两轴距离 d 平方的乘积，即

$$
I = I _ {\mathrm{C}} + M d ^ {2}\tag{6.34}
$$

下面利用图 6-4, 给出证明。

由转动惯量定义,有

$$
\begin{array}{r l} I _ {0} & = \sum m _ {i} r _ {i} ^ {2} = \sum m _ {i} (r _ {i} ^ {\prime} + d) ^ {2} \\ & = \sum m _ {i} r _ {i} ^ {\prime 2} + \sum m _ {i} d ^ {2} + 2 \sum m _ {i} r _ {i} ^ {\prime} d = I _ {\mathrm{C}} + M d ^ {2} \end{array}
$$

其中 $M = \sum m_{i}, \sum m_{i}r_{i}^{\prime} = Mr_{C}^{\prime}$ ，即等于质心系中质心位矢与总质量乘积，它等于零。证毕。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/737ab9b659b286dcd1614b24eabd497c2bdd96e36bb43592acfc58ca0222fdad.jpg)


## 定理 2 垂直轴定理

在所考察的刚体上，任取直角坐标系 Oxyz，记刚体对 x、y、z 轴的转动惯量分别为 $I_{x}$ 、 $I_{y}$ 、 $I_{z}$ ，则有结论

图6-4

$$
I _ {x} + I _ {y} + I _ {z} = 2 \sum_ {i} m _ {i} r _ {i} ^ {2}\tag{6.35}
$$

其中 $r_{i}$ 是刚体上第 i 个质量元到坐标原点的距离。

下面利用图 6-5 给出证明。

利用 $I_{x}, I_{y}, I_{z}$ 的定义，可以得到

$$
\begin{array}{r l} I _ {x} + I _ {y} + I _ {z} & = \sum m _ {i} (y _ {i} ^ {2} + z _ {i} ^ {2}) + \sum m _ {i} (z _ {i} ^ {2} + x _ {i} ^ {2}) + \sum m _ {i} (x _ {i} ^ {2} + y _ {i} ^ {2}) \\ & = 2 \sum m _ {i} (x _ {i} ^ {2} + y _ {i} ^ {2} + z _ {i} ^ {2}) = 2 \sum m _ {i} r _ {i} ^ {2} \end{array}
$$

证毕。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1e41d68d5ee61f59671f47b26b9e8240868a5fb5b091fe5b5025529dc15c9c91.jpg)


对于现阶段,如下推论可能更常用。

推论:一个平面分布的质点组(质量连续分布或分立离散分布均可),取 z 轴垂直于此平面,x、y 轴取在平面内,那么此质点组对三根轴的转动惯量有关系


图6-5


$$
I _ {z} = I _ {x} + I _ {y}
$$

证明:这是因为

$$
I _ {z} = \sum m _ {i} \left(x _ {i} ^ {2} + y _ {i} ^ {2}\right) = \sum m _ {i} x _ {i} ^ {2} + \sum m _ {i} y _ {i} ^ {2} = I _ {y} + I _ {x}\tag{6.36}
$$

显然，在式(6.35)中，取 $z_{i} = 0$ ，立即得到相同的结论。

例如，一块质量为 $M$ 、长为 $l_{1}$ 、宽为 $l_{2}$ 的匀质矩形薄板，对于

穿过平板中心且垂直于平板的轴，转动惯量为

$$
I = \frac {1}{1 2} M l _ {1} ^ {2} + \frac {1}{1 2} M l _ {2} ^ {2} = \frac {1}{1 2} M (l _ {1} ^ {2} + l _ {2} ^ {2})
$$

【练习6-8】质量为 $M$ 、半径为 $R$ 的匀质薄球壳，试求相对于过球心 $O$ 的轴的转动惯量 $\dot{I}$ 。

分析与解一 利用转动惯量的定义式(6.28)，即

$$
I = \sum m _ {i} r _ {i} ^ {2}
$$

再利用图 6-练 8, 把整个球面分成无限多个垂直于 z 轴的细环, 球面的转动惯量是全体圆环转动惯量之和, 即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/76e3d36d5c52827452c0fb72d01a353702e27d7f142b61f0285e865ab773f02e.jpg)


$$
I = \sum \frac {M}{4 \pi R ^ {2}} \cdot 2 \pi r \cdot R \mathrm{d} \theta \cdot r ^ {2} = \frac {M}{2 R} \sum r ^ {3} \mathrm{d} \theta
$$

利用 $r = R\sin \theta$ ，可得

图6-练8

$$
\sum_ {0} ^ {\pi} r ^ {3} \mathrm{d} \theta = R ^ {3} \sum_ {0} ^ {\pi} \sin^ {3} \theta \mathrm{d} \theta = \frac {4}{3} R ^ {3}
$$

代入得

$$
I = \frac {M}{2 R} \cdot \frac {4}{3} R ^ {3} = \frac {2}{3} M R ^ {2}
$$

分析与解二 利用图 6-练 8, 易看出

$$
I _ {x} = I _ {y} = I _ {z}\tag{①}
$$

应用垂直轴定理，有

$$
I _ {x} + I _ {y} + I _ {z} = 2 \sum m _ {i} r _ {i} ^ {2} = 2 (\sum m _ {i}) R ^ {2} = 2 M R ^ {2}\tag{②}
$$

两式联立得到

$$
I _ {z} = \frac {2}{3} M R ^ {2}\tag{③}
$$

【练习 6-9】质量为 M、长为 L、半径为 R 的匀质圆柱体，以过圆柱中心垂直于柱轴的直线为转轴，求此圆柱的转动惯量 I。

分析与解一 如图 6-练 9 所示,选取以柱轴中心为坐标原点的直角坐标 Oxyz。

把整个圆柱体分成无限多个无限薄的圆片,考虑图6-练9中离过中心O的z轴距离为x处、厚为dx的一个匀质薄圆片,其质量为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/80ceba59e1b8269e3e6034b5fb2eeb89da47195c5f1cd1a9a1708be2447855ca.jpg)


$$
\mathrm{d} m = \frac {M}{L} \mathrm{d} x
$$


图6-练9


相对 $x$ 轴的转动惯量为

$$
\mathrm{d} I _ {x} = \frac {1}{2} R ^ {2} \mathrm{d} m
$$

该薄圆片相对圆面上 $y$ 轴和 $z$ 轴的转动惯量相等，利用垂直轴定理的推论，得

$$
\mathrm{d} I _ {z} = \frac {1}{2} \mathrm{d} I _ {x} = \frac {1}{4} R ^ {2} \mathrm{d} m = \frac {M R ^ {2}}{4 L} \mathrm{d} x
$$

再利用平行轴定理，该薄圆片对过圆柱中心(质心)z轴的转动惯量为

$$
\mathrm{d} I = \mathrm{d} I _ {z} + \frac {M}{L} \mathrm{d} x \cdot x ^ {2} = \left(\frac {M R ^ {2}}{4 L} + \frac {M}{L} x ^ {2}\right) \mathrm{d} x
$$

因此，整个圆柱体相对于过圆柱中心垂直于柱轴的 z 轴的转动惯量为

$$
I = \sum \mathrm{d} I = \sum_ {- \frac {L}{2}} ^ {\frac {L}{2}} \left(\frac {M R ^ {2}}{4 L} + \frac {M}{L} x ^ {2}\right) \mathrm{d} x = \frac {1}{4} M R ^ {2} + \frac {1}{1 2} M L ^ {2}
$$

分析与解二 利用图 6-练 9, 在图中的坐标系 Oxyz 中, 易判定

$$
I _ {y} = I _ {z}
$$

并依转动惯量定义写出

$$
\begin{array}{r l} I _ {y} + I _ {z} & = \sum (z ^ {2} + x ^ {2}) \mathrm{d} m + \sum (x ^ {2} + y ^ {2}) \mathrm{d} m = \sum (y ^ {2} + z ^ {2}) \mathrm{d} m + \sum 2 x ^ {2} \mathrm{d} m \\ & = I _ {x} + \sum_ {- \frac {L}{2}} ^ {\frac {L}{2}} 2 x ^ {2} \cdot \frac {M}{L} \mathrm{d} x = \frac {1}{2} M R ^ {2} + \frac {2 M}{L} \cdot \frac {2}{3} \left(\frac {L}{2}\right) ^ {3} = \frac {1}{2} M R ^ {2} + \frac {1}{6} M L ^ {2} \end{array}
$$

即得

$$
I _ {z} = \frac {1}{2} \left(\frac {1}{2} M R ^ {2} + \frac {1}{6} M L ^ {2}\right) = \frac {1}{4} M R ^ {2} + \frac {1}{1 2} M L ^ {2}
$$

## (3) 转动动能

一个绕定轴转动的刚体动能表达式,可以通过与质点直线运动的类比,直接写出为 $\frac{I\omega^{2}}{2}$ ,这里转动惯量I对应于质点质量,角速度 $\omega$ 对应于质点的速度。或可直接给出一种证明:

$$
E _ {\mathrm{k}} = \frac {1}{2} \sum m _ {i} v _ {i} ^ {2} = \frac {1}{2} \sum m _ {i} (r _ {i} \omega) ^ {2} = \frac {1}{2} (\sum m _ {i} r _ {i} ^ {2}) \omega^ {2} = \frac {1}{2} I \omega^ {2}\tag{3.37}
$$

从对质点系的讨论中知道,如果动能有变化,必有力做了功。对于刚体,内力做功为零。因此,

刚体定轴转动下，外力矩所做功等于转动动能的增量，这就是刚体定轴转动下的动能定理。

证明如下：

由

$$
M _ {z} = \frac {\mathrm{d} (I \omega)}{\mathrm{d} t}, \quad M _ {z} \cdot \mathrm{d} \varphi = \mathrm{d} (I \omega) \frac {\mathrm{d} \varphi}{\mathrm{d} t} = I \omega \mathrm{d} \omega
$$

得到

$$
\sum_ {\varphi_ {1}} ^ {\varphi_ {2}} M _ {z} \mathrm{d} \varphi = \sum_ {\omega_ {1}} ^ {\omega_ {2}} I \omega \mathrm{d} \omega = \frac {1}{2} I \omega_ {2} ^ {2} - \frac {1}{2} I \omega_ {1} ^ {2}
$$

证毕。

以无摩擦转台实验为例。我们站在转台上由一种刚体状况(手臂伸开)变成另一种刚体状况(手臂收拢)时,角动量守恒,即 $I_{1}\omega_{1}=I_{2}\omega_{2}$ , 转速变快了。而能量情况又如何呢?由于动能表达式分别为

$$
\frac {1}{2} I _ {1} \omega_ {1} ^ {2} = \frac {1}{2} L _ {1} \omega_ {1}, \quad \frac {1}{2} I _ {2} \omega_ {2} ^ {2} = \frac {1}{2} L _ {2} \omega_ {2}
$$

角动能量守恒， $L_{1}=L_{2}$ ，当 $\omega_{2}>\omega_{1}$ 时，动能变大了。为什么此处动能不守恒呢？谁做了功？下面作出定性分析。

若转台不作转动,我们手中拿一物,先伸直后缩回,由于力与位移方向垂直,力不做功。若转台转动,情况有所不同。此时,物体上作用一惯性离心力,重物有飞开的趋势,只有克服离心力才能缩回,克服惯性离心力做的功应该与转动动能的增量一致。实际情况也确实如此。

让我们再看看那个转台实验，并进一步作些定性分析。我们把转动着的人的躯体和手臂区分开。在重物被拉回以后，转动加快，躯体部分也比以前转得快了，这部分的角动量增加。这说明，我们把手缩回时，一定有一力矩作用在躯体部分。离心力是不会产生转矩的，因为它沿径向。我们发现，在转动参照系中，把手缩回过程中，手臂受到科里奥利力 $(-2m\omega\times v')$ ，它是一个侧向力，产生对躯体的力矩，导致转动加快。

【练习6-10】复摆。一个任意形状的刚体，被悬挂在通过 $O$ 点的光滑水平转轴上。当物体重心处于转轴 $O$ 的正下方时，物体可保持静止；当物体略有偏离，可在平衡位置附近左右摆动。这个装置被称为复摆，又称物理摆，如图6-练10(a)所示。试讨论复摆的小角度摆动。设此刚体关于过质心 $C$ 的水平轴的转动惯量为 $I_{C} = mk^{2}$ ， $m$ 为刚体质量， $k$ 为回转半径。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d05a5a468990351f5bb7ea0d3218a21297225ac114c0699f049c26cc11f8fd1a.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d1e16946235e6d75d3a5df77963ebb3411081ef61ffd838801eb7243ba3ea18d.jpg)



(b)



图6-练10


1) 写出复摆小角度 $\theta$ 满足的动力学方程以及小角度摆动周期。

2) 利用 1) 小题得到的摆动周期表达式, 与单摆 (称为几何摆) 小角度摆动周期表达式相比较, 写出复摆的等值摆长 $l$ 的表达式 (即与单摆摆长表达式相当的表达式)。 $l$ 为多长时本系统周期最小? 此最小周期为多少?

3) 在系统达静平衡时, 等值摆长的下端点 $O'$ 在悬挂点 $O$ 的正下方。此时在 $O'$ 施加一个水平冲量 $J$ , 求在悬挂点 $O$ 由于冲击 $O'$ 点所产生的作用力多大?

分析与解 1）复摆的运动属刚体定轴转动。图 6-练 10(a) 中所示 $\theta$ 为刚体的偏转角，且为正方向，则力矩方向必为负。写出转动方程

$$
I _ {0} \ddot {\theta} = - m g h \sin \theta\tag{①}
$$

其中 $I_{0}$ 为刚体对于过 O 点的水平转轴的转动惯量，h 为 O 点到刚体质心的距离。当复摆作小角度摆动时， $\sin\theta\approx\theta$ ，得摆动方程

$$
\ddot {\theta} + \frac {m g h}{I _ {0}} \theta = 0\tag{②}
$$

小角度摆动周期为

$$
T = 2 \pi \sqrt {\frac {I _ {0}}{m g h}}\tag{③}
$$

2）上述复摆小幅摆动周期式③与单摆周期表达式

$$
T _ {0} = 2 \pi \sqrt {\frac {l}{g}}\tag{④}
$$

相比，复摆周期式中，相当于单摆周期式④中 $l$ 的表达式为

$$
l = \frac {I _ {0}}{m h}
$$

利用题中所给物理量,可以改写为

$$
l = \frac {I _ {0}}{m h} = \frac {I _ {\mathrm{C}} + m h ^ {2}}{m h} = \frac {m k ^ {2} + m h ^ {2}}{m h} = h + \frac {k ^ {2}}{h}\tag{⑤}
$$

这就是等值摆长的表达式。从中可以看出 l > h，所以可以把 OC 延长到 $O'$ ，使 $\overline{OO'} = l$ 。如果把刚体的 $O'$ 挂在转轴 O 上，容易证明，将会得到相同的小幅摆动周期。实验室里就利用这一特性制作了可倒摆，并由此精确测出当地的重力加速度 g。

由单摆的周期表达式知， $l$ 越大，周期越长。再由式⑤知，当 $h \to \infty$ 时，即悬挂点离质心很远时， $l \to \infty$ ，周期 $T \to \infty$ ；当 $h \to 0$ 时，即悬挂点在质心处， $l \to \infty$ ，周期还是趋于 $\infty$ 。可以想到， $h$ 必有一个值，使摆动周期取极小值。由于式⑤右式两项乘积为常量，所以在

$$
h = \frac {k ^ {2}}{h}
$$

时，即 $h = k$ 时， $l$ 取极小值。这个结论是说，当 $h$ 取值为 $k$ 时，复摆的小幅摆动周期最小。

此最小周期为

$$
T _ {\min} = 2 \pi \sqrt {\frac {2 k}{g}}
$$

其中 k 满足 $I_{c}=mk^{2}$ 。

3) 考察仅由 $O'$ 点上受的冲量 $J$ (即原有的在刚体上所受的各种力均不考虑) 所引起的悬

挂点 O 的状态变化。如图 6-练 10(b) 所示。

冲量 J 的作用, 利用质心运动定理, 必然得到刚体质心的平动速度 $v_{C}$ ; 同时, 再利用相对质心的角动量定理, 刚体将得到绕质心的转动角速度 $\omega$ 。分别写出方程

$$
J = m v _ {\mathrm{C}}, \quad J h ^ {\prime} = I _ {\mathrm{C}} \omega \quad \left(h ^ {\prime} = l - h = \frac {k ^ {2}}{h}\right)
$$

从中解得

$$
v _ {\mathrm{C}} = \frac {J}{m}, \quad \omega = \frac {J h ^ {\prime}}{I _ {\mathrm{C}}} = J \frac {\frac {k ^ {2}}{h}}{m k ^ {2}} = \frac {J}{m h}
$$

所以，由于 $O'$ 被冲击，在悬挂点产生的速度为

$$
v _ {O} = v _ {\mathrm{C}} + (- h \omega) = \frac {J}{m} - h \cdot \frac {J}{m h} = 0
$$

这个结果说明,复摆在静平衡状态下,如果在悬挂点下方等值摆长的下端点 $O^{\prime}$ 处受到一个垂直于 $\overline{OO^{\prime}}$ 方向的冲击力,在悬挂点处将不会产生附加的作用力。我们称 $O, O^{\prime}$ 互为打击中心。

【练习6-11】一块边长为 $a$ 的正方形匀质薄板，质量为 $M$ 。固定其一个角点竖直悬挂，在自身重力作用下在自身平面内摆动。在过板固定角点的对角线上的什么位置（除转轴处外），粘贴上质量 $m$ 的质点，板的摆动不会发生变化？已知边长为 $a$ 、质量为 $M$ 的匀质正方形薄板对于过板心垂直于板面的轴的转动惯量为 $I = \frac{Ma^2}{6}$ 。

分析与解一 未粘贴质点 m 时, 薄板对于过悬挂点垂直于板面轴的转动惯量为

$$
I _ {0} = \left[ \frac {1}{6} + \left(\frac {\sqrt {2}}{2}\right) ^ {2} \right] M a ^ {2} = \frac {2}{3} M a ^ {2}\tag{①}
$$

设质量为 m 的质点粘贴处离悬挂点距离为 x，则粘贴质点后转动惯量为

$$
I ^ {\prime} = \frac {2}{3} M a ^ {2} + m x ^ {2}\tag{②}
$$

要求小角度摆动周期相同,应有

$$
\frac {I _ {0}}{M g h} = \frac {I ^ {\prime}}{(M + m) g h ^ {\prime}}\tag{③}
$$

其中

$$
h = \frac {\sqrt {2}}{2} a, h ^ {\prime} = \frac {m x + M h}{M + m}\tag{④}
$$

其中 $h'$ 为粘贴 m 后，系统质心离转轴的距离。将式④代入式③，得

$$
\frac {\frac {2}{3} M a ^ {2}}{M g \cdot \frac {\sqrt {2}}{2} a} = \frac {\frac {2}{3} M a ^ {2} + m x ^ {2}}{g (m x + M \cdot \frac {\sqrt {2}}{2} a)}
$$

解得

$$
x = \frac {2 \sqrt {2}}{3} a\tag{⑤}
$$

分析与解二 质量为 $m$ 的质点粘贴处离悬挂点的距离 $x$ (过悬挂点的对角线上), 一定等 286

于未粘贴 $m$ 之前复摆的等值摆长，因为只有这样才能保持原来板的运动不变。所以

$$
x = h + \frac {I}{M h} = \frac {\sqrt {2}}{2} a + \frac {\frac {1}{6} M a ^ {2}}{M \cdot \frac {\sqrt {2}}{2} a} = \frac {2 \sqrt {2}}{3} a
$$

结论与式⑤相同。

## 3. 刚体的平面平行运动

## (1) 动力学方程

把三维空间中质心平动方程和角动量方程用于刚体平面运动, 只需平面中运动的质心运动方程(两个分量方程)和绕垂直于平面的某根转轴的转动方程, 即

$$
m \ddot {x} _ {\mathrm{C}} = F _ {x}\tag{6.38}
$$

$$
m \ddot {y} _ {\mathrm{C}} = F _ {y}\tag{6.39}
$$

$$
I \dot {\omega} = M _ {z}\tag{6.40}
$$

其中方程(6.40)中转动惯量 I 和力矩 $M_{z}$ 是相对同一根轴而言的，或者此轴取于惯性参照系中，或者此轴通过质心（尽管质心可能有加速度也无妨）。由于刚体平面平行运动有三个自由度，因此上述三个方程完全描述运动。

## (2) 动能定理

由质点系动能的柯尼希定理知,刚体平面平行运动中动能可以表为质心的平动动能与相对过质心轴的转动动能之和,即

$$
E _ {\mathrm{k}} = \frac {1}{2} m v _ {\mathrm{C}} ^ {2} + \frac {1}{2} I _ {\mathrm{C}} \omega^ {2}\tag{6.41}
$$

其中 $m$ 为刚体总质量， $I_{\mathrm{C}}$ 为刚体对于过质心转轴的转动惯量。

由质心运动方程,直接得到质心平动动能定理,即

$$
A _ {1} = \sum_ {1} ^ {2} \boldsymbol {F} \cdot \mathrm{d} \boldsymbol {r} _ {\mathrm{C}} = \Delta \left(\frac {1}{2} m v _ {\mathrm{C}} ^ {2}\right)\tag{6.42}
$$

其中 F 为刚体所受外力的合力。

由刚体绕过质心转轴转动的转动方程可得到转动动能定理，即

$$
A _ {2} = \sum_ {\varphi_ {1}} ^ {\varphi_ {2}} M _ {z} \mathrm{d} \varphi = \Delta \left(\frac {1}{2} I _ {\mathrm{C}} \omega^ {2}\right)\tag{6.43}
$$

其中 $M_{z}$ 为外力对过质心 z 轴的力矩之和(总外力矩)。

因此，刚体平面平行运动的动能定理为

$$
A = A _ {1} + A _ {2} = \sum_ {1} ^ {2} \boldsymbol {F} \cdot \overrightarrow {\mathrm{d}} r _ {\mathrm{C}} + \sum_ {\varphi_ {1}} ^ {\varphi_ {2}} M _ {z} \mathrm{d} \varphi = \Delta \left(\frac {1}{2} m v _ {\mathrm{C}} ^ {2} + \frac {1}{2} I _ {\mathrm{C}} \omega^ {2}\right)\tag{6.44}
$$

如果作用在刚体上的力是保守力，必然导致机械能守恒，即

$$
\frac {1}{2} m v _ {\mathrm{C}} ^ {2} + \frac {1}{2} I _ {\mathrm{C}} \omega^ {2} + U = \text {常量}\tag{6.45}
$$

其中 U 为保守力势能。

方程(6.45)可以作为动力学方程的补充,它可以代替三个动力学方程中任何一个。

【练习6-12】哑铃由长为 $L$ 的轻硬杆和固定在其两端的相同小球组成。开始时，哑铃放在光滑桌面上不动，且为南北指向。一个球开始受到总是指向东的恒力 F 作用。求当哑铃转 $90^{\circ}$ 时杆中张力。设两球质量均为 M。

分析与解一 这是一个简单的刚体平面平行运动的例子。

本系统中,一个小球受到一个大小不变、方向始终指向东的水平外力 F 作用,质心以加速度 a = F / 2M 作直线运动,杆两端的小球同时还不断地绕质心转动。

设系统开始作用时刻为 t=0，当达 t 时刻，系统(哑铃)质心移动距离 l，轻硬杆相对原位置转过角 $\varphi$ ，利用动能定理：外力做的功（刚体内力不做功）等于系统所增加的平动动能 $E_{k1}$ 和绕质心转动动能 $E_{k2}$ 之和，即

$$
E _ {\mathrm{k} 1} + E _ {\mathrm{k} 2} = F \left(l + \frac {1}{2} L \sin \varphi\right)\tag{①}
$$

其中

$$
E _ {\mathrm{k} 1} = \frac {1}{2} (2 M) v ^ {2} = \frac {1}{2} (2 M) (2 a l) = 2 M l \cdot \frac {F}{2 M} = F l\tag{②}
$$

$$
E _ {\mathrm{k} 2} = 2 \times \frac {1}{2} M \left(\frac {L}{2}\right) ^ {2} \omega^ {2} = \frac {1}{4} M L ^ {2} \omega^ {2}\tag{③}
$$

推导中已利用了 $v^{2} = 2al$ 。将式②、③代入式①，解得

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b70ec6ac1d403a3bb13e33bca561bd512d67c0ba565ccd928879b59075e8c6c4.jpg)


$$
\omega = \sqrt {\frac {2 F \sin \varphi}{M L}}
$$

在有加速度的平动质心系中求张力。作用在每一小球上的惯性力

④ 


图6-练12


$$
f = - M a = - \frac {F}{2}\tag{⑤}
$$

如图 6-练 12 所示, 写出作用在一个小球上的法向动力学方程

$$
T - \frac {F}{2} \sin \varphi = M \cdot \frac {L}{2} \omega^ {2}\tag{⑥}
$$

将 $\omega$ 的值(式④)代入, 得

$$
T = \frac {F}{2} \sin \varphi + \frac {M L}{2} \cdot \frac {2 F \sin \varphi}{M L} = \frac {3}{2} F \sin \varphi\tag{⑦}
$$

依题意， $\varphi = 90^{\circ}$ 时，有

$$
T = \frac {3}{2} F.\tag{⑧}
$$

分析与解二 在质心系中写出动能定理,不必考虑惯性力。

质心系中质心静止，刚体系统内力不做功，力 $F$ 做的功为

$$
A ^ {\prime} = F \cdot \frac {L}{2} \sin \varphi\tag{⑨}
$$

系统动能的增加为

$$
\Delta E _ {\mathrm{k}} ^ {\prime} = 2 \times \frac {1}{2} M \left(\frac {L}{2}\right) ^ {2} \omega^ {2}\tag{⑩}
$$

依动能定理,有

$$
A ^ {\prime} = \Delta E _ {k} ^ {\prime}\tag{⑪}
$$

则

$$
F \circ \frac {L}{2} \sin \varphi = \frac {1}{4} M L ^ {2} \omega^ {2} \quad \text {即} \quad \omega = \sqrt {\frac {2 F \sin \varphi}{M L}}\tag{⑫}
$$

与式④相同。后面解法与“分析与解一”相同。

(3) 车轮在地面上沿直线滚动

这里以车轮为例说明几个问题：

（i）如图 6-6 所示，平动是一维的，转动轴的方向也是确定的，故转动也是一维的，所以仅需要两个独立的坐标参量就可以描述车轮的滚动问题。

所谓纯滚动,是车轮前进的线位移 $\Delta x$ 等于车轮滚过的弧长 $\widehat{\Delta s} = r_{0}\Delta\varphi$ , 即

$$
\Delta x = \widehat {\Delta s} = r _ {0} \Delta \varphi
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1214407a0ff019a5b5045d62df1bfe5971027fa81f7b3bd21b3079801bd415f6.jpg)


所以车轮在地面上沿直线纯滚动是一个一维问题。易判定，在滚动中只有车轮中心 O 的运动轨迹是直线，其它各点的

图6-6

轨迹都是曲线，即所谓的旋转轮线(简称旋轮线)。纯滚动时 O 点速度 $v_{0}$ 满足

$$
v _ {0} = r _ {0} \omega\tag{6.46}
$$

（ii）车轮纯滚动，作为一个刚体的运动，其动能可写为式(6.24)的形式，即

$$
E _ {\mathrm{k}} = \frac {1}{2} m v _ {\mathrm{C}} ^ {2} + \frac {1}{2} I _ {\mathrm{C}} \omega^ {2}\tag{6.47}
$$

这是取质心作为基点时的形式。但原则上讲，在表述刚体动能时，基点总是可以任意选取的，只是动能不能写成式(6.24)的形式而已。如果我们取车轮与地面的接触点 $A$ 为基点，刚体此刻绕过 $A$ 点且垂直于车轮面的轴转动，其动能可以写成

$$
E _ {\mathrm{k}} = \sum \frac {1}{2} m _ {i} v _ {i} ^ {\prime 2} = \sum \frac {1}{2} m _ {i} r _ {i} ^ {\prime 2} \omega_ {A} ^ {2} = \frac {1}{2} (\sum m _ {i} r _ {i} ^ {\prime 2}) \omega_ {A} ^ {2}
$$

其中 $v_{i}^{\prime}, r_{i}^{\prime}$ 分别为刚体上第 i 个质点相对过 A 点轴的速度和距离。再利用刚体上不同点有相同的角速度（即 $\omega_{A} = \omega$ ）以及刚体相对于过 A 点水平轴的转动惯量 $I^{\prime} = \sum m_{i} r_{i}^{\prime 2}$ ，改写动能表达式

$$
E _ {\mathrm{k}} = \frac {1}{2} I ^ {\prime} \omega^ {2}\tag{6.48}
$$

比较式(6.47)和式(6.48)，得

$$
\frac {1}{2} I ^ {\prime} \omega^ {2} = \frac {1}{2} m v _ {\mathrm{C}} ^ {2} + \frac {1}{2} I _ {\mathrm{C}} \omega^ {2}
$$

又

$$
v _ {\mathrm{C}} = r _ {0} \omega
$$

联立解得

$$
I ^ {\prime} = I _ {\mathrm{C}} + m r _ {0} ^ {2}\tag{6.49}
$$

这便是转动惯量满足的平行轴定律。

（iii）纯滚动下的摩擦力。在处理理想刚体(即无形变,可以不考虑滚动摩擦)的纯滚动问题时,滚动物与其它静止物体的接触点相对静止,产生的摩擦力是静摩擦力。一个力所做功的功率为 $F \cdot v$ ，这种情况中接触点速度为零，摩擦力不做功。

注意,在判断这个静摩擦力的方向时需多加小心。两刚体纯滚接触时,静摩擦力方向的判定有一个一般可用的原则:设想两刚体表面不存在摩擦,判定其中一个刚体表面相对滑动将滑向何方,作用在此刚体表面的摩擦力方向必与其反向。

下面我们来看三个确定静摩擦力方向的实例。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d643cd59623ec610d46e9384ccc3ee3eb43d73e1a56fdfc8d25bb10128133122.jpg)


例一：车轮在刚性地面上纯滚动，如图6-7所示。为确定静摩擦力方向，先设想没有摩擦力，此时因水平方向无外力，质心将保持v运动，车轮的角速度也将保持不变，因为相对质心无力矩作用。因此，车轮仍保持关系 $v=R\omega$ 无相对滑动向前运动。由此判定静摩擦力为零。


图6-7


例二：判定汽车主动轮、被动轮所受静摩擦力方向，如图6-8所示。对于主动轮，因汽车发动机带动而产生转动，如果没有摩擦，将原地打滑，轮缘向后滑动。因此，主动轮不产生打滑现象，必须有向前的静摩擦车前进的动力。

力。这个力是推动汽车前进的动力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2b4dc73980260b0f5d1e6b15d1166f873ba6ab9b2acbe8abf6b6f73106de209b.jpg)



(a) 主动轮


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/20bed4cc1c067775e5de82675dba4c3fccb6354e76cc675c6cc62cfa68e6122a.jpg)



(b)被动轮



图6-8


对于被动轮，因主动能的推动，汽车得到速度，同时推动被动轮前进。若设想被动轮与地无摩擦，则其必向前滑动。因此，为使被动轮在地面滚动，必须有向后的摩擦力。这个力是阻力，它对汽车运动起阻碍作用。由于这个阻力与正压力成正比，因此在设计赛车时应尽量减少被动轮对地面的正压力。一般汽车前轮是被动轮，在设计赛车时，应尽量把车子重心移向后面的主动轮。当然被动轮对地面的正压力不能无限制减小。否则会无法控制前进方向。

例三：车轮在斜面上的纯滚动。图 6-9(a) 中已画出向上作纯滚动时静摩擦力的方向，这是因为，在车轮上滚时质心速度必减小，此时若无摩擦，转速不变，轮缘将向后滑动。因此，为保持纯滚动，静摩擦力必向上。如果车轮向下作纯滚动，质心速度必加快，若无摩擦，角速度不变，轮缘必向下滑动。因此，为保持纯滚动，静摩擦力方向还是向上，如图 6-9(b) 所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ce1db9f896ff05eb10be562463f1b0757754e79506bacace0042ac12cecd337b.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/9feb9d449ee09e9d30fcce323027f4ab38ca9f124d06b5d8bfe4fb3c2f8f0bfc.jpg)



(b)



图6-9


【练习6-13】一个半径为 $R$ 、质量为 $m$ 的均匀实心圆柱置于与水平面成 $\theta$ 角的一斜面上，如图6-练13(a)所示。令 $g$ 为重力加速度， $a$ 为圆柱轴线沿着斜面的加速度，圆柱和斜面之间的摩擦系数是 $\mu$ 。对于 $\theta$ 小于某一临界角 $\theta_{\mathrm{c}}$ 的条件下，这圆柱将沿斜面无滑动地滚下。

1) 临界角 $\theta_{\mathrm{c}}$ 是多大？

2）对于 $\theta < \theta_{\mathrm{c}}$ ，加速度 $a$ 是多少？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/9cf570bd3392f8a6290693ec7dd23851788bf88d4524a29418f97faa91b998f4.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/856f538fa3d07942b6da55f7e7edecd0b79f64f860471fbdb0a569d64af81bf4.jpg)



(b)



图6-练13


分析与解 1) 圆柱在斜面上纯滚动情形下, 质心运动方程和绕质心转动方程为 [图 6-练 13(b)]

$$
m g \sin \theta - f = m a\tag{①}
$$

$$
m g \cos \theta = N\tag{②}
$$

$$
f R = I \beta = \frac {1}{2} m R ^ {2} \beta\tag{③}
$$

纯滚动条件

$$
a = R \beta\tag{④}
$$

当 $\theta = \theta_{\mathrm{c}}$ 时，静摩擦力最大，即

$$
f = \mu N\tag{⑤}
$$

联立以上五个方程，并代入 $\theta = \theta_{\mathrm{c}}$ ，解得

$$
\tan \theta_ {\mathrm{c}} = 3 \mu \quad \text {即} \quad \theta_ {\mathrm{c}} = \arctan 3 \mu\tag{⑥}
$$

2) 当 $\theta < \theta_{c}$ 时，静摩擦力足以维持圆柱在斜面上的纯滚动。此时

$$
f <   \mu N\tag{⑦}
$$

联立方程①、③、④，解得

$$
a = \frac {2}{3} g \sin \theta\tag{⑧}
$$

讨论 在求解圆柱纯滚动线加速度 a 时, 利用了质心运动方程和绕质心转动方程。我们可以试用瞬时转轴 A, 并仿转动方程的形式写出绕瞬时转轴的转动方程

$$
M _ {A} = \frac {\mathrm{d} L _ {A}}{\mathrm{d} t} = I _ {A} \beta
$$

即

$$
m g \cdot R \sin \theta = \left(\frac {1}{2} m R ^ {2} + m R ^ {2}\right) \beta\tag{⑨}
$$

再利用式④(纯滚动条件),求出

$$
a = \frac {2}{3} g \sin \theta\tag{⑩}
$$

与式⑧相同。

两种方法得到相同的 a，后者只用了一个转动方程，显然更简捷。能否说明在刚体平面平行运动中绕瞬时转轴的转动方程形式与绕质心转动方程，或与惯性系中的转动方程形式确实应该一样呢？经研究发现，一般情况下，绕瞬时转轴的转动方程不能写成

$$
M = \frac {\mathrm{d} L}{\mathrm{d} t}\tag{⑪}
$$

只有在特定条件下,才可以写成上述形式。其原因是速度瞬心的速度尽量为零,但其加速度不为零。而本题2)小题正好满足这个特定条件。

这里所提及的特定条件可以用不同的语言叙述，限于篇幅，只得不加证明地选择其中一种写下。我们可以发现，这个速度瞬心在滚动刚体上和在静止空间中留下各自的轨迹，且两轨迹相切。如果刚体质心与速度瞬心的连线在运动中始终垂直于两瞬心轨迹的公切线（即为两瞬心轨迹的公法线，始终通过运动刚体的质心），那么绕瞬心转动方程就可以写成式⑪的形式。本例题正好满足此条件。

【练习6-14】光滑水平面上有两块平板 $A$ 和 $B$ , 质量均为 $M$ , 形状、大小完全相同。 $A$ 板以匀速率 $u = \sqrt{8gR}$ 向右运动。 $B$ 板上放着一个匀质薄圆筒, 半径为 $R$ , 质量也是 $M$ 。薄圆筒与两板间的摩擦系数 $\mu = 1/3$ 。薄圆筒与 $B$ 板最初处于静止状态, 且接触点离 $B$ 板左端距离为 $R$ , 如图6-练14(a)所示。某瞬时(记为 $t = 0$ ), $A$ 板与 $B$ 板发生完全非弹性碰撞。问: 自碰撞瞬时算起, 经过多长时间薄圆筒开始在板上作纯滚动?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ef480fa48e09ab71d0b2fc5f14c4dbfb88fafbf1c48c438bb6cd29a82315815a.jpg)



图6-练14


分析与解（i）A、B 碰撞阶段。因碰撞是完全非弹性的，所以碰后 A、B 两板具有共同的速度 $v_{0}$ ，而薄圆筒仍然不动。由动量守恒，有

$$
M u = 2 M v _ {0}
$$

得

$$
v _ {0} = \frac {1}{2} u = \sqrt {2 g R}
$$

（ii）薄圆筒在平板 B 上的滚动阶段。在 A、B 板碰后初始阶段，A、B 板作为整体向右作减速运动，而薄圆筒被 A、B 板带动，质心向右作加速运动，同时相对 A、B 板向左作加速滚动。

为了方便,在描述薄圆筒运动时,采用图6-练14(b)中固连在B板上的坐标系Oxy(非惯性系)。设薄圆筒中心在运动中的相对速度为 $v_{r}$ ,角速度为 $\omega$ ,板相对光滑水平面的加速度为a,分别写出薄圆筒在动系中的质心平动方程和绕质心转动方程,以及板在静系中的动力学方程,有

$$
M \frac {\mathrm{d} v _ {\mathrm{r}}}{\mathrm{d} t} = - F - M a\tag{①}
$$

$$
I _ {\mathrm{c}} \frac {\mathrm{d} \omega}{\mathrm{d} t} = F R\tag{②}
$$

$$
2 M a = F\tag{③}
$$

以上三个动力学方程,包含四个未知量 $(F、a、v_{r}、\omega)$ ,需补充一个方程。因为在进入纯滚动之前,薄圆筒与板有相对滑动,有

$$
F = \mu M g\tag{④}
$$

. 联立求解, 并注意 $\mu = 1/3, I_{\mathrm{C}} = MR^{2}$ , 初始条件: $t = 0$ 时, 有 $v_{\mathrm{r}}(0) = v_{0} = \sqrt{2gR}, \omega(0) = 0$ 。解得

$$
a = \frac {1}{6} g\tag{⑤}
$$

$$
v _ {\mathrm{r}} = \sqrt {2 g R} - \frac {1}{2} g t\tag{⑥}
$$

$$
R \omega = \frac {1}{3} g t\tag{⑦}
$$

利用薄圆筒在板上作纯滚动的条件,有

即

$$
v _ {\mathrm{r}} = R \omega
$$

$$
\sqrt {2 g R} - \frac {1}{2} g t = \frac {1}{3} g t
$$

解得

$$
t ^ {*} = t = \frac {6}{5 g} \sqrt {2 g R} = \frac {6 \sqrt {2}}{5} \sqrt {\frac {R}{g}} = 1. 7 0 \sqrt {\frac {R}{g}}\tag{⑧}
$$

自碰撞瞬时算起，经过时间 $t^*$ ，薄圆筒开始在板上作纯滚动。

此结果是否正确？应判定在 $t^{*}$ 时刻薄圆筒是否跑出 B 而到达 A。

下面计算薄圆筒到达两板连接处的时间 $t_1$ 。利用方程⑥，有

$$
\mathrm{d} x _ {c} = v _ {\mathrm{r}} \mathrm{d} t
$$

得到

$$
\sum_ {0} ^ {R} \mathrm{d} x _ {\mathrm{C}} = \sum_ {0} ^ {t _ {1}} \left(\sqrt {2 g R} - \frac {1}{2} g t\right) \mathrm{d} t \quad \text {即} \quad R = \sqrt {2 g R} t _ {1} - \frac {1}{4} g t _ {1} ^ {2}
$$

从中解得合理解(较大的解是冲过两板交线又返回的解,不合理)

$$
t _ {1} = 2 (\sqrt {2} - 1) \sqrt {\frac {R}{g}} = 0. 8 2 8 \sqrt {\frac {R}{g}} <   t ^ {*}\tag{⑨}
$$

这说明，薄圆筒尚未开始作纯滚动时，已离开 B 板到达 A 板。此后 B 板因不受水平阻力作用作匀速向右运动，而 A 板仍因受水平阻力而减速运动，A、B 板分离。因此，前面所写的 A、B 板不分离时的方程③已不成立。所得的方程⑤、⑥、⑦全不成立，需重解。

A、B 分离后，初始条件可用 $t_{1}$ 代入式⑥、⑦，得到

$$
v _ {\mathrm{r}} \left(t _ {1}\right) = \sqrt {2 g R} - \frac {1}{2} g t _ {1} = \sqrt {g R}\tag{⑩}
$$

$$
\omega \left(t _ {1}\right) = \frac {g}{3 R} t _ {1} = \frac {2 (\sqrt {2} - 1)}{3 R} \sqrt {\mathrm{g} R}\tag{⑪}
$$

（iii）薄圆筒在 $A$ 板上滚动阶段。薄圆筒的动力学方程仍为式①、②，即

$$
M \frac {\mathrm{d} v _ {\mathrm{r}}}{\mathrm{d} t} = - F - M a\tag{①}
$$

$$
I _ {\mathrm{c}} \frac {\mathrm{d} \omega}{\mathrm{d} t} = F R\tag{②}
$$

板的动力学方程改为(只有 A 板)

$$
M a = F\tag{⑫}
$$

$$
f = \mu M g\tag{④}
$$

其中 $\mu = \frac{1}{3}, I_{\mathrm{C}} = MR^2$ ，并利用 $t_1 = 2(\sqrt{2} - 1)\sqrt{\frac{R}{g}}$ 和初始条件式⑩、⑪，联立求解，得到

$$
a = \mu g = \frac {1}{3} g.\tag{⑬}
$$

$$
v _ {\mathrm{r}} (t) = - \frac {2}{3} g t + \frac {4 \sqrt {2} - 1}{3} \sqrt {g R}\tag{⑭}
$$

$$
\omega (t) = \frac {g}{3 R} t\tag{⑮}
$$

利用纯滚动条件

$$
v _ {1} (t) = R \omega (t) \quad \text {即} \quad - \frac {2}{3} g t + \frac {4 \sqrt {2} - 1}{3} \sqrt {g R} = \frac {1}{3} g t
$$

解得

$$
t = t _ {2} = \frac {4 \sqrt {2} - 1}{3} \sqrt {\frac {R}{g}}
$$

这个 $t_2$ 就是从 $A, B$ 发生碰撞的瞬时算起，到薄圆筒开始作纯滚动所经历的时间。

## 6.4 有心力场

## 6.4.1 有心力场中的基本方程

质点在运动过程中受到的某个力始终通过某固定点，则此力为有心力，此固定点称为力心。由于许多场合下有心力大小只与离力心的距离 r 有关，而与空间方位无关，因此有心力常表为

$$
\boldsymbol {F} = f (r) e _ {r}\tag{6.50}
$$

其中 $e_r = r / r$ 。当 $f(r) > 0$ 时，为斥力；当 $f(r) < 0$ 时，为引力。

质点在有心力场中运动受力对力心的力矩始终为零，所以角动量 L 守恒，又由于

$$
\boldsymbol {r} \cdot \boldsymbol {L} = \boldsymbol {r} \cdot (\boldsymbol {r} \times \boldsymbol {p}) = 0, \quad \boldsymbol {v} \cdot \boldsymbol {L} = 0
$$

其中 r 是取力心为原点，运动质点的位矢。所以角动量垂直于 r 和 p 组成的平面。质点运动被限制在通过力心并垂直于 L 的一个平面内，我们在此平面内讨论质点在有心力场中的运动，且为了方便，采用极坐标，取力心为原点。径向动力学方程和横向动力学方程分别写为

$$
m \left(\ddot {r} - r \dot {\theta} ^ {2}\right) = f (r)\tag{6.51}
$$

$$
m \left(r \ddot {\theta} + 2 \dot {r} \dot {\theta}\right) = 0\tag{6.52}
$$

方程(6.52)可改写为

$$
\frac {1}{r} \frac {\mathrm{d}}{\mathrm{d} r} (m r ^ {2} \dot {\theta}) = 0
$$

则

$$
m r ^ {2} \dot {\theta} = L \quad (\text {常量})\tag{6.53}
$$

即角动量大小为一个常量。再由质点位矢在 $\mathrm{dt}$ 时间内扫过面积的表达式

$$
\mathrm{d} A = \frac {1}{2} r (r \mathrm{d} \theta) = \frac {1}{2} r ^ {2} \dot {\theta} \mathrm{d} t
$$

知

$$
\frac {\mathrm{d} A}{\mathrm{d} t} = \frac {1}{2} r ^ {2} \dot {\theta} = \frac {L}{2 m}\tag{6.54}
$$

即,矢径在单位时间内扫过的面积为恒量,这就是万有引力问题中的开普勒第二定律,它与有心力的具体形式无关。

如果上述有心力函数 $f(x)$ 满足可积条件，即 $-f(x)\mathrm{d}r = \mathrm{d}U(r)$ ，则存在势能 $U(r)$ 。于是极坐标中机械能守恒方程可以写为

$$
\frac {1}{2} m \left(\dot {r} ^ {2} + r ^ {2} \dot {\theta} ^ {2}\right) + U (r) = E\tag{6.55}
$$

以上角动量 L、机械能 E 均为常量，由初始条件确定。两个运动积分关系式(6.53)、(6.55)可以代替运动方程(6.51)、(6.52)，作为求解有心力场问题的基本方程。

如果从方程(6.53)解出 $\dot{\theta}$ ，代入方程(6.51)，得到

$$
m \ddot {r} - \frac {L ^ {2}}{m r ^ {3}} = f (r)\tag{6.56}
$$

原则上，可以由此解出 $r = r(t)$ ，然后代入方程(6.53)便可解出 $\theta = \theta(t)$ ：

$$
\sum \mathrm{d} \theta = \sum \frac {L}{m r ^ {2}} \mathrm{d} t\tag{6.57}
$$

## 6.4.2 有效势能

如果改写方程(6.56)为

$$
m \ddot {r} = f (r) + \frac {L ^ {2}}{m r ^ {3}}\tag{6.58}
$$

可以看出右边第二项是惯性离心力。利用第5章式(5.20)，惯性离心力对应的离心势能可表示为

$$
U _ {\mathrm{cf}} (r) = \sum_ {r} ^ {\infty} \frac {L ^ {2}}{m r ^ {3}} \mathrm{d} r = \frac {L ^ {2}}{2 m r ^ {2}}\tag{6.59}
$$

因此，机械能守恒可表示为

$$
\frac {1}{2} m \dot {r} ^ {2} + V _ {\text { eff }} (r) = E\tag{6.60}
$$

其中 $V_{eff}$ 称为有效势能, 可表示为

$$
V _ {\mathrm{eff}} (r) = U (r) + U _ {\mathrm{cf}} (r) = U (r) + \frac {L ^ {2}}{2 m r ^ {2}}\tag{6.61}
$$

有效势能的引入可以把质点的二维平面运动用一个等效的一维运动代替。利用方程(6.60)只需对时间求一次积分便可得到 $r = r(t)$ 。而且可以利用有效势能和 $r$ 的关系讨论质点运动的范围、平衡时(代表作圆周运动)的位置(确定圆周运动半径)以及在平衡位置附近的径向小振动。以上种种可以理解成引入有效势能的理由。

在 $U(r) = -\alpha / r$ (其中 $\alpha$ 为常量) 的情况下, 有效势能随 r 的变化关系如图 6-10 所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/49853ed150ab768e5eca28832be6da45f821dc85c4b16da0ffdd2c1f364c416d.jpg)


对此曲线的说明：


图6-10


（i）这里只考虑 $L \neq 0$ 的情况，因为 $L = 0$ 代表经过力心的直线运动。

（ii）设有效势能 $V_{\mathrm{eff}}(r)$ 曲线最低点对应于 $r = r_0$ ，它是 $\frac{\mathrm{d}V_{\mathrm{eff}}(r)}{\mathrm{d}r} = 0$ 的根，即满足

$$
- f (r _ {0}) - \frac {L ^ {2}}{m r _ {0} ^ {3}} = 0
$$

这也是方程(6.58)中 $\ddot{r} = 0$ 的结论。那么 $r = r_0, \dot{\theta} = \frac{L}{mr_0^2}$ 是质

点运动的一个特解,它对应于质点作圆周运动,相应的总机械能为 $E_{min}$ 。

（iii）假设质点在径向受到小扰动，如果质点保持在圆轨道附近运动而不会远离。我们便说，这个圆形轨道是稳定的，即对 $r$ 而言，只在 $r = r_0$ 附近变化。这个圆形轨道的稳定性取决于 $\frac{\mathrm{d}^2V_{\mathrm{eff}}(r)}{\mathrm{d}r^2}\Big|_{r = r_0} = V_{\mathrm{eff}}''(r_0)$ 的正负号，如果是正号，则轨道是稳定的。可以证明（参阅第8章习题8-11），在轨道稳定条件下，微幅振动频率为

$$
\omega_ {r} = \sqrt {\frac {V _ {\mathrm{eff}} ^ {\prime \prime} (r _ {0})}{m}}
$$

这个结果相当于把 $r = r_0$ 邻近的 $V_{\mathrm{eff}}(r)$ 曲线用抛物线(图中虚线)作近似得到。

设质点沿 $r = r_0$ 作圆周运动 $(E = E_{\mathrm{min}})$ 时，受到径向冲击而得一个小的径向速度分量，于

是质点的能量 E 将大于 $E_{\min}$ ，但因动量矩（角动量）L 未变，所以 $V_{\mathrm{eff}}(r)$ 曲线未变。设在图 6-10 中此时水平线 E 与曲线 $V_{\mathrm{eff}}(r)$ 在 $r = r_{1}$ 和 $r = r_{2}$ 处相交，因为 $\frac{m\dot{r}^{2}}{2}$ 不能小于零，这就限制了 r 只能在 $r_{1} \leqslant r \leqslant r_{2}$ 范围内变化，相应的质点轨迹的可能情形如图 6-11(a)、(b) 所示。

下面给出质点由近心点 $M_{1}(r=$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/47cd517c2cf45819bf45cc0e7a1ba53022f48a4a904d4a84a9af53fddc2c06a2.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/edd7504def28e9a3c01d7d0af1a513c8158091573299809c7822e6e561ead131.jpg)



(b)



图6-11


$r_{1}$ 到远心点 $M_{0}(r=r_{2})$ 所需时间的形式解。利用方程(6.60)，得

$$
\Delta t = \sqrt {\frac {m}{2}} \sum_ {r _ {1}} ^ {r _ {2}} \frac {\mathrm{d} r}{\sqrt {E - V _ {\mathrm{eff}} (r)}}\tag{6.62}
$$

$\left[\text{若 } r_1, r_2 \text{ 与 } r_0 \text{ 相差极微小, 此时 } \Delta t \text{ 就是微幅振动的半周期, 即 } \Delta t = \frac{\pi}{\omega_r} = \pi \sqrt{\frac{m}{V_{\mathrm{eff}}''(r_0)}}\right]$ 在这段时间内, 矢径转过的角度 $\angle M_0 OM_1$ , 可利用 $\dot{\theta} = L / (mr^2)$ 求出, 即

$$
\Delta \theta = \sqrt {\frac {L ^ {2}}{2 m}} \sum_ {r _ {1}} ^ {r _ {2}} \frac {\mathrm{d} r}{r ^ {2} \sqrt {E - V _ {\text { eff }} (r)}}\tag{6.63}
$$

如果这个 $\Delta \theta$ 刚好等于 $\pi$ , 那么当质点到达下一个远心点 $M_2$ 时, 将与 $M_0$ 重合, 轨道封闭。这样的轨道运行一周时间为 $2\Delta t$ (等于一个周期)。如果 $\Delta \theta$ 接近 $\pi$ , 但不等于 $\pi$ , 则在绕一圈以后远心点将进动一个角度 $\angle M_0OM_2 = 2(\Delta \theta - \pi)$ 。当 $\Delta \theta > \pi$ 时为正进动, 当 $\Delta \theta < \pi$ 时为负进动。

（iv）如果质点的能量 $E^{\prime}$ 足够大，如图6-10中所示，则方程 $V_{\mathrm{eff}}(r) = E^{\prime}$ 只可能有一个根 $r_1$ ，此时 $\pmb{r}$ 的变化只受 $r\geqslant r_1$ 的限制，对应的轨道将延伸到无限远处，不再有界，更不封闭。

【练习 6-15】质量为 m 的小球，在光滑水平面上用原长为 $r_{0}$ 、弹性系数为 k 的弹簧与平面上固定点 O 相连，如图 6-练 15 所示。小球作半径为 R 的匀速圆周运动。某瞬时，小球受到沿径向的很小的冲击，求以后小球径向微幅振动的角频率。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/207b352b9c70972daf89b12ae55ac2258bcb24f39708f9615e06aae8d543b0bf.jpg)


分析与解 这里采用有效势能的方法求解。

先设法写出有效势能

$$
V _ {\mathrm{eff}} (r) = U (r) + \frac {L ^ {2}}{2 m r ^ {2}}
$$

图6-练15

① 

小球运动中受到的有心力为弹性力 $F(r)$ ，有

$$
F (r) = - k (r - r _ {0})
$$

负号代表这个力指向圆心。它的势能

$$
U (r) = \frac {1}{2} k (r - r _ {0}) ^ {2}\tag{②}
$$

系统角动量可以用受冲击前的值写出(径向冲击力不改变系统角动量),有

$$
L = m R u\tag{③}
$$

其中 u 是未受冲击前小球圆周运动速率, 它满足

$$
m \frac {u ^ {2}}{R} = k (R - r _ {0})
$$

解得

$$
u ^ {2} = \frac {k R (R - r _ {0})}{m}\tag{④}
$$

将式②、③、④分别代入式①，得有效势能表达式

$$
V _ {\mathrm{eff}} (r) = \frac {1}{2} k (r - r _ {0}) ^ {2} + \frac {1}{2 m r ^ {2}} m ^ {2} R ^ {2} \cdot \frac {k R (R - r _ {0})}{m} = \frac {1}{2} k (r - r _ {0}) ^ {2} + \frac {k R ^ {3} (R - r _ {0})}{2 r ^ {2}}
$$

$$
V _ {\mathrm{eff}} ^ {\prime} (r) = k \left(r - r _ {0}\right) - \frac {k R ^ {3} \left(R - r _ {0}\right)}{r ^ {3}}
$$

$$
V _ {\mathrm{eff}} ^ {\prime \prime} (R) = k + \frac {3 k R ^ {3} (R - r _ {0})}{r ^ {4}} \Big | _ {r = R} = k + 3 k \left(1 - \frac {r _ {0}}{R}\right) = k \left(4 - \frac {3 r _ {0}}{R}\right)
$$

小球微幅振动的角频率为

$$
\omega_ {r} = \sqrt {\frac {V _ {\text { eff }} ^ {\prime \prime} (R)}{m}} = \sqrt {\frac {k}{m} \left(4 - \frac {3 r _ {0}}{R}\right)}
$$

## 6.5 万有引力

万有引力定律的发现是人类探索自然界奥秘历史进程中最为光辉灿烂的成就之一，对物理学乃至整个自然科学的发展产生了极其深远的影响。与此同时，人们不免对于大自然能够如此完整而普遍地遵循简单的引力定律感到惊讶！

众所周知，引力定律告诉我们宇宙万物之中，每个物体都以一定的力吸引着周围其它物体，这个力正比于两物体(质点)的质量，反比于两物体(质点)间距离的平方，用公式表示其大小为

$$
F = G \frac {m m ^ {\prime}}{r ^ {2}}\tag{6.21}
$$

其中 $G$ 为万有引力常数， $G = 6.670 \times 10^{-11}$ 牛顿·米²/千克²。只要有足够的数学知识，如果把它与牛顿第二定律合起来，那么就可以讨论经典引力理论中引力作用下物体运动的全部结论。

人类探求星体运行规律的强烈欲望，促使长期以来对天体进行了详尽的观测，记录了大量数据，提出了各种各样的学说，直至15世纪后期，最终确立了哥白尼的日心说。在此之前，在行星到底是不是围绕太阳运行这一问题上有过激烈的争论。当时丹麦的天文学家第谷提出一个想法，他认为：如果能够足够精确地测得行星在天空中的实际位置，那么有关行星运动的争论或许就会得到解决。他主张，要想发现什么东西，仔细地去做一些实验比进行无休止的哲学争辩要好得多。据此，第谷在哥本哈根附近的希恩岛上的天文台里，花了整整20多年的时间进行观测，编制了篇幅庞大、高度精确的星表。第谷死后，其助手开普勒(数学家)对星表进行了整理研究。从这些数据中，开普勒发现了涉及行星运动的极其优美、又十分简洁的开普勒三定律。

开普勒的成功，使他十分兴奋。但是当时他还不知道这三条定律中隐含着更加普遍、更加简洁的万有引力定律。最终牛顿把它揭示出来了。

## 6.5.1 开普勒三定律

开普勒首先发现,每个行星都沿椭圆轨道绕太阳运行,而太阳处在椭圆的一个焦点上。其次,开普勒发现行星并不以均匀速率绕太阳运动,接近太阳时跑得快,远离太阳时跑得慢。确切地说,若以太阳为坐标原点,行星所在位置的矢径在相同的时间内扫过的面积相等。开普勒第三定律与前两条不同,它不是只涉及单独一颗行星,而是涉及太阳周围不同行星不同轨道之间的一种关系。它指出,如果把任意两颗行星的轨道周期和轨道大小进行比较,则周期的平方与轨道半长轴的三次方成正比。如果行星作圆周运动(实际上,许多行星轨道近似圆轨道),那么绕圆轨道周期的平方将与半径的三次方成正比。

开普勒三定律归纳为：

(1) 行星沿椭圆轨道绕太阳运行, 太阳位于椭圆的一个焦点上。

(2) 从太阳画到行星的矢径，在相等的时间间隔内扫过相等的面积。

(3) 行星绕太阳运行周期的平方正比于各行星轨道半长轴的立方： $T^{2} \propto a^{3}$ 。

这三条定律分别称为轨道定律、面积定律和周期定律。

【练习 6-16】直到牛顿最终得到万有引力定律表达式之前，人们已经认识到，物体之间存在引力，太阳的引力决定了行星运动。进一步，牛顿认为物体间的引力是万有的、普适的、统一的，即一切物体之间都存在这种引力作用，称为万有引力。牛顿指出，地上物体的运动规律与天上月亮运动的规律实质上是一样的。这个结论纠正了亚里士多德关于天上运动和地面运动是本质不同的两类运动的错误观念。

假设月亮绕地球运动轨道是一个圆轨道,试利用开普勒定律(即第二、第三定律)导出牛顿万有引力定律。

分析与解 由于地球质量远大于月亮质量,暂且认为地球不动,月亮绕地球作圆周运动,根据开普勒第二定律,月亮必作匀速圆周运动,向心加速度

$$
a = \frac {v ^ {2}}{r}
$$

其中 v 是月亮的速率, r 是圆轨道半径。根据开普勒第三定律, 月亮运动周期 T 满足

$$
T \propto r ^ {3 / 2}
$$

又注意到

$$
v = \frac {2 \pi r}{T}
$$

所以

$$
v \propto \frac {r}{r ^ {3 / 2}} = \frac {1}{r ^ {1 / 2}}
$$

代入向心加速度表达式, 得

$$
a \propto \frac {1}{r ^ {2}}
$$

或

$$
F = m _ {\text {月}} a \propto \frac {m _ {\text {月}}}{r ^ {2}}
$$

其中 $m_{月}$ 是月亮的质量。取比例系数为 k，写成等式

$$
F = m _ {\text { 月 }} \frac {k}{r ^ {2}} = F _ {\text { 地 } \rightarrow \text { 月 }}
$$

显然，k 应取决于地球的性质， $F_{地 \rightarrow 月}$ 指地球对月亮的引力。

根据万有引力的普适性,月亮对地球的引力应当有如下形式

$$
F _ {\text {月} \rightarrow \text {地}} = m _ {\text {地}} \frac {k ^ {\prime}}{r ^ {2}}
$$

其中 $k^{\prime}$ 取决于月亮的性质。再根据牛顿第三定律， $F_{\text{地} \to \text{月}}$ 与 $F_{\text{月} \to \text{地}}$ 大小相等，即

$$
\frac {k}{k ^ {\prime}} = \frac {m _ {\text {地}}}{m _ {\text {月}}}
$$

因此，有

$$
k = G m _ {\text {地}}, \quad k ^ {\prime} = G m _ {\text {月}}
$$

两式 $(F_{\text{地} \to \text{月}}$ 和 $F_{\text{月} \to \text{地}})$ 统一写为

$$
F = G \frac {m _ {\text {地}} m _ {\text {月}}}{r ^ {2}}
$$

利用牛顿提出的引力的普适性,任何两个分别具有质量 $m_{1}$ 和 $m_{2}$ 、相距 r 的质点之间的引力,总是沿着两质点连线方向,其大小为

$$
F = G \frac {m _ {1} m _ {2}}{r ^ {2}}
$$

式中 $G$ 是对所有质点都具有相同数值的普适常数（万有引力常数）。这就是牛顿万有引力定律。

【练习 6-17】 牛顿证明了:一个质量均匀分布的球壁状物质层,对放在其内部区域的质点不产生重力作用(即质点受此均匀球壁状物质层引力的合力为零),而对放置在其外部的质点则产生引力作用,而且其作用就像是整个球壁层的质量都集中在它的几何中心一样。

由此结论还可推得:一个质量球对称分布的球形物体(质量均匀分布的球体是其中一特例),对放在其内部离球心距离为 $r(r$ 小于球半径)的质点的重力作用等于球体中离球心相距 r 的球体内的质量对质点的合引力作用,而其作用就像是半径为 r 的球的那部分质量都集中在它的几何中心一样。离球心相距大于 r 的球体内的质量对质点的合引力作用为零。对放置在整个球外部的质点产生的引力作用就像是整个球体的质量集中在它的几何中心一样。

我们在此要求证明质量均匀分布的球壁状物质层对放置在球内任一点处的质点的合引力为零。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2bdcea2ae385f1e0806ca029d97675ceb783f407b3872c58778b0a07b98b37fc.jpg)



图6-练17


如图 6-练 17 所示, 质量为 M、半径为 R 的匀质薄球壳内任意一点 P 处有一点质量 m。以 P 为顶点作两对顶的很小的小圆锥, 它们在球壳面上分别截得很小的面积元 $\Delta A_{1}$ 、 $\Delta A_{2}$ 。试证:

1）两小面积元 $\Delta A_{1}$ 、 $\Delta A_{2}$ 的质量元对 P 点处点质量 m 所施引力之和为零；

2）整个球壳对壳内任意一点处的质点的合引力为零（牛顿方法）；

$(r<R)$ 处的点质量 m 的引力大小。

3) 求匀质球体(质量为 M、半径为 R)对球内离球心 r

分析与解 1）设对顶小圆锥在薄球壳上截得的小面元离 P 点的距离分别为 $r_{1}$ 、 $r_{2}$ （由于面元很小， $\Delta A_{1}$ 上任一点离 P 点距离可以认为都是 $r_{1}$ ；小面元 $\Delta A_{2}$ 也类似），令小面元的外法向为其方向。过小面元 $\Delta A_{1}$ 、 $\Delta A_{2}$ 中心、球心 O 作一平面，与薄球壳截得半径为 R 的大圆， $r_{1}$ 、 $r_{2}$ 必在此圆面上。小面元 $\Delta A_{1}$ 、 $\Delta A_{2}$ 的外法向都是球的径向，它们与 $r_{1}$ 、 $r_{2}$ 的夹角相等，设为 $\varphi$ ；过 $\Delta A_{1}$ 中心作一垂直于 $r_{1}$ 的截面（法向与 $r_{1}$ 一致），截小圆锥得小面元 $\Delta A_{1}^{\prime}$ ，同样，

过 $\Delta A_{2}$ 中心截得小面元 $\Delta A_2^{\prime}$ , 有关系

$$
\frac {\Delta A _ {1} ^ {\prime}}{\Delta A _ {2} ^ {\prime}} = \frac {r _ {1} ^ {2}}{r _ {2} ^ {2}}\tag{①}
$$

又因为

$$
\Delta A _ {1} = \frac {\Delta A _ {1} ^ {\prime}}{\cos \varphi}, \quad \Delta A _ {2} = \frac {\Delta A _ {2} ^ {\prime}}{\cos \varphi}\tag{②}
$$

代入式①, 得

$$
\frac {\Delta A _ {1}}{\Delta A _ {2}} = \frac {r _ {1} ^ {2}}{r _ {2} ^ {2}}\tag{③}
$$

因匀质薄球壳有

$$
\frac {\Delta m _ {1}}{\Delta m _ {2}} = \frac {\Delta A _ {1}}{\Delta A _ {2}}\tag{④}
$$

所以

$$
\frac {\Delta \dot {m} _ {1}}{\Delta m _ {2}} = \frac {r _ {1} ^ {2}}{r _ {2} ^ {2}}\tag{⑤}
$$

两面元的质量 $\Delta m_{1},\Delta m_{2}$ 对 $P$ 点质量 $m$ 的引力分别为

$$
f _ {1} = \frac {G \triangle m _ {1} \cdot m}{r _ {1} ^ {2}}, \quad f _ {2} = \frac {G \triangle m _ {2} \cdot m}{r _ {2} ^ {2}}
$$

利用式⑤得 $f_{1}=f_{2}$ ，而方向相反，所以合引力为零。

2）过 P 点作许多对顶小圆锥，把匀质薄球壳分成许多对 $\Delta A_{1}$ 、 $\Delta A_{2}$ （全部分完），每一对质量元对点质量 m 的合引力都为零，所以整个薄球壳对 P 点处的点质量 m 的合引力为零。

由于 P 点在薄球壳内是任意选取的, 所以不管质量为 m 的质点放在球内何处, 结论相同, 即匀质薄球壳内任意一点引力场强均为零。

3）设匀质球体内有一质点，质量为 m，离球心距离为 r。设想，球体内离球心大于 r 部分分成许许多多很薄的匀质薄球壳，而每个匀质薄球壳对 r 处的点质量 m 的合引力为零。所以匀质球体内离球心大于 r 部分对 r 处点质量的合引力为零。而球体内离球心小于 r 部分可以等价于球心处的一个质量为 $Mr^{3}/R^{3}$ 的质点对 m 产生的引力，其大小为

$$
f = \frac {G M m}{R ^ {3}} r\tag{⑥}
$$

这个力与 r 成正比,指向球心。

说明 关于引力势能。一个质量均匀分布的球壁状物质层，总质量为 M，半径为 R，对放置在球外距球心 $r (>R)$ 处、质量为 m 的质点，相互作用的引力势能为

$$
E _ {\mathrm{p}} = - G \frac {M m}{r} (r > R)\tag{⑦}
$$

就像球壁质量 M 全部集中在球心一样。面对放置在球内的质点(质量为 m)，相互作用的引力势能为一常量等于质点放置在球表面时的势能，即

$$
E _ {\mathrm{p}} = - G \frac {M m}{R} (r \leqslant R)\tag{⑧}
$$

一个质量球对称分布的球形物体(质量均匀分布的球体是其中一特例), 总质量为 M, 半径为 R, 对放置在球外距球心 $r (>R)$ 处的质点(设质量为 m), 相互作用的引力势能为

$$
E _ {\mathrm{p}} = - G \frac {M m}{r} (r \geqslant R)\tag{⑨}
$$

就像球体质量 M 全部集中在球心一样。

【练习6-18】从地球表面向火星发射火星探测器。设地球和火星都在同一平面上绕太阳作圆周运动。火星轨道半径 $R_{\mathrm{M}}$ 为地球轨道半径 $R_{\mathrm{E}}$ 的1.500倍。简单而又比较节省能量的发射过程可分为两步进行：第一步，在地球表面用火箭对探测器进行加速，使之获得足够的动能，从而脱离地球引力作用成为一个沿地球轨道运行的人造卫星。第二步是在适当时刻点燃与探测器连在一起的火箭发动机，在短时间内对探测器沿原方向加速，使其速度数值增加到适当值，从而使得探测器沿着一个与地球轨道及火星轨道分别在长轴两端相切的半个椭圆轨道射到火星上，如图6-练18(a)所示。问：

1）为使探测器成为沿地球轨道运行的人造卫星，必须加速探测器，使之在地面附近获得多大的速度(相对于地球)?

2）当探测器脱离地球并沿地球公转轨道稳定运行后，在某年3月1日零时测得探测器与火星之间的角距离为 $60^{\circ}$ ，如图6-练18(b)所示。问应在何年何月何日点燃探测器上的火箭发动机方能使探测器恰好落在火星表面？（时间计算仅需精确到日）已知地球半径 $R_{E}=6.4\times10^{6}m$ ，重力加速度g可取 $9.8m/s^{2}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0bdfd8ebdfd1ec939f122dd3f0fdb70afb6bbcc4c26a70ff6612c3268ad8816a.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/dbda299db4c79b20a65bcc8ecbe27f6166a94838ab2894b8c968a4dc69a5d6bb.jpg)



(b)



图6-练18


分析与解一 1）当探测器脱离地球引力作用成为沿地球轨道运动的人造卫星时，可以认为探测器相对地球的速度为零，探测器以与地球相同的速度和轨道绕日作圆周运动。因此，探测器在地面附近应获得的速度为

$$
v = \sqrt {\frac {2 G M _ {\mathrm{E}}}{R _ {\mathrm{E}}}} = \sqrt {2 g R _ {\mathrm{E}}} = 1. 1 2 \times 1 0 ^ {4} (\mathrm{m/s})
$$

这就是为了摆脱地球引力，地面上应具有的第二宇宙速度。

2）为使探测器沿椭圆轨道到达与火星轨道的相切点时，火星恰好运行到这一点，必须选择适当时机点燃火箭发动机。为此，需要求出几个物理量：

（i）探测器(或地球)在地球公转轨道上运动周期

$$
T _ {\mathrm{d}} = T _ {\mathrm{E}} = 3 6 5 (\text {天})
$$

以及对应的角速度

$$
\omega_ {\mathrm{d}} = \omega_ {\mathrm{E}} = \frac {3 6 0 ^ {\circ}}{3 6 5 \text {天}} = 0. 9 8 6 ^ {\circ} / \text {天}
$$

（ii）火星公转周期 $T_{\mathrm{M}}$ 和角速度 $\omega_{\mathrm{M}}$ ，易知

$$
T _ {\mathrm{M}} = 3 6 5 \sqrt {(1 . 5) ^ {3}} = 3 6 5 \times 1. 8 4 = 6 7 1 (\text {天})
$$

$$
\omega_ {\mathrm{M}} = \frac {3 6 0 ^ {\circ}}{6 7 1 \text {天}} = 0. 5 3 7 ^ {\circ} / \text {天}
$$

（iii）探测器在椭圆轨道上的运行周期 $T_{d}^{\prime}$ 。

探测器的椭圆轨道半长轴为

$$
\frac {R _ {\mathrm{E}} + R _ {\mathrm{M}}}{2} = 1. 2 5 R _ {\mathrm{E}}
$$

所以

$$
T _ {\mathrm{d}} ^ {\prime} = 3 6 5 \sqrt {(1 . 2 5) ^ {3}} = 3 6 5 \times 1. 4 0 = 5 1 0 (\text {天})
$$

因此，探测器从点燃火箭发动机至到达火星所需时间为

$$
\frac {1}{2} T _ {\mathrm{d}} ^ {\prime} = 2 5 5 (\text {天})
$$

（iv）探测器运行至火星的255天内，火星运行的角距离为

$$
\omega_ {\mathrm{M}} \cdot \frac {1}{2} T _ {\mathrm{d}} ^ {\prime} = 0. 5 3 7 ^ {\circ} / \text {天} \times 2 5 5 \text {天} = 1 3 7 ^ {\circ}
$$

为了使探测器到达火星轨道时,正好射到火星上,那么探测器在椭圆轨道近日点点燃火箭发动机时,火星应在其远日点的切点之前137°处,也即探测器点燃发动机时,与火星的角距离应为

$$
1 8 0 ^ {\circ} - 1 3 7 ^ {\circ} = 4 3 ^ {\circ}
$$

但是, 已知某年 3 月 1 日零时探测器与火星的角距离为 $60^{\circ}$ (火星在前, 探测器在后), 为使其角距离成为 $43^{\circ}$ , 必须等待一段时间, 设为 $t$ 天, 使二者达到角距离 $43^{\circ}$ 的合适位置。 $t$ 满足

$$
6 0 ^ {\circ} - 4 3 ^ {\circ} = (\omega_ {\mathrm{d}} - \omega_ {\mathrm{M}}) t \quad \text {即} \quad t = \frac {6 0 ^ {\circ} - 4 3 ^ {\circ}}{\omega_ {\mathrm{d}} - \omega_ {\mathrm{M}}} = \frac {1 7}{0 . 4 4 9} = 3 7. 8 \approx 3 8 (\text {天})
$$

因此点燃火箭发动机的时刻应为当年的3月1日之后38天，即同年的4月7日。

分析与解二 2)为使探测器沿椭圆轨道到达与火星轨道的相切点时,火星恰好运行到这一点,必须选择适当时机点燃火箭发动机。

首先应算出探测器在椭圆轨道上的运动周期 $T_{d}^{\prime}$ 。利用开普勒第三定律，与地球圆轨道周期 $T_{E}$ 比较：

$$
\left(\frac {T _ {\mathrm{d}} ^ {\prime}}{T _ {\mathrm{E}}}\right) ^ {2} = \left[ \frac {\frac {1}{2} (R _ {\mathrm{E}} + 1 . 5 R _ {\mathrm{E}})}{R _ {\mathrm{E}}} \right] ^ {3} = \left(\frac {2 . 5}{2}\right) ^ {3}
$$

得

$$
T _ {\mathrm{d}} ^ {\prime} = T _ {\mathrm{E}} \left(\frac {2 . 5}{2}\right) ^ {3 / 2} = T _ {\mathrm{E}} \left(\frac {5}{4}\right) ^ {3 / 2}\tag{①}
$$

然后,再次利用开普勒第三定律于地球和火星两圆轨道,在圆轨道下,可把周期改用角速度,即

$$
\left(\frac {\omega_ {\mathrm{E}}}{\omega_ {\mathrm{M}}}\right) ^ {2} = \left(\frac {R _ {\mathrm{M}}}{R _ {\mathrm{E}}}\right) ^ {3} = \left(\frac {3}{2}\right) ^ {3}
$$

其中 $R_{\mathrm{M}}$ 和 $R_{\mathrm{E}}$ 分别为火星、地球绕太阳运动圆半径，并利用了已知条件 $R_{\mathrm{M}} / R_{\mathrm{E}} = 1.500$ 。由

此得

$$
\omega_ {\mathrm{M}} = \omega_ {\mathrm{E}} \Big (\frac {2}{3} \Big) ^ {3 / 2}\tag{②}
$$

$$
\omega_ {\mathrm{E}} - \omega_ {\mathrm{M}} = \left[ 1 - \left(\frac {2}{3}\right) ^ {3 / 2} \right] \omega_ {\mathrm{E}}\tag{③}
$$

当探测器沿椭圆运动半个周期时，火星绕太阳转过角度为 $\theta_{\mathrm{M}}$ ，有

$$
\theta_ {\mathrm{M}} = \omega_ {\mathrm{M}} \frac {1}{2} T _ {\mathrm{d}} ^ {\prime} = \omega_ {\mathrm{E}} \left(\frac {2}{3}\right) ^ {3 / 2} \frac {1}{2} T _ {\mathrm{E}} \left(\frac {5}{4}\right) ^ {3 / 2} = \pi \left(\frac {5}{6}\right) ^ {3 / 2}\tag{④}
$$

因此，为使探测器到达火星轨道时，正好射到火星上，那么探测器在椭圆轨道近日点点燃火箭发动机时，要求火星离远日点的切点之前角度为 $\theta_{\mathrm{M}}$ 处。而在3月1日零时，火星离该切点之前角度为 $\pi -\pi /3 = 2\pi /3$ 。所以需等待一段时间，使 $2\pi /3$ 逐渐变大，达 $\theta_{\mathrm{M}}$ 。设需等待的时间为 $t$ ，且因为 $\theta_{\mathrm{M}} = \pi \left(\frac{5}{6}\right)^{3 / 2} > \frac{2}{3}\pi$ ，则 $t$ 应满足

$$
\theta_ {\mathrm{M}} - \frac {2}{3} \pi = (\omega_ {\mathrm{E}} - \omega_ {\mathrm{M}}) t\tag{⑤}
$$

再利用式③和④,解得

$$
t = \frac {\theta_ {\mathrm{M}} - \frac {2}{3} \pi}{\omega_ {\mathrm{E}} - \omega_ {\mathrm{M}}} = 0. 1 0 3 2 T _ {\mathrm{E}} \approx 3 7. 8 (\text {天})
$$

与前面的解法结果相同。

## 6.5.2 引力问题的基本动力学方程

若行星在太阳引力场中以速度 v 运动,那么以后行星将始终在从太阳指向行星的位矢 r 和速度 v 组成的平面内运动,因为行星所受引力没有垂直于此平面的分力。因此,可以断言,行星的运动是一个二维平面运动。这就是“有心力场”一节中已经得到的结论。据此,原则上可以用两个一维动力学方程,作为引力问题的基本动力学方程。

由于我们常常讨论二体孤立引力系统，一个是产生引力场的物体(称为引力源)，一个是在引力场中运动的物体，若两物相距甚远，物体作为质点处理。当引力源质量远大于在引力场中运动的物体质量时，可以近似认为引力源不动，物体在不动的引力场中运动；当引力源质量不足够大时，常采用在质心系中讨论，此孤立系统的质心系也是惯性系。选用极坐标讨论引力问题。原点选在不动的引力源上，或系统质心上，运动物体受的力均通过原点，是有心力，在极坐标中只有径向力，没有横向力。分别写出径向分量和横向分量的动力学方程，即

$$
m \left(\ddot {r} - r \dot {\theta} ^ {2}\right) = F _ {r}\tag{6.22}
$$

$$
m (r \ddot {\theta} + 2 \dot {r} \dot {\theta}) = \frac {1}{r} \frac {\mathrm{d} (m r ^ {2} \dot {\theta})}{\mathrm{d} t} = 0\tag{6.23}
$$

其中 m 为受引力作用物体的质量。当引力源不动时，r 为运动物体离引力源的距离，此时

$$
F _ {r} = - G \frac {M m}{r ^ {2}}
$$

式中 M 为引力源质量。

考虑到运动方程可以用守恒方程取代(如果存在守恒方程的话)，而且守恒方程会比动力

学方程更方便地求得其运动。我们将设法寻找相互独立的守恒方程。

由开普勒第二定律知，行星在太阳引力作用下单位时间内矢径扫过的面积相等，即

$$
\frac {1}{2} r v _ {\theta} = \mathrm{恒量}
$$

其中 $v_{\theta}$ 为横向速度大小, 如图 6-12 所示。用角动量 L 改写为

$$
L = m r v _ {\theta} = m r ^ {2} \dot {\theta}\tag{6.24}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/4678535a82b83ac210e7c7de3470c3612f64a2488b8f8f4adc56c4bccf9b5985.jpg)


因此，开普勒第二定理指出角动量在行星运动过程中是一个守恒量。这个结论与方程(6.23)相一致。

图6-12

另外，万有引力是一个保守力，行星在太阳引力场中运动，机械能守恒，即

$$
\frac {1}{2} m v ^ {2} - G \frac {M m}{r} = E\tag{6.25}
$$

其中 $v^{2} = v_{r}^{2} + v_{\theta}^{2}, E$ 为机械能。

守恒方程(6.24)和(6.25)中的 L 和 E 由初始条件确定。我们可以把这两守恒方程作为研究行星运动的基本动力学方程。

应该说明：

(1) 守恒方程(6.24)和(6.25)是研究行星绕太阳作椭圆运动的基本动力学方程,它们也是研究在太阳引力场中其它飞行物运动的基本动力学方程,不管此飞行物是作椭圆运动,还是作抛物线运动或双曲线运动。

(2) 一个飞行物在某引力场中作椭圆运动时, 总机械能 E<0; 作抛物线运动时, E=0; 作双曲线运动时, E>0。

(3) 一质点在引力场中(设引力源不动)运动可以利用牛顿第二定律在极坐标下给出的两个分量动力学方程(6.22)(径向)和(6.23)(横向), 又有两个守恒方程动力学(6.24)(角动量守恒)和(6.25)(机械能守恒), 其中横向动力学方程(6.23)就是角动量守恒方程。所以剩下三个方程: 径向方程和两个守恒方程, 原则上任选其中两个方程均可作为求解问题的两个基本方程。

## 6.5.3 关于绕日运行轨道的几个问题

(1) 若某飞行物的质量为 m，绕日（不动的引力源）作半径为 r 的圆周运动；则其速率 $v_{1}$ 易求，为

$$
v _ {1} = \sqrt {\frac {G M}{r}}\tag{6.26}
$$

其中 M 为太阳质量, r 为飞行物至太阳的距离。这个速度将随 r 的不同而不同, r 越大, $v_{1}$ 越小。

若某飞行物在离太阳中心距离 r 处，以速率 $v_{2}$ 运动正好能脱离太阳引力飞向无穷远处，则 $v_{2}$ 的大小为

$$
v _ {2} = \sqrt {\frac {2 G M}{r}}\tag{6.27}
$$

这个速度称为逃逸速度。它可以从总能量为零求得。这个逃逸速度大小也随 $r$ 的不同而不同。例如，假设一个彗星正好以抛物线轨道绕日运动，那么此彗星在轨道上任一点处的速度都是逃逸速度。在此，逃逸速度大小并非恒量，因为 $r$ 在不断变化，而机械能始终等于零。

【练习 6-19】引力半径与宇宙半径。在地球表面平抛一个物体,如果速度足够大,它将可能绕地球作圆周运动。此时的速度值被称为第一宇宙速度,其值为

$$
v _ {1} = \sqrt {\frac {G M _ {\mathrm{e}}}{R _ {\mathrm{E}}}} = \sqrt {g R _ {\mathrm{E}}} = \sqrt {9 . 8 \times 6 4 0 0 \times 1 0 ^ {3}} \approx 7. 9 (\text {千米/秒})
$$

如果速度更大，以至此物逃离地球，不再返回，那么这个速度至少应为

$$
v _ {2} = \sqrt {2 g R _ {\mathrm{E}}} \approx 1 1. 2 (\text {千米/秒})
$$

这个速度被称为第二宇宙速度。

以上是对地球而言。对于任何一个质量为 M，半径为 r 的均匀球形体系都有类似于地球情况下的这两个特征速度。求：

1) 若此球形系统的第二宇宙速度超过光速, 那么 r 的最大值记为 $r_{g}$ , 被称为引力半径。设地球质量为 $6.0 \times 10^{24}$ 千克, 计算地球的引力半径 $r_{g}$ ;

2）若物质均匀分布于半径为 r 的球体内，质量密度为 $\rho$ ，总质量为 M。且此时的 r 正好是引力半径 $r_{g}$ ，写出 $r_{g}$ 的表达式。设宇宙环境在大尺度上质量是均匀分布的，质量密度平均值为 $10^{-29}$ 克/厘米 $^{3}$ ，求 $r_{g}$ 。这个半径称为宇宙半径。

分析与解 1) 由题文给出第二宇宙速度与光速的关系为

$$
\sqrt {\frac {2 G M}{r}} > c
$$

解得

$$
r <   \frac {2 G M}{c ^ {2}}
$$

引力半径为

$$
r _ {\mathrm{g}} = \frac {2 G M}{c ^ {2}}
$$

代入地球质量 M，以及引力常数 G 和光速 c，得

$$
r _ {\mathrm{g}} \approx 0. 9 (\text {厘米})
$$

设想地球全部质量缩小到 1 厘米以下的小球内,那么外界就得不到这个地球的任何光信息,这就是黑洞。

2）由题给各物理量，总质量表为

$$
M = \frac {4}{3} \pi r ^ {3} \rho
$$

又， $r$ 正好是引力半径，即

$$
r _ {\mathrm{g}} = \frac {2 G \cdot \frac {4}{3} \pi r _ {\mathrm{g}} ^ {3} \rho}{c ^ {2}}
$$

解得

$$
r _ {\mathrm{g}} = \left(\frac {3 c ^ {2}}{8 \pi G \rho}\right) ^ {1 / 2}
$$

用题给 $\rho$ 的数据代入，得到

$$
r _ {\mathrm{g}} \approx 1 0 ^ {2 6} (\text {米})
$$

我们不可能把光发射到 $10^{26}$ 米以外的空间。这个尺度称为宇宙半径。

【练习 6-20】第三宇宙速度。从地球表面以一定速度发射宇宙飞船，使它不仅能摆脱地球的引力束缚，而且能摆脱太阳的引力束缚，继而飞向太空。这一相对地球发射速度的最小值称为第三宇宙速度。求此第三宇宙速度的值。

分析与解 设第三宇宙速度的大小为 $v_{3}$ 。

宇宙飞船自地球发射后,不仅能脱离地球引力,且在地球引力消失时,相对地球速度不为零,设此相对地球速度为 u,则有能量关系

$$
\frac {1}{2} m v _ {3} ^ {2} - G \frac {M _ {\mathrm{E}} m}{R _ {\mathrm{E}}} = \frac {1}{2} m u ^ {2}\tag{①}
$$

其中 $M_{\mathrm{E}}$ 和 $R_{\mathrm{E}}$ 分别为地球质量和地球半径， $m$ 为飞船质量。

由于地球正绕太阳运行,此处用圆轨道近似,地球绕行速度大小为

$$
V _ {\mathrm{E}} = \sqrt {\frac {G M _ {\odot}}{r _ {\mathrm{E}}}} \approx 3. 0 \times 1 0 ^ {4} (\text {米/秒})\tag{②}
$$

其中 $M_{\odot}$ 为太阳质量， $r_{\mathrm{E}}$ 为地球到太阳的平均距离，即地球绕太阳圆轨道半径。

为了节省能量,希望并设法使 u 的方向与 $V_{E}$ 的方向一致。因此,宇宙飞船相对太阳速度为 $u + V_{E}$ 。为了使宇宙飞船能够脱离太阳引力束缚,此速度应满足

$$
\begin{array}{r l} {u + V _ {\mathrm{E}} = \sqrt {\frac {2 G M _ {\odot}}{r _ {\mathrm{E}}}} = \sqrt {\frac {2 \times (6 . 6 7 \times 1 0 ^ {- 1 1}) \times 1 . 9 9 \times 1 0 ^ {3 0}}{1 . 5 0 \times 1 0 ^ {1 1}}}} \\ & {\approx 4. 2 0 \times 1 0 ^ {4} (\text {米/秒})} \end{array}\tag{③}
$$

得

$$
u = 1. 2 0 \times 1 0 ^ {4} (\text { 米   /   秒 })\tag{④}
$$

把方程①改写为

$$
v _ {3} ^ {2} = u ^ {2} + \frac {2 G M _ {\mathrm{E}}}{R _ {\mathrm{E}}} = u ^ {2} + v _ {2} ^ {2}\tag{⑤}
$$

这里已利用第二宇宙速度表达式

$$
v _ {2} = \sqrt {\frac {2 G M _ {\mathrm{E}}}{R _ {\mathrm{E}}}} = 1. 1 2 \times 1 0 ^ {4} (\text {米/秒})\tag{⑥}
$$

把式④和⑥代入式⑤,得到第三宇宙速度

$$
v _ {3} = 1. 6 6 \times 1 0 ^ {4} (\text { 米   /   秒 })
$$

(2) 根据开普勒第一定律, 行星绕日运行轨道是椭圆轨道, 太阳在其中一个焦点上。而且在运行中行星运动的机械能 E 是负值。

⑦ 

如图 6-13 所示, 我们把方程(6.24)、(6.25)应用于轨道的 A 和 B 两处, A 处为近日点, B 处为远日点。设 A 和 B 离焦点 $F_{1}$ (引力源太阳所在处) 的距离统一用 r 表示, A 和 B 两处的速率统一用 v 表示, 分别写出

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f06029aca93427267225bfec266ccc8508f5e3264db72451645938abf918d85e.jpg)



图6-13


$A$ 和 $B$ 两处满足的方程：

$$
L = m r v, \quad \frac {1}{2} m v ^ {2} - G \frac {M m}{r} = E
$$

其中 $v = v_{\theta}$ ，因为 $A$ 和 $B$ 两处 $v_{r} = 0$ ，联立得到 $r$ 满足的方程

$$
\frac {1}{2} \dot {m} \left(\frac {L}{m r}\right) ^ {2} - G \frac {M m}{r} = E.
$$

整理得到 $r$ 的二次方程

$$
r ^ {2} + \frac {G M m}{E} r - \frac {L ^ {2}}{2 m E} = 0
$$

可以肯定， $A$ 和 $B$ 两处的矢径长度均为方程的根，即有

$$
r _ {A} = a - c, \quad r _ {B} = a + c
$$

利用一元二次方程的韦达定理,得关系式

$$
r _ {A} + r _ {B} = (a - c) + (a + c) = 2 a = - \frac {G M m}{E}\tag{6.28}
$$

$$
r _ {A} \cdot r _ {B} = (a - c) (a + c) = a ^ {2} - c ^ {2} = b ^ {2} = - \frac {L ^ {2}}{2 m E}\tag{6.29}
$$

由以上两式可得到重要结论

$$
E = - \frac {G M m}{2 a}\tag{6.30}
$$

此式表明,行星运动的机械能仅与椭圆轨道的半长轴有关,与椭圆轨道的半短轴无关。这个结论尽管是在 A、B 两特殊点导得,但由于机械能 E 是守恒量,在运动轨道上每一处都正确。

还可以利用(6.28)、(6.29)两式，写出直角坐标系中椭圆轨道方程

$$
\frac {x ^ {2}}{\left(- \frac {G M m}{2 E}\right) ^ {2}} + \frac {y ^ {2}}{\left(\sqrt {- \frac {L ^ {2}}{2 m E}}\right) ^ {2}} = 1\tag{6.31}
$$

【练习 6-21】从北极发射一导弹，落在赤道上（经历纬度 $90^{\circ}$ ）。求能量最省的发射速度。引力常数 $G = 6.67 \times 10^{-11} \, 米^{3}/(\text{千克} \cdot \text{秒}^{2})$ ，地球半径 $R_{E} = 6.4 \times 10^{6}$ 米，地球质量 $M_{E} = 6.0 \times 10^{24}$ 千克。忽略空气阻力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/c58b03724b19594ac92bba91b09a28d54d53b01c6fd7afbe630bdb7939ddf6b7.jpg)



图6-练21


分析与解 如图 6-练 21 所示, 图中 A 点是北极发射点, B 点为导弹落地点, 在赤道上。导弹在地球外部空间的轨道是椭圆轨道的一部分。根据对称性, 椭圆长轴 MN 是直角 $\angle AOB$ 的角平分线。

导弹在地球引力场中按椭圆轨道运动,机械能为

$$
E = - G \frac {M _ {\mathrm{E}} m}{2 a}
$$

为使能量取最小值,应取最小的半长轴 a 值。

设椭圆轨道的两焦点在 $F_{1}$ 和 $F_{2}$ 处，其中 $F_{1}$ 必在地球中心。因北极发射点 A 在椭圆轨道上，依椭圆的性质，

有关系

$$
\overline {{{A F _ {1}}}} + \overline {{{A F _ {2}}}} = 2 a
$$

其中 $\overline{AF_1} = R$ ，所以只有当 $\overline{AF_2}$ 取最小值时， $a$ 才是最小值。在 $MN$ 上的 $F_{2}$ 满足 $AF_{2} \perp F_{1}F_{2}$ 时， $AF_{2}$ 即为最小值。由图中可知

$$
2 a = R _ {\mathrm{E}} + \frac {\sqrt {2}}{2} R _ {\mathrm{E}} = \frac {1}{2} R _ {\mathrm{E}} (2 + \sqrt {2}) \quad \text {即} \quad a = \frac {1}{4} R _ {\mathrm{E}} (2 + \sqrt {2})
$$

利用 $A$ 点处机械能的表达式

$$
\frac {1}{2} m v _ {A} ^ {2} - G \frac {M _ {\mathrm{E}} m}{R _ {\mathrm{E}}} = - G \frac {M _ {\mathrm{E}} m}{2 a} = - G \frac {M _ {\mathrm{E}} m}{2 R _ {\mathrm{E}}} \cdot \frac {4}{2 + \sqrt {2}}
$$

解得

$$
v _ {A} ^ {2} = \frac {G M _ {\mathrm{E}}}{R _ {\mathrm{E}}} 2 (\sqrt {2} - 1)
$$

所以能量最省的发射速度为(读者可自行求解发射速度的方向)

$$
v _ {\mathrm{min}} = \sqrt {\frac {G M _ {\mathrm{E}}}{R _ {\mathrm{E}}} 2 (\sqrt {2} - 1)} \approx 7. 2 0 \times 1 0 ^ {3} (\text { 米   /   秒 })
$$

【练习6-22】这里讨论一个不带动力的宇宙航行器，去瞄准并命中一个遥远的行星（设为静止）问题。若用望远镜观察行星，其形状像一个圆盘，这个圆盘的面积为 $\pi R^2, R$ 是行星的半径。倘若引力不起作用，那么应把宇宙航行器对准这个面积，即能命中此行星。可是，宇宙航行器一路上将受行星引力吸引，情况将更有利于命中行星。引力将倾向于使航行器向着行星偏转，使得某些没有对准这个面积 $(\pi R^2)$ 的轨道也会有机会命中行星。结果是，命中行星的有效面积 $A_{\mathrm{e}}$ 大于行星的几何截面积 $A_{\mathrm{g}} = \pi R^2$ 。 $A_{\mathrm{e}}$ 被称为行星的俘获截面。我们的问题就是要求出 $A_{\mathrm{e}}$ 。（计算中忽略太阳和其它行星的影响）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a7780e5a46705e7029f08720b74ae6c96ddb9476d161b9e4a1aa739a8f7f6392.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/fb76be661d79cab639ce37da03a66b563f7c5d995151eeeabee297f02157dd0d.jpg)



(b)



图6-练22


分析与解 如图 6-练 22(a) 所示, 为航行器命中行星的几个可能的轨道。

由于航行器的发射点远离靶标行星, 即这个距离远大于行星半径 R, 以致两者间作用力十分微弱, 图中几个不同轨道开始实际上是互相平行的, 起始轨道与图中 aa 线间距离 b 称为轨道的瞄准距离。我们只需求出航行器能够命中行星的最大 b 值。于是, 能够命中行星的轨道必须通过的面积为

$$
A _ {\mathrm{e}} = \pi b ^ {2}
$$

如图 6-练 22(b) 所示, $r \sin \varphi = b$ , 并利用初始条件, $r \to \infty$ , $v = v_0 (v_0$ 为航行器射入时的初速度), 由机械能守恒和角动量守恒, 得

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} m [ v (R) ] ^ {2} - \frac {G M m}{R}
$$

$$
m b v _ {0} = m R v (R)
$$

联立消去 $v(R)$ ，解得

$$
b ^ {2} = R ^ {2} \left(1 + \frac {\frac {G M m}{R}}{\frac {m v _ {0} ^ {2}}{2}}\right)
$$

命中行星的有效面积为

$$
A _ {\mathrm{e}} = \pi R ^ {2} \left(1 + \frac {\frac {G M m}{R}}{\frac {m v _ {0} ^ {2}}{2}}\right) = \pi R ^ {2} \left[ 1 - \frac {U (R)}{E} \right]
$$

其中 $U(R) = -GMm/R$ 。

如果“去掉”引力， $U(R)\rightarrow0, A_{\mathrm{e}}=\pi R^{2}$ ; 如果 $E\rightarrow0, A_{e}\rightarrow\infty$ ，这意味着航行器从静止出发，将不可避免地会落到行星上去。

(3) 利用机械能守恒定律式(6.25)以及机械能与椭圆半长轴的关系式(6.30)，可以求出行星在椭圆轨道任一处的速率。由

$$
\frac {1}{2} m v ^ {2} - \frac {G M m}{r} = - \frac {G M m}{2 a}
$$

整理得

$$
v = \sqrt {2 G M \left(\frac {1}{r} - \frac {1}{2 a}\right)}\tag{6.32}
$$

此式表示,若已知行星椭圆轨道的半长轴,那么行星离太阳的距离就能确定行星的速率。利用此式,求出图6-13中A、B、C三点的速率分别为

$$
v _ {A} = \sqrt {\frac {G M}{a} \circ \frac {a + c}{a - c}}\tag{6.33}
$$

$$
v _ {B} = \sqrt {\frac {G M}{a} \cdot \frac {a - c}{a + c}}\tag{6.34}
$$

$$
v _ {c} = \sqrt {\frac {G M}{a}}\tag{6.35}
$$

它们有关系

$$
v _ {C} ^ {2} = v _ {A} \cdot v _ {B}
$$

即 $C$ 点速率是 $A$ 点、 $B$ 点速率的几何平均值。

(4) 利用质点作曲线运动时的法向动力学方程

$$
f _ {\mathrm{n}} = \frac {m v ^ {2}}{\rho}
$$

可以得到行星椭圆轨道各处的曲率半径表达式。如图6-13所示，椭圆轨道上任一点 $P$ 处，行星运动法向动力学方程为

$$
\frac {G M m}{r ^ {2}} \cos \theta = \frac {m v ^ {2}}{\rho}
$$

解得曲率半径 $\rho$ 的表达式为

$$
\rho = \frac {r ^ {2} v ^ {2}}{G M \cos \theta}\tag{6.36}
$$

利用这个结果以及式(6.33)、(6.34)、(6.35)，易得图6-13中 $A, B, C$ 三点椭圆曲线的曲率半径分别为

$$
\rho_ {A} = \frac {b ^ {2}}{a}, \quad \rho_ {B} = \frac {b ^ {2}}{a}, \quad \rho_ {C} = \frac {a ^ {2}}{b}
$$

## (5) “卫星怪象”

开普勒第三定律成立的条件是:各行星必须在同一引力源(太阳)作用下运动,而且引力源质量远远大于行星的质量(原则上引力源应有无穷大质量,或引力源不动)。

卫星绕地球运动也满足开普勒第三定律。若卫星绕地球运动轨道是一个圆，利用式(6.30)，写出能量守恒方程

$$
\frac {1}{2} m v ^ {2} - \frac {G M m}{r} = - \frac {G M m}{2 r}
$$

知，圆轨道上运动的动能等于引力势能量值(绝对值)的一半，即

$$
\frac {1}{2} m v ^ {2} = \frac {G M m}{2 r}\tag{6.37}
$$

此处 M 和 m 分别为地球和卫星的质量，r 为卫星圆轨道半径。改写为

$$
E _ {\mathrm{k}} = - E
$$

即卫星圆轨道的机械能等于动能的负值。给两边作一个小变化，得

$$
\Delta E _ {\mathrm{k}} = - \Delta E\tag{6.38}
$$

此式表示，机械能的减少必导致动能的增加。这个结论被称为“卫星怪象”。

卫星怪象可作如下解释：

设初始时卫星绕地球作半径为 r 的圆周运动,由于种种原因机械能减少,半径缓慢减小,半径变为 $r - \Delta r$ (此处 $\Delta r$ 为小的正值)。引力势能的增量为

$$
- \frac {G M m}{r - \Delta r} - \left(- \frac {G M m}{r}\right) = - G M m \frac {r - (r - \Delta r)}{r (r - \Delta r)} \approx - \frac {G M m}{r ^ {2}} \Delta r
$$

利用式(6.37)，动能增量为

$$
\Delta E _ {\mathrm{k}} = \frac {G M m}{2 (r - \Delta r)} - \frac {G M m}{2 r} = G M m \cdot \frac {1}{2} \frac {r - (r - \Delta r)}{r (r - \Delta r)} \approx \frac {G M m}{2 r ^ {2}} \Delta r
$$

所以机械能增量为

$$
\Delta E = - \frac {G M m}{r ^ {2}} \Delta r + \frac {1}{2} \frac {G M m}{r ^ {2}} \Delta r = - \frac {G M m}{2 r ^ {2}} \Delta r
$$

得到

$$
\Delta E _ {\mathrm{k}} = - \Delta E
$$

【练习 6-23】有一群质量为 m 的质点, 它们运动在具有公共中心的各个圆轨道上, 每个粒子具有相同的动能。如果存在的力只是相互间的牛顿引力, 求粒子数密度与离中心距离 r 之间的函数关系(假设密度是球对称的)。

分析与解 由于每个粒子作绕公共中心的圆轨道运动,且质量密度相对于公共中心是球对称的,所以,若此粒子圆轨道半径为 r,则将受到以公共中心为球心,r 为半径的球形空间内质量 $M(r)$ 的引力(方向指向中心)，相当于 $M(r)$ 集中在中心的一个质点对m的引力。而且，此粒子的动能T(题中告知动能为常量)在圆运动下等于总机械能的负值，即

$$
T = \frac {G M (r) m}{2 r}
$$

则

$$
M (r) = \frac {2 T r}{G m}\tag{①}
$$

由于密度(质量密度或粒子数密度)是球对称的,设质量密度为 $\rho(r)$ , 于是在 $r \rightarrow r + \Delta r$ 范围内的粒子质量之和为

$$
\Delta M (r) = 4 \pi r ^ {2} \rho (r) \Delta r\tag{②}
$$

于是有

$$
\rho (r) = \frac {1}{4 \pi r ^ {2}} \frac {\Delta M}{\Delta r} = \frac {1}{4 \pi r ^ {2}} \frac {2 T}{G m} = \frac {T}{2 \pi G m r ^ {2}}
$$

此处已应用式①。 $\rho(r)$ 是单位体积中的质量,所以单位体积中的粒子数 $n(r)$ 为

$$
n (r) = \frac {\rho (r)}{m} = \frac {T}{2 \pi G m ^ {2} r ^ {2}}
$$

【练习6-24】三个形状、大小、密度、材质完全相同的小行星，如图6-练24所示。行星(a)上有一个从表面 $A$ 点到球心 $O$ 的很窄的试验用、内壁光滑的矿井；行星(b)上有一个以表面 $A$ 点到球心 $O$ 作为直径的球形空腔；行星(c)因某种原因被运走半个行星，只剩规则的半球体。

1) 在(a)、(b)行星表面 A 点处, 无初速地掉入一物, 试计算在两个行星中, 从 A 落到球心 O 点撞击速度之比以及从 A 掉到 O 点所经历时间之比;

2) 在(c)行星上, 若在原来球形小行星表面的重力加速度为 $g_{0}$ , 请问余下的半球圆形表面的中心位置(即原来球的球心)的重力加速度 g 是多大?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d3b587cfe77c05814b351d63987919b0739a67b6ba66776ab86824c194b8a029.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b04464ab0e1e3609dab873b9dd7efad6096f466f8d354b800d6aba86620da0a5.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/bb4a967d74fe81736d1a6d534700d2c20714a1d46364ed05e4ede74554d998c4.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/182e23551a03c3722967775a55e079758968f1b253a269f32f43a30aa23deee0.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/7ec1cc5bb6aa162d7f5d3b4f8a316c57ef9b86fd5edb01199e926fe860d73e73.jpg)



图6-练24



(e)


分析与解 1) 行星(a)由于矿井通道很窄,其容积远小于小行星体积,可以忽略不计。令小行星密度为 $\rho$ , 半径为 R, 当掉入矿井之物达球体内离球心 r 处时, 其重力加速度仅由球体内小于 r 的行星部分质量的引力所产生, 即 r 处重力加速度(单位质量物体量所受的力)为

$$
g (r) = G \frac {m (r)}{r ^ {2}} = G \frac {\frac {4}{3} \pi r ^ {3} \rho}{r ^ {2}} = \frac {4 \pi G \rho}{3} r = \omega^ {2} r\tag{①}
$$

由此可知，落入矿井的物体一路上重力加速度与到小行星中心距离成正比，并指向中心。这是一个简谐力。因此物体下落经历时间为

$$
t _ {1} = \frac {T}{4} = \frac {1}{4} \frac {2 \pi}{\omega} = \frac {\pi}{2 \omega}\tag{②}
$$

达井底的速度为

$$
v _ {1} = R \omega\tag{③}
$$

对于行星(b)，先讨论球腔内的重力场。带空腔的球体，利用叠加原理，可以看成由两个匀质球体叠加而成，一个是质量密度为 $+\rho$ 、半径为 $R$ 的匀质实球体，另一个是质量密度为 $-\rho$ （称为负质量行星物质）、半径为 $R / 2$ 的匀质负质量球体(其位置在空腔的位置)。在空腔中实际的重力场是上述两球所产生的重力场的叠加。

如图 6-练 24(d) 所示, 腔内任一点 P, 它既在大球(小行星)内, 又在负密度小球内, 两分场的重力加速度均与位置矢量成正比, 比例系数用式①写为 $-\omega^{2}$ 。合加速度写为

$$
\mathbf {g} = - \omega^ {2} \mathbf {r} + \omega^ {2} (\mathbf {r} + \mathbf {c}) = \omega^ {2} \mathbf {c}
$$

其中 $|c| = R / 2$ 。这是一个常矢量，说明此值与 $P$ 在腔内位置无关，即球形空腔内是均匀重力场，其加速度方向与 $c$ 相同，即由 $A$ 指向 $O$ 点方向，大小为 $\frac{\omega^2R}{2}$ 。物体在此重力场中落下，一路上作匀加速运动，因此，物体从 $A$ 落入，达 $O$ 点经历时间为

$$
t _ {2} = \sqrt {\frac {2 R}{g}} = \sqrt {\frac {2 R}{\frac {1}{2} R \omega^ {2}}} = \frac {2}{\omega}
$$

到达 $O$ 点的速度为

$$
v _ {2} = g t _ {2} = \frac {1}{2} R \omega^ {2} \cdot \frac {2}{\omega} = R \omega
$$

最后得

$$
\frac {t _ {1}}{t _ {2}} = \frac {\pi}{2 \omega} \cdot \frac {\omega}{2} = \frac {\pi}{4}, \quad \frac {v _ {1}}{v _ {2}} = 1
$$

这里应给出说明:行星(a)中物件从 A 处下落到达 O 点经历时间比在行星(b)中下落经历时间稍短,但是到达 O 点时的速度相等。

相同速度到达 O 点, 表示在 O 点有相同的动能, 这不是巧合。对于行星(a), 因小行星中心处比表面处重力势能小, 所以落下的物体获得相应大小的动能。行星(b)与行星(a)相比, 情况相同的是有相同的匀质实球体, 物体均从 A 到 O; 情况不同的是, 行星(b)多了一个负密度小球的分场, 但物体从 A 到 O, 正好从此负密度小球的表面到表面, 即这个分场带来的是零重力势能差。因此两种情况各自总的重力势能变化相同, 所获动能相等, 达 O 点时速度相等。

2) 设想行星(c)半球被分成无限多个无限薄等厚的半球壳, 如图 6-练 24(e) 所示, 令

$$
R = n \Delta R \quad \text {即} \quad \Delta R = \frac {R}{n}
$$

其中 $n \to \infty$ ，则 $\Delta R = R / n \to 0$ 。

考察每个半球壳对半球圆形表面中心 O 的引力加速度(对单位质量的力或引力场强)的贡献,取其中任意一个半球壳,原则上,对 O 点重力加速度的贡献应该是此球壳上每一个质量元对 O 点重力加速度贡献的矢量和。考虑到这无限多个球壳等厚，且相对 O 的位形完全相似，所以每个球壳的贡献应与球壳质量成正比，而球壳质量又与球壳半径平方成正比，即 $\Delta m \propto r^{2}$ 。影响球壳对 O 点引力加速度贡献的第二个因素是质量与 O 点的距离，球壳上每一质量元离 O 点的距离均为半径 r，也是因各球壳相对 O 点位置的完全相似性，所以球壳产生的引力场应该与距离 r 平方成反比，即 $\propto 1/r^{2}$ 。综上分析，有结论：这里所分得的无限多个薄球壳对 O 点引力加速度（引力强度）的贡献是相等的。

根据上述分得的 $n$ 个半球壳, 可以选择最外层半球壳来计算 $O$ 点 $g$ 值。最外层半球壳质量为

$$
(\Delta m) _ {\text {外}} = 2 \pi R ^ {2} \frac {R}{n} \rho
$$

其中 $\rho$ 为小行星的密度。由半球体产生的总的引力加速度(引力场强)是最外层的半球壳产生的引力加速度的 n 倍, 即, 这与最外层半球壳质量

$$
M = n (\Delta m) _ {\text {外}} = 2 \pi R ^ {3} \rho
$$

时的情况相同,这个质量是实际半球体质量的3倍。

质量为 M 的半球壳作用在球心处单位质量质点上的作用力(即引力加速度)的大小,等于这个单位质量质点对球壳的总作用力,即对球壳上单位表面积上作用力与 $\pi R^{2}$ 之积,即

$$
g = P \cdot \pi R ^ {2} = G \frac {\frac {M}{2 \pi R ^ {2}}}{R ^ {2}} \cdot \pi R ^ {2} = \pi G \rho R
$$

小行星是完整球体时表面引力加速度 $g_{0}$ 为

$$
g _ {0} = G \frac {\frac {4}{3} \pi R ^ {3} \rho}{R ^ {2}} = \frac {4}{3} \pi G \rho R
$$

最后得到

$$
g = \frac {3}{4} g _ {0}
$$

说明 以上解法,强调了用分析方法。也可以利用直接计算的方法:

同样把半球体分成无限多个无限薄的半球壳(厚度只需无限小,而不必相等)。设其中任一个薄球壳半径为 r, 厚度为 dr。此半球壳质量在半球体圆形表面的中心 O 产生的引力场强(即引加速度)为

$$
\mathrm{d} g = G \frac {2 \pi r ^ {2} \mathrm{d} r \frac {\rho}{2 \pi r ^ {2}}}{r ^ {2}} \pi r ^ {2} = G \pi \rho \mathrm{d} r \quad \text {即} \quad g = \sum_ {0} ^ {R} G \pi \rho \mathrm{d} r = G \pi \rho R
$$

这就是半球体在圆形表面中心产生的重力加速度，它与 $g_{0}$ 的关系为

$$
g = \frac {3}{4} g _ {0}
$$

## 6.5.4 漫游太阳系

人类飞越外行星的飞行具有重大的科学价值。漫游太阳系的旅行已经开始进行，人类已经实现了把航天器发射到地球邻近行星(金星、火星、土星等)的飞行。

1989年10月美国国家航空航天局从位于佛罗里达州肯尼迪发射中心，把重2223千克、造价为14亿美元的“伽利略”号木星探测器发射升空。设置在探测器上的摄像机拍下了极具科学价值的大量图片，在2002年1月17日最后一次对木星的主要卫星——木卫一拍摄中，与木卫一的最近距离仅仅100公里。至此，由于其推进燃料即将被耗尽，若最后不加控制，探测器会撞向木星的另一颗卫星——木卫二。地面控制中心科技人员最后控制该探测器的飞行路线，让其自己飞向木星的大气层，利用其巨大的大气压力将其消灭于无形。

对外行星探索的巨大困难之一是直接飞行的时间过长。幸好，当宇宙飞船飞近途中的行星时，借助于万有引力加速可以把飞行时间大大缩短。

在 20 世纪 70 年代, 外行星排列成有利的阵势, 使得一只飞船有可能对木星、土星、天王星和海王星进行“漫游”。这种四行星漫游的可能性约每隔 175 年才出现一次。

如果由地球发射一航天器,首先要进行加速,使摆脱地球引力,进入绕太阳的轨道。我们就从飞行器摆脱地球引力进入绕太阳的圆轨道算起(此轨道近似认为与地球绕太阳的轨道相切),算出直接奔天王星所需时间。这里假设当飞行器到天王星轨道某一点时,天王星正好赶到那里,这可以由发射时间控制。计算中空间尺度用宇宙单位(AU)量度,1AU等于地球到太阳的距离。天王星到太阳的距离为19.2AU。利用开普勒第三定律,比较地球绕太阳的圆轨道和飞行器直接飞向天王星的椭圆轨道,易得飞行器直接飞抵天王星至少需要的时间

$$
t = \frac {1}{2} T = \frac {1}{2} T _ {\mathrm{E}} \Big (\frac {a}{a _ {\mathrm{E}}} \Big) ^ {3 / 2} = \frac {1}{2} (1 0. 1) ^ {3 / 2} \approx 1 6 (\text {年})
$$

其中 $a_{E}$ 为地球绕太阳圆运动的半径，a 为飞行器椭圆轨道的半长轴， $T_{E}$ 为地球绕太阳一周的时间(1 年)。

如果飞行器在奔向天王星途中，遇到木星，从木星边缘擦过，将得到加速。假定时间掌握得好，只需5年时间就能到达天王星。当然，这部分计算，我们暂时不作讨论。

我们要介绍的是，飞行器行经某一行星，并擦边飞行过程中，是怎样得到加速的。

为了便于说明问题,我们用一个具体的系统进行讨论。在一项空间研究项目中,考察向太阳系外发射空间探测器的两种方案。第一种方案是以足够大的速度发射探测器,使其直接逃逸出太阳系。第二种方案是使探测器靠近某个行星(本例中是火星),然后借助于行星改变其运动方向,并达到逃逸太阳系所必需的速率。我们的目的是要算出两种方案中为使探测器逃逸出太阳系必须具有相对地球运动(在绕太阳轨道的切向)的最小速度值。已知火星轨道平均半径 $a_{M}=1.5AU$ 。

讨论中假定：

（1）探测器仅在太阳或行星(火星)的万有引力场中运动。当探测器进入火星引力场范围内时，只需考虑火星引力，无需考虑太阳引力(因为探测器与火星作为整体绕太阳飞行，正如讨论月球绕地球运动时，无需考虑太阳引力一样)。

(2) 所有行星(这里相关的是地球和火星)在同一平面内沿相同的方向绕太阳在圆轨道上运动。

(3) 探测器进入直至离开火星引力场所需时间,与火星绕太阳运动的周期相比很小,并认为在这段时间内火星运动速度方向不变。

下面按第一种方案，确定探测器直接逃逸出太阳系必须具有相对地球运动的最小速度。

若探测器从地面发射，为逃逸地球引力场必须花费一部分能量，为使摆脱地球引力后速度(相对地心)不为零,那么还应多于上述能量。设这个速度大小为 $v_{a}^{\prime}$ , 为利用地球绕太阳的速度, $v_{a}^{\prime}$ 的方向应与地球绕太阳运动的速度 $v_{E}$ 方向一致。这样得到探测器相对太阳的速度 $v_{a}$ 为

$$
v _ {a} = v _ {a} ^ {\prime} + v _ {\mathrm{E}}\tag{6.39}
$$

直接逃逸出太阳引力场， $v_{a}$ 应满足

$$
\frac {1}{2} m v _ {a} ^ {2} - \frac {G M m}{a _ {\mathrm{E}}} \geqslant 0\tag{6.40}
$$

其中 m 和 M 分别为探测器的质量和太阳的质量, $a_{E}$ 是地球绕太阳作圆运动半径, G 是引力常数。解得

$$
v _ {a} ^ {2} \geqslant \frac {2 G M}{a _ {\mathrm{E}}} = 2 v _ {\mathrm{E}} ^ {2}\tag{6.41}
$$

这里利用了

$$
v _ {\mathrm{E}} = \sqrt {\frac {G M}{a _ {\mathrm{E}}}} \approx 3 0 (\mathrm{km/s})\tag{6.42}
$$

最后得

$$
v _ {a} ^ {\prime} = v _ {a} - v _ {\mathrm{E}} = (\sqrt {2} - 1) v _ {\mathrm{E}} \approx 1 2. 4 (\mathrm{km/s})\tag{6.43}
$$

再考虑第二种方案。设 $v_{b}^{\prime}$ 和 $v_{b}$ 分别为地心参照系和日心参照系中探测器的速度，并有关系

$$
v _ {b} = v _ {b} ^ {\prime} + v _ {\mathrm{E}}\tag{6.44}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d34151e9b35b76cbc5a18873ea097cced2f4fd5b5c1f6f58326f2cc24862748d.jpg)



图6-14


与第一种方案一样， $v_{b}^{\prime}$ 和 $v_{E}$ 方向一致。

探测器在日心系中以速度 $v_{b}$ 运动, 这是一个横向速度, 在太阳引力作用下飞向火星轨道。设探测器抵达火星轨道处的径向速度和横向速度为 $v_{r}$ 和 $v_{\theta}$ , 如图 6-14 所示。根据开普勒第二定律(角动量守恒)和机械能守恒定律有关系

$$
v _ {b} a _ {\mathrm{E}} = v _ {\theta} a _ {\mathrm{M}}\tag{6.45}
$$

$$
\frac {1}{2} m v _ {b} ^ {2} - \frac {G M m}{a _ {\mathrm{E}}} = \frac {1}{2} m \left(v _ {\theta} ^ {2} + v _ {r} ^ {2}\right) - \frac {G M m}{a _ {\mathrm{M}}}\tag{6.46}
$$

其中 $a_{M}$ 为火星绕太阳圆运动轨道半径。解得

$$
v _ {\theta} = v _ {b} \cdot \frac {a _ {\mathrm{E}}}{a _ {\mathrm{M}}} = r v _ {b}\tag{6.47}
$$

$$
v _ {r} = \sqrt {v _ {b} ^ {2} (1 - r ^ {2}) - 2 v _ {\mathrm{E}} ^ {2} (1 - r)}\tag{6.48}
$$

式中

$$
r = \frac {a _ {\mathrm{E}}}{a _ {\mathrm{M}}} = \frac {2}{3}\tag{6.49}
$$

如果探测器进入火星轨道附近，正好火星抵达，由于火星引力范围相对较小，就可以近似认为探测器以上述速度 $\boldsymbol{v}=(v_{0},v_{r})$ 进入火星引力场。设此时火星的速度为 $\boldsymbol{v}_{\mathrm{M}}=(v_{\mathrm{M}},0)$ ，只有横向（切向）速度分量。因此，探测器刚进入火星引力场时的相对速度大小为

$$
u = \sqrt {v _ {\mathrm{r}} ^ {2} + (v _ {\theta} - v _ {\mathrm{M}}) ^ {2}}\tag{6.50}
$$

在火星参照系中,探测器运动中能量守恒。因此,在刚进入与刚脱离火星引力场时的相对速率相等(探测器在刚进入与刚脱离火星引力场时势能为零),仍为 u 。如果发射探测器的时机掌握得好,可以设法使脱离火星引力场时的相对速度方向与火星运动方向相同,则得到相对太阳中心的速度大小为

$$
v _ {\mathrm{M}} + u = v _ {\mathrm{M}} + \sqrt {v _ {\mathrm{r}} ^ {2} + (v _ {\theta} - v _ {\mathrm{M}}) ^ {2}}\tag{6.51}
$$

如果这个速率达到逃逸速率 $\sqrt{2} v_{\mathrm{M}}$ 大小，那么探测器必定能逃逸出太阳系。把这个关系写为

$$
v _ {\mathrm{M}} + u = \sqrt {2} v _ {\mathrm{M}}\tag{6.52}
$$

即

$$
(\sqrt {2} - 1) v _ {\mathrm{M}} = \sqrt {v _ {\mathrm{r}} ^ {2} + (v _ {\theta} - v _ {\mathrm{M}}) ^ {2}} \quad \text {即} \quad (3 - 2 \sqrt {2}) v _ {\mathrm{M}} ^ {2} = v _ {\mathrm{r}} ^ {2} + (v _ {\theta} - v _ {\mathrm{M}}) ^ {2}\tag{6.53}
$$

将

$$
v _ {\mathrm{M}} = \sqrt {\frac {G M}{a _ {\mathrm{M}}}} = \sqrt {\frac {G M}{a _ {\mathrm{E}}}} \sqrt {\frac {a _ {\mathrm{E}}}{a _ {\mathrm{M}}}} = \sqrt {r} v _ {\mathrm{E}}
$$

$$
v _ {b} = v _ {b} ^ {\prime} + v _ {\mathrm{E}}\tag{6.54}
$$

以及式(6.47)、(6.48)代入式(6.53)，得到

$$
v _ {b} ^ {\prime} = v _ {\mathrm{E}} \left(r \sqrt {r} - 1 + \sqrt {r ^ {3} + 2 - 2 \sqrt {2} r}\right) \approx 5. 5 (\mathrm{km/s})\tag{6.55}
$$

其中已利用 $v_{E}=30km/s$ ，把 $v_{a}^{\prime}$ 和 $v_{b}^{\prime}$ 作一比较，说明借助于火星的引力作用可以得到一部分能量。

上面讨论的探测器在火星附近擦边而过的事件,对于火星参照系而言,是一次散射,机械能守恒;对于太阳参照系而言,是一次碰撞,探测器获得了能量。火星由于质量很大,虽损失了能量,但状态几乎不变。

【练习6-25】宇宙飞行器和小行星都绕太阳在同一平面内作圆周运动，飞行器的质量比小行星的质量小得很多，飞行器的速率为 $v_{0}$ ，小行星的轨道半径为飞行器轨道半径的6倍。有人企图借助飞行器与小行星的碰撞使飞行器飞出太阳系，于是他便设计了如下方案：1）当飞行器在其圆周轨道的适当位置时，突然点燃飞行器上的喷气发动机，经过极短时间后立即关闭发动机，使飞行器获得所需的速度，沿圆周轨道的切线方向离开圆轨道；2)飞行器到达小行星的轨道时正好位于小行星的前缘，速度的方向和小行星在该处速度的方向相同，正好可被小行星碰撞；3)小行星与飞行器的碰撞是弹性正碰。不计燃烧的燃料质量。

(i)试通过计算证明按上述方案能使飞行器飞出太阳系；

（ii）设在上述方案中，飞行器从发动机取得的能量为 $E_{1}$ 。如果不采取上述方案而是令飞行器在圆轨道上突然点燃喷气发动机，经过极短时间后立即关闭发动机，使飞行器获得足够的速度沿圆轨道切线方向离开圆轨道后能直接飞出太阳系。采用这种办法时，飞行器从发动机取得的能量的最小值用 $E_{2}$ 表示。问 $E_{1} / E_{2}$ 为多少？

分析与解（i）设太阳的质量为 $M_0$ ，飞行器的质量为 $m$ ，飞行器绕太阳作圆周运动的轨道半径为 $R$ 。根据所设计的方案，可知飞行器是从其原来的圆轨道上某处出发，沿着半个椭圆轨道到达小行星轨道上的。该椭圆既与飞行器原来的圆轨道相切，又与小行星的圆轨道相切。要使飞行器沿此椭圆轨道运动，应点燃发动机使飞行器的速度在极短时间内，由 $v_{0}$ 变为某一值 $u_{0}$ 。设飞行器沿椭圆轨道到达小行星轨道时的速度为u，因大小为 $u_{0}$ 和u的这两个速度的方向都与椭圆的长轴垂直，由开普勒第二定律可得

$$
u _ {0} R = 6 u R\tag{①}
$$

由能量关系,有

$$
\frac {1}{2} m u _ {0} ^ {2} - G \frac {M _ {0} m}{R} = \frac {1}{2} m u ^ {2} - G \frac {M _ {0} m}{6 R}\tag{②}
$$

由牛顿万有引力定律，有

$$
G   \frac {M _ {0}   m}{R ^ {2}}   =   m   \frac {v _ {0} ^ {2}}{R} \quad \text {即} \quad v _ {0}   =   \sqrt {\frac {G M _ {0}}{R}}\tag{③}
$$

联立式①、②、③，解得

$$
u _ {0} = \sqrt {\frac {1 2}{7}} v _ {0}\tag{④}
$$

$$
u = \sqrt {\frac {1}{2 1}} v _ {0}\tag{⑤}
$$

设小行星绕太阳运动的速度为 V，小行星的质量 M，由牛顿万有引力定律

$$
G \frac {M _ {0} M}{(6 R) ^ {2}} = M \frac {V ^ {2}}{6 R}
$$

得

$$
V = \sqrt {\frac {G M _ {0}}{6 R}} = \sqrt {\frac {1}{6}} v _ {0}\tag{⑥}
$$

可以看出

$$
V > u\tag{⑦}
$$

由此可见，只要选择好飞行器在圆轨道上合适的位置离开圆轨道，使得它到达小行星轨道处时，小行星的前缘也正好运动到该处，则飞行器就能被小行星撞击。可以把小行星看作是相对静止的，飞行器以相对速度 V-u 射向小行星，由于小行星的质量比飞行器的质量大得多，碰撞后，飞行器以同样的速率 V-u 弹回，即碰撞后，飞行器相对小行星的速度的大小为 V-u，方向与小行星的速度的方向相同，故飞行器相对太阳的速度为

$$
u _ {1} = V + V - u = 2 V - u
$$

或将式⑤、⑥代入，得

$$
u _ {1} = \left(\sqrt {\frac {2}{3}} - \sqrt {\frac {1}{2 1}}\right) v _ {0}\tag{⑧}
$$

如果飞行器能从小行星的轨道上直接飞出太阳系，它应具有的最小速度为 $u_{2}$ ，有

$$
\frac {1}{2} m u _ {2} ^ {2} - G \frac {M _ {0} m}{6 R} = 0
$$

得

$$
u _ {2} = \sqrt {\frac {G M _ {0}}{3 R}} = \sqrt {\frac {1}{3}} v _ {0}\tag{⑨}
$$

可以看出

$$
u _ {1} = \frac {1}{\sqrt {3}} \left(\sqrt {2} - \frac {1}{\sqrt {7}}\right) v _ {0} > \frac {1}{\sqrt {3}} v _ {0} = u _ {2}\tag{⑩}
$$

飞行器被小行星撞击后具有的速度足以保证它能飞出太阳系。

（ii）为使飞行器能进入椭圆轨道，发动机应使飞行器的速度由 $v_{0}$ 增加到 $u_{0}$ ，飞行器从发动机取得的能量

$$
E _ {1} = \frac {1}{2} m u _ {0} ^ {2} - \frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} m \frac {1 2}{7} v _ {0} ^ {2} - \frac {1}{2} m v _ {0} ^ {2} = \frac {5}{1 4} m v _ {0} ^ {2}\tag{⑪}
$$

若飞行器从其圆周轨道上直接飞出太阳系，飞行器应具有的最小速度为 $u_{3}$ ，有

$$
\frac {1}{2} m u _ {3} ^ {2} - G \frac {M _ {0} m}{R} = 0
$$

由此得

$$
u _ {3} = \sqrt {2 \frac {G M _ {0}}{R}} = \sqrt {2} v _ {0}\tag{⑫}
$$

飞行器的速度由 $v_{0}$ 增加到 $u_{3}$ ，应从发动机获取的能量为

$$
E _ {2} = \frac {1}{2} m u _ {3} ^ {2} - \frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} m v _ {0} ^ {2}\tag{⑬}
$$

所以

$$
\frac {E _ {1}}{E _ {2}} = \frac {\frac {5}{1 4} m v _ {0} ^ {2}}{\frac {1}{2} m v _ {0} ^ {2}} = 0. 7 1\tag{⑭}
$$

【练习6-26】有两颗地球卫星 $M_{1}$ 和 $M_{2}$ 沿同一椭圆轨道运动，地球中心在此椭圆的一个焦点上。又设 $M_{1}, M_{2}$ 相距不远（忽略两者间作用力），可将圆弧 $\widehat{M_1M_2}$ 看成直线。已知直线 $M_{1}M_{2}$ 的中点经近地点时， $\overline{M_1M_2} = b$ ，近地点到地心的距离为 $R_{1}$ ，远地点到地心的距离为 $R_{2}$ 。

1) 求直线 $M_{1}M_{2}$ 的中心经远地点时两颗卫星的距离。

2) 若取卫星处于近地点时 $\varphi = 0$ ，则在任意 $\varphi$ 角时，两颗卫星的距离多大？其中 $\varphi$ 为卫星相对地心的方位角。

分析与解 1）两颗卫星沿同一椭圆轨道运动，周期相同，后一颗卫星落后于前一颗卫星的时间始终相同，即两颗卫星间的航程所需时间 $\Delta t$ 是不变的。

在近地点, 设 $M_{1}M_{2}$ 的中点速率为 $v_{1}$ , 两颗卫星相距不远, 都在近地点附近, 可认为这一段的速率均近似为 $v_{1}$ , 故有

$$
v _ {1} \Delta t = b
$$

在远地点，速率为 $v_{2}, M_{1}, M_{2}$ 间距为 $v_{2} \Delta t$ ，利用角动量守恒，得

$$
v _ {1} R _ {1} = v _ {2} R _ {2} \text {即} v _ {2} = \frac {R _ {1}}{R _ {2}} v _ {1}
$$

此处 $M_{1}, M_{2}$ 相距

$$
\overline {{{M _ {1} M _ {2}}}} = v _ {2} \Delta t = \frac {R _ {1}}{R _ {2}} v _ {1} \Delta t = \frac {R _ {1}}{R _ {2}} b\tag{①}
$$

2) 再考察任意 $\varphi$ 点, 先求速率 $v$ , 利用机械能守恒表达式

$$
\frac {1}{2} m v ^ {2} - \frac {G M m}{r} = - \frac {G M m}{2 a}
$$

解得 $r$ 处的速率为

$$
\dot {v} = \sqrt {2 G M \left(\frac {1}{r} - \frac {1}{2 a}\right)}\tag{②}
$$

利用椭圆轨道半长轴满足的表达式

$$
2 a = R _ {1} + R _ {2}
$$

以及近地点 $r = R_{1}$ ，代入式②写出近地点的速率

$$
v _ {1} = \sqrt {2 G M \left(\frac {1}{R _ {1}} - \frac {1}{R _ {1} + R _ {2}}\right)}\tag{③}
$$

联立式②、③，得

$$
v = v _ {1} \sqrt {\frac {1}{r} - \frac {1}{R _ {1} + R _ {2}}} \sqrt {\frac {R _ {1} \left(R _ {1} + R _ {2}\right)}{R _ {2}}}\tag{④}
$$

所谓解出 $v$ ，应写为 $v = v(\varphi)$ 。因此，下面将设法把 $1 / r$ 写成 $\varphi$ 的表达式。利用极坐标下的轨道方程

$$
r = \frac {p}{1 + e \cos \varphi}
$$

得近地点、远地点距离

$$
R _ {1} = \frac {p}{1 + e}, R _ {2} = \frac {p}{1 - e}
$$

联立，从中解出 $p$ 和 $e$ 分别为

$$
p = \frac {2 R _ {1} R _ {2}}{R _ {2} + R _ {1}}, e = \frac {R _ {2} - R _ {1}}{R _ {2} + R _ {1}}
$$

代入极坐标下轨道方程,得

$$
\frac {1}{r} = \frac {R _ {1} + R _ {2}}{2 R _ {1} R _ {2}} \left(1 + \frac {R _ {2} - R _ {1}}{R _ {2} + R _ {1}} \cos \varphi\right) = \frac {1}{2 R _ {1} R _ {2}} \left[ \left(R _ {1} + R _ {2}\right) + \left(R _ {2} - R _ {1}\right) \cos \varphi \right]
$$

代入方程④,得

$$
\begin{array}{r l} v = & v _ {1} \sqrt {\frac {R _ {1} (R _ {1} + R _ {2})}{R _ {2}} \frac {1}{r} - \frac {R _ {1}}{R _ {2}}} = v _ {1} \sqrt {\frac {(R _ {1} + R _ {2}) ^ {2} + (R _ {2} ^ {2} - R _ {1} ^ {2}) \cos \varphi}{2 R _ {2} ^ {2}} - \frac {R _ {1}}{R _ {2}}} \\ = & \frac {v _ {1}}{2 R _ {2}} \sqrt {2 [ (R _ {1} ^ {2} + R _ {2} ^ {2}) + (R _ {2} ^ {2} - R _ {1} ^ {2}) \cos \varphi ]} \end{array}
$$

此刻在 $\varphi$ 处两颗卫星的距离为

$$
\overline {{{M _ {1} M _ {2}}}} = v \Delta t = \frac {b}{2 R _ {2}} \sqrt {2 \left[ \left(R _ {1} ^ {2} + R _ {2} ^ {2}\right) + \left(R _ {2} ^ {2} - R _ {1} ^ {2}\right) \cos \varphi \right]}
$$

这个结果在两特定位置可以得到验证：当 $\varphi = 0$ 时， $\overline{M_1M_2} = b$ ；当 $\varphi = \pi$ 时， $\overline{M_1M_2} = R_1b / R_2$ 。

【练习6-27】使航天器飞越太阳系的设计方案之一，建议使用面积 $S = 1\mathrm{km}^2$ 的太阳帆。当航天器绕太阳沿半径 $R_{\mathrm{E}} = 1.5\times 10^{8}\mathrm{km}$ 的地球轨道运行时，太阳帆展开。在随后运行中，指令帆始终朝向并垂直太阳光线的方向，在地球轨道上太阳光压强为 $p = 10^{-5}\mathrm{Pa}$ 。不考虑地球以及其它行星的引力影响。太阳质量与万有引力恒量的乘积 $M_{\mathrm{s}}G = 1.3\times 10^{20}\mathrm{m}^3 /\mathrm{s}^2$ ，问：

1）当航天器质量为多少时，它可以飞离太阳系？

2）当航天器最大质量为多少时，它可以飞到半径 $R_{\mathrm{M}} = 2.3\times 10^{8}\mathrm{km}$ 的火星轨道？

分析与解 1）当航天器在地球绕太阳轨道上运行、太阳帆张开时，太阳引力和太阳光压力作用在航天器上，其合力为

$$
F = G \frac {M _ {\mathrm{S}} m}{R _ {\mathrm{E}} ^ {2}} - p S = G \frac {m}{R _ {\mathrm{E}} ^ {2}} \left(M _ {\mathrm{S}} - \frac {p S R _ {\mathrm{E}} ^ {2}}{G m}\right) = G \frac {M _ {\text {效}} m}{R _ {\mathrm{E}} ^ {2}}\tag{①}
$$

其中

$$
M _ {\text { 效 }} = M _ {\mathrm{S}} - \frac {p S R _ {\mathrm{E}} ^ {2}}{G m}\tag{②}
$$

这个合力表达式表示,太阳光压好像减少了太阳对航天器的引力。这个合力似乎告知,太阳质量不是 $M_{\mathrm{S}}$ , 而是这个减少后的等效质量 $M_{\text{效}}$ 。应该说明的是, 这个等效质量 $M_{\text{效}}$ 是一个不变的常量, 尽管表达式中含有只适用于地球轨道上的太阳光压强 $p$ 。但可以证明 $pR_{\mathrm{E}}^{2}$ 是一个常量。设 $P$ 为太阳光功率常数(单位时间内辐射的总能量), 照在帆上的光压 $p$ (航天器在地球绕太阳轨道上) 为

$$
p = \alpha \frac {P}{4 \pi R _ {\mathrm{S}} ^ {2}} \cdot \frac {1}{c} \cdot S\tag{③}
$$

其中 $\alpha$ 为由帆的反射系数决定的常量。由此得

$$
p \circ R _ {\mathrm{S}} ^ {2} = \text {常量}\tag{④}
$$

引入等效质量后,可以不考虑太阳光压而给出处理。

在质量为 $M_{效}$ 的物体引力场里, 航天器总机械能为

$$
E = \frac {1}{2} m v ^ {2} - G \frac {M _ {\mathrm{效}} m}{r}\tag{⑤}
$$

它是一个守恒量。利用太阳帆展开后瞬间写出航天器在轨道上任一点机械能表达式

$$
E = \frac {1}{2} m v _ {\mathrm{地}} ^ {2} - G \frac {M _ {\mathrm{效}} m}{R _ {\mathrm{E}}}\tag{⑥}
$$

其中 $v_{地}$ 可以利用航天器展开太阳帆前瞬间的地球圆轨道方程写出，有

$$
v _ {\text {地}} = \sqrt {\frac {G M _ {\mathrm{s}}}{R _ {\mathrm{E}}}}\tag{⑦}
$$

将式⑦代入式⑥,并利用式②,可得

$$
E = G \frac {m}{R _ {\mathrm{E}}} \Big (\frac {M _ {\mathrm{s}}}{2} - M _ {\text {效}} \Big) = G \frac {m}{R _ {\mathrm{E}}} \Big (\frac {p S R _ {\mathrm{E}} ^ {2}}{G m} - \frac {1}{2} M _ {\mathrm{s}} \Big)
$$

航天器能飞离太阳系条件为 $E \geqslant 0$ ，即

$$
\frac {p S R _ {\mathrm{E}} ^ {2}}{G m} - \frac {1}{2} M _ {\mathrm{s}} \geqslant 0\tag{⑧}
$$

由此解出航天器可以飞离太阳系的质量

$$
m \leqslant \frac {2 p S R _ {\mathrm{E}} ^ {2}}{G M _ {\mathrm{s}}} \approx 3. 3 6 \times 1 0 ^ {3} \mathrm{kg}\tag{⑨}
$$

当航天器质量更大时，万有引力部分变大，不易飞离太阳系，它将沿闭合轨道运行 $(E<0)$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a183f99b5bec5a1ddfa20fe64018f2e5939cb790af030de605c5022e3a339c6b.jpg)


2）设 m 为某一质量 $m_{1}$ 时，航天器轨道与火星轨道、地球轨道均相切，如图 6-练 27 所示，这条轨道是航天器能够飞到火星轨道所具有一切可能质量 m 中， $m_{1}$ 是最大的。这个椭圆轨道半长轴等于 $(R_{\mathrm{E}} + R_{\mathrm{M}})/2$ 。在切点处航天器速度只有横向速度 $v_{地}$ 、 $v_{火}$ ，如图 6-练 26 所示。分别写出角动量守恒方程和机械能守恒方程：


图6-练26


$$
R _ {\mathrm{E}} v _ {\mathrm{地}} = R _ {\mathrm{M}} v _ {\mathrm{火}}\tag{⑩}
$$

$$
\frac {1}{2} m _ {1} v _ {\text {地}} ^ {2} - G \frac {M _ {\text {效}} m _ {1}}{R _ {\mathrm{E}}} = \frac {1}{2} m _ {1} v _ {\text {火}} ^ {2} - G \frac {M _ {\text {效}} \cdot m _ {1}}{R _ {\mathrm{M}}}\tag{⑪}
$$

联立式⑩、⑪，并利用 $v_{\text{地}} = \sqrt{\frac{GM_{\mathrm{S}}}{R_{\mathrm{E}}}}$ ，整理化简得

$$
2 M _ {\text {效}} R _ {\mathrm{M}} = M _ {\mathrm{S}} (R _ {\mathrm{M}} + R _ {\mathrm{E}}) \quad \text {即} \quad 2 \left(M _ {\mathrm{S}} - \frac {p S R _ {\mathrm{E}} ^ {2}}{G m _ {1}}\right) R _ {\mathrm{M}} = M _ {\mathrm{S}} (R _ {\mathrm{M}} + R _ {\mathrm{E}})
$$

由此求出航天器可以飞到火星轨道所具有的最大质量为

$$
m _ {1} = \frac {2 p S R _ {\mathrm{E}} ^ {2}}{G M _ {\mathrm{S}}} \cdot \frac {R _ {\mathrm{M}}}{R _ {\mathrm{M}} - R _ {\mathrm{E}}} \approx 1 0 ^ {4} \mathrm{kg}
$$

## 6.6 二质点系统的相对运动

二质点系统是最简单的质点系统。通常，大家把二质点孤立系统问题称为二体问题。二体问题中系统动量守恒，质心保持匀速直线运动，或保持静止。万有引力相互作用的两质点问题和两质点碰撞问题均属二体问题。

二质点系统，在没有任何约束的条件下，有6个自由度，描述系统的位形需6个独立参量，例如 $(x_{1},y_{1},z_{1};x_{2},y_{2},z_{2})$ 。因此，在求解二质点系统的运动时需要用6个动力学方程（标量方程）。原则上，上述结论是不可能改变的。但是，用哪6个独立参量来描述该二质点系统，是可以选择的。鉴于此，对二质点孤立系统的动力学描述通常采用以下两种方法：

(1) 对两个质点分别写出牛顿动力学方程, 共两个矢量方程 (在三维空间中, 有六个标量方程)。

(2) 写出二质点孤立系统的质心运动方程和两质点相对运动方程,也有两个矢量方程。

对于二体问题,人们愿意用第(2)种方法,因为孤立系统的质心运动不必从动力学方程求解,由初始条件可以直接得到不变的质心速度。这样,只需求解两质点的相对运动方程。需求解的方程数减少一半,显然此法较优。

如图 6-15 所示, 设质点 1 和质点 2 的质量分别为 $m_{1}$ 和 $m_{2}$ , 它们的位矢分别为 $r_{1}$ 和 $r_{2}$ , 质点 1 受到质点 2 的作用力为 $f_{12}$ , 质点 2 受到质点 1 的作用力为 $f_{21}$ , 由牛顿第三定律, 有

$$
f _ {1 2} = - f _ {2 1}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/892e47d71d6985cbf0f52241b1a6263f667e4c950c0276a01761529f11f24c7d.jpg)


两质点动力学方程分别为


图6-15


$$
m _ {1} \boldsymbol {a} _ {1} = f _ {1 2}, \quad m _ {2} \boldsymbol {a} _ {2} = f _ {2 1} = - f _ {1 2}
$$

联立求得

$$
\boldsymbol {a} _ {1} - \boldsymbol {a} _ {2} = \left(\frac {1}{m _ {1}} + \frac {1}{m _ {2}}\right) \boldsymbol {f} _ {1 2}
$$

令 $a_{12} = a_1 - a_2, a_{12}$ 是质点1相对质点2的加速度。方程改写为

$$
\mu \pmb {a} _ {1 2} = \pmb {f} _ {1 2}\tag{6.56}
$$

其中

$$
\mu = \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}}\tag{6.57}
$$

$\mu$ 称为 $m_{1}$ 和 $m_{2}$ 的折合质量。方程(6.56)就是质点1相对于质点2的相对动力学方程。此方程告诉我们，质点1在质点2的参照系中运动时所遵循的动力学方程仍满足质点1（称动质点）受到的力与质点1相对质点2的加速度成正比，但比例系数是两质点的折合质量（而不是动质点质量）。

原则上,质点1在质点2参照系中的动力学方程应写成:质点1的质量 $m_{1}$ 乘上质点1相对质点2的加速度 $a_{12}$ 等于质点1实际受到的力 $f_{12}$ 加上由于质点2参照系的加速运动带来的惯性力。这样,质点1的动力学方程中包含了质点2的运动,显然,处理不便。我们这里给出的相对动力学方程(6.56)只涉及质点1的受力和运动。因此,二体问题的这种处理又称为等效一体问题。

显然, 若作 $a_{12} \rightarrow -a_{21}, f_{12} \rightarrow -f_{21}$ 代换, 方程(6.56) 可以变为

$$
\mu \boldsymbol {a} _ {2 1} = \boldsymbol {f} _ {2 1}
$$

即,变成质点 2 相对质点 1 的相对动力学方程。

下面对等效一体问题的处理方法作出讨论：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2bd7eb9829f9f0bf6d44200e9054641b1482e73d4665911855889b112a3dd454.jpg)


1）等效一体问题的动力学方程(6.56)，既是质点1在质心系中的动力学方程，又是质点2在质心系中的动力学方程。证明如下：

图6-16

如图 6-16 所示, 二质点系统在运动中, 质点 1、质点 2 和质心 C 始终在同一条直线上。设质点 1 和质点 2 相对于质心的位矢分别为 $r_{1C}$ 和 $r_{2C}$ , 有关系:

$$
\begin{array}{r l} & {\pmb {r} _ {1 C} = \frac {m _ {2}}{m _ {1} + m _ {2}} \pmb {r} _ {1 2}, \qquad \pmb {r} _ {2 C} = - \frac {m _ {1}}{m _ {1} + m _ {2}} \pmb {r} _ {1 2}} \\ & {\frac {\Delta \pmb {r} _ {1 C}}{\Delta t} = \frac {m _ {2}}{m _ {1} + m _ {2}} \frac {\Delta \pmb {r} _ {1 2}}{\Delta t}, \qquad \frac {\Delta \pmb {r} _ {2 C}}{\Delta t} = - \frac {m _ {1}}{m _ {1} + m _ {2}} \frac {\Delta \pmb {r} _ {1 2}}{\Delta t}} \end{array}\tag{6.58}
$$

当 $\Delta t\to 0$ 时有

$$
\boldsymbol {v} _ {1 C} = \frac {m _ {2}}{m _ {1} + m _ {2}} \boldsymbol {v} _ {1 2}, \quad \boldsymbol {v} _ {2 C} = - \frac {m _ {1}}{m _ {1} + m _ {2}} \boldsymbol {v} _ {1 2}\tag{6.59}
$$

同理

$$
\pmb {a} _ {1 C} = \frac {m _ {2}}{m _ {1} + m _ {2}} \pmb {a} _ {1 2}, \qquad \pmb {a} _ {2 C} = - \frac {m _ {1}}{m _ {1} + m _ {2}} \pmb {a} _ {1 2}\tag{6.60}
$$

所以,等效一体问题的动力学方程(6.56)可以改写,即

$$
\mu \boldsymbol {a} _ {1 2} = \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} \boldsymbol {a} _ {1 2} = f _ {1 2}
$$

则

$$
m _ {1} \pmb {a} _ {1 C} = f _ {1 2}\tag{6.61}
$$

或

$$
m _ {2} a _ {2 C} = - f _ {1 2} = f _ {2 1}\tag{6.62}
$$

方程(6.61)、(6.62)分别为质点1、质点2在质心系中的动力学方程。此处质心系是惯性系。

2）等效一体问题中的动能表达式

$$
E _ {\mathrm{k}} = \frac {1}{2} \mu v _ {1 2} ^ {2}\tag{6.63}
$$

等于二体系统在质心系中的系统总动能。证明如下：

质心系中系统总动能为

$$
\begin{array}{r l} \frac {1}{2} m _ {1} v _ {1 C} ^ {2} + \frac {1}{2} m _ {2} v _ {2 C} ^ {2} & = \frac {1}{2} m _ {1} \left(\frac {m _ {2}}{m _ {1} + m _ {2}} v _ {1 2}\right) ^ {2} + \frac {1}{2} m _ {2} \left(\frac {m _ {1}}{m _ {1} + m _ {2}} v _ {1 2}\right) ^ {2} \\ & = \frac {1}{2} \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} v _ {1 2} ^ {2} \left(\frac {m _ {2}}{m _ {1} + m _ {2}} + \frac {m _ {1}}{m _ {1} + m _ {2}}\right) = \frac {1}{2} \mu v _ {1 2} ^ {2} \end{array}
$$

其中已利用式(6.59)。证毕。

3）等效一体问题中的动能定理表述为

$$
A _ {1} ^ {\text {内}} = \frac {1}{2} \mu v _ {1 2} ^ {2} - \frac {1}{2} \mu (v _ {1 2}) _ {0} ^ {2}\tag{6.64}
$$

其中 $A_{1}^{内}$ 是作用在质点 1 上的内力对质点 1 做的功。由于二体系统是孤立系统，外力为零， $A^{外} \equiv 0$ 。

设法把这个二质点孤立系统在惯性系中(包括质心系)写出动能定理。根据柯尼希定理(5.13)，动能包括两部分，质心运动动能 $\frac{Mv_{c}^{2}}{2}$ 和相对质心运动的动能 $(E_{k}^{\prime})$ 。由于这里讨论的二体系统是孤立系统，质心运动动能不变，所以动能的增量等于系统在质心系中动能的增量，即等效一体问题下的动能(6.63)的增量。因此，惯性系中动能定理可以写为

$$
A _ {\text {惯}} = \frac {1}{2} \mu v _ {1 2} ^ {2} - \frac {1}{2} \mu (v _ {1 2}) _ {0} ^ {2}\tag{6.65}
$$

比较方程(6.64)和(6.65)，有结论：

（i） $A_{内}=A_{惯}$ ，这是因为作为作用力与反作用力的一对内力做的功与参照系的选择无关，对于不同的惯性系，或对于非惯性系都一样。这个结论，在摩擦力情况下，我们早已知道。

（ii）对于二体孤立系统，等效一体问题下的动能定理等同于质心系中的动能定理，它与惯性系下系统动能定理完全相同。

4) 二质点孤立系统的实际处理, 可以采用如下方法:

（i）利用等效一体方程(6.56)，选定“动”质点和“静”质点，质量为折合质量 $\mu = \frac{m_{1} m_{2}}{m_{1} + m_{2}}$ 的“动”质点相对“静”质点运动，写出等效一体方程，并求解此方程，得所求之结论。

而且对应于等效一体方程的动量定理、动能定理、角动量定理均正确。

（ii）选定“动”质点和“静”质点，而质点质量均保持不变(仍为 $m_{1},m_{2}$ )，写出“动”质点相对“静”质点运动的动力学方程，并求解此方程。在所得结论中，把动质点的质量改为折合质量

$\mu$ ,便成所求结论。这一步骤称为二体修正。

（iii）上述方法（ii），在讨论万有引力问题时失效！这是因为在设定的“动”、“静”质点而又保持两质点质量不变条件下，由动力学方程所求得的结论中，不会出现“动”质点质量。无法依（ii）中方法给出二体修正。

如何利用(ii)，对结论作出二体修正？

设质量分别为 M, m 的二质点孤立系统，在相互引力作用下运动。利用等效一体方程 (6.56)，选定 m 为“动”质点，M 为“静”质点，令“动”质点质量为 $\mu = \frac{Mm}{M + m}$ ，写出方程

$$
- G \frac {M m}{r ^ {2}} \frac {r}{r} = \frac {M m}{M + m} \ddot {r}
$$

其中 $r$ 为“动”质点的相对位矢。改写此式为

$$
- G \frac {M + m}{r ^ {2}} \frac {r}{r} = \ddot {r}\tag{6.66}
$$

再利用方法(ii)，令 $m$ 为“动”质点， $M$ 为“静”质点，质量 $m, M$ 均不变，写出 $m$ 相对 $M$ 的相对运动的动力学方程

$$
- G \frac {M m}{r ^ {2}} \frac {r}{r} = m \ddot {r}
$$

其中 $r$ 仍为“动”质点的相对位矢。改写此式为

$$
G \frac {M}{r ^ {2}} \frac {r}{r} = \ddot {r}\tag{6.67}
$$

比较式(6.66)和(6.67)可知,利用方法(Ⅱ)所得方程(6.67)中不出现“动”质量m,只出现“静”质量M,所以由此方程所得结论中也不出现“动”质量m,只出现“静”质量M。而且方程(6.67)中的“静”质量M,在利用等效一体方程(6.56)所得利用方程(6.66)中,变为 $(M+m)$ 。由此可以得到利用方法(Ⅱ)处理万有引力问题的二体修正方法:把由方法(Ⅱ)所得的结论中出现的“静”质量M改成质量之和 $(M+m)$ ,便可得到所求的结论。

例如，在二体问题下，开普勒第三定律的表达式（由太阳静止不动得到）

$$
T ^ {2} = \frac {4 \pi^ {2}}{G M} a ^ {3}
$$

可以直接作出二体修正,变为

$$
T ^ {2} = \frac {4 \pi^ {2}}{G (M + m)} a ^ {3}
$$

这个比例系数不仅与 M 有关, 还与各行星质量 m 有关。由于行星质量远小于太阳质量 M, 所以这个修正不大。以最大行星木星为例, $m = 1.90 \times 10^{27}$ 千克, 而太阳质量 $M = 1.99 \times 10^{30}$ 千克, m/M 约为千分之一。

【练习6-28】假设宇宙空间的一个惯性系中，有两颗相距为 $d$ ，质量分别为 $M$ 和 $m$ 的静止不动的星球，在万有引力的相互作用下，开始相向运动。求两星球自静止起，至相碰止，共经历多长时间？设两星球半径远比相互间距离小。

分析与解一 在质心系中处理,如图 6-练 28 所示,C 为系统质心,离 M、m 的初始距离分别为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/099aa6da3dea394892e72a267024459620687c55320a5de85dca0fa7b537a90b.jpg)


$$
d _ {M} = \frac {m}{M + m} d, \quad d _ {m} = \frac {M}{M + m} d
$$


图6-练28


因系统初始静止, 又无外力作用, 所以在系统运动过程中, 质心 C 始终静止。因此两星球自静止起, 至相碰止, 经历的时间正好等于 m 从初始位置落到 C 点经历的时间。

m 落向 C 点, 初始受到来自 M 的大小为 $GMm/d^{2}$ 的引力。为了计算 m 落到 C 点过程中经历的时间, 可以等效地认为初始 m 受到来自 C 点处的引力

$$
G \frac {M m}{d ^ {2}} = G \frac {M m}{d _ {m} ^ {2}} \left(\frac {d _ {m}}{d}\right) ^ {2} = G \frac {M ^ {\prime} m}{d _ {m} ^ {2}}
$$

这个表达式表示在 $C$ 点处有一个质量为

$$
M ^ {\prime} = M \left(\frac {d _ {m}}{d}\right) ^ {2}
$$

的物体施予 m 的引力。

m 自初始位置静止起, 至落到 C 点止 (M 也达 C 点, 相碰), 利用开普勒第三定律, 算出经历时间 t 为

$$
\begin{array}{l} t = \frac {1}{2} T ^ {\prime} = \frac {1}{2} \sqrt {\frac {4 \pi^ {2}}{G M ^ {\prime}} \left(\frac {1}{2} d _ {m}\right) ^ {3}} = \frac {1}{2} \sqrt {\frac {4 \pi^ {2}}{G M} \left(\frac {d}{d _ {m}}\right) ^ {2} \cdot \frac {1}{8} d _ {m} ^ {3}} \\ = \frac {\pi}{2} \sqrt {\frac {d ^ {2}}{2 G M} d _ {m}} = \frac {\pi}{2} \sqrt {\frac {d ^ {3}}{2 G (M + m)}} \end{array}
$$

分析与解二 令 m 为动质点、M 为静质点，m、M 保持不变。同样利用开普勒第三定律，写出 m 从静止落至 M 处经历的时间 $t_{1}$ 为

$$
t _ {1} = \frac {1}{2} T = \frac {1}{2} \sqrt {\frac {4 \pi^ {2}}{G M} \left(\frac {1}{2} d\right) ^ {3}} = \frac {\pi}{2} \sqrt {\frac {d ^ {3}}{2 G M}}
$$

再作二体修正： $M\to M + m$ ，得到 $M,m$ 相碰需经历时间

$$
t = \frac {\pi}{2} \sqrt {\frac {d ^ {3}}{2 G (M + m)}}
$$

以上两解法，显然后者(利用二体修正)更简捷。

【练习6-29】有两个质量均为 $m$ 的质点 $A$ 和 $B$ 用一根劲度系数为 $k$ 、自然长度为 $a$ 的轻弹簧相连，静置于光滑的水平面上。第三个质量也为 $m$ 的质点 $C$ 以垂直于弹簧的水平速度 $V$ 运动，射中质点 $B$ ，并粘在 $B$ 上。为使系统在以后的运动中弹簧拉伸到最大长度 $3a$ ，试求质点 $C$ 在与 $B$ 碰前的速度 $V$ 应为多大？

分析与解一 先在静参照系中考察 C 与 B 的碰撞过程。因碰撞是完全非弹性碰撞，两质点粘在一起，质量变为 2m。易知，这个质量为 2m 的质点速度 v = V/2。

下面应用孤立二体问题处理。它包含等效一体问题方程、动能定理、动量定理、角动量定理，以及可能存在的守恒方程。

设未受碰撞的质点 A 作为“静”质点，粘在一起的质点 $(B, C)$ 作为“动”质点。“动”质点质量改用折合质量，即

$$
\mu = \frac {2 m \cdot m}{2 m + m} = \frac {2}{3} m\tag{①}
$$

“动”质点相对“静”质点运动，机械能守恒，即

$$
\frac {1}{2} \mu (\dot {r} ^ {2} + r ^ {2} \dot {\varphi} ^ {2}) + \frac {1}{2} k (r - a) ^ {2} = \frac {1}{2} \mu v ^ {2} = \frac {1}{8} \mu V ^ {2}\tag{②}
$$

“动”质点对“静”质点角动量守恒，即

$$
\dot {\mu r ^ {2}} \dot {\varphi} = \mu a v = \frac {1}{2} \mu a V\tag{③}
$$

当 $r = r_{\max} = 3a$ 时， $\dot{r} = 0$ ，代入式②、③，得

$$
9 \mu a ^ {2} \dot {\varphi} ^ {2} + 4 k a ^ {2} = \frac {1}{4} \mu V ^ {2}\tag{④}
$$

$$
9 a ^ {2} \dot {\varphi} = \frac {1}{2} a V\tag{⑤}
$$

联立式④、⑤，消去 $\dot{\varphi}$ ，并代入式①，得 $C$ 质点碰前速度

$$
V = 3 a \sqrt {\frac {3 k}{m}}.\tag{⑥}
$$

分析与解二 采用系统碰后的质心平动系, 讨论质量为 $2m$ 的质点 $(B, C$ 粘在一起) 的运动。

系统(A、B、C、弹簧)质心在静系中速度为

$$
v _ {\mathrm{C}} = \frac {m V}{3 m} = \frac {1}{3} V\tag{⑦}
$$

质量为 $2m$ 的质点，刚碰后在质心系中速度

$$
v _ {0} ^ {\prime} = v - v _ {\mathrm{C}} = \frac {1}{2} V - \frac {1}{3} V = \frac {1}{6} V\tag{⑧}
$$

$2m$ 质点离质心的距离

$$
r _ {0} ^ {\prime} = \frac {1}{3} a\tag{⑨}
$$

以及对质心的角动量(初始值)

$$
2 m \cdot r _ {0} ^ {\prime} \cdot v _ {0} ^ {\prime} = 2 m \cdot \frac {1}{3} a \cdot \frac {1}{6} V = \frac {1}{9} m a V\tag{⑩}
$$

由于 $2m$ 质点相对质心未拉伸的弹簧长度为

$$
r _ {0} ^ {\prime} = \frac {1}{3} a
$$

所以相对质心的一段弹簧的劲度系数应为

$$
k ^ {\prime} = 3 k\tag{⑪}
$$

因此，在质心系中 $2m$ 质点运动中的弹性势能应写为

$$
U ^ {\prime} = \frac {1}{2} k ^ {\prime} (r ^ {\prime} - r _ {0} ^ {\prime}) ^ {2} = \frac {3}{2} k \left(r ^ {\prime} - \frac {1}{3} a\right) ^ {2}\tag{⑫}
$$

其中 $r'$ 为运动中 2m 质点离质心的距离,有

$$
r = 3 r ^ {\prime}
$$

此处 r 为系统运动中弹簧总长。因此，在弹簧最大伸长时，有

$$
r = r _ {\max} = 3 a, \quad r ^ {\prime} = r _ {\max} ^ {\prime} = \frac {1}{3} r _ {\max} = a
$$

分别写出质心系中 $2m$ 质点满足的机械能守恒和角动量守恒方程

$$
\frac {1}{2} \circ 2 m \left(\dot {r} ^ {\prime 2} + r ^ {\prime 2} \dot {\varphi} ^ {2}\right) + \frac {3}{2} k \left(r ^ {\prime} - \frac {1}{3} a\right) ^ {2} = \frac {1}{2} \circ 2 m \left(\frac {1}{6} V\right) ^ {2}\tag{⑬}
$$

$$
2 m r ^ {\prime 2} \dot {\varphi} = \frac {1}{9} m a V\tag{⑭}
$$

代入 $r' = r_{max}' = a, \dot{r}' = 0$ ，消去 $\dot{\varphi}$ ，解得

$$
V = 3 a \sqrt {\frac {3 k}{m}}\tag{⑮}
$$

分析与解三 本系统在 B、C 两质点碰撞前后，相对弹簧上系统质心角动量守恒，碰后机械能守恒。

设系统在 B、C 质点碰后粘在一起的瞬间，系统转动角速度为 $\omega_{0}$ ，写出角动量守恒方程为

$$
m \cdot \frac {1}{3} a \cdot V = \left[ 2 m \left(\frac {1}{3} a\right) ^ {2} + m \left(\frac {2}{3} a\right) ^ {2} \right] \omega_ {0}\tag{⑯}
$$

从中解得

$$
\omega_ {0} = \frac {V}{2 a}\tag{⑰}
$$

设系统中弹簧达最大长度 3a 时, 系统转动角速度为 $\omega$ , 写出角动量守恒、机械能守恒方程

$$
m \circ \frac {1}{3} a \circ V = [ 2 m a ^ {2} + m (2 a) ^ {2} ] \omega\tag{⑱}
$$

$$
\frac {1}{2} \left[ 2 m \left(\frac {1}{3} a\right) ^ {2} + m \left(\frac {2}{3} a\right) ^ {2} \right] \omega_ {0} ^ {2} = \frac {1}{2} \left[ 2 m a ^ {2} + m (2 a) ^ {2} \right] \omega^ {2} + \frac {1}{2} k (2 a) ^ {2}\tag{⑲}
$$

从式⑱)解得

$$
\omega = \frac {V}{1 8 a}\tag{⑳}
$$

将式⑰、⑳代入式⑲，解出 C 质点碰前速度

$$
V = 3 a \sqrt {\frac {3 k}{m}}
$$

【练习6-30】一双星系统，两颗星的质量分别为 $M$ 和 $m$ （设 $M > m$ ），距离为 $d$ ，在引力作用下绕不动质心作圆周运动。设这两颗星近似为质点。在超新星爆炸中，质量为 $M$ 的星体损失质量 $\Delta M$ 。假设爆炸是瞬时的、球对称的，并且对残余体不施加任何作用力（或作用力抵消），对另一颗星也无直接作用。试求，在什么条件下，余下的新的双星系统仍被约束而不相互远离。

分析与解一 原系统在引力作用下,分别绕质心作圆周运动,相互不远离,这是一个被约束的系统,系统总机械能量必定小于零。在突然发生爆炸,使质量为 M 的星体损失质量 $\Delta M$ 的情况下,系统是否为约束系统的判定,必须把系统总机械能量除去质心平动动能后加以判定,即判定质心系中总机械能是否小于零,若小于零,系统便为约束系统,大于或等于零则不是。

在超新星爆炸之前，质心静止。设以质心为原点， $r_{1}$ 和 $r_{2}$ 为 M 和 m 至质心的距离。则

$$
r _ {1} + r _ {2} = d, \quad r _ {1} = \frac {m d}{M + m}, \quad r _ {2} = \frac {M d}{M + m}
$$

两星体在万有引力作用下绕质心作圆周运动, 设 $\omega$ 为运动角速度, 写出其中一个星体的动力学方程

$$
M r _ {1} \omega^ {2} = \frac {G M m}{d ^ {2}}
$$

解得

$$
\omega^ {2} = \frac {G (M + m)}{d ^ {3}}
$$

在此式中， $\omega$ 仅与两质量之和有关，所以 m 绕质心的角速度也为此值。

超新星爆炸之后瞬间， $\Delta M$ 脱离星体 M，剩余的质量 $M - \Delta M$ 相对原质心的角速度未变，两星距离未变。所以新系统的新势能为

$$
E _ {\mathrm{p}} = - \frac {G (M - \Delta M) m}{d}
$$

在新质心系中的动能为

$$
E _ {\mathrm{k}} = \frac {1}{2} (M - \Delta M) (r _ {1} \omega) ^ {2} + \frac {1}{2} m (r _ {2} \omega) ^ {2} - E _ {\mathrm{k0}}
$$

其中 $E_{k0}$ 为质心的动能。为了求出 $E_{k0}$ ，先求质心速度

$$
v _ {\mathrm{C}} = \frac {m (r _ {2} \omega) - (M - \Delta M) (r _ {1} \omega)}{M - \Delta M + m} = \frac {\Delta M (r _ {1} \omega)}{M - \Delta M + m}
$$

这里利用了两星体系统在质心系中动量为零这一事实，即 $mr_{2}\omega = Mr_{1}\omega$ 。所以新系统在新质心系中的总机械能为

$$
\begin{array}{r l} E _ {\mathrm{p}} + E _ {\mathrm{k}} & = - \frac {G (M - \Delta M) m}{d} + \frac {1}{2} (M - \Delta M) (r _ {1} \omega) ^ {2} + \frac {1}{2} m (r _ {2} \omega) ^ {2} \\ & - \frac {1}{2} (M - \Delta M + m) \frac {(\Delta M) ^ {2} (r _ {1} \omega) ^ {2}}{(M - \Delta M + m) ^ {2}} \end{array}
$$

利用新系统为约束系统的条件

$$
E _ {\mathrm{p}} + E _ {\mathrm{k}} <   0
$$

整理后得到

$$
\Delta M <   \frac {1}{2} (M + m)
$$

运算中利用了 $Gm / d = r_1d\omega^2, r_1 / r_2 = m / M$ ，以及式 $r_1$ 和 $r_2$ 的表达式。

分析与解二 利用二体孤立系统的等效一体问题处理。因为等效一体问题中的动能等于质心系中系统总动能。无需从原惯性系总动能减去质心动能得到。

新系统的相互作用势能为

$$
E _ {\mathrm{p}} ^ {\prime} = - \frac {G (M - \triangle M) m}{d}
$$

新系统在质心系中的动能为

$$
E _ {\mathrm{k}} ^ {\prime} = \frac {1}{2} \mu (\omega d) ^ {2}
$$

为使新系统不分离,质心系中机械能应满足

$$
E _ {\mathrm{p}} ^ {\prime} + E _ {\mathrm{k}} ^ {\prime} <   0
$$

即

$$
\frac {1}{2} \frac {(M - \Delta m) m}{M - \Delta M + m} \omega^ {2} d ^ {2} - \frac {G (M - \Delta M) m}{d} <   0
$$

利用

$$
\omega^ {2} = \frac {G (M + m)}{d ^ {3}}, \quad \omega^ {2} d ^ {2} = \frac {G (M + m)}{d}
$$

代入得

$$
\frac {1}{2} \frac {(M - \triangle M) m}{M - \triangle M + m} \frac {G (M + m)}{d} - \frac {G (M - \triangle M) m}{d} <   0
$$

化简得

$$
\frac {M + m}{2 (M - \Delta M + m)} <   1
$$

最后得系统不分离条件

$$
\Delta M <   \frac {1}{2} (M + m)
$$

此处，结论是一样的，但方法简便多了。

## 6.7 例题

【例题 6-1】在光滑的水平桌面上,一个质量为 m 的质点系于一根原长为 a 的轻橡皮绳的一端,橡皮绳的另一端系于桌面上一固定点 O。橡皮绳拉伸时的劲度系数为 k。若质点在开始时被拉至距 O 点距离为 2a 处,并给质点在垂直于橡皮绳方向以初速度 V。

1) 为使质点绕 O 点作圆周运动, 求 V 的大小;

2）为使橡皮绳不松弛， $V$ 的最小值 $V_{\mathrm{min}}$ 为多大？

3) 当 $0 < V < V_{\min}$ 时，质点在运动中距 $O$ 点的最小距离 $r_{\min}$ 为多大？

分析与解 1) 质点作圆周运动, 橡皮绳伸长量 $2a - a = a$ 不变。由圆周运动的动力学方程

$$
k a = m \frac {V ^ {2}}{2 a}
$$

解得

$$
V = a \sqrt {\frac {2 k}{m}}\tag{①}
$$

2）为使橡皮绳不松弛，质点在运动中离 O 点最短距离应等于 a。由于在此运动过程中，质点受力指向 O 点，相对于 O 点的力矩为零，所以对于 O 点角动量守恒（或开普勒第二定律成立）。与此同时，本系统机械能守恒。

设初始时，质点速度取最小值 $V_{\mathrm{min}}$ ，质点在离 $O$ 点距离等于 $a$ 时的速度为 $v$ ，速度 $v$ 必垂直于此时质点与 O 点的连线(否则,质点与 O 点距离会小于 a,绳有松弛)。写出角动量守恒和机械能守恒方程

$$
2 a V _ {\min} = a v\tag{②}
$$

$$
\frac {1}{2} m V _ {\min} ^ {2} + \frac {1}{2} k a ^ {2} = \frac {1}{2} m v ^ {2}\tag{③}
$$

联立式②和③，消去 v，求得

$$
V _ {\min} = a \sqrt {\frac {k}{3 m}}\tag{④}
$$

3) 当质点初始速度 $V$ 在 0 到 $V_{\min}$ 范围内时, 质点在运动中橡皮绳将会有松弛。在绳未松弛阶段, 质点受到指向 $O$ 点的弹力, 相对于 $O$ 点的力矩为零; 在绳松弛阶段, 质点不受弹力作用 (水平方向无外力), 相对于 $O$ 点的力矩仍为零。因此, 角动量守恒仍然成立。与此同时, 机械能守恒成立, 只是松弛阶段无外力 (水平方向) 作用, 即无弹力势能。

设质点距 O 点最小距离为 $r_{min}$ ，对应的速度为 v。此速度方向必与质点与 O 点最短距离的连线垂直。分别写出两个守恒方程

$$
2 a V = r _ {\mathrm{min}} v\tag{⑤}
$$

$$
\frac {1}{2} m V ^ {2} + \frac {1}{2} k a ^ {2} = \frac {1}{2} m v ^ {2}\tag{⑥}
$$

方程⑤和⑥中的未知量是 $r_{min}$ 和 v，联立方程⑤和⑥，消去 v，求得

$$
r _ {\min} = \frac {2 V a}{\sqrt {V ^ {2} + \frac {k}{m} a ^ {2}}}\tag{⑦}
$$

【例题6-2】质量相等的四个质点 $A, B, C, D$ 用不可伸长的细绳相连，置于光滑的水平桌面上，且满足 $AB = BC = CD$ ，并构成正六边形的三个边。初始时，各绳拉直但无张力。如图6-例2(a)所示。然后在质点 $A$ 上作用一个沿 $BA$ 方向的冲量，使质点 $A$ 突然得到一个沿 $BA$ 方向的速度 $u$ 。证明：与此同时质点 $D$ 将获得沿 $DC$ 方向、大小为 $u / 13$ 的速度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/7711ac36e1a176a7fecccf42a15bfa70af775a8de466d7b1561be31c9d5d0daf.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d73d7b35e467960701e623fff54e6459682a916ac368b25148215ea4c3ef37ac.jpg)



(b)



图6-例2


分析与解 设 D 沿 DC 方向速度为 $u_{1}$ ，再设 B 的速度为 $(u, v_{B})$ ，C 的速度为 $(u_{1}, v_{C})$ ，这里已考虑到细绳 AB 和 CD 不可伸长。各质点速度示于图 6-例 2(b) 中。

A 得到速度 u，且冲量沿 BA 方向，所以系统在垂直于 BA 方向的动量守恒，即

$$
m \left(v _ {B} + v _ {C} \cos 6 0 ^ {\circ} - u _ {1} \cos 3 0 ^ {\circ} - u _ {1} \cos 3 0 ^ {\circ}\right) = 0
$$

绳 $BC$ 上 $B$ 和 $C$ 沿 $BC$ 方向的速度分量相等，以保证 $BC$ 长度不变，得

$$
u \cos 6 0 ^ {\circ} - v _ {B} \cos 3 0 ^ {\circ} = u _ {1} \cos 6 0 ^ {\circ} - v _ {C} \cos 3 0 ^ {\circ}
$$

以上两方程中未知量有三个： $u_{1}$ 、 $v_{B}$ 、 $v_{C}$ 。需再找一个方程。

由于冲量沿 BA 方向, 过 B 点, 对于过 B 点垂直于桌面的轴的冲量矩为零, 所以系统对此轴角动量守恒, 即

$$
2 m u _ {1} \cdot \overline {{{B C}}} \cos 3 0 ^ {\circ} + m v _ {C} \cdot \overline {{{B C}}} \cos 6 0 ^ {\circ} = 0
$$

联立以上三式，消去 $v_{B}, v_{C}$ ，得

$$
u _ {1} = \frac {u}{1 3}
$$

【例题6-3】用一根不可伸长的细绳一端连着处在光滑水平面上质量为 $m$ 的质点，另一

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2eb2c8d453b20f01d5d41a5f7a905a6874468c1757110121faaca8397eace44a.jpg)


端穿过一光滑小孔 O 悬挂质量为 M 的物体。开始时使 m 距孔 O 的距离为 a，且有一垂直于绳的速度 v，如图 6-例 3 所示。试求当 m 再次运动到速度方向与绳垂直时，它离小孔的距离 x。


图6-例3


分析与解 考察由绳子、m 和 M 组成的系统，在运动中除了重力做功外其它外力均不做功。绳中张力为内力，由于绳不可伸长，作为内力的绳中张力对系统做功为零。因此，可以写出机械能守恒关系式

$$
\frac {1}{2} m v ^ {\prime 2} = \frac {1}{2} m v ^ {2} + M g h\tag{①}
$$

其中 h 为两种状态(m 的速度先后两次垂直于绳子)下 M 下降的高度,且满足

$$
h = a - x\tag{②}
$$

$v'$ 为 m 再次运动到速度方向与绳垂直时，m 的速度大小。由于在这两种状态下，M 的速度均为零，所以机械能关系式中 M 的动能均为零。

事实上式①中包含了两个未知量 $h$ 和 $v'$ ，或者说 $x$ 和 $v'$ 。为求 $x$ ，还需寻找一个方程。

如果把通过小孔 O 的铅垂线取作 z 轴, 系统所受外力有: m 所受重力, 水平面给 m 的支承力, 小孔给绳的约束力, 以及 M 所受重力。它们对于 z 轴的总力矩为零, 所以系统对 z 轴角动量守恒, 得

$$
m x v ^ {\prime} = m a v\tag{③}
$$

把式③中的 $v'$ 、式②中的 h 分别代入式①，得

$$
m \frac {a ^ {2} v ^ {2}}{x ^ {2}} - m v ^ {2} = 2 M g (a - x)
$$

整理得

$$
\left(x ^ {2} - \frac {m v ^ {2}}{2 M g} x - \frac {m v ^ {2}}{2 M g} a\right) (x - a) = 0
$$

此式中 x 的一个解 x = a，为开始状态。解二次方程式，得解

$$
x = \frac {1}{2} \left[ \frac {m v ^ {2}}{2 M g} \pm \sqrt {\left(\frac {m v ^ {2}}{2 M g}\right) ^ {2} + 4 a \frac {m v ^ {2}}{2 M g}} \right]
$$

x 应取正值, 因此最后得

$$
x = \frac {m v ^ {2}}{4 M g} + \frac {1}{2} \sqrt {\frac {m v ^ {2}}{2 M g} \left(\frac {m v ^ {2}}{2 M g} + 4 a\right)}
$$

【例题6-4】一物自地面以第一宇宙速度竖直上抛，达最高点后返回地面上的抛掷点，求此物运动的时间。已知地球半径 $R_{\mathrm{E}} = 6400$ 公里，设此过程中地球静止不动。

分析与解 很容易算出此物所能达到的最高点离地面距离 h 。利用引力场中机械能守恒定律和第一宇宙速度 $v_{1}$ 的表达式，即

$$
\frac {1}{2} m \dot {v _ {1} ^ {2}} - G \frac {M _ {\mathrm{E}} m}{R _ {\mathrm{E}}} = - G \frac {M _ {\mathrm{E}} m}{R _ {\mathrm{E}} + h}\tag{①}
$$

$$
v _ {1} ^ {2} = \frac {G M _ {\mathrm{E}}}{R _ {\mathrm{E}}}\tag{②}
$$

联立解得

$$
h = R _ {\mathrm{E}}\tag{③}
$$

物体运动的路径可以看成是在地球引力作用下的一个退化了的椭圆的一部分,地球中心是一个焦点,半长轴等于 $R_{E}$ 。

这个运动路径是退化了的椭圆轨道, 可以这样理解: 若物体在最高点处有一个小的横向速度(垂直于此物与地心的连线), 物体将作一个非常扁的椭圆轨道运动。当此横向速度趋于零, 即得到本题的路径。容易看出, 在极限条件下, 这个扁椭圆半长轴等于 $R_{\mathrm{E}}$ , 因此其极限周期与在地球引力场中作半径为 $R_{\mathrm{E}}$ 的圆周运动周期相等, 即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/99e1b43d57f69427d7314c61c2f9147ff0a320d73ea2ad2c49a1ab835f2aef99.jpg)



图6-例4


$$
T _ {0} = \frac {2 \pi R _ {\mathrm{E}}}{v _ {1}} = 2 \pi \sqrt {\frac {R _ {\mathrm{E}}}{g}}\tag{④}
$$

这里已利用了第一宇宙速度表达式②，以及

$$
g = \sqrt {\frac {G M _ {\mathrm{E}}}{R _ {\mathrm{E}} ^ {2}}}\tag{⑤}
$$

物体自地面上抛,然后返回地面上抛掷点,可以用图6-例4中扁椭圆近似表出,自地心作为始点的矢径扫过的面积用图中阴影表示。设此扁椭圆的半长轴为a,半短轴为b,椭圆面积为 $\pi ab$ 。利用开普勒第二定律,可以直接写出极限情况下 $(a\rightarrow R,b\rightarrow0)$ 矢径扫过阴影部分需要的时间

$$
t = T _ {0} \frac {\frac {1}{2} \pi a b + a b}{\pi a b} = T _ {0} \left(\frac {1}{2} + \frac {1}{\pi}\right) = (\pi + 2) \sqrt {\frac {R _ {\mathrm{E}}}{g}} \approx 4. 1 2 \times 1 0 ^ {3} (\text {秒})
$$

这个时间 t 就是本题中物体的运动时间。

【例题6-5】一个质量为 $M$ 、半径为 $R$ 的星球以速度 $\pmb{V}$ 通过质量密度为 $\rho$ 的非常稀薄的气体，如图6-例5(a)所示。由于它的引力场，此星球将吸引迎面接近它的粒子，并俘获撞在它表面上的所有气体分子。设相对于速度 $\pmb{V}$ ，原子的热运动速度可以忽略，原子间的相互作用不计。求作用在星球上的阻力。

分析与解 为分析方便,选星球参照系,气体分子远处以速度 $(-V)$ 向星球运动。在星球引力场作用下,气体分子撞向星球的示意图如图6-例5(b)所示。

设刚能被此星球俘获的气体分子的瞄准距离为 b，该原子被俘获前瞬间的速率（A 点处速率）为 v，由角动量守恒和机械能守恒得

$$
v R = V b, \quad \frac {1}{2} v ^ {2} - \frac {G M}{R} = \frac {1}{2} V ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f882e2fe0a05d1c3c06b97fc4317d2efe70a667573755926693523d0a4a25c33.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/8ea3ea5d0548ae6761fc7ceba59ea543271a58c2cf2341bd772f408667b6896c.jpg)



(b)



图6-例5


联立消去 v, 解得

$$
b = \sqrt {R ^ {2} + \frac {2 G M R}{V ^ {2}}}.
$$

此星球受到的气体阻力等于单位时间吸引的动量,即

$$
f _ {\text {阻}} = (\pi b ^ {2} \bullet V \bullet \rho) V = \pi \rho V ^ {2} \Big (R ^ {2} + \frac {2 G M R}{V ^ {2}} \Big) = \pi R ^ {2} \rho \Big (V ^ {2} + \frac {2 G M}{R} \Big)
$$

这就是星球在速度为 V 时受到的空气阻力, 方向与 V 方向相反。

【例题6-6】质量为 $M$ 的宇航站和对接上的质量为 $m$ 的飞船沿圆形轨道围绕地球运动着，其轨道半径是地球半径 $R$ 的 $n = 1.25$ 倍。某瞬时，飞船从宇航站沿运动方向射出后沿椭圆轨道运动，其最远点到地心的距离为 $8nR$ 。问飞船与宇航站的质量比 $m / M$ 为何值时，飞船绕地球运行一周后正好与宇航站相遇。

分析与解 本题中只讨论宇航站和飞船分离后在无动力情况的飞行。飞船射出离开宇航站将遵从动量守恒定律；飞船与宇航站分离后各自轨道可由基本动力学方程(即开普勒第二定律和机械能守恒方程)处理；两者轨道与周期的关系可由开普勒第三定律处理。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0c6b5f7f355083284ee7e7b606106ac0ddc134860326d8c537f23de8a7083561.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6b3e663d71d0ddf1dcf55e3c101d9b516df4f4f4039e3345edc9b8a6f6b2490b.jpg)



(b)



图6-例6


如图 6-例 6(a) 所示, 飞船在未被射离宇航站前绕地球作圆周运动, 共同速度大小为 u, 有

$$
u = \sqrt {\frac {G M _ {\text {地}}}{n R}}\tag{①}
$$

设在圆轨道 C 点处, m 与 M 分离, 此时相对于地球球心, 飞船速度为 v, 宇航站速度为 V, 满足动量守恒定律

$$
(M + m) u = M V + m v
$$

得两者质量比的表达式

$$
\frac {m}{M} = \frac {u - V}{v - u}\tag{②}
$$

为求出比值,必须先求出满足题中条件的 v 和 V。

飞船与宇航站分离后，各自作椭圆轨道运动。由于 M > m，所以 v > V。因此，C 点是 M 的最远点，m 的最近点。如图 6-例 6(b) 所示。

下面的讨论,假设 v 和 V 同向。

设 $M$ 运行的椭圆轨道的最近点到地心距离为 $r$ ，则此椭圆半长轴为

$$
a _ {1} = \frac {1}{2} (n R + r)\tag{③}
$$

而 $m$ 运行的椭圆轨道的半长轴为

$$
a _ {2} = \frac {1}{2} (n R + 8 n R) = \frac {9}{2} n R\tag{④}
$$

再设 $M$ 和 $m$ 绕地球轨道的周期分别为 $T_{1}$ 和 $T_{2}$ ，由开普勒第三定律知

$$
\left(\frac {T _ {1}}{T _ {2}}\right) ^ {2} = \left(\frac {a _ {1}}{a _ {2}}\right) ^ {3}\tag{⑤}
$$

为了满足 $m$ 运行一周后 $M$ 与 $m$ 能够在 $C$ 点相遇，则需满足

$$
\frac {T _ {2}}{T _ {1}} = k (\text {正整数})\tag{⑥}
$$

因此，有

$$
\frac {a _ {2}}{a _ {1}} = \frac {9 n R}{n R + r} = k ^ {2 / 3}\tag{⑦}
$$

即

$$
\frac {r}{n R + r} = 1 - \frac {k ^ {2 / 3}}{9}\tag{⑧}
$$

再对 m 和 M 的轨道方程分别用基本动力学方程进行讨论, 解出含 r 的 v 和 V 的表达式。设 m 在远地点和 M 在近地点的速度大小分别为 $v_{1}$ 和 $V_{1}$ , 写出机械能守恒方程和开普勒第二定律, 即

$$
\frac {1}{2} m v ^ {2} - G \frac {M _ {\text {地}} m}{n R} = \frac {1}{2} m v _ {1} ^ {2} - G \frac {M _ {\text {地}} m}{8 n R}\tag{⑨}
$$

$$
n R v = 8 n R v _ {1}\tag{⑩}
$$

$$
\frac {1}{2} M V ^ {2} - G \frac {M _ {\text {地}} M}{n R} = \frac {1}{2} M V _ {1} ^ {2} - G \frac {M _ {\text {地}} M}{r}\tag{⑪}
$$

$$
n R V = r V _ {1}\tag{⑫}
$$

由式⑩和⑫解出 $v_{1}$ 和 $V_{1}$ ，分别代入式⑨和⑪，解得

$$
v _ {\cdot} = \frac {4}{3} \sqrt {\frac {G M _ {\text {地}}}{n R}}\tag{⑬}
$$

$$
V = \sqrt {\frac {2 r}{n R + r}} \sqrt {\frac {G M _ {\text {地}}}{n R}}\tag{⑭}
$$

将式①、⑬和⑭代入式②，得

$$
\frac {m}{M} = 3 \left(1 - \sqrt {\frac {2 r}{n R + r}}\right) = 3 - \sqrt {2 (9 - k ^ {2 / 3})}\tag{⑮}
$$

这里已利用式⑧的结果。

进一步确定 k。对 M 的轨道有要求，即 M 不能掉到地面，因此 r 应满足

$$
R <   r <   n R\tag{⑯}
$$

代入式⑧, k 应满足

$$
\frac {1}{n + 1} <   \left(1 - \frac {k ^ {2 / 3}}{9}\right) <   \frac {1}{2}\tag{⑰}
$$

由题中提供, n = 1.25, 解得

$$
9. 5 <   k <   1 1. 2\tag{⑱}
$$

$k$ 取正整数，则

$$
k _ {1} = 1 0 \quad \text {或} \quad k _ {2} = 1 1\tag{⑲}
$$

代入式⑮,得飞船与宇航站质量之比

$$
\left({\frac {m}{M}}\right) _ {1} = 0. 0 4 8 \quad {\text {或}} \quad \left({\frac {m}{M}}\right) _ {2} = 0. 1 5 3\tag{⑳}
$$

说明 当 V 与 v 反向时, 式②变为

$$
\frac {m}{M} = \frac {u + V}{v - u}\tag{②1}
$$

其余讨论均相同,得到的 k 值仍为式⑲,代入式⑳,得到

$$
\left(\frac {m}{M}\right) _ {1} = 5. 5 9 \quad \text {或} \qquad \left(\frac {m}{M}\right) _ {2} = 5. 8 4
$$

这个结果说明宇航站质量小于飞船质量。通常情况下，这个结果不合理，舍去。

【例题6-7】假设宇宙空间中远离其它星体有两质点 $A$ 和 $B$ , 它们的质量分别为 $m$ 和

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2732c85d67168fb79ad8ed8d1f92be56ce97771c4609667b998dfda1a8d7c0dc.jpg)



图6-例7


M。开始时，A 和 B 相距为 $l_{0}$ ，相对于某惯性系，A 静止，B 以初速 $v_{0}$ 沿 AB 连线方向运动。为维持 B 的速度不变，应对 B 施加一个沿着其运动方向的外力 F，如图 6-例 7 所示。

1) 试求 A、B 间距离最大时，外力 F 的值；

2) 计算从开始起到 A、B 间距离最大时，变力 F 做

的功。

分析与解 1) 为保持 B 的速度不变, B 受的合外力应等于零, F 应随时平衡 A 对 B 的引力。而 A 在 B 的引力作用下, 开始向着 B 运动, 两者间距将会变化, 所以 F 应该是一个变力。如果在题设的惯性系中讨论两者距离的变化将同时面对物体 A 在变力作用下的运动, 这是很困难的。考虑到题中要求 B 保持速度不变, 以 B 为参照系仍然是一个惯性系。在这个新参照系中, A 的速度为 $v_{0}$ , 方向沿 BA 连线背离 B 的方向。于是问题变得简单了, 只需求解以初速$v_{0}$ 在不动的 B 的引力作用下 A 能到达的最远距离 $l_{max}$ 。 $l_{max}$ 一经求出，A、B 间的引力便确定了，从而求得用以平衡作用于 B 上引力的外力 F。

在 B 参照系中, 写出可能的三种能量关系:

$$
\left[ - \frac {G M m}{l _ {\max}}, v _ {0} <   \sqrt {\frac {2 G M}{l _ {0}}} \right.\tag{①}
$$

$$
\frac {1}{2} m v _ {0} ^ {2} - \frac {G M m}{l _ {0}} = 0, \quad v _ {0} = \sqrt {\frac {2 G M}{l _ {0}}}\tag{②}
$$

$$
\left\lfloor \frac {1}{2} m v _ {A} ^ {\prime 2}, \quad v _ {0} > \sqrt {\frac {2 G M}{l _ {0}}} \right.\tag{③}
$$

即，只有 $v_{0}$ 小于逃逸速度时，才存在 A、B 间距最大值； $v_{0}$ 大于或等于逃逸速度时，不存在间距最大值； $l \rightarrow \infty$ ，此时， $F \rightarrow 0$ 。

在 $v_{0} < \sqrt{\frac{2GM}{l_{0}}}$ 的条件下，解得

$$
l _ {\max} = \frac {2 l _ {0} G M}{2 G M - l _ {0} v _ {0} ^ {2}}\tag{④}
$$

用于平衡 A 对 B 的引力作用, 外力 F 为

$$
F = \frac {G M m}{l _ {\max} ^ {2}} = \frac {(2 G M - l _ {0} v _ {0} ^ {2}) ^ {2} m}{4 G M l _ {0} ^ {2}}\tag{⑤}
$$

2）回到原参照系，初始时 B 的速度为 $v_{0}$ ，A 的速度为零，两者相距为 $l_{0}$ 。

在 $v_{0} < \sqrt{\frac{2GM}{l_{0}}}$ 条件下，当 $A, B$ 间相距为 $l_{\max}$ 时， $A$ 和 $B$ 的速度 $v_{A} = v_{B} = v_{0}$ 。利用功能原理，直接写出力 $F$ 做的功

$$
\begin{array}{r l} W & = \left(\frac {1}{2} m v _ {A} ^ {2} + \frac {1}{2} M v _ {B} ^ {2} - \frac {G M m}{l _ {\max}}\right) - \left(\frac {1}{2} M v _ {0} ^ {2} - \frac {G M m}{l _ {0}}\right) \\ & = \frac {1}{2} m v _ {0} ^ {2} + G M m \left(\frac {1}{l _ {0}} - \frac {1}{l _ {\max}}\right) = m v _ {0} ^ {2} \end{array}\tag{⑥}
$$

其中已利用关系式①。

在 $v_{0} > \sqrt{\frac{2GM}{l_{0}}}$ 的条件下，由关系式③求得 $B$ 参照系中，当 $l\to \infty$ 时，质点 $A$ 的速度 $v_{A}^{\prime}$ 为

$$
v _ {A} ^ {\prime} = \sqrt {v _ {0} ^ {2} - \frac {2 G M}{l _ {0}}}\tag{⑦}
$$

回到原参照系,质点 A 的速度 $v_{A}$ 为

$$
v _ {A} = v _ {0} - v _ {A} ^ {\prime} = v _ {0} - \sqrt {v _ {0} ^ {2} - \frac {2 G M}{l _ {0}}}\tag{⑧}
$$

B 的速度为 $v_{0}$ 。利用功能原理，直接写出力 F 做的功

$$
\begin{array}{r l} W & = \left(\frac {1}{2} m v _ {A} ^ {2} + \frac {1}{2} M v _ {0} ^ {2}\right) - \left(\frac {1}{2} M v _ {0} ^ {2} - \frac {G M m}{l _ {0}}\right) \\ & = \frac {1}{2} m \left(v _ {0} - \sqrt {v _ {0} ^ {2} - \frac {2 G M}{l _ {0}}}\right) ^ {2} + \frac {G M m}{l _ {0}} = m v _ {0} \left(v _ {0} - \sqrt {v _ {0} ^ {2} - \frac {2 G M}{l _ {0}}}\right) \end{array}\tag{⑨}
$$

在 $v_{0} = \sqrt{\frac{2GM}{l_{0}}}$ 条件下，可直接从关系式⑨得到

$$
W = m v _ {0} ^ {2}
$$

【例题6-8】一质量为 $m = 12 \times 10^{3} \mathrm{~kg}$ 的太空飞船在围绕月球的圆轨道上运动，其高度 $h = 100 \mathrm{~km}$ 。为使飞船降落到月球表面，喷气发动机在 $P$ 点作一次短时间发动。从喷口喷出的热气流相对飞船的速度为 $u = 10000 \mathrm{~m} / \mathrm{s}$ 。月球半径为 $R = 1700 \mathrm{~km}$ ，月球表面的落体加速度 $g = 1.7 \mathrm{~m} / \mathrm{s}^{2}$ 。飞船可用两种不同方式到达月球（如图6-例8所示）。

1）向前喷射，使飞船到达月球背面的 $A$ 点，并相切。 $A$ 点与 $P$ 点相对。

2）向外侧喷射，使飞船得到一指向月球中心的动量，其轨道与月球表面 B 点相切。

试分别计算上述两种情形下所需要的燃料量。

分析与解 飞船在 P 点短时间发动喷气发动机, 短时间内改变速度, 使轨道变成椭圆。按方式 1), P 为椭圆轨道的远月点, A 为近月点; 按方式 2), B 为近月点, P 既非近月点, 也非远月点。但后一种不改变横向速度。这两种方式都可以用基本动力学方程(即两个守恒方程)求解。求出两种轨道中, P 点处应该具有的速度, 然后应用动量守恒定律求出喷射的燃气质量。由于题中告知, 喷气发动机在短时间内发动, 因此, 在求喷射燃气量时, 近似成一次性喷射, 而非某段时间内的连续喷射。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/adf243ba49124d21e083ea3f674863985b1bbfcc9ebf2e9aeff0548d3a549018.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/723805fbf525d85b414ba76d59d5d445fc85b476d915731ac581865ec8f706be.jpg)



(b)



图6-例8


飞船在月球表面以上高 h 处作圆周运动, 其速率 $v_{0}$ 很容易求得, 有

$$
v _ {0} = \sqrt {\frac {G M}{R + h}} = \sqrt {\frac {g R ^ {2}}{R + h}} = 1 6 5 2 (\mathrm{m/s})
$$

1) 由于飞船在 P 点处短时间喷射，飞船位置几乎不变，仍在 P 点处。速度由 $v_{0}$ 减小为 $v_{a}$ 。令 A 点处速度为 $v_{A}$ ，分别写出两个守恒方程

$$
v _ {a} (R + h) = v _ {A} R, \quad \frac {1}{2} m v _ {a} ^ {2} - \frac {G M m}{R + h} = \frac {1}{2} m v _ {A} ^ {2} - \frac {G M m}{R}
$$

其中 M 为月球质量, m 为飞船质量。联立解得

$$
v _ {a} = \sqrt {\frac {2 g R ^ {3}}{(R + h) (2 R + h)}} = 1 6 2 8 (\mathrm{m/s})
$$

所以，反向喷气需使速度减少 $\Delta v$ ，有

$$
\Delta v = v _ {0} - v _ {a} = 2 4 (\mathrm{m/s})
$$

在一次性喷气的近似下,写出喷气前后的动量守恒关系

$$
m v _ {0} = (m - \Delta m _ {1}) v _ {a} + \Delta m _ {1} (v _ {a} + u)
$$

其中 $\Delta m_{1}$ 为方式1)中喷出燃气量，解得

$$
\Delta m _ {1} = \frac {m (v _ {0} - v _ {a})}{u} = 2 8. 8 (\mathrm{kg})
$$

2）向外侧喷射燃气，飞船得到一指向月球中心 O 点的分速度 $v_{r}$ 。令 B 点处速度为 $v_{B}$ 。分别写出两个守恒方程

$$
v _ {0} (R + h) = v _ {B} R, \quad \frac {1}{2} m \left(v _ {0} ^ {2} + v _ {\mathrm{r}} ^ {2}\right) - \frac {G M m}{R + h} = \frac {1}{2} m v _ {B} ^ {2} - \frac {G M m}{R}
$$

联立求解, 得

$$
v _ {r} = \frac {h}{R} v _ {0} = 9 7 (\mathrm{m/s})
$$

这就是方式2)所要求的在 $P$ 点得到的指向月球中心的速度分量。再利用一次性喷射近似，写出喷射前后在 $PO$ 方向的动量守恒关系

$$
0 = (m - \Delta m _ {2}) v _ {r} - \Delta m _ {2} (u - v _ {r}).
$$

其中 $\Delta m_{2}$ 为喷出的燃气量, 解得

$$
\Delta m _ {2} = \frac {m v _ {r}}{u} = 1 1 6. 4 (\mathrm{kg})
$$

对 $\Delta m_{1}$ 和 $\Delta m_{2}$ 作一比较，显然选择第一种方式登月节省燃料。

【例题6-9】考虑由一根穿过光滑桌面上小孔的不可伸长细绳相连的两个相等质量的质点组成的系统，如图6-例9(a)所示。设绳长为 $l$ ，求悬挂质点沿竖直方向运动时桌面上质点的运动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/411697ce6aadd97c03ab5576a6d3e5571fd4f7d5a66cae51691afbd50bd9670b.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/78b58d35c9508e1b2eacfd7cdf347f53ee17797e58ed8ed1a7c27eaed46c3b85.jpg)



(b)



图6-例9


分析与解 取原点在桌上圆孔处的柱坐标系 $(r, \theta, z)$ ，令 $z$ 轴向上为正。桌面上质点的坐标为 $(r, \theta, 0)$ ，悬挂质点的坐标为 $(0, 0, z)$ ，两质点坐标 $r$ 和 $z$ 满足关系 $r - z = l$ ，则

$$
\ddot {r} = \ddot {z}\tag{①}
$$

因此两质点系统的运动只有两个独立坐标,分别用 $r, \theta$ 描述。桌面上质点作平面运动,细绳张力 T 为有心力,写出方程

$$
m (\ddot {r} - r \dot {\theta} ^ {2}) = - T\tag{②}
$$

$$
m (\ddot {r \theta} + 2 \dot {r \theta}) = 0\tag{③}
$$

悬挂质点作竖直运动,方程为

$$
T - m g = m \ddot {z} = m \ddot {r}\tag{④}
$$

联立方程②、④，得

$$
2 m \ddot {r} - m r \dot {\theta} ^ {2} + m g = 0\tag{⑤}
$$

由方程③可得角动量守恒方程

$$
m r ^ {2} \dot {\theta} = L (\text {常量})\tag{⑥}
$$

联立方程⑤、⑥，消去 $\dot{\theta}$ ，得

$$
2 m \ddot {r} - \frac {L ^ {2}}{m r ^ {3}} + m g = 0\tag{⑦}
$$

讨论方程⑦的解：

（i）径向方程⑦的一个圆轨道解 $r = r_0$ 

$$
\ddot {r} = 0, \quad L ^ {2} = m ^ {2} r _ {0} ^ {3} g\tag{⑧}
$$

要求初速度满足

$$
\dot {r} = 0, \quad \dot {\theta} = \frac {L}{m r _ {0} ^ {2}} = \sqrt {\frac {g}{r _ {0}}}\tag{⑨}
$$

由此可知,给出初始角速度或初始角动量,作圆周运动的半径是一定的。此时,圆轨道上的离心力 $L^{2}/mr^{3}$ 正好与绳中拉力 mg 相等。

（ii）考虑对圆形轨道径向的微小偏离，考察运动的稳定性。令 $r = r_0 + \Delta r, \Delta r \ll r_0$ ，代入方程⑦，略去 $\Delta r / r_0$ 的二级及二级以上高级无穷小量，得到

$$
2 m \frac {\mathrm{d} ^ {2} (\Delta r)}{\mathrm{d} t ^ {2}} - \frac {L ^ {2}}{m r _ {0} ^ {3}} \left(1 - \frac {3 \Delta r}{r _ {0}}\right) + m g = 0\tag{⑩}
$$

代入圆轨道条件式⑧(径向扰动, L 不变), 得运动方程

$$
\frac {\mathrm{d} ^ {2} (\Delta r)}{\mathrm{d} t ^ {2}} + \frac {3 g}{2 r _ {0}} \Delta r = 0
$$

即

$$
\ddot {r} + \frac {3 g}{2 r _ {0}} (r - r _ {0}) = 0\tag{⑪}
$$

这是一个径向谐振动方程,角频率为

$$
\omega_ {r} = \sqrt {\frac {3 g}{2 r _ {0}}}\tag{⑫}
$$

由此可知，质点在圆形轨道附近作微振动，显然是一个稳定的运动。方程⑪的通解为

$$
r = r _ {0} + \varepsilon_ {0} \cos (\omega t + \alpha_ {0})\tag{⑬}
$$

其中 $\varepsilon_0, \alpha_0$ 由初始条件确定。设 $t = 0$ 时，

$$
\left\{ \begin{array}{l} r (0) = r _ {0} + \varepsilon_ {0} \\ \dot {r} (0) = 0 \end{array} \right.\tag{⑭}
$$

得运动方程的解为

$$
r (t) = r _ {0} + \varepsilon_ {0} \cos \omega t\tag{⑮}
$$

与径向微振动相伴的圆形轨道角运动，可由方程⑥的角动量守恒方程求解。由式⑥得

$$
\sum_ {\theta_ {0}} ^ {\theta} \mathrm{d} \theta = \sum_ {0} ^ {t} \frac {L}{m r ^ {2}} \mathrm{d} t \approx \sum_ {0} ^ {t} \frac {L}{m r _ {0} ^ {2}} \left(1 - 2 \frac {r - r _ {0}}{r _ {0}}\right) \mathrm{d} t
$$

再代入方程⑮,解得

$$
\theta (t) = \theta_ {0} + \frac {L}{m r _ {0} ^ {2}} \left(t - \frac {2 \varepsilon_ {0}}{\omega r _ {0}} \sin \omega t\right)\tag{⑯}
$$

选取初始条件, 即 t = 0 时,

$$
\theta (0) = \theta_ {0}, L = m r _ {0} ^ {2} \sqrt {\frac {g}{r _ {0}}}
$$

这个初始条件表示 L 是对应半径为 $r_{0}$ 而角速度为 $\sqrt{\frac{g}{r_{0}}}$ 的圆轨道的角动量。得到质点横向运动的解

$$
\theta (t) = \sqrt {\frac {g}{r _ {0}}} \left(t - \frac {2 \varepsilon_ {0}}{\omega r _ {0 .}} \sin \omega t\right)\tag{⑰}
$$

（iii）上述两种运动是方程⑦运动类型中有限的两种可能解。由于对方程⑦的完全解求解暂时有困难，这里仅作定性的讨论。

这个系统满足机械能守恒条件。方程⑦中表示存在两个力，重力 $mg$ 和离心力 $\frac{L^2}{mr^3}$ ，对应的势能分别为

$$
U _ {\text {重}} = m g z = m g (r - l)\tag{⑱}
$$

$$
U _ {\mathrm{cf}} = \frac {L ^ {2}}{2 m r ^ {2}}\tag{⑲}
$$

因此有效势能为

$$
V _ {\mathrm{eff}} (r) = m g (r - l) + \frac {L ^ {2}}{2 m r ^ {2}}\tag{20}
$$

总机械能为

$$
E = \frac {1}{2} (2 m) \dot {r} ^ {2} + V _ {\mathrm{eff}} (r)\tag{②1}
$$

其中 $0 \leqslant r \leqslant l$ 。这个等效势能曲线可由图6-例9(b)画出。由方程②1得径向速度

$$
\dot {r} = \pm \sqrt {\frac {1}{m} [ E - V _ {\mathrm{eff}} (r) ]}\tag{②2}
$$

允许运动发生的实际区域应满足

$$
V _ {\mathrm{eff}} (r) \leqslant E\tag{②3}
$$

由此得到几个结论：

(a) 允许运动区域 $V_{\mathrm{eff}}(r) \leqslant E$ ，由初始条件 $E = V_{\mathrm{eff}}(r)$ ，可以得到转折点处的最大和最小半径。

(b) 由有效势能可以求出桌面上质点作圆周运动的半径。由 $V_{\mathrm{eff}}(r)$ 的极小值确定 $r_0$ 。

$$
\left[ \frac {\mathrm{d} V _ {\text {eff}} (r)}{\mathrm{d} r} \right] _ {r = r _ {0}} = 0 = m g - \frac {L ^ {2}}{m r _ {0} ^ {3}}\tag{②4}
$$

$$
L ^ {2} = m ^ {2} r _ {0} ^ {3} g
$$

这个结论与方程⑧相同。

(c) 当 $E$ 稍大于 $V_{\mathrm{eff}}(r_0)$ 时, 桌面上的质点在 $r = r_0$ 附近的 $V_{\mathrm{eff}}(r)$ 势阱中进行微小的径向振动。这可以由方程⑦的改写形式

$$
2 m \ddot {r} = - \frac {\mathrm{d}}{\mathrm{d} r} V _ {\text { eff }} (r)\tag{26}
$$

看出。对其中 $V_{\mathrm{eff}}(r)$ 在 $r_{0}$ 点附近展开（展开成泰勒级数 $^{*}$ ）

$$
\begin{array}{r l} V _ {\text {eff}} (r) & = V _ {\text {eff}} (r _ {0}) + \frac {1}{1 !} \left[ \frac {\mathrm{d} V _ {\text {eff}} (r)}{\mathrm{d} r} \right] _ {r = r _ {0}} (r - r _ {0}) + \frac {1}{2 !} \left[ \frac {\mathrm{d} ^ {2} V _ {\text {eff}} (r)}{\mathrm{d} r ^ {2}} \right] _ {r = r _ {0}} (r - r _ {0}) ^ {2} \\ & + \frac {1}{3 !} \left[ \frac {\mathrm{d} ^ {3} V _ {\text {eff}} (r)}{\mathrm{d} r ^ {3}} \right] _ {r = r _ {0}} (r - r _ {0}) ^ {3} + \dots \\ & \approx V _ {\text {eff}} (r _ {0}) + \frac {1}{2} \left[ \frac {\mathrm{d} ^ {2} V _ {\text {eff}} (r)}{\mathrm{d} r ^ {2}} \right] _ {r = r _ {0}} (r - r _ {0}) ^ {2} \end{array}
$$

这里已利用式②4，并略去比 $(r - r_0)^2$ 更高级的小量。所以

$$
\frac {\mathrm{d}}{\mathrm{d} r} V _ {\text {eff}} (r) \approx \left[ \frac {\mathrm{d} ^ {2} V _ {\text {eff}} (r)}{\mathrm{d} r ^ {2}} \right] _ {r = r _ {0}} (r - r _ {0}) = V _ {\text {eff}} ^ {\prime \prime} (r _ {0}) (r - r _ {0})\tag{⑳}
$$

把式②7代入式②6，再改写为

$$
\ddot {r} + \frac {1}{2 m} V _ {\mathrm{eff}} ^ {\prime \prime} (r _ {0}) (r - r _ {0}) = 0\tag{28}
$$

因为 $V_{\mathrm{eff}}^{\prime}(r) = mg - \frac{L^{2}}{mr^{3}}$ ，所以有

$$
V _ {\text {eff}} ^ {\prime \prime} (r _ {0}) = \frac {3 L ^ {2}}{m r ^ {4}} \Big | _ {r = r _ {0}} = \frac {3 m ^ {2} r _ {0} ^ {3} g}{m r _ {0} ^ {4}} = \frac {3 m g}{r _ {0}}\tag{⑲}
$$

代入式②8，得

$$
\ddot {r} + \frac {3 g}{2 r _ {0}} (r - r _ {0}) = 0\tag{③0}
$$

这个方程就是方程⑪。

【例题 6-10】质量为 M 的重球用长为 l 的轻杆与固定点 O 铰链（无大小、无质量、无摩擦）相连。如果重球并不限制在某个竖直平面内，则称为球面摆。试分析球面摆的运动，并寻找重球运动的最高位置和最低位置。

分析与解（i）取柱坐标 $(\rho, \varphi, z), z$ 轴竖直向下，坐标原点在固定点 $O$ 点。小球运动中有一个约束方程，即

$$
\rho^ {2} + z ^ {2} = l ^ {2}\tag{①}
$$

因此球面摆的运动是二维运动。可以用两个方程处理。

（ii）根据“首选守恒”的原则，找守恒方程。重球运动中受两个力作用：一为重力，另一为杆中推力或拉力。因相对过 O 点竖直轴力矩始终为零，所以角动量在 z 轴方向分量守恒；又因重力是保守力，杆支撑力始终不做动，所以系统机械能守恒。这样可以由两个守恒方程代替两个动力学方程，足以处理这个二维运动系统。

（iii）写出两个守恒方程

$$
m \rho^ {2} \dot {\varphi} = L _ {z} (\text {常量})\tag{②}
$$

$$
\frac {1}{2} m \left(\dot {\rho} ^ {2} + \dot {\rho} ^ {2} \dot {\varphi} ^ {2} + \dot {z} ^ {2}\right) - m g z = E (\text {常量})\tag{③}
$$

联立式②、③，消去 $\dot{\varphi}$ 。利用 $\rho^2\dot{\varphi}^2 = \frac{m^2\rho^4\dot{\varphi}^2}{m^2\rho^2} = \frac{L_z^2}{m^2\rho^2}$ ，代入式③，并令 $v_{\perp}^{2} = \dot{\rho}^{2} + \dot{z}^{2}(v_{\perp}$ 为沿子午线方向速率），得

$$
v _ {\perp} ^ {2} + \left(\frac {L _ {z}}{m}\right) ^ {2} \frac {1}{\rho^ {2}} - 2 g z = \frac {2 E}{m}
$$

为了讨论重球所在最高、最低位置，利用式① $\rho^2 = l^2 - z^2$ ，代入上式得

$$
v _ {\perp} ^ {2} + \frac {L _ {z} ^ {2}}{m ^ {2} (l ^ {2} - z ^ {2})} - 2 g \dot {z} = \frac {2 E}{m}\tag{④}
$$

（iv）寻找最高、最低位置，即令 $v_{\perp} = 0$ 时得到重球在最高、最低位置 $z$ 满足的一个三次代数方程

$$
\frac {L _ {z} ^ {2}}{m ^ {2} (l ^ {2} - z ^ {2})} - 2 g z - \frac {2 E}{m} = 0
$$

整理得

$$
f (z) = \left(z + \frac {E}{m g}\right) (z + l) (z - l) + \frac {L _ {z} ^ {2}}{2 m ^ {2} g} = 0\tag{⑤}
$$

讨论这个方程：

设初始条件: $z = z_0 (|z_0| \leqslant l)$ , 沿子午线方向初速度为 $v_{\perp 0}$ , 沿纬度方向初速度为 $v_{//0}$ , 则 $E, L_z$ 的值分别为

$$
E = \frac {1}{2} m (v _ {\perp 0} ^ {2} + v _ {\parallel 0} ^ {2}) - m g z _ {0}\tag{⑥}
$$

$$
L _ {z} = m v _ {\parallel 0} \sqrt {l ^ {2} - z _ {0} ^ {2}}\tag{⑦}
$$

把这些值代入方程⑤,可得

$$
f (z _ {0}) = - \frac {v _ {\perp 0} ^ {2}}{2 g} (l ^ {2} - z _ {0} ^ {2}) \leqslant 0\tag{⑧}
$$

为了讨论方程⑤的三个 z 的解, 先定性地看一下 $f(z)$ 取值的趋势:

$$
\left\{ \begin{array}{l} f (- \infty) = - \infty \\ f (- l) > 0 \\ f (z _ {0}) \leqslant 0 \quad (- l <   z _ {0} <   l) \\ f (+ l) > 0 \\ f (+ \infty) = + \infty \end{array} \right.
$$

由此可知，方程⑤在 $(- \infty, -l)$ 之间至少有一个负根，这个根没有物理意义，舍去。

另外两个根,应根据方程⑧的两种初始情况分别处理:

(a) 当 $f(z_0) < 0$ 时，由方程⑧可知，初速度沿子午线方向的分量 $v_{\perp 0}$ 不等于零，在(-l,

$+l)$ 之间 z 有两个实根 $z_{1}, z_{2}$ ，而 $z_{0}$ 满足

$$
z _ {1} <   z _ {0} <   z _ {2}
$$

如图6-例10(a)左图所示，右图画出在 $z_{1} > 0$ 时，质点运动被限制在两个水平面 $z = z_{1}$ 和 $z = z_{2}$ 之间的运动轨迹。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/9af4e179d080be036047c834da257a2652197bedfb9485cdcc02f8422f0952e1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/cd936c9073445d6d89f2cfa972aced3118db8d330bab14e31d3c17be1186beee.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/2e3d8964715a7a910c0b164c5635352b8b064ce12d6c09c11ef140a2a8b8185d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/87687d32dafaab971d8b97393aedf813c0a09d79b26f483cd93498b9c9726205.jpg)



(b)



图6-例10


(b) 当 $f(z_0) = 0$ ，即初速度沿纬度方向时 ( $v_{\perp 0} = 0$ )，那么 $z = z_0$ 就是其中的一个根。如果此时 $f'(z_0) = 0$ 同时成立，则 $z = z_0$ 是重根。质点沿一个水平面作圆周运动，成为一个圆锥摆，如图6-例10(b)所示。

这是因为

$$
\begin{array}{r l} f ^ {\prime} (z _ {0}) & = \left(z _ {0} + \frac {E}{m g}\right) (2 z _ {0}) + (z _ {0} ^ {2} - l ^ {2}) = 0 \\ & = \left\{z _ {0} + \frac {1}{m g} \left[ \frac {1}{2} m (v _ {\perp 0} ^ {2} + v _ {\parallel 0} ^ {2}) - m g z _ {0} \right] \right\} (2 z _ {0}) + (z _ {0} ^ {2} - l ^ {2}) \end{array}
$$

将 $v_{\perp 0} = 0$ 代入，得

$$
f ^ {\prime} (z) _ {0} = \frac {v _ {/ / 0} ^ {2}}{g} z _ {0} + (z _ {0} ^ {2} - l ^ {2}) = 0
$$

由此解得

$$
v _ {/ / 0} = \sqrt {l ^ {2} - z _ {0} ^ {2}} \sqrt {\frac {g}{z _ {0}}} = \rho_ {0} \sqrt {\frac {g}{z _ {0}}}
$$

利用图 6-例 10(b)，得

$$
v _ {/ / 0} = \sqrt {\frac {\rho_ {0} ^ {2} g}{z _ {0}}} = \sqrt {\frac {l ^ {2} \sin^ {2} \theta \cdot g}{l \cos \theta}} = \sqrt {\frac {g l}{\cos \theta}} \cdot \sin \theta
$$

这是一个圆锥摆满足的横向速度表达式。

当 $f(z_0) = 0$ ，而 $f'(z_0 \neq 0)$ ，这相当于图6-例10(a)中左图所示，或 $z_0 = z_1$ ，或 $z_0 = z_2$ 。在 $z_0 = z_1$ 时， $f'(z_0) < 0$ ，表示初始时刻，重球在 $z = z_0 = z_1$ 位置，开始运动， $z$ 将变大；在 $z_0 = z_2$ 时， $f'(z_0) > 0$ ，表示初始时刻，重球在 $z = z_0 = z_2$ 位置，开始运动， $z$ 将变小。

【例题6-11】在一个倾角为 $\alpha$ 的斜面上镶嵌着许多同样的滚筒，相邻滚筒间的距离为 $d$ 。滚筒是沿水平方向放置、质量为 $m$ 、半径为 $r$ 的表面覆盖着橡胶的圆柱形铁棍。质量为 $M$ 、长度远大于 $d$ 的厚木板在斜面的顶端释放，如图6-例11所示。求木板的最终速度 $v_{\mathrm{max}}$ 。忽略空气阻力和滚筒转轴处的摩擦。

分析与解一 i）厚木板的最终速度应该是一个稳定的、大小不变的速度，所以板下滚筒的运动状态也应该有类似的状态。显然，在木板最终速度 $v_{max}$ 条件下，板的速度与板下滚筒的表面线速度将会有一个不变的关系。具体是什么关系呢？根据题文所述，滚筒“表面覆盖橡胶”，表示木板与滚筒表面间的摩擦力大。由此可以提出第一个合理的假设：木板达稳定的最终速度时，板下滚筒已被完全带动，滚筒表面线速度已达木板的最终速度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3e74fca8916dea6825ec6925fe009d8231268c22acc3456f8763b236d3fe1b9d.jpg)



图6-例11


ii）又根据题文所述，滚筒是一个“圆柱形铁棍”，虽然滚筒表面覆盖橡胶（通常是一层薄橡胶），我们仍然可以提出第二条合理假设：滚筒是一个匀质圆柱体，相对柱轴的转动惯量为 $I = \frac{1}{2} mr^2$ 。

iii）设厚木板板长为 L，依题意，L 远大于 d，木板在最终阶段下行距离 L 时，板下滚筒将被带动。但是，可以判定，板前端部分刚达板下的少数几个滚筒还不能完全被带动，所以说，木板下行板长 L 距离，被完全带动的滚筒数为 L/d 个，似乎不够严谨。但是考虑到木板下行的上一个 L 距离同样存在板前端未被完全带动的情况，所以可以说，平均而言，在最终阶段板下行距离 L，被完全带动的滚筒数为 L/d 个。这可以认为是本题求解之前的第三个合理假设。

下面求解。设在最终阶段，木板沿斜面下行距离 L，写出能量守恒方程

$$
M g L \sin \alpha = \frac {L}{d} \left(\frac {1}{2} I \omega_ {\max} ^ {2} + Q\right)\tag{①}
$$

注意:系统重力做的功,不仅使板下 L/d 个滚筒得到转动动能,而且在带动过程中由于摩擦力做功而损耗能量。式中 Q 为板带动每一个滚筒所耗散的能量。式中 $\omega_{max}$ 满足 $v_{max} = r\omega_{max}$ 。
为求 $v_{max}$ ，先求 Q。

令单个滚筒和木板作为一个系统,设板带动这个滚筒过程中,两者间的滑动摩擦力为 $F(t)$ (随时间变化也无妨)。

我们知道,一个摩擦力做的功可正、可负,但是作为作用力和反作用力的一对摩擦力做功之和不可能是正功。这一对摩擦力做功之和的大小等于摩擦力的大小与相对位移的乘积。依此,有

$$
Q = \sum F (t) [ v _ {\max} - r \omega (t) ] d t\tag{②}
$$

再令这个滚筒作为研究对象, 滚筒在受板的摩擦力 $F(t)$ 而被带动的过程中, 在 dt 时间内, 应用角动量定理

$$
r F (t) \mathrm{d} t = I \mathrm{d} \omega\tag{③}
$$

对带动的全过程求和,有

$$
r \sum F (t) \mathrm{d} t = I \omega_ {\max}\tag{④}
$$

把式③、④代入式②，得

$$
\begin{array}{r l} Q & = v _ {\max} \sum F (t) \mathrm{d} t - \sum r F (t) \omega (t) \mathrm{d} t \\ & = \omega_ {\max} r \sum F (t) \mathrm{d} t - \sum_ {0} ^ {\omega_ {\max}} \omega (t) \cdot I \mathrm{d} \omega = I \omega_ {\max} ^ {2} - \frac {1}{2} I \omega_ {\max} ^ {2} = \frac {1}{2} I \omega_ {\max} ^ {2} \end{array}\tag{⑤}
$$

将式⑤代入式①, 得

$$
\begin{array}{r l} M g L \sin \alpha & = \frac {L}{d} \left(\frac {1}{2} I \omega_ {\max} ^ {2} + \frac {1}{2} I \omega_ {\max} ^ {2}\right) = \frac {L}{d} \cdot I \omega_ {\max} ^ {2} \\ & = \frac {L}{d} \cdot \frac {1}{2} m r ^ {2} \omega_ {\max} ^ {2} = \frac {L}{d} \cdot \frac {1}{2} m v _ {\max} ^ {2} \end{array}
$$

求得最终速度

$$
v _ {\max} = \sqrt {\frac {2 M g d \sin \alpha}{m}}\tag{⑥}
$$

分析与解二 在前面给出的三个合理假设后,可以进一步分析。

i）木板最终速度 $v_{max}$ 是一个不变的速度，所以，在最终阶段木板所受合力为零，即木板所受摩擦力为

$$
f = M g \sin \alpha\tag{⑦}
$$

ii）在最终阶段， $M$ 下行 $L$ ，平均而言带动 $L / d$ 个滚筒，使其表面线速度达 $\upsilon_{\mathrm{max}}$ ，等效地也可以认为，在最终阶段， $M$ 下行过程中，平均而言每移动距离 $d$ ，带动一个滚筒。其经历时间为

$$
t = \frac {d}{v _ {\max}}\tag{⑧}
$$

iii）在最终阶段，木板与板下已完全带动的滚筒表面无相对位移，又木板最终速度为常量，所以两者间已无摩擦。木板所受摩擦力仅由将被带动的最后一个滚筒产生。

综上分析,利用最后被带动的那个滚筒,写出角动量定理

$$
(f \cdot r) t = I \omega_ {\max} = \frac {1}{2} m r v _ {\max}\tag{⑨}
$$

将式⑦、⑧代入，得

$$
M g \sin \alpha \circ r \frac {d}{v _ {\max}} = \frac {1}{2} m r v _ {\max}
$$

从中解得

$$
v _ {\max} = \sqrt {\frac {2 M g d \sin \alpha}{m}}\tag{⑩}
$$

式⑩与式⑥完全相同。

【例题6-12】一个半径为 $a$ 、质量为 $m$ 的匀质圆环被投射到一个倾角为 $\alpha$ 的粗糙斜面上，开始有向下的质心速度 $v_{0}$ 和一个使环沿斜面向上运动倾向的角速度 $\Omega_0$ 。开始，环处在距斜面底部高度为 $h$ 处，圆环保持在一个竖直平面内运动，若到达斜面底部时刚好处于静止。求：

1）圆环与斜面间的摩擦系数；

2）圆环的初始角速度 $\Omega_0$ 。

分析与解 图6-12例(a)所示是 $t = 0$ 时圆环在斜面上的位置， $x$ 轴沿斜面向下，原点 $O$ 位于 $t = 0$ 时圆环与斜面的接触点，因此，圆环到达斜面底部时，圆环质心的坐标也是圆环与斜面接触点的坐标，为 $x = h\csc \alpha$ ，图中 $f$ 为滑动摩擦力，有

$$
f = \mu m g \cos \alpha
$$

根据题意，圆环沿斜面向下运动，初角速度为 $\Omega_{0}$ ，接触点初始相对速度为 $v_{0} + a\Omega_{0} > 0$ ，摩擦力 f 沿斜面向上。环达底部刚好静止，即达底部时质心速度和角速度均为零，在此之前，圆环一路运动都是有滑动的滚动，摩擦力一直存在， $f = \mu mg\cos\alpha$ ，且 $f > mg\sin\alpha$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/d25b628aca01c9f96aefa500662def808a737f6c839d64fc94b2e6b35899c543.jpg)



图6-例12


1) 利用质心沿 $x$ 方向运动方程

$$
m \ddot {x} = m g \sin_ {\alpha} - \mu m g \cos_ {\alpha}\tag{①}
$$

这是一个 $\mu$ 待求的、x 随时间 t 变化的二阶微分方程，它可以写成 $\dot{x}$ 随 t 变化的一阶微分方程，也可以写成 $\dot{x}$ 随 x 变化的一阶微分方程。由于本题初、末态的 x 坐标明确， $\mu$ 易求，所以采用后者处理。

于是利用 $\ddot{x} = \frac{\mathrm{d}\dot{x}}{\mathrm{d}x}\cdot \frac{\mathrm{d}x}{\mathrm{d}t} = \dot{x}\frac{\mathrm{d}\dot{x}}{\mathrm{d}x} = \frac{1}{2}\frac{\mathrm{d}(\dot{x}^2)}{\mathrm{d}t},$ 代入式①，得

$$
\sum_ {v _ {0}} ^ {0} \frac {1}{2} \mathrm{d} \left(\dot {x} ^ {2}\right) = \sum_ {0} ^ {h \csc \alpha} \left(g \sin \alpha - \mu \cos \alpha\right) \mathrm{d} x\tag{②}
$$

积分可得

$$
- \frac {1}{2} v _ {0} ^ {2} = (g \sin \alpha - \mu g \cos \alpha) h \csc \alpha = g h - \mu g h \cot \alpha
$$

从中解得摩擦系数

$$
\mu = \frac {g h + \frac {1}{2} v _ {0} ^ {2}}{g h \cot \alpha} = \tan \alpha \left(1 + \frac {v _ {0} ^ {2}}{2 g h}\right)\tag{③}
$$

2）解法一：利用质心运动定理和绕质心角动量定理求解。先写出质心运动方程

$$
\begin{array}{l} m \ddot {x} = m g \sin \alpha - \mu m g \cos \alpha \\ \sum_ {v _ {0}} ^ {0} \mathrm{d} \dot {x} = \sum_ {0} ^ {t _ {1}} (g \sin \alpha - \mu g \cos \alpha) \mathrm{d} t \\ - v _ {0} = (g \sin \alpha - \mu g \cos \alpha) t _ {1} \end{array}
$$

代入式③, 解得

$$
t _ {1} = \frac {2 h}{v _ {0} \sin a}\tag{④}
$$

再写出绕质心角动量定理

$$
m a ^ {2} \ddot {\theta} = - (\mu m g \cos \alpha) a
$$

利用初始条件, 即 t=0 时, $\dot{\theta}=\Omega_{0}$ , 求解上式, 有

$$
\sum_ {\Omega_ {0}} ^ {0} \mathrm{d} \dot {\theta} = \sum_ {0} ^ {t _ {2}} - \left(\frac {1}{a} \mu g \cos \alpha\right) \mathrm{d} t
$$

$$
- \Omega_ {0} = - \frac {1}{a} \mu g \cos \alpha \cdot t _ {2}
$$

代入式③, 解得

$$
t _ {2} = \frac {\Omega_ {0} a}{\left(1 + \frac {v _ {0} ^ {2}}{2 g h}\right) g \sin \alpha}\tag{⑤}
$$

由于 $t_1 = t_2$ ，得

$$
\frac {\Omega_ {0} a}{\left(1 + \frac {v _ {0} ^ {2}}{2 g h}\right) g \sin \alpha} = \frac {2 h}{v _ {0} \sin \alpha}
$$

解得圆环初始角速度

$$
\Omega_ {0} = \frac {v _ {0} ^ {2} + 2 g h}{a v _ {0}}\tag{⑥}
$$

解法二:利用绕固定轴转动的角动量定理。

选择过初始接触点 O 垂直于纸面的水平轴, 如图 6-例 12(b) 所示。写出圆环运动中任一位置时的角动量定理

$$
\begin{array}{l} \frac {\mathrm{d} (I _ {\mathrm{C}} \Omega - m a v)}{\mathrm{d} t} = - m g (x \cos \alpha + a \sin \alpha) + (m g \cos \alpha) x = - m g a \sin \alpha \\ \sum_ {(I _ {\mathrm{C}} \Omega_ {0} - m a v _ {0})} ^ {0} \mathrm{d} (I _ {\mathrm{C}} \Omega - m a v) = - \sum_ {0} ^ {t} m g a \sin \alpha \mathrm{d} t \\ - (I _ {\mathrm{C}} \Omega_ {0} - m a v _ {0}) = - m g a \sin \alpha \cdot t \end{array}\tag{⑦}
$$

由于一路上环的质心作匀加速直线运动，所以

$$
t = \frac {\frac {h}{\sin \alpha}}{\frac {v _ {0}}{2}} = \frac {2 h}{v _ {0} \sin \alpha}
$$

代入式⑦,再利用 $I_{c}=ma^{2}$ , 解得

$$
\Omega_ {0} = \frac {v _ {0} ^ {2} + 2 g h}{a v _ {0}}\tag{⑧}
$$

式⑧与式⑥完全相同。

【例题 6-13】一质量为 m 的卫星绕质量为 M 的行星沿半径为 r 的圆轨道运动，运动角速度为 $\omega$ ，而行星绕过质心的自转轴以角速度 $\Omega$ 自转，两种角速度的方向一致（同向）。已知行星绕自转轴的转动惯量为 I。

1) 通常两个角速度 $\omega$ 和 $\Omega$ 不相等。由于潮汐摩擦作用，使行星自转角速度和卫星轨道角速度都会发生变化，试求这两种角速度改变量之间的关系。

2）潮汐摩擦将使行星与卫星系统的机械能减少。试问在什么条件下最终能使系统达机械能不变的稳定平衡状态？

分析与解 1) 行星、卫星系统中, 设卫星本身的自转运动忽略不计, 且 $M \gg m$ 。系统相对行星中心的角动量

$$
L = I \Omega + m r ^ {2} \omega\tag{①}
$$

当卫星绕行量转动时,行星表面上的气体、液体甚至固体均会产生潮汐现象,再加上 $\omega$ 与 $\Omega$ 的不相等,必定会产生摩擦作用,导致行星的自转角速度 $\Omega$ 和卫星绕行星作圆周运动的角速度 $\omega$ 均发生改变,而 $\omega$ 的改变又将引起 r 的改变。这些改变量之间的关系,可以通过对式①的微分求得,有

$$
\mathrm{d} L = I \mathrm{d} \Omega + m r ^ {2} \mathrm{d} \omega + 2 m r \omega \mathrm{d} r\tag{②}
$$

本题系统可以近似为孤立系统,所以 dL=0,又因卫星绕行星作圆周运动,有方程

$$
G \frac {M m}{r ^ {2}} = m r \omega^ {2}
$$

从中解出

$$
\omega^ {2} = \frac {G M}{r ^ {3}}\tag{③}
$$

对式③两边取微分, 得

$$
2 \omega \mathrm{d} \omega = - \frac {3 G M}{r ^ {4}} \mathrm{d} r = - \frac {3 \omega^ {2}}{r} \mathrm{d} r
$$

$$
\mathrm{d} r = - \frac {2 r}{3 \omega} \mathrm{d} \omega\tag{④}
$$

代入式②, 得

$$
\mathrm{d} L = I \mathrm{d} \Omega - \frac {1}{3} m r ^ {2} \mathrm{d} \omega = 0\tag{⑤}
$$

得 $\Omega, \omega$ 两变化量的关系

$$
\mathrm{d} \Omega = \frac {m r ^ {2}}{3 I} \mathrm{d} \omega\tag{⑥}
$$

(2) 写出本题系统机械能守恒方程

$$
E = \frac {1}{2} I \Omega^ {2} + \frac {1}{2} m r ^ {2} \omega^ {2} - G \frac {M m}{r}\tag{⑦}
$$

两边微分, 得

$$
\mathrm{d} E = I \Omega \mathrm{d} \Omega + m r ^ {2} \omega \mathrm{d} \omega + m r \omega^ {2} \mathrm{d} r + G \frac {M m}{r ^ {2}} \mathrm{d} r
$$

利用式③, 得

$$
\mathrm{d} E = I \Omega \mathrm{d} \Omega + m r ^ {2} \omega \mathrm{d} \omega + 2 m r \omega^ {2} \mathrm{d} r
$$

再将式④、⑥代入，得

$$
\frac {\mathrm{d} E}{\mathrm{d} \omega} = \frac {1}{3} m r ^ {2} (\Omega - \omega)\tag{⑧}
$$

体系达平衡状态(即能量不变的平衡态)时,满足 $dE/d\omega=0$ , 解得

$$
\Omega = \omega
$$

要使系统处于稳定的平衡状态,机械能应取极小,即满足

$$
\left. \frac {\mathrm{d} ^ {2} E}{\mathrm{d} \omega^ {2}} \right| _ {\Omega = \omega} > 0
$$

即

$$
\left(\frac {\mathrm{d} ^ {2} E}{\mathrm{d} \omega^ {2}}\right) _ {\Omega = \omega} = \left[ \frac {1}{3} m r ^ {2} \left(\frac {\mathrm{d} \Omega}{\mathrm{d} \omega} - 1\right) + \frac {2}{3} m r (\Omega - \omega) \frac {\mathrm{d} r}{\mathrm{d} \omega} \right] _ {\Omega = \omega} > 0
$$

把式⑥和 $\Omega = \omega$ 代入，得

$$
\frac {1}{3} m r ^ {2} \left(\frac {m r ^ {2}}{3 I} - 1\right) > 0
$$

即

$$
\frac {m r ^ {2}}{I} > 3
$$

这就是最终使系统达 $\Omega = \omega$ 的机械能不变的稳定平衡状态需满足的条件。设行星是一个质量为 M、半径为 R 的匀质球体， $I = \frac{2}{5} MR^{2}$ ，则其条件为 $\frac{5mr^{2}}{2MR^{2}} > 3$ 。

【例题6-14】质量为 $m$ 的行星绕质量为 $M(M$ 比 $m$ 大得多)的恒星运动。 $m$ 上除了受到 $M$ 的引力作用以外，还受到一个小的有心力，行星势能改写为

$$
V (r) = - \frac {G M m}{r} + \frac {\varepsilon}{r ^ {2}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0bbb62ae0d45e6d30b15e96a637bd24ad512080fcf308e26392b88aa971865d1.jpg)


其中 $\varepsilon$ 是一个小量。可以设想轨道是近似圆形的。求轨道图 6-例 14 中两远心点间的幅角。这个幅角称为进动角，图 6-例 14 中这个进动角前进方向与行星圆周运动转动方向一致，称为正进动。

分析与解一 采用动力学方程求解。由势能表达式


图6-例14


$$
V (r) = - \frac {G M m}{r} + \frac {\varepsilon}{r ^ {2}}\tag{①}
$$

求出力的表达式

$$
F _ {r} = - \frac {\mathrm{d} V (r)}{\mathrm{d} r} = - \frac {G M m}{r ^ {2}} + \frac {2 \varepsilon}{r ^ {3}}\tag{②}
$$

写出极坐标下的基本方程

$$
m \left(\ddot {r} - r \dot {\theta} ^ {2}\right) = - \frac {G M m}{r ^ {2}} + \frac {2 \varepsilon}{r ^ {3}}\tag{③}
$$

$$
L = m r ^ {2} \dot {\theta}\tag{④}
$$

联立方程③、④，将

$$
r \dot {\theta} ^ {2} = \frac {m ^ {2} r ^ {4} \dot {\theta} ^ {2}}{m ^ {2} r ^ {3}} = \frac {L ^ {2}}{m ^ {2} r ^ {3}}
$$

代入方程③,得

$$
m \ddot {r} = - \frac {G M m}{r ^ {2}} + \frac {2 \varepsilon}{r ^ {3}} + \frac {L ^ {2}}{m r ^ {3}}
$$

令 $r = r_0 + x(x \ll r_0)$ ，则 $\ddot{r} = \ddot{x}$ ，改写方程

$$
\begin{array}{r l} m \ddot {x} & = - \frac {G M m}{r _ {0} ^ {2}} \frac {1}{\left(1 + \frac {x}{r _ {0}}\right) ^ {2}} + \frac {2 \varepsilon}{r _ {0} ^ {3}} \frac {1}{\left(1 + \frac {x}{r _ {0}}\right) ^ {3}} + \frac {L ^ {2}}{m r _ {0} ^ {3}} \frac {1}{\left(1 + \frac {x}{r _ {0}}\right) ^ {3}} \\ & \approx - \frac {G M m}{r _ {0} ^ {2}} \left(1 - \frac {2 x}{r _ {0}}\right) + \frac {2 \varepsilon}{r _ {0} ^ {3}} \left(1 - \frac {3 x}{r _ {0}}\right) + \frac {L ^ {2}}{m r _ {0} ^ {3}} \left(1 - \frac {3 x}{r _ {0}}\right) \end{array}\tag{⑤}
$$

无径向运动时， $x = 0,\ddot{x} = 0$ ，代入得

$$
- \frac {G M m}{r _ {0} ^ {2}} + \frac {2 \varepsilon}{r _ {0} ^ {3}} + \frac {L ^ {2}}{m r _ {0} ^ {3}} = 0\tag{⑥}
$$

将式⑥代入式⑤, 得

$$
m \ddot {x} = - \left(\frac {6 \varepsilon}{r _ {0} ^ {4}} + \frac {3 L ^ {2}}{m r _ {0} ^ {4}} - \frac {2 G M m}{r _ {0} ^ {3}}\right) x\tag{⑦}
$$

利用式⑥,改写式⑦为

$$
m \ddot {x} = - \frac {G M m}{r _ {0} ^ {3}} x\tag{⑧}
$$

其中，近似圆周运动半径 $r_0$ 可以由式⑥求出，有

$$
r _ {0} = \frac {2 \varepsilon + \frac {L ^ {2}}{m}}{G M m} = \frac {2 \varepsilon m + L ^ {2}}{G M m ^ {2}}\tag{⑨}
$$

方程⑧是谐振动方程,从中得径向小振动的圆频率为

$$
\omega_ {r} ^ {2} = \frac {G M}{r _ {0} ^ {3}} = G M \left(\frac {G M m ^ {2}}{2 \varepsilon m + L ^ {2}}\right) ^ {3} = \frac {(G M) ^ {4} m ^ {6}}{(2 \varepsilon m + L ^ {2}) ^ {3}} \quad \text {即} \quad \omega_ {r} = \frac {(G M) ^ {2} m ^ {3}}{(2 \varepsilon m + L ^ {2}) ^ {3 / 2}}\tag{⑩}
$$

又有横向运动角频率

$$
\omega_ {0} = \frac {L}{m r _ {0} ^ {2}} = \frac {L}{m} \left(\frac {G M m ^ {2}}{2 \varepsilon m + L ^ {2}}\right) ^ {2} = \frac {L (G M) ^ {2} m ^ {3}}{(2 \varepsilon m + L ^ {2}) ^ {2}}\tag{⑪}
$$

由式⑩、⑪得

$$
\frac {\omega_ {0}}{\omega_ {r}} = \frac {L}{(2 \varepsilon m + L ^ {2}) ^ {1 / 2}}\tag{⑫}
$$

设从轨道的一个远心点到相邻的另一个远心点，横向运动角速度转过角位移为 $\Delta\varphi$ ，经历的时间为 $\Delta t$ （它等于径向振动的一个周期），对应的远心点进动角位移为 $\varphi = \Delta\varphi_{p}$ 。两者有关系

$$
\varphi = \Delta \varphi - 2 \pi = \Delta \varphi_ {\mathrm{p}} = \omega_ {p} \Delta t = (\omega_ {0} - \omega_ {r}) \Delta t\tag{⑬}
$$

其中 $\omega_{p}$ 为进动角速度。 $\Delta t$ 可利用横向转动运动求出，有

$$
\Delta t = \frac {\Delta \varphi}{\omega_ {0}} = \frac {\varphi + 2 \pi}{\omega_ {0}}\tag{⑭}
$$

代入式⑬, 得

$$
\varphi = \left(\omega_ {0} - \omega_ {r}\right) \frac {\varphi + 2 \pi}{\omega_ {0}} = \left(1 - \frac {\omega_ {r}}{\omega_ {0}}\right) (\varphi + 2 \pi) = \left(1 - \frac {\omega_ {r}}{\omega_ {0}}\right) \varphi + 2 \pi \left(1 - \frac {\omega_ {r}}{\omega_ {0}}\right)
$$

从中解出

$$
\begin{array}{l} \varphi = 2 \pi \left(\frac {\omega_ {0}}{\omega_ {r}} - 1\right) = 2 \pi \left[ \frac {L}{(2 \varepsilon m + L ^ {2}) ^ {1 / 2}} - 1 \right] \\ = 2 \pi \left[ \frac {1}{\left(1 + \frac {2 \varepsilon m}{L ^ {2}}\right) ^ {1 / 2}} - 1 \right] \approx 2 \pi \left(1 - \frac {\varepsilon m}{L ^ {2}} - 1\right) = - \frac {2 \pi \varepsilon m}{L ^ {2}} \end{array}\tag{⑮}
$$

推导中已利用了式⑫，以及 $\varepsilon$ 为小量的条件。这就是所求的两远心点间进动角大小。说明两点：（i）相邻远心点间的幅角（进动角），除了与题中所给小有心力参数有关，还与初始角动量有关；（ii）在本题条件下，结论中的负号表示进动方向与横向转动方向相反。

分析与解二 采用有效势能求解。利用题给势能表达式①，写出有效势能

$$
V _ {\mathrm{eff}} (r) = V (r) + \frac {L ^ {2}}{2 m r ^ {2}} = - \frac {G M m}{r} + \frac {\varepsilon}{r ^ {2}} + \frac {L ^ {2}}{2 m r ^ {2}}\tag{⑯}
$$

先求 $V_{\mathrm{eff}}^{\prime}(r)$ ，有

$$
V _ {\text {eff}} ^ {\prime} (r) = \frac {\mathrm{d} V _ {\text {eff}} (r)}{\mathrm{d} r} = \frac {G M m}{r ^ {2}} - \frac {2 \varepsilon}{r ^ {3}} - \frac {L ^ {2}}{m r ^ {3}}\tag{⑰}
$$

近似圆周运动半径 $r_0$ 满足方程

$$
\frac {\mathrm{d} V _ {\mathrm{eff}} (r)}{\mathrm{d} r} \Big | _ {r = r _ {0}} = 0 \quad \text {即} \quad \frac {G M m}{r _ {0} ^ {2}} - \frac {2 \varepsilon}{r _ {0} ^ {3}} - \frac {L ^ {2}}{m r _ {0} ^ {3}} = 0\tag{⑱}
$$

解得

$$
r _ {0} = \frac {2 \varepsilon m + L ^ {2}}{G M m ^ {2}}.\tag{⑲}
$$

再求 $V_{\mathrm{eff}}^{\prime \prime}(r_0)$ ，有

$$
V _ {\mathrm{eff}} ^ {\prime \prime} (r) = - \frac {2 G M m}{r ^ {3}} + \frac {3 (2 \varepsilon m + L ^ {2})}{m r ^ {4}}
$$

$$
\begin{array}{r l} V _ {\text {eff}} ^ {\prime \prime} (r _ {0}) & = - \frac {2 G M m}{r _ {0} ^ {3}} + \frac {3 (2 \varepsilon m + L ^ {2})}{m r _ {0} ^ {4}} \\ & = - \frac {2 (G M) ^ {4} m ^ {7}}{(2 \varepsilon m + L ^ {2}) ^ {3}} + \frac {3 (G M) ^ {4} m ^ {7}}{(2 \varepsilon m + L ^ {2}) ^ {3}} = \frac {(G M) ^ {4} m ^ {7}}{(2 \varepsilon m + L ^ {2}) ^ {3}} \end{array}\tag{⑳}
$$

上述推导中已利用式⑲。利用角频率表达式，有

$$
\omega_ {r} = \sqrt {\frac {1}{m} V _ {\mathrm{eff}} ^ {\prime \prime} \left(r _ {0}\right)} = \frac {(G M) ^ {2} m ^ {3}}{\left(2 \varepsilon m + L ^ {2}\right) ^ {3 / 2}}\tag{②1}
$$

再利用横向运动角频率

$$
\omega_ {0} = \frac {L (G M) ^ {2} m ^ {3}}{(2 \varepsilon m + L ^ {2}) ^ {2}}
$$

得

$$
\frac {\omega_ {0}}{\omega_ {r}} = \frac {L}{(2 \varepsilon m + L ^ {2}) ^ {1 / 2}}\tag{②2}
$$

这个表达式与式⑫相同。以下解法与“分析与解一”相同。

【例题6-15】某空间站 $A$ 绕地球作圆周运动，轨道半径为 $r_A = 6.73 \times 10^6 \mathrm{~m}$ ，一人造地球卫星 $B$ 在同一轨道平面内作圆周运动，轨道半径为 $r_B = 3 r_A / 2, A$ 和 $B$ 均沿逆时针方向运行。现从空间站 $A$ 上发射一飞船（对空间站无反冲）前去回收该卫星。为了节省燃料，除了短暂的加速或减速变轨过程外，飞船在往返过程中均采用同样形状的逆时针椭圆转移轨道，作无动力飞行。往返两过程的椭圆轨道均位于空间站和卫星的圆轨道平面内，且其近地点和远地点分别位于空间站和卫星的圆轨道上，如图6-例15(a)所示。已知：地球半径 $R_E = 6.38 \times 10^6 \mathrm{~m}$ ，地球表面重力加速度 $g = 9.80 \mathrm{~m} / \mathrm{s}^2$ 。忽略飞船在变轨过程中所用的短暂时间及在此相应时间内绕地球转过的角度。试求：

1) 飞船离开空间站 A 进入椭圆转移轨道所必需的速率增量 $\Delta v_{A}$ ; 若飞船在远地点恰与卫星 B 相遇, 为了实现无相对运动的捕获, 飞船所需的速率增量 $\Delta v_{B}$ 。

2) 按上述方式回收卫星, 飞船从发射到返回空间站至少需要的时间, 空间站 A 至少需要绕地球转过的角度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/eae4d129253393ee965b1da07268da3997793003a43415ff858db691d54a7d64.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/de9640f8587f49c23cba0cbf18cd2817222339f89f71d44dbbcb7b112d73497e.jpg)



图6-例15


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/8d8b3511bb515805150a8145a85accf821e8cc066eb3b1a0321c52da15f0c737.jpg)



(c)


分析与解 1) 因空间站 A 和卫星 B 分别在以 $r_{A}$ 、 $r_{B}$ 为半径的绕地球圆轨道上运动，所以速度大小分别为

$$
v _ {A 0} = \sqrt {\frac {G M}{r _ {A}}} = \sqrt {\frac {G M}{R _ {\mathrm{E}} ^ {2}} \frac {R _ {\mathrm{E}} ^ {2}}{r _ {A}}} = R _ {\mathrm{E}} \sqrt {\frac {g}{r _ {A}}} = 7. 6 9 9 \times 1 0 ^ {3} \mathrm{m/s}\tag{①}
$$

$$
v _ {B 0} = \sqrt {\frac {G M}{r _ {B}}} = R _ {\mathrm{E}} \sqrt {\frac {g}{r _ {B}}} = R _ {\mathrm{E}} \sqrt {\frac {2 g}{3 r _ {A}}}\tag{②}
$$

飞船进入椭圆转移轨道后，其机械能为

$$
E = - \frac {G M m}{2 a}\tag{③}
$$

式中 a 是椭圆轨道半长轴, 有关系

$$
2 a = r _ {A} + r _ {B} = \frac {5}{2} r _ {A}\tag{④}
$$

设飞船在椭圆轨道近地点和远地点处的速度大小分别为 $v_{A}, v_{B}$ ，则

$$
\frac {1}{2} m v _ {A} ^ {2} - \frac {G M m}{r _ {A}} = - \frac {G M m}{2 a}
$$

从中解得

$$
v _ {A} = \sqrt {2 G M \left(\frac {1}{r _ {A}} - \frac {1}{2 a}\right)} = R _ {\mathrm{E}} \sqrt {2 g \left(\frac {1}{r _ {A}} - \frac {1}{2 a}\right)} = R _ {\mathrm{E}} \sqrt {\frac {6 g}{5 r _ {A}}}\tag{⑤}
$$

同理,可解得

$$
v _ {B} = R _ {\mathrm{E}} \sqrt {2 g \left(\frac {1}{r _ {B}} - \frac {1}{2 a}\right)} = R _ {\mathrm{E}} \sqrt {\frac {8 g}{1 5 r _ {A}}}\tag{⑥}
$$

分别由式①、⑤和式②、⑥得到

$$
\Delta v _ {A} = v _ {A} - v _ {A 0} = \left(\sqrt {\frac {6}{5}} - 1\right) R _ {\mathrm{E}} \sqrt {\frac {g}{r _ {A}}} = 7 3 5 \mathrm{m/s}\tag{⑦}
$$

$$
\Delta v _ {B} = v _ {B 0} - v _ {B} = \left(\sqrt {\frac {2}{3}} - \sqrt {\frac {8}{1 5}}\right) R _ {\mathrm{E}} \sqrt {\frac {g}{r _ {A}}} = 6 6 4 \mathrm{m/s}\tag{⑧}
$$

2）设空间站 A、卫星 B 和飞船的运动周期分别为 $T_{A}$ 、 $T_{B}$ 和 T，依开普勒第三定律有

$$
\frac {T _ {A} ^ {2}}{r _ {A} ^ {3}} = \frac {T _ {B} ^ {2}}{r _ {B} ^ {3}} = \frac {T ^ {2}}{a ^ {3}}\tag{⑨}
$$

式中

$$
T _ {A} = \frac {2 \pi r _ {A}}{v _ {A 0}}\tag{⑩}
$$

飞船从 $A$ 到 $B[$ 图6-例15(a)中 $A$ 到和图6-例15(b)中 $B]$ 所用时间为

$$
\Delta t _ {1} = \frac {T}{2}\tag{⑪}
$$

经 $\Delta t_{1}$ 时间和无相对运动的捕获后，飞船和卫星同时到达图6-例15(b)中远地点 $N$ 并开始以相同速率 $v_{B}$ 和半径 $r_B$ 作圆周运动，此时空间站 $A$ 绕地球转过角度 $\Delta \varphi_{A}$ ，位置如图6-例15(b)所示，且

$$
\Delta \varphi_ {A} = 3 6 0 ^ {\circ} \frac {\Delta t _ {1}}{T _ {A}}.\tag{⑫}
$$

即，飞船经历了椭圆轨道半个周期 $\Delta t_{1}$ 后，空间站 $A$ 相对于飞船超前了

$$
\Delta \varphi_ {0} = \Delta \varphi_ {A} - 1 8 0 ^ {\circ}\tag{⑬}
$$

如果想选择一个合适的时刻,使捕获了卫星的飞船经短暂减速后,沿同样形状的椭圆轨道在近地点 M 和空间站 A 相遇,如图 6-15(c) 所示。则 A 与飞船必须处于这样的相对位置,即空间站 A 须超前(以相同的绕地球绕行方向考察)飞船

$$
\Delta \varphi = 3 6 0 ^ {\circ} \cdot n - \Delta \varphi_ {0}, \quad n = 1, 2, 3, \dots\tag{⑭}
$$

设从飞船捕获到卫星时刻算起，经 $\Delta t_{2}$ 时间后运动到上述相对位置，则应满足

$$
\left(\frac {3 6 0 ^ {\circ}}{T _ {A}} \Delta t _ {2} + \Delta \varphi_ {A}\right) - \left(\frac {3 6 0 ^ {\circ}}{T _ {B}} \Delta t _ {2} + 1 8 0 ^ {\circ}\right) = \Delta \varphi\tag{⑮}
$$

取

$$
\min \Delta t _ {2} = \min \left(\frac {\Delta \varphi + 1 8 0 ^ {\circ} - \Delta \varphi_ {A}}{3 6 0 ^ {\circ}} \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}}\right)\tag{⑯}
$$

所以飞船从发射到返回空间站至少需要的时间为

$$
(\Delta t) _ {\min} = 2 \Delta t _ {1} + \min \Delta t _ {2}\tag{⑰}
$$

其中

$$
2 \Delta t _ {1} = T = T _ {A} \left(\frac {a}{r _ {A}}\right) ^ {3 / 2} = \frac {2 \pi}{R _ {\mathrm{E}} \sqrt {g}} r _ {A} ^ {3 / 2} \left(\frac {r _ {A} + r _ {B}}{2 r _ {A}}\right) ^ {3 / 2}\tag{⑱}
$$

$$
\begin{array}{r l} \min \Delta t _ {2} & = \min \left[ \frac {3 6 0 ^ {\circ} \cdot n - (\Delta \varphi_ {A} - 1 8 0 ^ {\circ}) + 1 8 0 ^ {\circ} - \Delta \varphi_ {A}}{3 6 0 ^ {\circ}} \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \right] \\ & = \min \left[ \left(n + 1 - \frac {2 \Delta \varphi_ {A}}{3 6 0 ^ {\circ}}\right) \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \right] \\ & = \min \left[ \left(n + 1 - \frac {2 \cdot 3 6 0 ^ {\circ} \cdot \frac {\Delta t _ {1}}{T _ {A}}}{3 6 0 ^ {\circ}}\right) \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \right] \end{array}
$$

$$
= \min \left[ \left(n + 1 - \frac {2 \Delta t _ {1}}{T _ {A}}\right) \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \right]\tag{⑲}
$$

取 $n = 1(\Delta t_2 > 0)$ ，有

$$
\begin{array}{r l} \min \Delta t _ {2} & = \left(2 - \frac {2 \Delta t _ {1}}{T _ {A}}\right) \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} = \left[ 2 - \left(\frac {a}{r _ {A}}\right) ^ {3 / 2} \right] \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \\ & = \frac {2 \pi r _ {A} ^ {3 / 2}}{R _ {\mathrm{E}} \sqrt {g}} \frac {2 - \left(\frac {r _ {A} + r _ {B}}{2 r _ {A}}\right) ^ {3 / 2}}{1 - \left(\frac {r _ {A}}{r _ {B}}\right) ^ {3 / 2}} \end{array}\tag{⑳}
$$

所以，有

$$
(\Delta t) _ {\min} = \frac {2 \pi r _ {A} ^ {3 / 2}}{R _ {E} \sqrt {g}} \left\{\left(\frac {r _ {A} + r _ {B}}{2 r _ {A}}\right) ^ {3 / 2} + \frac {2 - \left(\frac {r _ {A} + r _ {B}}{2 r _ {A}}\right) ^ {3 / 2}}{1 - \left(\frac {r _ {A}}{r _ {B}}\right) ^ {3 / 2}} \right\} = 1. 5 0 \times 1 0 ^ {4} (\mathrm{s})\tag{②1}
$$

空间站绕地球至少转过的角度

$$
(\Delta \varphi_ {A}) _ {\mathrm{min}} = \frac {(\Delta t) _ {\mathrm{min}}}{T _ {A}} \cdot 3 6 0 ^ {\circ} = 9 8 1 ^ {\circ}\tag{②2}
$$

说明: $\min\Delta t_{2}$ 还可用下法求解:

飞船捕获卫星时刻,如图 6-例 15(b) 所示,空间站 A 相对飞船超前了 $\Delta\varphi_{0}$ ; 捕获了卫星的飞船开始沿同样形状椭圆轨道奔向近地点 M 和空间站相遇,如图 6-例 15(c) 所示。两者相对角位置最小相差

$$
3 6 0 ^ {\circ} - 2 \Delta \varphi_ {0} = 3 6 0 ^ {\circ} - 2 \times (\Delta \varphi_ {A} - 1 8 0 ^ {\circ}) = 2 (3 6 0 ^ {\circ} - \Delta \varphi_ {A})
$$

须经历的最短时间为

$$
\begin{array}{r l} \min \Delta t _ {2} & = \frac {2 (3 6 0 ^ {\circ} - \Delta \varphi_ {A})}{\omega_ {A} - \omega_ {B}} = \frac {2 (3 6 0 ^ {\circ} - \Delta \varphi_ {A})}{3 6 0 ^ {\circ} \left(\frac {1}{T _ {A}} - \frac {1}{T _ {B}}\right)} = 2 \left(1 - \frac {\Delta t _ {1}}{T _ {A}}\right) \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \\ & = \left(2 - \frac {T}{T _ {A}}\right) \frac {T _ {A} T _ {B}}{T _ {B} - T _ {A}} \end{array}
$$

这个结果与式⑳相同。

【例题6-16】如图6-例16(a)所示，质量均为 $m$ 的两小球 $A$ 和 $B$ 连于长为 $l$ 的轻质刚性杆两端，初始时，竖直置于光滑桌面上，保持静止。而后一水平恒力 $\pmb{F}$ 作用在小球 $B$ 上，试求轻杆与水平方向夹角为锐角 $\theta$ 时，光滑桌面所提供的支承力 $N$ 的大小。

分析与解一 设在 $F$ 作用下, 经过时间 $t, B$ 球移动了一段距离 $S$ 达 $B'$ , 此时杆与水平方向夹角为 $\theta$ , 如图6-例16(a)所示。

（i）写出此刻 $B$ 球动力学方程

$$
F - T \cos \theta = m a _ {B}\tag{①}
$$

$$
N = m g - T \sin \theta\tag{②}
$$

其中 T 为杆中张力， $a_{B}$ 为 B 球加速度，N 待求。两个方程中有三个未知量，还需找方程。

（ii）在 B 加速参照系中写出 A 球法向动力学方程

$$
T + m g \sin \theta - m a _ {B} \cos \theta = m \frac {v _ {A} ^ {\prime 2}}{l}\tag{③}
$$

联立式①、③，消去 $a_{B}$ ，化简为

$$
T (1 + \cos^ {2} \theta) = F \cos \theta - m g \sin \theta + \frac {m}{l} v _ {A} ^ {\prime 2}\tag{④}
$$

其中又多了 $v_{A}^{\prime}$ (未知量)，仍需再找方程。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6d160d5c09bf25162c1af2b53eccc1cc84340e1e7d3054676738cb462f4b347f.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/70a10f8f966b8e8f7c71f248955b5baa0e94cb6aded728cd1fae325f009d56c1.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/b86d5f205cc3738e15424bba2541f36f6bc6ae661e2b18008aebf52600e8fd2c.jpg)



(c)



图6-例16


（iii）利用图6-例16(b)写出系统动能定理

$$
\begin{array}{r l} F \cdot S + m g l (1 - \sin \theta) & = \frac {1}{2} m v _ {B} ^ {2} + \frac {1}{2} \left[ (v _ {A}) _ {x} ^ {2} + (v _ {A}) _ {y} ^ {2} \right] \\ & = \frac {1}{2} m v _ {B} ^ {2} + \frac {1}{2} m \left[ (v _ {B} - v _ {A} ^ {\prime} \sin \theta) ^ {2} + (v _ {A} ^ {\prime} \cos \theta) ^ {2} \right] \\ & = m v _ {B} ^ {2} + \frac {1}{2} m v _ {A} ^ {\prime 2} - m v _ {B} v _ {A} ^ {\prime} \sin \theta \end{array}\tag{⑤}
$$

其中又增加了 $v_{B}$ (未知量)，继续找方程。

(iv) 利用质心速度 x 分量表达式

$$
\left(v _ {C}\right) _ {x} = \left(\boldsymbol {v} _ {B} + \boldsymbol {v} _ {C} ^ {\prime}\right) _ {x} = v _ {B} - \frac {1}{2} v _ {A} ^ {\prime} \sin \theta\tag{⑥}
$$

而 $(v_{C})_{x}$ 从质心运动中得到。质心动力学方程 $x$ 分量为

$$
F = 2 m (a _ {C}) _ {x} \quad \text {即} \quad (a _ {C}) _ {x} = \frac {F}{2 m}
$$

由质心 $C$ 的水平位移

$$
x _ {C} = S - \frac {l}{2} \cos \theta = \frac {1}{2} (a _ {C}) _ {x} t ^ {2}
$$

从中解得

$$
t ^ {2} = \frac {2 \left(S - \frac {l}{2} \cos \theta\right)}{\left(a _ {C}\right) _ {x}} = \frac {2 m (2 S - l \cos \theta)}{F}
$$

质心速度的 $x$ 分量为

$$
\left(v _ {C}\right) _ {x} = \left(a _ {C}\right) _ {x} t = \frac {F}{2 m} \sqrt {\frac {2 m (2 S - l \cos \theta)}{F}} = \sqrt {\frac {F (2 S - l \cos \theta)}{2 m}}\tag{⑦}
$$

联立式⑥、⑦，得

$$
v _ {B} = \frac {1}{2} v _ {A} ^ {\prime} \sin \theta + \sqrt {\frac {F (2 S - l \cos \theta)}{2 m}}\tag{⑧}
$$

(V) 联立式⑤、⑧，消去 $v_{B}$ ，得

$$
\begin{array}{r l} F \cdot S + m g l (1 - \sin \theta) & = m \left[ \frac {1}{2} v _ {A} ^ {\prime} \sin \theta + \sqrt {\frac {F (2 S - l \cos \theta)}{2 m}} \right] ^ {2} + \frac {1}{2} m v _ {A} ^ {\prime 2} \\ & - \frac {1}{2} m v _ {A} ^ {\prime 2} - m v _ {A} ^ {\prime} \sin \theta \sqrt {\frac {F (2 S - l \cos \theta)}{2 m}} \\ & = \frac {1}{2} m v _ {A} ^ {\prime 2} \left(1 - \frac {1}{2} \sin^ {2} \theta\right) + \frac {1}{2} F (2 S - l \cos \theta) \end{array}
$$

整理得

$$
m v _ {A} ^ {\prime 2} = \frac {2}{1 - \frac {\sin^ {2} \theta}{2}} \left[ \frac {1}{2} F l \cos \theta + m g l (1 - \sin \theta) \right]\tag{⑨}
$$

将式⑨代入式④,解得

$$
T = \frac {1}{1 + \cos^ {2} \theta} \left\{F \cos \theta - m g \sin \theta + \frac {4}{l (2 - \sin^ {2} \theta)} \left[ \frac {1}{2} F l \cos \theta + m g l (1 - \sin \theta) \right] \right\}
$$

再代入式②, 得

$$
\begin{array}{r l} N & = m g - \frac {\sin \theta}{1 + \cos^ {2} \theta} \left\{F \cos \theta - m g \sin \theta + \frac {4}{l (2 - \sin^ {2} \theta)} \left[ \frac {1}{2} F l \cos \theta + m g l (1 - \sin \theta) \right] \right\} \\ & = \frac {2 m}{(1 + \cos^ {2} \theta) ^ {2}} \left[ g (2 - 2 \sin \theta + \sin^ {2} \theta) - \frac {F}{2 m} \sin \theta \cos \theta (4 - \sin^ {2} \theta) \right] \end{array}\tag{⑩}
$$

分析与解二 易得系统质心在桌面系中水平方向加速度 $a_{Cx}$ ，有

$$
a _ {C x} = \frac {F}{2 m}\tag{⑪}
$$

引入平动加速非惯性系 $S'$ ，它相对桌面具有水平加速度 $a_{cx}$ 。在此 $S'$ 系中，系统质心 $C$ 有竖直向下的速度 $v_c$ 和竖直向下的加速度 $a_c$ ，两小球所受水平方向合力（外力和惯性力之和）大小均为 $F/2$ ，方向相反，如图6-例16(c)所示。引入图示运动学量后，写出功能原理（由于 $S'$ 系不是质心系，所以下述方程中已加入惯性力做功）

$$
m g l (1 - \sin \theta) + 2 \times \frac {F}{2} \cdot \frac {l}{2} \cos \theta = \frac {1}{2} \times 2 m v _ {C} ^ {2} + \frac {1}{2} I \omega^ {2}\tag{⑫}
$$

其中

$$
I = 2 \times m \left(\frac {l}{2}\right) ^ {2} = \frac {1}{2} m l ^ {2}, \quad v _ {C} = \frac {\omega l}{2} \mathrm{cos} \theta , \text {即} \omega = \frac {2 v _ {C}}{l \mathrm{cos} \theta}
$$

代入式⑫，改写为

$$
\begin{array}{r l} m g l (1 - \sin \theta) + \frac {1}{2} F l \cos \theta & = m v _ {C} ^ {2} + \frac {1}{4} m l ^ {2} \left(\frac {2 v _ {C}}{l \cos \theta}\right) ^ {2} \\ & = m v _ {C} ^ {2} + \frac {m v _ {C} ^ {2}}{\cos^ {2} \theta} = m v _ {C} ^ {2} \frac {\cos^ {2} \theta + 1}{\cos^ {2} \theta} \end{array}
$$

整理得

$$
v _ {C} ^ {2} = \frac {\cos^ {2} \theta}{1 + \cos^ {2} \theta} \left[ g (1 - \sin \theta) + \frac {F}{2 m} \cos \theta \right] l\tag{⑬}
$$

在桌面系中(桌面系与 $S'$ 系中质心 C 的竖直分量 $a_{c}$ 不变)利用系统在竖直方向质心动力学方程

$$
2 m g - N = 2 m a _ {c}\tag{⑭}
$$

从式⑬可中求 $a_{c}$ :式两边对时间求导,得

$$
2 v _ {C} a _ {C} = \frac {1}{1 + \cos^ {2} \theta} \left\{\frac {2 \sin \theta}{1 + \cos^ {2} \theta} \left[ g (1 - \sin \theta) + \frac {F}{2 m} \cos \theta \right] + \cos \theta \left(g \cos \theta + \frac {F}{2 m} \sin \theta\right) \right\} \cdot 2 v _ {C}
$$

推导中已利用 $\frac{\mathrm{d}\theta}{\mathrm{d}t} = -\omega = -\frac{2v_C}{l\cos\theta}$ 即得

$$
a _ {C} = \frac {1}{(1 + \cos^ {2} \theta) ^ {2}} \left[ g (2 \sin \theta - 2 \sin^ {2} \theta + \cos^ {2} \theta + \cos^ {4} \theta) + \frac {F}{2 m} \sin \theta \cos \theta (4 - \sin^ {2} \theta) \right]\tag{⑮}
$$

将式⑮代入⑭,得光滑桌面所提供的支承力

$$
N = \frac {2 m}{(1 + \cos^ {2} \theta) ^ {2}} \left[ g (2 - 2 \sin \theta + \sin^ {2} \theta) + \frac {F}{2 m} \sin \theta \cos \theta (4 - \sin^ {2} \theta) \right]\tag{⑯}
$$

结果与式⑩相同。

## 习题6

6-1 半径分别为 R 和 r 的两个质量分布均匀的圆环, 外切于 P 点(两环在同一平面内)。若 P 点处放一质量为 m 的质点, 恰使两圆环对质点的万有引力的合力为零, 问大小圆环的质量线密度必须满足的条件。

6-2 双星是由两颗星组成的一个系统，两星在引力作用下绕系统的质心旋转。设两星的总质量为 M，旋转周期等于 T。求两颗星之间的距离。

6-3 卫星在地球附近的赤道平面内运动,运动方向或者顺地球自转方向,或者与之相反。在地面参照系中,求卫星在第二种情况下的动能是第一种情况下动能的多少倍?

6-4 1) 假定地球表面附近的一个地球卫星每90分钟转一周, 还假定月球表面附近的一个月球卫星也需90分钟转一周。关于月球的组成你能得出什么结论?

2）求中子星卫星绕中子星旋转的最小可能周期。已知中子星密度 $\rho = 10^{17}$ 千克/米 $^{3}$ ，G = 6.67 × 10 $^{-11}$ 牛顿·米 $^{2}$ /千克 $^{2}$ 。

6-5 已知太阳光从太阳射到地球需 8 分 20 秒, 地球公转轨道可近似看成圆轨道, 地球半径约为 $6.4 \times 10^{6}$ 米。试估算太阳质量 M 与地球质量 m 之比为多少? (取 1 位有效数字)

6-6 考虑到地球上物体除受地球的引力外还受到太阳的引力作用,若用弹簧秤称量同一物体的重量时,白天的示数与夜晚的示数是否相同?说明理由。设地球上各点到太阳的距离之差忽略不计。

6-7 试证明下面四种运动的周期相等,并给出周期的大小:

1) 靠近地面的卫星绕行周期；

2）物体穿过地球隧道中的运动周期；

3）在引力场强 $g = 9.8$ 牛顿/千克的均匀引力场中，摆长为地球半径的单摆运动周期；

4）在实际的地球引力场中，摆长为无限长的单摆运动周期。

6-8 一个处在围绕太阳轨道上的彗星, 轨道是一个扁椭圆。在远日点速率为 10km/s, 在近日点的速率为 80km/s。若地球在其圆周轨道上的速率为 30km/s, 轨道半径为 $1.5 \times 10^{8}$ km。求此彗星的远日点离太阳距离。

6-9 太阳离银河系中心大约相距 $R = 25000$ 光年，近似地以17000000年的周期（记为 $T$ )在一圆周上运动。地球离太阳的距离 $r = 8$ 光分（光在8分钟内传播的路程）。请以这些数据(以及别的熟知的数据)求出以太阳质量为单位的银河系的近似质量。计算中可以假定作用在太阳上的引力近似成银河系的质量集中在其中心时对太阳的引力。并假设地球绕太阳轨道、太阳绕银河系中心轨道近似为圆轨道。

6-10 利用当地重力加速度的异常,可以勘探某种矿床。我们使用单摆,于矿床上方测量其周期的变化,来探知有无矿床。若矿床的形状是半径 R=1 千米的球,球心在深度 h=1.2 千米处,矿石密度是地球密度的 3 倍,地球可以看作是均匀的,半径为 $R_{E}=6\ 400$ 千米。计算此矿床上方单摆振动周期的相对变化 $\Delta T/T$ 。(在此 $\Delta T \ll T$ )

6-11 从地球表面与竖直向上方向成 $\alpha$ 角的方向发射一质量为 $m$ 的导弹, 初速 $v_{0} = \sqrt{\frac{GM}{R}}$ , $M$ 为地球质量, $R$ 为地球半径, 忽略空气阻力和地球自转的影响, 求导弹上升的最大高度。

6-12 1997年8月26日在日本举行的国际天文学大会上，德国Max Planck学会的一个研究组宣布了他们的研究成果：银河系的中心可能存在一个大黑洞。他们的根据是用口径为 $3.5\mathrm{m}$ 的天文望远镜对猎户座中位于银河系中心附近的星体进行近6年的观测所得到的数据。他们发现，距离银河系中心约60亿公里的星体正以 $2000\mathrm{km / s}$ 的速度围绕银河系中心旋转。根据上面的数据，试在经典力学的范围内（见提示2），通过计算确认，如果银河系中心确实存在黑洞的话，其最大半径是多少？（引力常数 $G = 6.67\times 10^{-20}\mathrm{km}^3\cdot \mathrm{kg}^{-1}\cdot \mathrm{s}^{-2}$ ）

提示:1) 黑洞是一种密度极大的天体,其表面的引力是如此之强,以至于包括光在内的所有物质都逃脱不了其引力作用;

2) 计算中可以采用拉普拉斯经典黑洞模型, 在这种模型中, 黑洞表面上的所有物质, 即使初速度等于光速 c 也逃脱不了其引力的作用。

6-13 经过天文望远镜长期观测,人们在宇宙中已经发现了许多双星系统,通过对它们的研究,使我们对宇宙中物质的存在形式和分布情况有了较深刻的认识。

双星系统由两个星体构成,其中每个星体的线度都远小于两星体之间的距离。一般双星系统距离其它星体很远,可以当作孤立系统处理。

现根据对某一双星系统的光度学测量确定,该双星系统中每个星体的质量都是 M,两者距离为 L。它们正围绕两者连线的中点做圆周运动。

1）试计算该双星系统的运动周期 $T_{\text{计算}}$ ；

2) 若实验上观测到的运动周期为 $T_{\text{观测}}$ ，且 $T_{\text{观测}}: T_{\text{计算}} = 1: \sqrt{N} (N > 1)$ 。为了解释 $T_{\text{观测}}$ 与 $T_{\text{计算}}$ 的不同，目前有一种流行理论认为，在宇宙中可能存在一种望远镜观测不到的暗物质。作为一种简化模型，我们假定在这两个星体连线为直径的球体内均匀分布着这种暗物质，而不考虑其它暗物质的影响。试根据这一模型和上述观测结果确定该星系间这种暗物质

的密度。

6-14 许多观察表明,自然界的周期性变化常会在地球上的动植物身上留下不同的痕迹,鹦鹉螺是一种4亿多年前在地球上繁殖生长的软体动物,它的气室外壳上的波纹生长线数目随其生活的年代不同而不同。1978年美国科学家卡姆和普姆庇在研究了不同地质年代的鹦鹉螺壳后,发现现存的9个当代鹦鹉螺个体的气室外壳上的生长线都是30条左右,而古代的36例鹦鹉螺化石中,地质年代愈古老,生长线的数目愈少;距今29百万年的新生代渐新世的标本上有26条;距今100百万年的中生代白垩纪的标本上有22条;距今180百万年的中生代侏罗纪的标本上有18条;距今320百万年的古生代石炭纪的标本上有15条;距今470百万年的古生代奥陶纪的标本上只有9条。他们认为这些生长线记录着地球及其周围天体的演变历史,并根据上述数据作了一个大胆的假设:鹦鹉螺外壳上的生长线条数的变化是月球绕地球运动周期随年代变化的反映。试问:由此假设你能得出关于月球运动的什么结论?试通过计算说明此结论。

注:假设从古至今,地球质量和自转周期以及月球质量都没有发生变化。也不考虑物理常数的变化。

6-15 1) 相距为 $L$ 、质量相等 $(m_{1} = m_{2} = m)$ 的两颗星在引力作用下作距离保持不变的转动，求转动周期和每颗星的速度大小。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/727db33eabf04ec862117e187bd6b4c2592151205824b60f9cfdbdac97b9bd52.jpg)



图6-习16


2) 由于某种特殊原因,1)中两颗星的速度大小同时突然变为其二分之一,方向仍垂直两星的连线。问双星系统的转动周期变为多大?

6-16 如图 6-习 16 所示, 一质量为 m 的质点, 处在光滑的水平面上, 用绳连着穿过一光滑小孔悬挂一质量为 M 的物体。设 m 一方面绕孔转动, 另外它在与孔连线方向作振动, 其与孔的距离最大为 a, 最小为 b。试证明, 这两极值位置的动能各为 $\frac{Mgb^{2}}{a+b}$ 和 $\frac{Mga^{2}}{a+b}$ 。

6-17 质量均为 $m$ 的小球 1 和 2, 用长为 $4a$ 的细线相连, 以速度 $v$ 沿着与线垂直的方向在光滑水平台面上运动, 线处于伸直状态。在运动过程中, 线上距离小球 1 为 $a$ 的一点与固定在台面上的一竖直光滑细钉相碰, 设在以后的运动中两球不相碰。求: 小球 1 与钉的最大距离。(要求精确到 $0.01a$ )

6-18 弹性绳子的一端固定于光滑水平桌面上的 O 点, 另一端与桌面上质量为 m 的小球 P 相连, 绳子的自然长度为 a, 弹性系数为 k。初始时, $\overline{OP} = 2a$ , 且小球的速度垂直 OP。求证:

1) 如果起始时小球的动能超过总机械能的四分之一, 则以后绳子不会再达到它的自然长度;

2）如果起始时小球的动能是总机械能的五分之一，则绳将在某一时刻回到自然长度，且在以后保持松弛的时间间隔为 $\frac{4}{5}\sqrt{\frac{m}{k}}$ 。

6-19 弹性绳子的一端固定在光滑水平面上的 O 点, 另一端系一质量为 m 的小球 P。

已知弹性绳的原长为 $l$ ，弹性系数 $k = 2mg / l$ 。开始时小球 $P$ 在水平面上以常速率 $u = \sqrt{\frac{3gl}{2}}$ 作匀速圆周运动，后突然摁住弹性绳的中点 $A$ ，取 $\overline{AP} = \rho$ 。求在以后的运动中，小球的径向速度 $\dot{\rho} = 0$ 时， $\rho$ 所满足的代数方程。

6-20 如图 6-习 20 所示, 光滑桌面上有一质量为 m 的小球 P, 用不可伸长的绳子与另一小球 Q 相连, Q 的质量是 km。绳子穿过桌面上光滑小孔 O, 绳子 OQ 部分自由悬挂。初始时, $\overline{OP} = a$ , 小球 P 的速度大小为 $\sqrt{8ga}$ , 方向垂直于 OP。

1) 常数 k 在何值条件下, Q 将上升。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/391cb3e4deeb1be090f1e5cd7d40d7d37f60383bc0f1c1c67e9a4b2cc4e268a5.jpg)


2) $P$ 在运动中离孔 $O$ 最大距离可以达到 $2a$ , 问 $k$ 应为多大?

6-21 旋转曲面的柱坐标方程是

图6-习20

$$
2 a ^ {3} z = a ^ {2} \rho^ {2} + \rho^ {4}
$$

其中 $a$ 是常数， $z$ 轴竖直向上为正。一质点沿光滑曲面内壁作半径为 $a$ 的水平匀速圆周运动。求：

1）质点圆周运动的速度大小；

2）如果质点受到沿曲面子午线方向的一个微小冲击，求质点作微振动的周期。

6-22 匀质圆环静止在光滑水平面上, 质量与环相等的甲虫从静止开始沿环爬行, 甲虫在环上爬行时相对于环的角速度为 $\omega_0$ 。问圆环和甲虫如何运动? 当甲虫在环上爬行一圈后, 环相对环心的角位移为多少?

6-23 在光滑桌面上,一根匀质直杆绕过其中心的竖直轴以角速度 $\omega_{0}$ 旋转。若突然固定杆的一端,求杆随后绕过此端点竖直轴旋转的角速度。如果再放开,杆将如何运动?设杆长为 2l。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/30e5bf9690dec50ce98966deffbd3f1f51fafdef01604894a035f3f2df2f8366.jpg)


6-24 一匀质圆盘以角速度 $\omega$ 绕它边缘上一点 $A$ 在自身平面内转动, 如图 6-习 24 所示。若 $A$ 点突然被释放, 同时圆盘边缘上另一点 $B$ 突然被固定, 求圆盘绕 $B$ 点转动的角速度 $\omega'$ 。已知 $AB$ 弧所对圆心角为 $\alpha$ 。


图6-习24


6-25 从地球表面以第一宇宙速度发射一火箭,不计空气阻力。求证:初速度与竖直向上夹角每增减 $1^{\circ}$ ,射程相应地增减222公里。已知地球半径R=6370公里。

6-26 设地球是一个静止的匀质球体, 质量为 M、半径为 R。今有

一物, 质量为 m, 在离地面高为 R 处, 由静止开始自由下落, 当到达地面时正好落到一条沿地球直径的光滑细隧道。此后该物以地心为中心位置穿越隧道, 来回运动不止。求该物体运动的周期。

6-27 1) 一质量为 $m$ 的宇宙飞船, 环绕一个行星作圆周运动, 轨道半径为 $R_0$ , 飞船速率为 $v_0$ 。求用 $R_0, v_0$ 作为常量表示的引力 $F$ 的表达式。

2）如果此飞船在圆轨道某处突然获得一个径向速度分量 $v_{r}$ （设 $v_{r} < v_{0}$ ），轨道变为椭圆轨道。试用 $R_{0}, v_{0}, v_{r}$ 写出新轨道方程。

## 第7章 静力学

静力学是动力学的特例, 是研究在相关参照系中物体达到静态平衡的条件, 以及平衡的性质。静态平衡以及平衡性质是由物体受力情况和周围约束环境共同决定。流体静力学研究静止流体内的压强以及静止流体与周围物体的作用。静力学的研究具有实际意义, 它是水利工程、机械、建筑等领域的重要基础。

## 7.1 力和力矩

## 7.1.1 力与力系

我们已经知道,力是物体间的相互作用,是改变物体运动状态或改变物体形状的原因。当我们把物体理想化为质点或刚体时,即不计物体的大小或不计物体形状变化时,力是改变物体运动状态的原因。

力有大小、方向、作用点三个要素。对于刚体，力可以沿作用线滑移，即可以沿作用线方向改变作用点，而不会改变该力对刚体的作用效果。必须强调，力的这种可传递特性只对刚体适用。所以，作用在刚体上的力，三个要素是：大小、方向和作用线。

若作用在刚体上有多个力,将组成力系。如果刚体平衡,即刚体静止或保持运动状态不变(可取适当参照系,使其静止),作用于刚体上力系中各力的效应(平动效应和转动效应)相互抵消。这个力系称为平衡力系。在静力学中遇到的均为平衡力系。

通常遇到的力系有共点力系、平行力系、力偶等。

## 7.1.2 重力和重心

一个物体的重力是在地球表面附近地球对物体上各质元引力的合力,这个合力的大小等于各质元所受地球引力大小之和,这个合力的方向竖直向下,这个合力的作用点称为重心。由于重力与质量成正比,重力合力的作用点就是质心。即重心与质心相合。

地球对物体上各质元的引力是一个平行力系，方向竖直向下。所谓合力，就是其作用与各质元共同受力的作用效果相同的一个等效力。为寻找这个等效力，可以设想在物体上再作用一个与此等效力大小相等、方向相反且与之作用在同一点的附加力。这时，物体将处于静止平衡状态，既不移动，又不转动。因这个附加力大小也等于物体上各质元受到地球引力大小之和，方向竖直向上，所以物体不移动。为使物体相对于这个附加力作用点不转动，应满足

$$
\sum_ {i} m _ {i} g x _ {i} = 0, \quad \sum_ {i} m _ {i} g y _ {i} = 0
$$

其中 $m_{i}$ 为物体上第 $i$ 个质元的质量， $x_{i}$ 和 $y_{i}$ 为过作用点的水平坐标中质元 $m_{i}$ 的 $x, y$ 坐标。由此可知，这个作用点就是重心，同时又是质心。

尽管物体的重心和质心相合，但物理意义各不相同。重心是整个物体各质元受到地球引力的等效作用点,它只有在地球表面附近小范围内(远比地球线度小,重力加速度 g 为恒量)才有意义;而质心是物体质量分布的中心,它与地球是否存在无关。

在考察平动加速参照系(设加速度为 a)时,为了在此加速参照系中讨论动力学问题,必须引入惯性力,即在考虑真实力以外,此加速参照系中每一质点 $m_{i}$ 还受到一个与参照系加速度成正比、方向与加速度方向相反的惯性力 $-m_{i}a$ 。作用在每一个质点上的平动惯性力组成一个与质量成正比的平行力系。利用与前面相同的分析,可知其等效作用点在质心。

## 7.1.3 力矩和力偶矩

我们已经知道,在绕轴转动的情况下,力矩是改变物体绕轴转动状态的原因。若把作用于物体上的力写成柱坐标下的分量形式

$$
\boldsymbol {F} = \left(\boldsymbol {F} _ {t}, \boldsymbol {F} _ {r}, \boldsymbol {F} _ {z}\right)
$$

其中 $\hat{z}$ 为转轴方向， $\hat{r}$ 和 $\hat{t}$ 分别为垂直于轴平面内的径向和横向。则力 F 相对于转轴的力矩 M，可以写成式(6.5)的形式，即

$$
M = F _ {t} \cdot r\tag{7.1}
$$

其中 r 为作用点离轴的距离。这是因为 $F_{r}$ 和 $F_{z}$ 相对于转轴的转动效果均为零，如图 7-1。力 F 相对于转轴的力矩，也可以写成式(6.6)的形式，即

$$
M = F _ {\perp} r \sin \theta = F _ {\perp} \cdot d\tag{7.2}
$$

其中

$$
F _ {\perp} = \sqrt {F _ {t} ^ {2} + F _ {r} ^ {2}}
$$

即 F 在垂直于轴平面内的分量。式(7.2)中的 $\theta$ 为 r 与 $F_{\perp}$ 的交角。力矩是一个矢量，它不仅

有大小,而且有方向,且满足平行四边形法则。在绕轴的情况下,力矩方向视其作用使物体从静止发生绕轴转动是逆时针转还是绕顺时针转(从逆着 z 轴方向观测),前者取为正,后者取为负(这种判定称右手定则)。在定轴转动情况下,只有两个转动方向,力矩 M 可用代数值表示。

一般情况下，力矩矢量写成

$$
\boldsymbol {M} = \boldsymbol {r} \times \boldsymbol {F}\tag{7.3}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/bf149c6d76709fbc270f8236ab9480a35e7067918b51f271c7f194ce7adeba48.jpg)


这个力矩矢量可以写成式(6.10)的三个分量(那里力矩矢量写成 $\pmb{\tau})M_{x}, M_{y}$ 和 $M_{z}$ 。式(7.3)中 $\pmb{M}$ 是相对于图7-1中 $O$ 点的力矩， $M_{x}, M_{y}$ 和 $M_{z}$ 是力矩矢量 $\pmb{M}$ 在 $x, y$ 和 $z$ 轴的分

图7-1

量值,这三个分量值分别表示相对于轴 x、轴 y 和轴 z 的力矩。相对于点 O 的力矩(7.3),称为位矢 r(不一定在垂直于 z 轴的平面上)与力 F 的矢积(或称叉积)。力矩 M 的大小为

$$
| \boldsymbol {M} | = | \boldsymbol {r} | \cdot | \boldsymbol {F} | \sin \theta\tag{7.4}
$$

其中 $\theta$ 为 $r$ 与 $F$ 小于 $\pi$ 的交角。力矩 $M$ 的方向由右手定则确定：将右手四指从 $r$ 通过小于 $\pi$ 的 $\theta$ 角方向转到力 $F$ ，此时大拇指的指向为矢积的方向。因此， $M$ 垂直于由 $r$ 和 $F$ 组成的平面，如图7-2所示。

若有多个力作用于物体,物体受到的总力矩等于各个力产生力矩的矢量和。这个结论对于相对点的力矩 M,还是对于相对某根轴(例如 z 轴)的力矩都是正确的。

一对大小相等、方向相反但不共线的力称为力偶。力偶的合力为零，但对垂直于两力所在平面的任意轴线的合力矩不为零。如图7-3中的 $F_{1}, F_{2}$ 组成力偶， $F_{1} = -F_{2} = F, P$ 为力偶平面 $(F_{1}, F_{2}$ 所在平面)内任意一点，则 $F_{1}$ 和 $F_{2}$ 对通过 $P$ 且垂直于力偶面的总力矩量值为

$$
F _ {1} \cdot \overline {{{P O _ {1}}}} - F _ {2} \cdot \overline {{{P O _ {2}}}} = F \cdot \overline {{{O _ {1} O _ {2}}}}\tag{7.5}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/c7187275e4969257250e216dabe83b4859eb32313ac25a0485f9946e34081650.jpg)



图7-2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/756486bd7709631cdb691150d79572903d492c73cd81ee018bc1721210dba261.jpg)



图7-3


其中 $\overline{O_{1}O_{2}}$ 为组成此力偶两平行力间的垂直距离。故力偶的任一力和两力作用线间垂直距离的乘积，等于两力对垂直于力偶面的任意轴线的力矩代数和。称两力间的垂直距离为力偶臂，而称力和力偶臂的乘积为力偶矩。力偶矩是力偶唯一的力学效果，也是一个矢量，方向用右手法则来确定。由此看出，力偶矩为一自由矢量，可作用于力偶面上的任意一点，与不能改变作用线的力矢量不同。

力偶矩 $M$ 也可写为

$$
M = r \times F
$$

式中 r = AB，如图 7-3 所示。

## 7.2 物体平衡条件

## 7.2.1 共点力系作用下物体平衡条件

在共点力系作用下的物体,其平衡条件为合外力等于零。可用下面方式表示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f63ea16e5ff5d5342e24f26c2d3ca67b654c2d004ebb5669587c8bfeca84d37b.jpg)


(1) 直角坐标下的分量表示

$$
\sum F _ {i x} = 0, \quad \sum F _ {i y} = 0, \quad \sum F _ {i z} = 0\tag{7.6}
$$

若物体所受各力又组成平面力系,则物体平衡方向只需两个分量方程。


图7-4


## (2) 矢量表示

逐个力矢量相加,如图 7-4 所示,各矢量首尾相接,在力平衡条件下,最后必形成封闭折线(图中以平面力系为例画出)。

值得提请注意,若一物体在三力作用下达平衡,此三力平衡力系有特性:1) 三力必共面、共点;2) 三个力矢量构成封闭三角形。这两

个特性在解题中有实际用途。

【练习 7-1】如图 7-练 1(a) 所示, 质量为 m 的匀质圆环水平放置在一个表面光滑、半顶角为 $\theta$ 的圆锥体上。静止后, 圆环半径为 r 。求环内张力的增量。

分析与解一 圆环上取长为 $\Delta s$ 的小圆弧作为研究对象。分别在竖直面内、水平面内作受力图，如图7-练1(b)、(c)所示。列出平衡方程，有

$$
\Delta N \cdot \sin \theta = \Delta m g, \quad \Delta N \cdot \cos \theta = 2 T \cdot \sin \left(\frac {1}{2} \Delta \varphi\right) \approx T \Delta \varphi
$$

再利用 $\Delta m = m \cdot \frac{\Delta \varphi}{2\pi}$ , 联立得

$$
\tan \theta = \frac {m g}{2 \pi T}
$$

解得张力

$$
T = \frac {m g}{2 \pi} \cot \theta
$$

分析与解二 上面利用环上一段小圆弧建立平衡方程,从而求出环内张力增量。称其为微元法。这种方法,尽管很有效,但有时并非最佳方法。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/26d67dd39d7e7a0f17d2b29ed4b4aba07dba54980b14eab64ed7017ab7049a35.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/55108b25f01383ca1e02c1c2d3e7beb8678ef1f612269297fea79fc750ba14c6.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1c73d993192803f600d676a95c3d655b0f75c4a08a9014d589b1d7c62c9e888a.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/885f5c5c996922ac6abf86b4249caf9a64bda42ca000326ccfc9e3399cea5ab4.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/362934203ab575b08ddf7a2cf60596f50605b0035c5b70bdce185e450898c1b0.jpg)



(e)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/72e571d8bf44ed2f6d0ea6c565dcd96d6e38698dca8dc9283ec5281927a9c609.jpg)



(f)



图7-练1


这里利用半个圆环作为对象，建立平衡方程，从而求出环内张力。

事实上，环放置在圆锥体上，保持水平位置，锥体支承力在水平方向分力作用下，受力图如图7-练(d)所示。取其一半，示于图7-练1(e)。此半圆环受的水平方向力有：半圆环端左半环对右半环的张力T、半环上径向向外的均匀力(分布力)。

设半圆环上径向向外的均匀分布力在单位长圆弧上的作用力大小为 $f_{0}$ ，为保持半圆环的静止平衡，半圆环上的分布力的合力，必须与两半圆环端受到张力平衡。前者合力大小为 $f_{0} \cdot 2r$ ，后者合力为 2T，得方程

$$
2 T = f _ {0} \cdot 2 r
$$

解得

$$
T = f _ {0} r
$$

其中 $f_{0}$ 为单位环弧上受到的水平径向向外的力, 其值为

$$
f _ {0} = \frac {m g}{2 \pi r} \cot \theta
$$

所以

$$
T = \frac {m g}{2 \pi} \cot \theta
$$

说明:以单位长圆弧上作用力为 $f_{0}$ 的均匀分布在半圆环上的分布力的合力,其方向可由对称性确定,如图7-练1(f)中的 x 方向,其大小可以由各元弧上 $\Delta l$ 上受力在 x 方向分量叠加得到。设合力为 f,则

$$
f = \sum \left(f _ {0} \Delta l _ {i}\right) \cos \theta_ {i} = \sum f _ {0} \left(\Delta l _ {i} \cdot \cos \theta_ {i}\right) = \sum f _ {0} \Delta y _ {i} = f _ {0} \sum \Delta y _ {i} = 2 r f _ {0}
$$

【练习7-2】两个质量分别为 $m_{1}, m_{2}$ 的光滑小珠，套在竖直放置、固定的光滑大圆环上，并用不可伸长的细绳相连，如图7-练2(a)所示。平衡时细绳与铅直线的夹角为 $\theta$ ，细绳所对圆心角为 $\alpha$ 。求证

$$
\tan \theta = \frac {m _ {1} + m _ {2}}{m _ {1} - m _ {2}} \cot \frac {\alpha}{2}
$$

(设 $m_{2}>m_{1}$ )。

分析与解一 分别对 $m_{1}$ 、 $m_{2}$ 作平衡分析，给出解。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a38024746900e52c2c2cc470e01ee3e51b32cd1e13c7b49233dff19f2db96bfd.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/af7f68d3a0d216fdbf3b5dc3d5012490d5215aec648c9ff15907157a86284217.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6a443664f73810cfd507f7ee2440800d02bd4afa0397ca1a15c673e2b387a748.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/585062cffa3c7f0e4e3ae424404510cdca48d24fbda64f34cd28e63bf7fbadda.jpg)



(d)



图7-练2


分别画出 $m_{1}$ 、 $m_{2}$ 的受力图 7-练 2(d) 和 (c)。由图 7-练 2(d) 的几何关系，可知 $m_{1}$ 的平衡方程

$$
\frac {T}{\sin \beta_ {1}} = \frac {m _ {1} g}{\sin \frac {1}{2} (\pi - \alpha)}
$$

解得绳中张力 $T$ 为

$$
T = m _ {1} g \frac {\sin \beta_ {1}}{\cos \frac {\alpha}{2}} = m _ {1} g \frac {\sin [ \theta - \frac {1}{2} (\pi - \alpha) ]}{\cos \frac {\alpha}{2}} = - m _ {1} g \frac {\cos (\theta + \frac {\alpha}{2})}{\cos \frac {\alpha}{2}}\tag{①}
$$

由图7-练 $2(\mathbf{c})$ 的几何关系，可知 $m_{2}$ 的平衡方程

$$
\frac {T}{\sin \beta_ {2}} = \frac {m _ {2} g}{\sin \frac {1}{2} (\pi - \alpha)}
$$

解得绳中张力 $T$ 为

$$
T = m _ {2} g \frac {\sin \beta_ {2}}{\cos \frac {\alpha}{2}} = m _ {2} g \frac {\sin \left[ \pi - \theta - \frac {1}{2} (\pi - \alpha) \right]}{\cos \frac {\alpha}{2}} = m _ {2} g \frac {\cos \left(\theta - \frac {\alpha}{2}\right)}{\cos \frac {\alpha}{2}}\tag{②}
$$

联立方程①、②，得

$$
- m _ {1} \cos (\theta + \frac {\alpha}{2}) = m _ {2} \cos (\theta - \frac {\alpha}{2})\tag{③}
$$

把余弦函数展开,整理得

$$
\tan \theta = \frac {m _ {1} + m _ {2}}{m _ {1} - m _ {2}} \cot \frac {\alpha}{2}\tag{④}
$$

得证。

分析与解二 两小珠和细绳作为整体进行考察。系统受力分析如图7-练2(b)所示。相对大环圆心 $O$ 写出系统力矩平衡方程

$$
m _ {1} g \cdot R \sin \beta_ {1} = m _ {2} g \cdot R \sin \beta_ {2}\tag{⑤}
$$

其中 R 为光滑大环半径,且

$$
\beta_ {1} = \theta - \frac {1}{2} (\pi - \alpha)\tag{⑥}
$$

$$
\beta_ {2} = \pi - \theta - \frac {1}{2} (\pi - \alpha) = \frac {1}{2} \pi - \theta + \frac {\alpha}{2}\tag{⑦}
$$

将式⑥、⑦代入式⑤，得

$$
- m _ {1} \cos \left(\theta + \frac {\alpha}{2}\right) = m _ {2} \cos \left(\theta - \frac {\alpha}{2}\right)
$$

此式即为方程③，经整理得结果式④。得证。

以上两种解法,第二种方法显得简捷明了。

值得注意的是,所得结论告知,图7-练2(a)中 $m_{1}$ 应低于 $m_{2}$ 。

【练习7-3】如图7-练3(a)所示，在倾角为 $\varphi$ 的足够大粗糙斜面上，有一质量为 $m$ 的质点，用一根弹性绳拴住。绳的另一端固定在斜面上 $O'$ 点，弹性绳原长为 $L$ ，劲度系数为 $k$ ，斜面与质点间的静摩擦系数为 $\mu$ 。试确定质点在斜面上可静止的区域，并画出此区域边界的示意图。

分析与解 本题是 1994 年第 11 届全国中学生物理竞赛的一道决赛题。

看到题目,首先想到的是,当绳子无伸长的情况如何。其次,想到弹性有拉伸时,质点可能静止在斜面上的区域边缘位置,因为过分拉长弹性绳是不可能使质点静止的。最后再统一讨论本题所求的区域。

讨论前,应先解决质点位置的描述。如图7-练3(b)所示,斜面上固定绳子一端的 $O'$ 作为坐标原点,沿斜面最大倾斜方向向上为x轴正向。质点在斜面上的位置M用极坐标 $(r,\theta)$ 表示。

1) 弹性绳无伸长时, 质点可以到达的区域为斜面上的一个圆, 圆心在 $O'$ 点, 半径为 $L$ 。为方便称此圆为圆 I , 如图 7-练 3(c) 所示 (纸平面即为斜面)。显然, 质点在此圆面上 (包括边缘), 弹性绳无伸长, 质点在斜面上只受两个力作用: 重力沿斜面的分力 $P_{\parallel} = P \sin \varphi$ (其中 $P = mg$ ) 和摩擦力 $f$ 。因此由圆 I 确定的圆面称为“二力区域”。质点在此区域是否可能静止, 取

决于静摩擦系数 $\mu$ 的大小：

(i) 当 $\mu \geqslant \tan \varphi$ ，即最大静摩擦力

$$
f _ {\mathrm{m}} = \mu P \cos \varphi \geqslant P \sin \varphi
$$

时，质点可以在此区域内任意位置静止不动；

(ii) 当 $\mu < \tan\varphi$ ，即最大静摩擦力

$$
f _ {\mathrm{m}} <   P \sin \varphi
$$

时，质点将不可能在此区域静止不动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/52db3c86b25bb31525fb47b42541f612a416bbe21cb5940351ee39e781594d23.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/883718a31d743d0efc58c110765977422f9168c65a83dd917770c4a96be8faa1.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/abc406433bd767f299d5adb350b10456eee949c30e1948cb07a60176e8504e55.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/fa2cb57c1392b0373520b5e6d78283b0ab0400c1532091257e23c558d7e833f9.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/59382508695a789b424bb6f7f2efd527129b13b79233f5f954d37dffb113e2c5.jpg)



(d)



(e)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/c6d6272b02c67ca20143ce5b93d1a9853928069219a88a3909468b14822829e8.jpg)



(f)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/502dd12aabca93465d903460a2af3eb83055f4b1927bcd488257a064181ed6f5.jpg)



(g)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3c909dc2f57944e6e1b3a23803e8009334fda2bbc25553be5571f00283384626.jpg)



(h)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a20508fca0e2cdd8d6af6501feb9020e6e70591b10bb65a7b5389e6a72ac3a6a.jpg)



(i)



图7-练3


2）弹性绳有伸长，质点静止不动。设质点位置在点 $M, \overline{O'M} = r > L$ ，质点除受 $P_{\parallel}, f$ 作用外，还受绳中弹性力作用。质点在三力作用下保持静止，则三个力矢量构成闭合三角形。

当质点所受静摩擦力为最大静摩擦力时,即

$$
f _ {\mathrm{m}} = \mu P \cos \varphi
$$

设质点位置在 $M_{C}$ ，离 $O^{\prime}$ 点距离为 $r_{C}$ 。质点可静止的外边缘就是许许多多点 $M_{C}$ 组成的封闭曲线。若质点在此曲线外，最大静摩擦力不足以保持质点静止，静平衡成为不可能。

利用质点达 $M_{c}$ 时，三力平衡三个力矢量构成封闭三角形，即

$$
\boldsymbol {P} _ {\parallel} + \boldsymbol {f} _ {\mathrm{m}} + \boldsymbol {F} = 0
$$

其中 $P_{\parallel} = P\sin \varphi, f_{\mathrm{m}} = \mu P\cos \varphi, F = k(r_{\mathrm{C}} - L)$ ，且 $P_{\parallel}$ 为方向、大小均不变的常矢量， $f_{\mathrm{m}}$ 大小不变。在图7-练3(d)中， $O' O = P_{\parallel}, OA = f_{\mathrm{m}}, AO' = F, A$ 点必处在以 $O$ 为圆心， $f_{\mathrm{m}}$ 为半径的一个圆上。为方便讨论，称此图为圆Ⅱ。

应该注意, 图(d)中, $\overline{O'M_{c}}$ 为绳伸长后的总长度, 而 $P_{\parallel}, f_{m}, F$ 均表示力, 量纲与 $\overline{O'M_{c}}$ 不同。那么圆Ⅱ中的 O 点、A 点如何确定呢?

若 $O$ 点、 $A$ 点已经确定，则

$$
\overline {{{O ^ {\prime} M _ {\mathrm{C}}}}} = r _ {\mathrm{C}}, \quad F = k (r _ {\mathrm{C}} - L) = k \overline {{{A O ^ {\prime}}}}, \quad \overline {{{A O ^ {\prime}}}} = \frac {F}{k}, \quad r _ {\mathrm{C}} = \overline {{{A O ^ {\prime}}}} + L, \quad L = \overline {{{A M _ {\mathrm{C}}}}}
$$

同理可得

$$
\overline {{{O ^ {\prime} O}}} = \frac {P _ {/ /}}{k}, \quad \overline {{{O A}}} = \frac {f _ {\mathrm{m}}}{k}
$$

同样，为了方便讨论，把各 $M_{\mathrm{C}}$ 组成的封闭曲线称为封闭曲线Ⅲ。如图7-练3(e)中虚线所示。

这里应该强调指出,当质点在圆Ⅰ以外(即绳有伸长),又在封闭曲线Ⅲ以内,质点仍将在三力作用下得到平衡,此时静摩擦力将小于最大静摩擦力。质点可以保持静平衡。这一结论,由图7-练3(d)容易看出。

3）用方程表示闭合曲线Ⅲ（这部分内容对回答问题不是必要的）。

如果按力的单位写出 A 点的轨迹, 必为以 O 为圆心、 $f_{m}$ 为半径的圆。方程为

$$
f _ {\mathrm{m} x} ^ {2} + f _ {\mathrm{m} y} ^ {2} = f _ {\mathrm{m}} ^ {2}
$$

其中

$$
f _ {\mathrm{mr}} = P _ {/ /} + F \cos \theta = P \sin \varphi + F \cos \theta , \quad f _ {\mathrm{my}} = F \sin \theta , \quad f _ {\mathrm{m}} = P \cos \varphi
$$

代入方程得

$$
(P \sin \varphi + F \cos \theta) ^ {2} + (F \sin \theta) ^ {2} = \mu^ {2} P ^ {2} \cos^ {2} \varphi
$$

利用 $F = k(r_{\mathrm{C}} - L)$ ，并化简整理得

$$
P ^ {2} \sin^ {2} \varphi + k ^ {2} \left(r _ {\mathrm{C}} - L\right) ^ {2} + 2 k \left(r _ {\mathrm{C}} - L\right) P \sin \varphi \cos \theta = \mu^ {2} P ^ {2} \cos^ {2} \varphi
$$

这个方程给出了 $r_{\mathrm{C}}$ 与 $\theta$ 的关系，即 $M_{\mathrm{C}}$ 的极坐标方程。显然，此方程不是一个圆。

此处 $L \neq 0$ ，根据前面讨论知，此方程描述了封闭曲线Ⅲ。当 $L = 0$ 时，此封闭曲线变为圆心在 $O$ 点的圆Ⅱ。

4) 确定可静止区域边界。综合 1)、2) 两部分的考察得到：

(i) $\mu >\tan \varphi$ 

这种情况, $f_{m}>P_{//}$ ,所以 $\overline{O'O}<\overline{OA}$ , $O'$ 一定在圆Ⅱ内,由图7-练3(f)、(g)看出,圆Ⅱ也一定在闭合曲线Ⅲ内。

当 $L > (f_{\mathrm{m}} - P_{//}) / k$ 时，圆I与圆Ⅱ相交，如图7-练3(f)所示。

当 $L \leqslant (f_{\mathrm{m}} - P_{//}) / k$ 时，圆I在圆Ⅱ内，或圆I与圆Ⅱ相切[图7-练3(g)所示圆I在圆Ⅱ内]。

结论是:闭合曲线Ⅲ内均为质点 M 可静止区域。圆Ⅰ内为二力作用下(无弹力)可静止区域,其余部分为三力作用下可静止区域。

( Ⅱ ) $\mu = \tan\varphi$ 

这种情况, $f_{m}=P_{//}$ ,所以 $\overline{O'O}=\overline{OA}$ , $O'$ 在圆Ⅱ上。闭合曲线Ⅲ与圆Ⅰ相交,交点连线为过 $O'$ 点且与圆Ⅱ相切的直径。如图7-练3(h)所示。

结论是:二力平衡区与三力平衡区之和为质点可静止区域。

(iii) $\mu < \tan \varphi$ 

这种情况， $f_{m}<P_{//}$ ，无二力平衡区域。圆Ⅱ和闭合曲线Ⅲ均不含 $O'$ 点。

当 $L > (P_{\parallel} - f_{\mathrm{m}}) / k$ 时，圆I圆II相交；当 $L < (P_{\parallel} - f_{\mathrm{m}}) / k$ 时，圆I在圆Ⅱ外。前者如图7-练3(i)所示。

结论:闭合曲线Ⅲ所包含区域为三力作用下质点可静止区域。

## 7.2.2 定轴转动物体的平衡条件

可绕定轴转动的物体平衡条件是:作用在物体上各力对轴的力矩代数和等于零。即

$$
\sum M _ {i} = 0\tag{7.7}
$$

## 7.2.3 一般物体的平衡条件

若物体处于静止状态,既不发生移动,又不发生转动,其平衡条件是合力为零,合力矩为零。写成分量形式

$$
\sum F _ {i x} = 0, \quad \sum F _ {i y} = 0, \quad \sum F _ {i z} = 0
$$

$$
\sum M _ {i x} = 0, \quad \sum M _ {i y} = 0, \quad \sum M _ {i z} = 0\tag{7.8}
$$

若物体上所受各力为平面力系，力和力矩的平衡方程可简化为

$$
\sum F _ {i x} = 0, \quad \sum F _ {i y} = 0, \quad \sum M _ {i z} = 0\tag{7.9}
$$

这里已假设平面力系所处平面为 $xy$ 平面。

共面力系的平衡条件,也可换成如下判定方法(证明略):

若一物体(这里均指刚体)在共面力系作用下处于平衡状态,设力平面 xy 中有三个不共线点 A、B、C,则此物体平衡条件为

$$
\sum (M _ {i z}) _ {A} = 0, \quad \sum (M _ {i z}) _ {B} = 0, \quad \sum (M _ {i z}) _ {C} = 0\tag{7.10}
$$

注意:这里给出的结论,并不要求彻底弄清其道理,只是想指出,解题时由几个力矩平衡方程也是有可能把问题解决的。

【练习7-4】一长方形匀质薄板 $AB$ ，可绕通过其重心、垂直于长度方向的固定水平轴 $O$ （垂直纸面）自由转动，如图7-练4(a)所示。在板上轴 $O$ 左侧距 $O$ 点为 $L$ 处以轻绳悬挂一质量为 $m$ 的物体。在轴 $O$ 的右侧板上放一质量也是 $m$ 的立方体，立方体边长以及其左侧面到轴 $O$ 的距离均为 $l$ 。已知起始时板处于水平位置，挂物与地面相接触，轻绳绷紧，整个系统处于平衡状态。现在立方体右侧面中心处施一沿水平方向向右的力 $F$ 去拉它，若用符号 $\mu$ 表示立方体与板面间的静摩擦系数，当 $F$ 从零开始逐渐增大至某一数值时，整个系统的平衡状态将开始被破坏。试讨论：可能出现几种平衡状态被破坏的情况？每种情况出现的条件是什么？要求在以 $\mu$ 为纵坐标、 $x(=2L/l-3)$ 为横坐标的图中，画出可能发生这几种情况出现的区域。不要求讨论这些区域交界线上的平衡状态被破坏的情况。

分析与解 起始时 $F = 0$ ，已知系统处于静止状态，且绳是绷紧的，用 $T$ 表示绳中张力，由力矩平衡方程可知

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/538411b1ef1cecd84146c75a16d529aec0e3b4fb30e9c2e37d0e94619b3b8263.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/52ea01c69aeaf397a16557ba309afdeb4bcb321afd6b7896458bd51c433a3e48.jpg)



(b)



图7-练4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/777e50e2dac384a4bdcbfc5f0e0e6082c982bce63e0861cc94b35cb516bdb037.jpg)



(c)


$$
T L = m g \left(l + \frac {l}{2}\right)\tag{①}
$$

因为重物静止在地面上,所以有

$$
T \leqslant m g
$$

由以上两式可得

$$
m g L \geqslant m g \frac {3}{2} l\tag{②}
$$

即

$$
x = \left(\frac {2 L}{l} - 3\right) \geqslant 0\tag{③}
$$

这是初始 $F = 0$ 、系统静止时， $L$ 与 $l$ 必须满足的条件。如图7-练4(b)所示。

当 F 从零逐渐增大, 开始破坏原来的平衡有几种可能:

若立方体发生滑动,则要求

$$
F > \mu m g\tag{④}
$$

若立方体不发生滑动而绕右下棱转动，则由转动定律可知，此时应满足的条件为

$$
F \frac {l}{2} > m g \frac {l}{2}
$$

即

$$
F > m g\tag{⑤}
$$

若立方体既不滑动也不转动而板发生偏转，由于此时立方体和板之间无相对运动，可将立方体和板作为一个整体，它们所受的外力有 F、立方体的重力和绳子的张力，如果板将发生偏转，则左侧的重物将离地，绳中的张力等于 mg。由转动定律可知，板发生偏转应满足的条件为

$$
F \frac {l}{2} + m g \frac {3}{2} l > m g L \quad \text {即} \quad F > \left(\frac {2 L}{l} - 3\right) m g = x m g\tag{⑥}
$$

当 $F$ 逐渐增大时究竟发生什么运动，取决于上述④、⑤、⑥三个条件哪个先被满足，实际上这取决于 $\mu, l$ 和 $L$ 的值。

下面就通过比较式④、⑤、⑥这三个条件，作出判断如下：

1) 当 $\mu, x$ 和 1 中 $\mu$ 最小，即 $\mu < 1, \mu < x$ ，则首先满足的是 $F > \mu mg$ ，故先发生立方体滑动；

2）当 $\mu, x$ 和 1 中 1 最小，即 $1 < \mu, 1 < x$ ，则首先满足的是 F > mg，故先发生立方体绕其右下棱转动；

3) 当 $\mu, x$ 和 1 中 $x$ 最小，即 $x < 1, x < \mu$ ，则首先满足的是 $F > xmg$ ，故先发生板偏转。

由上列各种情况判断,可得图 7-练 4(c)。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/e8e63c4b4601e194e1c039126baf6ed5469ddf9273a85b6fa95bd96c9bc2c588.jpg)


【练习 7-5】半径为 R 的光滑半球形碗，固定于水平桌面上，一根长为 L 的光滑匀质棒，一端在碗内，一端在碗外，斜靠在碗缘。如图 7-练 5 所示。求平衡时，棒与水平面的夹角 $\theta$ 。

图7-练5

分析与解 显然, 当 L > 4R 时, 棒无法保持平衡; 当 L = 4R, 棒保持平衡时, $\theta = 0$ 。

讨论 L<4R 的 $\theta$ 应满足的关系式。

如图 7-练 5 所示, 设 $\theta$ 为棒与水平方向的夹角, O 为球形碗的球心。棒受三个力作用, 棒端 A 受力方向沿碗底方向 AO, 碗沿 B 处棒受力方向垂直于棒的 BE, 棒重心过 C 点, 平衡时三力交于一点 E。根据图 7-练 5 中几何关系, 有

$$
\overline {{{A C}}} = \overline {{{A B}}} - \overline {{{B C}}} = 2 R \cos \theta - (2 R \sin \theta) \cdot \tan \theta
$$

利用 $\overline{AC} = L / 2$ ，代入化简为

$$
2 \cos^ {2} \theta - \frac {L}{4 R} \cos \theta - 1 = 0
$$

解得

$$
\cos \theta = \frac {1}{4} \left[ \frac {L}{4 R} + \sqrt {\left(\frac {L}{4 R}\right) ^ {2} + 8} \right]
$$

这里已选取了 $\theta$ 在 $0 \to \pi / 2$ 间的合理解。当 $L = 4R$ 时，代入得

$$
\cos \theta = 1
$$

即

$$
\theta = 0
$$

与开始分析时的预期一致。

【练习7-6】课桌的桌面与水平面之间的夹角 $\alpha = 40^{\circ}$ ，在桌面上放一支正六角形铅笔，使铅笔既不向下滚动，又不向下滑动，如图7-练6(a)所示。试求：1）在此情况下，铅笔与桌面间的摩擦系数应有多大？2）铅笔应该与桌面上水平方向成多大角度 $\varphi$ 放置？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/de4ccf3cdc05ef406a585a985143c7029bd5bbe4b1cecd9bdef571d9412b8050.jpg)



图7-练6


分析与解 1）在六角形铅笔不发生滚动条件下，铅笔不产生滑动的临界条件为

$$
m g \sin \alpha - \mu_ {\mathrm{m}} \cdot m g \cos \alpha = 0
$$

其中 $\mu_{m}$ 为铅笔不向下滑动的临界静摩擦系数。解得

$$
\mu_ {\mathrm{m}} = \tan \alpha \approx 0. 8 3 9 1
$$

所以，静摩擦系数 $\mu$ 应满足

$$
\mu \geqslant 0. 8 3 9 1\tag{①}
$$

2）在六角形铅笔不产生滑动的条件下，铅笔不向下滚动，铅笔轴向与桌面上水平方向最小夹角设为 $\varphi_{m}$ ，六角形中心到正六角形任意一顶点的距离设为 l。利用图 7-练 6(b)，写出相对于过 A 点平行于铅笔轴向的轴线的临界转动平衡方程

$$
m g \sin_ {\alpha} \cdot \cos \varphi_ {\mathrm{m}} \cdot l \cos 3 0 ^ {\circ} - m g \cos_ {\alpha} \cdot l \sin 3 0 ^ {\circ} = 0
$$

解得

$$
\cos \varphi_ {\mathrm{m}} = \frac {\tan 3 0 ^ {\circ}}{\tan \alpha} \approx 0. 6 8 8 \quad \text {即} \quad \varphi_ {\mathrm{m}} \approx 4 6 ^ {\circ} 3 0 ^ {\prime}
$$

372 

所以铅笔不滚动条件为

$$
\varphi \geqslant 4 6 ^ {\circ} 3 0 ^ {\prime}\tag{②}
$$

综合上述讨论，铅笔既不向下滑动，又不向下滚动 $\mu$ 和 $\varphi$ 应满足的条件为式①和②。

【练习7-7】如图7-练7(a)所示，三根相同的圆柱体叠放在水平桌面上，圆柱体与桌面间的静摩擦系数为 $\mu_{1}$ ，各圆柱体间的静摩擦系数为 $\mu_{2}$ 。为保持三圆柱体相互接触且处于平衡，试比较 $\mu_{1}, \mu_{2}$ 最小值的大小，并给出 $\mu_{1}, \mu_{2}$ 应满足的条件。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/bc22d8577faf6835083934da1f374de5c4d9bfee2dcc46a67d6e7582d56febd0.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/07bb644060ece85a5308340f64352b6ccca8b91ee93e6c1e65338a5367475677.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3ca66cca1d3452b02cbfd1effc2ad65f341a558efe62b131f499f9467bb22629.jpg)



图7-练7



(c)


分析与解 事实上, 当解出了 $\mu_{1}, \mu_{2}$ 最小值的大小, 自然也就知道了 $\mu_{1}, \mu_{2}$ 的最小值哪个大了。这里还是先讨论 $\mu_{1}, \mu_{2}$ 最小值的大小关系。

所谓 $\mu_{1}$ 、 $\mu_{2}$ 最小值，就是指三圆柱保持图 7-练 7(a) 中叠放位形的临界状态（将分离而未分离状态）下，最小所应有的 $\mu_{1}$ 、 $\mu_{2}$ 的值。

系统处于临界状态时,下面两圆柱 B 和 C 之间无相互挤压。再根据系统的对称性,只对圆柱 A 和 B 作受力分析,如图 7-练 7(b)和(c)所示。并在下面的表达中,设 $\mu_{1}$ 和 $\mu_{2}$ 就是其最小值。

利用图 7-练 7(b) 中对圆柱 B 的受力分析, 写出对 B 点的力矩平衡方程, 立即得到

$$
f _ {1} = f _ {2}\tag{①}
$$

再画出 $f_{1}$ 和 $f_{2}$ 两力交点 $O$ ，写出对 $O$ 点力矩平衡方程

$$
N _ {1} \cdot \overline {{{H O}}} = N _ {2} \cdot \overline {{{E O}}} + G \cdot \overline {{{H O}}}
$$

利用几何关系 $\overline{HO} = \overline{EO}$ ，得

$$
N _ {1} = N _ {2} + G\tag{②}
$$

其中 $G$ 为圆柱体重力。则

$$
N _ {1} > N _ {2}\tag{③}
$$

联立式①、③，得

$$
\frac {f _ {1}}{N _ {1}} <   \frac {f _ {2}}{N _ {2}} \quad \text {即} \quad \mu_ {1} <   \mu_ {2}\tag{④}
$$

此式说明，当系统各接触面均处于临界状态时，最小静摩擦系数间的大小关系。

计算最小静摩擦系数 $\mu_{1}$ 、 $\mu_{2}$ 的大小。

从三个圆柱体整体考察,直接得到

$$
N _ {1} = \frac {3}{2} G\tag{⑤}
$$

代入方程②,得

$$
N _ {2} = \frac {1}{2} G\tag{⑥}
$$

再利用图 7-练 7(c) 中圆柱体 A 的受力分析, 写出竖直方向力的平衡方程

$$
2 N _ {2} \cos 3 0 ^ {\circ} + 2 f _ {1} \sin 3 0 ^ {\circ} = G\tag{⑦}
$$

联立式⑥、⑦，解得

$$
f _ {1} = G \left(1 - \frac {\sqrt {3}}{2}\right)
$$

则 $\mu_{1},\mu_{2}$ 的最小值分别为

$$
\mu_ {1} = \frac {f _ {1}}{N _ {1}} = \frac {2}{3} (1 - \frac {\sqrt {3}}{2}), \quad \mu_ {2} = \frac {f _ {2}}{N _ {2}} = 2 (1 - \frac {\sqrt {3}}{2})
$$

所以，为保持三圆柱在图7-练7(a)中的位形，静摩擦系数 $\mu_{1},\mu_{2}$ 应满足的条件为

$$
\mu_ {1} \geqslant \frac {2}{3} (1 - \frac {\sqrt {3}}{2}) \approx 0. 0 9, \quad \mu_ {2} \geqslant 2 (1 - \frac {\sqrt {3}}{2}) \approx 0. 2 7
$$

【练习 7-8】一桁架由 11 根等长的杆组成, $A, B, \cdots, G$ 是铰链, 如图 7-练 8(a) 所示。 $A$ 点刚性固定, $G$ 点只在竖直方向支撑住。忽略杆的重量, 一重物 $W$ 挂在 $E$ 处, 每根杆受纯拉伸或压缩力作用。求: $A, G$ 点的竖直支承力和每根杆的拉伸或压缩力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/14909f5fac138ea0b0096c65dc2aee0098be1925c3bce35270274e76677ecb85.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/fe9461b0c1577cc3e8906283f68b2dc70c99c446eeb092cbc2a5297a59a2d1d5.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a027151a071ef575d7d97575b2f809a071f26bc14894bdbeadff88194339bc5c.jpg)



(c)



图7-练8


分析与解 首先考察整个结构在外力作用下的平衡。由于不计杆重,外力示于图 7-练 8 (b) 中,得平衡方程

$$
N _ {A x} = 0, \quad N _ {A y} + N _ {G y} - W = 0, \quad W \cdot \overline {{{A E}}} - N _ {G y} \cdot \overline {{{A G}}} = 0
$$

解得

$$
N _ {A x} = 0, \quad N _ {A y} = \frac {1}{3} W, \quad N _ {G y} = \frac {2}{3} W\tag{①}
$$

然后，把内力和外力示于图7-练8(c)中，并分别考察每个连接点的平衡。

A 点受三个力 $(N_{Ay}, T_{1}, C_{2})$ :

$$
\left\{ \begin{array}{l} N _ {A y} - T _ {1} \sin 6 0 ^ {\circ} = 0 \\ C _ {2} - T _ {1} \sin 3 0 ^ {\circ} = 0 \end{array} \right.
$$

解得

$$
T _ {1} = \frac {2 \sqrt {3}}{9} W, \quad C _ {2} = \frac {\sqrt {3}}{9} W\tag{②}
$$

B 点受三个力 $(T_{1}, T_{4}, C_{3})$ :

$$
\left\{ \begin{array}{l} T _ {1} \sin 3 0 ^ {\circ} + C _ {3} \sin 3 0 ^ {\circ} - T _ {4} = 0 \\ T _ {1} \sin 6 0 ^ {\circ} - C _ {3} \sin 6 0 ^ {\circ} = 0 \end{array} \right.
$$

利用式②中 $T_{1}$ ，解得

$$
C _ {3} = \frac {2 \sqrt {3}}{9} W, T _ {4} = \frac {2 \sqrt {3}}{9} W\tag{③}
$$

C 点受四个力 $(C_{2}, C_{3}, T_{5}, C_{6})$ :

$$
\left\{ \begin{array}{l} C _ {6} - T _ {5} \sin 3 0 ^ {\circ} - C _ {3} \sin 3 0 ^ {\circ} - C _ {2} = 0 \\ C _ {3} \sin 6 0 ^ {\circ} - T _ {5} \sin 6 0 ^ {\circ} = 0 \end{array} \right.
$$

利用式②中的 $C_{2}$ 和式③中的 $C_{3}$ ，解得

$$
T _ {5} = \frac {2 \sqrt {3}}{9} W, \quad C _ {6} = \frac {\sqrt {3}}{3} W\tag{④}
$$

$D$ 点受四个力 $(T_{4}, T_{5}, C_{7}, T_{8})$ :

$$
\left\{ \begin{array}{l} T _ {4} + T _ {5} \sin 3 0 ^ {\circ} + C _ {7} \sin 3 0 ^ {\circ} - T _ {8} = 0 \\ T _ {5} \sin 6 0 - C _ {7} \sin 6 0 ^ {\circ} = 0 \end{array} \right.
$$

利用式③中的 $T_{4}$ 和式④中的 $T_{5}$ ，解得

$$
C _ {7} = \frac {2 \sqrt {3}}{9} W, \quad T _ {8} = \frac {4 \sqrt {3}}{9} W\tag{⑤}
$$

E 点受五个力 $(W,C_{6},C_{7},C_{9},C_{10})$ :

$$
\left\{ \begin{array}{l} C _ {1 0} + C _ {9} \sin 3 0 ^ {\circ} - C _ {7} \sin 3 0 ^ {\circ} - C _ {6} = 0 \\ C _ {9} \sin 6 0 ^ {\circ} + C _ {7} \sin 6 0 ^ {\circ} - W = 0 \end{array} \right.
$$

利用式④中的 $C_{6}$ 和式⑤中的 $C_{7}$ ，解得

$$
C _ {9} = \frac {4 \sqrt {3}}{9} W, \quad C _ {1 0} = \frac {2 \sqrt {3}}{9} W\tag{⑥}
$$

F 点受三个力 $(C_{9}, T_{8}, T_{11})$ :

$$
\left\{ \begin{array}{l} T _ {8} - C _ {9} \sin 3 0 ^ {\circ} - T _ {1 1} \sin 3 0 ^ {\circ} = 0 \\ C _ {9} \sin 6 0 ^ {\circ} - T _ {1 1} \sin 6 0 ^ {\circ} = 0 \end{array} \right.
$$

利用式⑤中的 $T_{8}$ 和式⑥中的 $C_{9}$ ，解得

$$
T _ {1 1} = \frac {4 \sqrt {3}}{9} W, \quad T _ {8} = \frac {4 \sqrt {3}}{9} W\tag{⑦}
$$

G 点受三个力 $(N_{Gy}, T_{11}, C_{10})$ 

$$
\left\{ \begin{array}{l} T _ {1 1} \sin 3 0 ^ {\circ} - C _ {1 0} = 0 \\ N _ {G y} - T _ {1 1} \sin 6 0 ^ {\circ} = 0 \end{array} \right.
$$

利用式①中的 $N_{Gy}$ 、式⑥中的 $C_{10}$ 和式⑦中的 $T_{11}$ ，得知此两式为恒等式。这里从式①到式⑦的全部解均为正值，说明图7-练8(c)中所给出各力的方向正确。

【练习7-9】某光滑曲面由曲线 $y = f(x)$ 绕竖直 $y$ 轴旋转一周形成。一个自然半径为 $a$ 、质量为 $m$ 、劲度系数为 $k$ 的匀质弹簧圆环置于该曲面之上，能水平静止于任意高度处，求曲线方程。

分析与解一 如图 7-练 9(a) 为过 y 轴平面与光滑曲面相交所得曲线 $y = f(x)$ ，设圆环水平置于光滑曲面上，与曲线 $y = f(x)$ 交于一点 $P(x, y)$ ，达水平平衡。此时弹簧圆环半径为x。在环上 $P(x, y)$ 处取一段小弧元，长为 $\Delta s$ ，质量为 $\Delta m = m \Delta s / (2\pi x)$ 。 $\Delta m$ 在图示平面内受力有：光滑曲面支承力 $\Delta N$ （方向沿 P 点处曲线法向）、重力 $\Delta m \cdot g$ 、小弧元上两端张力的合力 $\Delta f$ （圆环平面上指向环心）。三力平衡，如图 7-练 9(b) 所示，得

$$
\Delta f = \frac {\Delta m g}{\tan \alpha} = \frac {\Delta m \cdot g}{\tan \left(\varphi - \frac {\pi}{2}\right)} = - \Delta m \cdot g \tan \varphi = - \frac {m g}{2 \pi x} \Delta s \cdot \tan \varphi\tag{①}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/1b9a7c920b4a62908222c0516b5a17987f6a89e825732204b8b7f450b15ad81c.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a9309b280ea1ee98c0d4f74aeddd5b4d938ce773eddb0fa86af9cc9dbaac27eb.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/e8e4f7368500be628c2964a80b26ee5a8c3bab14c4ede7db8339c8bfecb367a8.jpg)



(c)



图7-练9


又，弹簧圆环在 $P(x,y)$ 处达水平平衡时，弹簧伸长量

$$
\Delta l = 2 \pi (x - a)
$$

弹簧圆环中张力

$$
T = k \Delta l = 2 \pi k (x - a)\tag{②}
$$

利用图 7-练 $9(c)$ ，考察弧元 $\Delta s$ 受力平衡，有

$$
2 T \sin \left({\frac {1}{2}} \Delta \theta\right) = \Delta f \quad {\text {即}} \quad \Delta f = T \Delta \theta
$$

利用 $\Delta s = x\Delta \theta$ ，改写为

$$
\Delta f = T \frac {\Delta s}{x} = \frac {1}{x} \cdot 2 \pi k (x - a) \Delta s\tag{③}
$$

联立式①、③，得

$$
- \frac {m g}{2 \pi x} \tan \varphi \triangle s = \frac {2 \pi k}{x} (x - a) \triangle s \quad \text {即} \quad \tan \varphi = - \frac {4 \pi^ {2} k}{m g} (x - a)\tag{4}
$$

利用 $\tan \varphi = \mathrm{dy} / \mathrm{dx}$ ，代入得

$$
\begin{array}{r l} & {\mathrm{d} y = - \frac {4 \pi^ {2} k}{m g} (x - a) \mathrm{d} x} \\ & {\sum \mathrm{d} y = - \frac {4 \pi^ {2} k}{m g} \sum (x - a) \mathrm{d} (x - a)} \\ & {y = - \frac {2 \pi^ {2} k}{m g} (x - a) ^ {2} + A (\text {任意常数})} \end{array}\tag{⑤}
$$

分析与解二 本系统是一个随遇平衡系统,写出在 $P(x,y)$ 处水平弹簧圆环的机械能

$$
E = \frac {1}{2} k (\Delta l) ^ {2} + m g y = \frac {1}{2} k \cdot [ 2 \pi (x - a) ] ^ {2} + m g y
$$

从中解出

$$
y = - \frac {2 \pi^ {2} k}{m g} (x - a) ^ {2} + E ^ {\prime}
$$

这里的 $E' = E/(mg)$ 是不随位形改变的常量，从数学上，与式⑤中的 A 具有相同意义。

【练习7-10】如图7-练10(a)所示，质量均为 $m$ 的 $n(n > 3)$ 个相同匀质圆柱体依次搁置在倾角为 $30^{\circ}$ 的斜面上，并用铅垂设置的铰支板挡住。若已知圆柱半径为 $R$ 、板长为 $l$ ，各圆柱与斜面和挡板之间的摩擦系数 $\mu = 1 / 3$ ，且不计各圆柱之间的摩擦，试求维持系统平衡的最大水平力 $P$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/0d4ab13a06ca17313edde9cbc25df01d533a1a8b155baeac05760f823fc2e690.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/42d72f781c79bbf8ba8ec8a797a92b7dd3ccab30537dae2bfabcdfa4bd9febfa.jpg)



图7-练10



(b)


分析与解 （i）先考察圆柱 $O_{n}$ 的平衡和受力。圆柱 $O_{n}$ 受三个力作用：重力、圆柱 $O_{n-1}$ 对圆柱 $O_{n}$ 的作用力，斜面对圆柱 $O_{n}$ 的作用力，在不考虑两圆柱间摩擦的条件下，圆柱 $O_{n}$ 受到的前两个力均通过柱心 $O_{n}$ 。再根据三力平衡汇交定理，为使圆柱 $O_{n}$ 达静平衡，斜面所施作用力也需通过 $O_{n}$ ，即只有法向弹力而无切向摩擦力。依次判定，由圆柱 $O_{n}$ 起，直到圆柱 $O_{2}$ ，与斜面间均无摩擦力。

(ii) 再研究圆柱 $O_{2}, O_{3}, \cdots, O_{n}$ 共 n - 1 个柱体的整体平衡，由 $\sum F_{x} = 0$ ，得

$$
N _ {2} = (n - 1) m g \sin 3 0 ^ {\circ} = \frac {n - 1}{2} m g\tag{①}
$$

其中 $N_{2}$ 是圆柱 $O_{1}$ 与 $O_{2}$ 间的法向作用力。

（iii）再研究圆柱体 $O_{1}$ 的受力平衡，如图7-练10(b)所示。由相对 $O_{1}$ 点力矩平衡，即 $\sum M_{O_1} = 0$ ，得

$$
\boldsymbol {F} _ {1} = \boldsymbol {F} _ {1} ^ {\prime}\tag{②}
$$

设 $\overline{AO} = \overline{BO} = a = \sqrt{3} R$ ，由相对 $O$ 点力矩平衡，即 $\sum M_O = 0$ ，得

$$
N _ {1} a + m g R = N _ {1} ^ {\prime} a + N _ {2} R\tag{③}
$$

由式①知，当 $N > 3$ 时， $N_{2} > mg$ ，再代入式③，得

$$
N _ {1} ^ {\prime} <   N _ {1}\tag{④}
$$

联立式②、④，可知 $A$ 处作用力的摩擦角大于 $B$ 处的摩擦角，即如果圆柱 $O_{1}$ 达临界平衡， $A$ 点接触处将先达临界。此时对应的 $P$ 为所求最大水平力。在此临界情形下，有

$$
F _ {1} ^ {\prime} = \mu N _ {1} ^ {\prime}\tag{⑤}
$$

写出相对 $B$ 点的力矩平衡方程，即 $\sum M_B = 0$ ，有

$$
N _ {1} ^ {\prime} R \cos 3 0 ^ {\circ} = F _ {1} ^ {\prime} R (1 + \sin 3 0 ^ {\circ}) + m g R + N _ {2} R \sin 3 0 ^ {\circ}\tag{⑥}
$$

将式①代入式⑥, 得

$$
N _ {1} ^ {\prime} = \frac {(n + 3) (\sqrt {3} + 1)}{4} m g, \quad F _ {1} ^ {\prime} = \mu N _ {1} ^ {\prime} = \frac {(n + 3) (\sqrt {3} + 1)}{1 2} m g
$$

利用图7-练10(a)，写出沿 $x^{\prime}$ 轴的受力平衡方程，即 $\sum F_{x'} = 0$ ，得

$$
N _ {1} = N _ {2} \cos 3 0 ^ {\circ} + F _ {1} ^ {\prime} \cos 3 0 ^ {\circ} + N ^ {\prime} \sin 3 0 ^ {\circ} = \frac {(5 \sqrt {3} + 3) n + 3 \sqrt {3} + 9}{1 2} m g
$$

（Ⅳ）最后研究铰支板的平衡。写出铰支板相对 O 点力矩平衡方程，即 $\sum M_{O} = 0$ ，得

$$
P l = N _ {1} \cdot \sqrt {3} R
$$

所以,最后得到维持系统平衡的最大水平力

$$
P _ {\max} = \frac {R}{4 l} [ (5 + \sqrt {3}) n + 3 (1 + \sqrt {3}) ] m g
$$

【练习 7-11】如图 7-练 11(a)，有一固定的、半径为 a、内壁光滑的半球形碗（碗口处于水平位置），O 为球心。碗内搁置一质量为 m、边长为 a 的等边三角形均匀薄板 ABC，板的顶点 A 位于碗内最低点，碗的最低点处对顶点 A 有某种约束，使板上 A 点不能滑动，只能转动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/ccf4915fd1e0582cda2008d6d10b5f4d2a3a3d3c66ca44507e6034ab0318bdd9.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/a7f0b0d0cde9f136261ffc96e4988f0f05ed4cf1c5c821173b34eeba16f60874.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/bdf190e342da3a88cd22635c656bcc39a84d5278a1a936f009405e2fa8b8c83b.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/930ef35ebe8b65a1340fa76a9bf355a048b0b921fec13f807ac3a33d63fa7733.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/43ea1e803551e96ac5591774c96774f599174146fcfc26fbebf9c2cf6722bd2d.jpg)



(e).



图7-练11


1) 当三角形薄板达到平衡时, 求出碗对顶点 A、B、C 的作用力的大小各为多少?

2）当板处于上述平衡状态时，若解除对 A 点的约束，让它能在碗的内表面上从静止开始自由滑动。求此后三角形薄板可能具有的最大动能。

分析与解 1) 从图 7-练 11(a) 中可看出 $\triangle ABC$ 板受力情况: $B$ 点处受到沿 $BO$ 方向的力 $F_{B}$ ; $C$ 点处受到沿 $CO$ 方向的力 $F_{C}$ ; $A$ 点处受通过 $A$ 点的力 $F_{A}$ , 方向不明; 板心受到的重力 $mg$ , 竖直向下。共四个力。

可以发现 $F_{B}$ 、 $F_{C}$ 在同一平面内，如果把这两力合成一个合力，那么薄板受三力，讨论其平衡问题较方便。

为了便于处理,先画出 OABC 四点组成的立体图形,如图 7-练 11(b)。图中 $O'$ 点为正三角形 A、B、C 的中心,当 ABC 三点在球面上时, $OO'$ 必垂直三角形 ABC; 图 7-练 11(b) 中 $\Delta OBC$ 也是一个边长为 a 的正三角形,为了求 $F_{B}$ 和 $F_{C}$ 的合力,画出图 7-练 11(c),有

$$
\pmb {F} _ {B} + \pmb {F} _ {C} = \pmb {N}. (\pmb {N} \text {沿} D O \text {方向})
$$

根据三角板的对称性,有

$$
\boldsymbol {F} _ {B} = \boldsymbol {F} _ {C}, \quad N = 2 F _ {B} \cos 3 0 ^ {\circ}\tag{①}
$$

当求得 N，便可得 $F_{B}$ 、 $F_{C}$ ；图 7-练 11(b) 中 $\Delta ODA$ 在竖直平面内，重力作用点在 $O'$ ，重力 mg 和 N 同在此竖直平面内，根据三力平衡汇交定理，过 A 点的作用力也应在此平面内，且交于一点，这种情况画在图 7-练 11(d) 中，三力交于 E 点。

为了便于求得 $F_{A}$ 和 $N$ ，先求出图7-练11(d)中 $\varphi$ 角。 $\Delta DOA$ 是一个等腰三角形， $DO$ 和 $DA$ 分别是边长为 $a$ 的正三角形OBC和正三角形ABC中边长上的高，其长为

$$
\overline {{{D O}}} = \overline {{{D A}}} = \frac {\sqrt {3}}{2} a
$$

又 $O'$ 点是边长为 $a$ 的正三角形的重心，所以

$$
\overline {{{O ^ {\prime} A}}} = \frac {2}{3} \overline {{{D A}}} = \frac {\sqrt {3}}{3} a
$$

所以

$$
\sin \varphi = \frac {\sqrt {3}}{3} \quad \text {则} \quad \cos \varphi = \frac {\sqrt {6}}{3}\tag{②}
$$

综上分析, 正三角形薄板上受到三个力 $N$ 、 $mg$ 、 $F_A$ , 达平衡时构成力三角形, 示于图 7-练 11 (e) 中, 图中 $F_A \perp N$ , $N$ 与 $mg$ 交角为 $\pi/2 - \varphi$ , 得

$$
F _ {A} = m g \sin \left(\frac {\pi}{2} - \varphi\right) = m g \cos \varphi = \frac {\sqrt {6}}{3} m g\tag{③}
$$

$$
N = m g \cos \left(\frac {\pi}{2} - \varphi\right) = m g \sin \varphi = \frac {\sqrt {3}}{3} m g\tag{④}
$$

再由式①, 得

$$
F _ {B} = F _ {C} = \frac {N}{2 \cos 3 0 ^ {\circ}} = \frac {1}{\sqrt {3}} \cdot \frac {\sqrt {3}}{3} m g = \frac {1}{3} m g\tag{⑤}
$$

以上式③和⑤便是所求之值。

2) 在解除 $A$ 点的约束以后, 正三角形薄板可以自由滑动, 当三角形 $ABC$ 重心 $O'$ 在球心正下方时, 位置最低。因此, 三角形薄板 $ABC$ 重心下降的最大高度为

$$
\Delta h = \overline {{{O O ^ {\prime}}}} (1 - \cos \varphi)\tag{⑥}
$$

所以，此后三角形薄板可能具有的最大动能为

$$
\begin{array}{r l} \left(E _ {\mathrm{k}}\right) _ {\max} & = m g \cdot \overline {{{O O ^ {\prime}}}} (1 - \cos \varphi) = m g \cdot a \cos \varphi (1 - \cos \varphi) \\ & = m g \cdot a \cdot \frac {\sqrt {6}}{3} \left(1 - \frac {\sqrt {6}}{3}\right) = m g a \left(\frac {\sqrt {6}}{3} - \frac {2}{3}\right) \end{array}\tag{⑦}
$$

## 7.2.4 摩擦角及其应用

第 3 章中我们对摩擦力进行了讨论,这一小节将对于摩擦以及在实际问题中的应用作进

一步讨论。

从第3章中知道，两固体接触面在有相对滑动或相对滑动趋势时会产生阻碍相对滑动或相对滑动趋势的力，前者称为滑动摩擦力 $f_{\mathrm{k}}$ ，后者称为静摩擦力 $f_{\mathrm{s}}$ 。并有经验公式(3.4)和(3.5)，即

$$
f _ {\mathrm{k}} = \mu_ {\mathrm{k}} N, \quad f _ {\mathrm{s}} \leqslant \mu_ {\mathrm{s}} N\tag{7.11}
$$

其中 N 为两接触面间的法向力(称正压力)， $\mu_{k}$ 和 $\mu_{s}$ 分别称为滑动摩擦系数和静摩擦系数。在许多场合，粗糙地取为

$$
\mu_ {\mathrm{k}} = \mu_ {\mathrm{s}} = \mu
$$

应该给予关注的是,一般情况下,静摩擦力是一个通过两物接触面相互作用的未知的切向力,它的大小取决于周围环境施加的作用力以及物体所处的状态。只有在临界状态,即物体在接触面处将产生相对滑动又未产生相对滑动的临界状态时,静摩擦力等于最大静摩擦力,即

$$
(f _ {\mathrm{s}}) _ {\max} = \mu_ {\mathrm{s}} N\tag{7.12}
$$

为处理问题方便,在此引进摩擦角的概念。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f607a67167ffdbdeb29d2d3a6ed29930f2c7a5f439c2ec055d27248d87c5446f.jpg)


描述一物通过接触面受到另一物的作用力(即,接触面处受到的合力),与描述一般的作用力一样,需确定其大小和方向。通常,把这个作用力分解成接触面的法向分力(正压力或支承力)和切向分力(摩擦力),需确定的是这两个分力的大小。


图7-5


设正压力为 N、摩擦力为 f、合力为 F，它们的矢量关系如图 7-5 所示。由式(7.11)，有关系

$$
\tan \varphi = \frac {f}{N} = \mu
$$

即，由于正压力和摩擦力的特定关系，有可能把摩擦系数 $\mu$ 用某个角度 $\varphi$ 的正切来描述，这个角 $\varphi$ 称为摩擦角，它是合力 $F$ 与法向的交角，表示合力的方向。对于滑动摩擦和静摩擦分别有关系

$$
\tan \varphi_ {\mathrm{k}} = \frac {f _ {\mathrm{k}}}{N} = \mu_ {\mathrm{k}}\tag{7.13}
$$

$$
\tan \varphi_ {\mathrm{s}} = \frac {f _ {\mathrm{s}}}{N}\tag{7.14}
$$

当静摩擦力达最大静摩擦力 $(f_{s})_{\max}$ 时,有关系

$$
\tan \varphi_ {\mathrm{sm}} = \frac {(f _ {\mathrm{s}}) _ {\max}}{N} = \mu_ {\mathrm{s}} \geqslant \tan \varphi_ {\mathrm{s}}\tag{7.15}
$$

以上三式中， $\varphi_{k}$ 称为滑动摩擦角， $\varphi_{s}$ 和 $\varphi_{sm}$ 分别称静摩擦角和最大静摩擦角。

因摩擦角表示合力 F 的方向, 可以断定:

（1）在滑动摩擦条件下，滑动摩擦系数为定值，则摩擦角也为定值。即在保持相对滑动条件下，改变外界条件，只改变接触面处所受合力的大小，不会改变合力的方向。

(2) 在静摩擦条件下, 静摩擦系数为定值, 仍无法唯一确定其静摩擦角 $\varphi_{\mathrm{s}}$ , 但是, 只要接触面不发生滑动, 静摩擦角将不会大于最大静摩擦角, 即

$$
\varphi_ {\mathrm{s}} \leqslant \varphi_ {\mathrm{sm}}\tag{7.16}
$$

例如，一物置于倾角为 $\alpha$ 的粗糙斜面上，最大静摩擦角为 $\varphi_0$ ，即静摩擦系数 $\mu_{\mathrm{s}}$ 满足 $\mu_{\mathrm{s}} =$ $\tan\varphi_{0}$ 。如果 $\varphi_{0}>\alpha$ ，则不管此物重量大小，或在此物上加多大的竖直向下外力，均不会沿斜面自行滑下，其原因是 $mg\sin\alpha$ 小于最大静摩擦力 $\mu_{s}mg\cos\alpha$ 。这一现象称为自锁，如图 7-6 所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/983d04719af7a23de9df679d2ae3a1bff73c1a808fffdacb10176f26f18a8a00.jpg)



图7-6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6807e39b3f9f33ae5ad766df518be6d8d0d0e5320c360676cfa23a5b5b346e6c.jpg)



图7-7


这个原理对破冰船船体截面形状的设计有指导意义。如图 7-7 所示，破冰船在寒冷海域航行，船体截面形状中的 $\alpha$ 角要求足够大，希望海中冰块压向船体时不要发生自锁，而是沿船壳向下滑去，顶多将船身稍稍抬起，却大大减轻了挤压对船体的伤害。

【练习 7-12】一均匀直棒倾斜地放在半空心球形碗内(在过球心的竖直平面内)，若球心到直棒两端所张的圆心角为 $2\alpha$ ，如图 7-练 12(a) 所示，直棒与球碗内表面的静摩擦系数为 $\mu_{s} = \tan\beta$ ，试证明直棒与水平面间的最大倾角

$$
\theta = \arctan \left[ \frac {\tan (\alpha + \beta) - \tan (\alpha - \beta)}{2} \right]
$$

分析与解 这是第2届全国力学竞赛的一道决赛题。这里利用最大静摩擦角求解。

题文要证明的最大倾角 $\theta$ ，是直棒在球形碗内保持平衡的临界状态下的倾角。容易看出，直棒两端 A 和 B 与碗底接触处必同时达到临界状态，这是因为一旦发生滑动，两接触处必同时滑动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/5f8e91f19fd31d6a1ed13de9abb15e071e3cdaad33583c22cfc73e8b668655fa.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/bedbd6d6d6bf0e99af014025e997452aa64107592adb0206188caf81be1be1dd.jpg)



(b)



图7-练12


设棒两端点所受碗底支承力和静摩擦力均用其合力表示，A、B 端分别受力为 $F_{A}$ 和 $F_{B}$ ，另外还受重力作用。根据三力平衡条件，三力交于一点 $O^{\prime}$ ，如图 7-练 12(b) 所示。在临界状态 $F_{A}$ 、 $F_{B}$ 与 A、B 处碗底法向交角均为 $\beta$ 。利用图中几何关系，得最大倾角 $\theta$ 的正切，即

$$
\begin{array}{l} \tan \theta = \frac {\overline {{C D}}}{\overline {{O ^ {\prime} D}}} = \frac {\frac {1}{2} (\overline {{A D}} - \overline {{D B}})}{\overline {{O ^ {\prime} D}}} = \frac {1}{2} \left(\frac {\overline {{A D}}}{\overline {{O ^ {\prime} D}}} - \frac {\overline {{D B}}}{\overline {{O ^ {\prime} D}}}\right) = \frac {1}{2} [ \tan (\alpha + \beta) - \tan (\alpha - \beta) ] \\ \theta = \arctan \left[ \frac {\tan (\alpha + \beta) - \tan (\alpha - \beta)}{2} \right] \end{array}
$$

得证。

【练习 7-13】倾角为 $\theta$ 的楔置于水平地面上，楔的斜面上放一物块 A，物块与斜面之间的静摩擦系数和滑动摩擦系数均为 $\mu$ 。开始时，楔静止，物块 A 静止在斜面上，且离地面高度为 h。现让楔以恒加速度 a 沿水平面向右运动，如图 7-练 13(a) 所示。

1) 求加速度 a 在什么范围内, 才能使 A 沿斜面滑下?

2) 设加速度 $a$ 在上面求得的范围内, 求物块 $A$ 从楔开始运动起经多长时间落到水平地面上?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/74d1bc429da67d6dadbc3f4cb98f35fa7624703e449f79a5781a0e52e41195d0.jpg)



(a) 地面参照系


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f037011cf248c75895814d972a310ac3d59893a8ed3ac51f3279bd2959354025.jpg)



(b) 地面参照系


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/3563a9059e575a8364d2c33259e0bd92224cd6179bd4eafc5e9daf90449af78f.jpg)



(c) 楔参照系


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/07745c930bb365d86572e438e44b1fb3e23f3dad8734b466814276eb85274959.jpg)



图7-练13



(d) 楔参照系


分析与解 1) 由题文知, 物块 A 开始静止在楔斜面上, 表明

$$
\mu > \tan \theta \quad \text {或} \quad \varphi_ {\mathrm{sm}} > \theta
$$

当楔向右加速运动时,为使物块 A 在斜面上滑动,应要求:(i) 物块在斜面上向下滑动;(ii) 物块不能脱离斜面。

第(i)个要求,可以利用楔加速运动下物块将滑未滑的临界状态确定加速度a的一个临界值 $a_{0}$ 。利用最大静摩擦角,物块A的受力图示于图7-练13(b)。得水平方向动力学方程

$$
m a _ {0} = m g \tan (\varphi_ {\mathrm{sm}} - \theta)
$$

此临界加速度为

$$
a _ {0} = g \tan (\varphi_ {\mathrm{sm}} - \theta) = g \frac {\tan \varphi_ {\mathrm{sm}} - \tan \theta}{1 + \tan \varphi_ {\mathrm{sm}} \tan \theta} = g \frac {\mu - \tan \theta}{1 + \mu \tan \theta}
$$

为使物块 A 下滑, 楔的加速度 a 应满足

$$
a > g \frac {\mu - \tan \theta}{1 + \mu \tan \theta}\tag{①}
$$

第(Ⅱ)个要求说明 a 不能过大,应保证楔斜面对物块的支承力 N 满足

$$
N \geqslant 0
$$

利用楔加速运动下物块将脱离斜面未脱离斜面的临界状态确定加速度 $a$ 的另一个临界值 $a_1$ 。在此状态下，作用在物块上的 $N = 0$ ，摩擦力 $f = 0$ ，但仍在斜面上。利用楔参照系，物块 $A$ 上只受重力 $mg$ 和惯性力 $ma_1$ 的作用，如图7-练13(c)所示。利用其合力在斜面法向分力为零，得方程

$$
m a _ {1} \sin \theta = m g \cos \theta
$$

解得

$$
a _ {1} = g \cot \theta
$$

再由物块不离开斜面的条件 $N \geqslant 0$ ，所以楔的加速度应满足

$$
a \leqslant g \cot \theta\tag{②}
$$

联立式①、②，斜面加速度必须满足

$$
g \frac {\mu - \tan \theta}{1 + \mu \tan \theta} <   a \leqslant g \cot \theta
$$

2) 在物块 $A$ 未脱离斜面, 又在斜面上滑动的条件下, 取楔参照系, 如图7-练13(d), 写出物块 $A$ 的方程

$$
m g \cos \theta = m a \sin \theta + N, \quad m g \sin \theta + m a \cos \theta - \mu N = m a ^ {\prime}
$$

联立消去 $N$ ，求出物块 $A$ 相对楔斜面的相对加速度

$$
a ^ {\prime} = g \sin \theta + a \cos \theta - \mu (g \cos \theta - a \sin \theta)
$$

物块下滑到水平面的时间为

$$
t = \sqrt {\frac {2 h}{\frac {\sin \theta}{a ^ {\prime}}}} = \sqrt {\frac {2 h}{\sin \theta [ a (\cos \theta + \mu \sin \theta) + g (\sin \theta - \mu \cos \theta) ]}}
$$

【练习7-14】在水平杆 $MN$ 上套上两小环 $A$ 和 $B$ , 一长为 $l$ 的不可伸长的细线两端分别系在环 $A, B$ 上, 并在细线中点挂一质量为 $M$ 的物块 $C$ , 如图7-练14(a)所示。设 $A, B$ 环与杆间的静摩擦系数为 $\mu$ 。

若两小环质量忽略不计,利用摩擦角,立即得到 A、B 间的最大距离

$$
x = l \sin \varphi = l \tan \varphi \cdot \cos \varphi = \frac {l \tan \varphi}{\sqrt {1 + \tan^ {2} \varphi}} = \frac {l \mu}{\sqrt {1 + \mu^ {2}}}
$$

本题设两小环的质量均为 $m(m \neq 0)$ ，求系统达静平衡时小环 A、B 间的最大距离 x。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/6ef19d50600375f7576d6746dda6c87390d3cdfa78ad54c2862936291423dc5d.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/8d840d044b613320a5f9538efe8a8057ad35fdb087224f4edcb52ae3e7b162db.jpg)



(b)



图7-练14


分析与解一 利用受力平衡求解。

设绳中张力为 T，绳与杆法向交角为 $\varphi$ 。由物块 C 的平衡条件得

$$
2 T \cos \varphi = M g\tag{①}
$$

设杆作用在环上的支承力为 N，静摩擦力为 f，写出环 A 的平衡方程

$$
N = m g + T \cos \varphi\tag{②}
$$

$$
f = T \sin \varphi\tag{③}
$$

当 A、B 相距最远时达静平衡，f 为最大静摩擦力，即

$$
f = \mu N\tag{④}
$$

联立方程②、③、④，消去 $N$ 和 $f$ ，整理得

$$
T (\sin \varphi - \mu \cos \varphi) = \mu m g\tag{⑤}
$$

联立方程①、⑤，消去 $T$ ，整理得

$$
\tan \varphi = \mu \left(1 + \frac {2 m}{M}\right)\tag{⑥}
$$

利用

$$
\sin \varphi = \tan \varphi \cdot \cos \varphi = \frac {\tan \varphi}{\sqrt {1 + \tan^ {2} \varphi}} = \frac {\mu (1 + \frac {2 m}{M})}{\sqrt {1 + \mu^ {2} (1 + \frac {2 m}{M}) ^ {2}}}
$$

得平衡时环 $A, B$ 间的最大距离

$$
\dot {x} = l \sin \varphi = \frac {\mu l (1 + \frac {2 m}{M})}{\sqrt {1 + \mu^ {2} (1 + \frac {2 m}{M}) ^ {2}}}\tag{⑦}
$$

分析与解二 上述结论说明,在小环具有质量时,绳与杆的法向交角并非最大静摩擦角 $\varphi_{sm}$ 。这是因为杆作用在小环 A 上的法向支承力和最大静摩擦力的合力等于作用在小环 A 上的绳中张力与小环重力的合力。显然,合力方向不沿绳的方向。因此,若要利用绳中张力和环 A 的重力合力确定的最大静摩擦角 $\varphi_{sm}$ , 必须找出 $\varphi_{sm}$ 与 $\varphi$ 的关系, 而后才能得到系统达静平衡时的最大 A、B 间的距离。

利用 C 的平衡, 得到绳中张力 T 满足的方程①, 即

$$
2 T \cos \varphi = M g
$$

再利用图 7-练 14(b) 中的几何关系, 写出正弦定理, 有

$$
\frac {m g}{\sin (\varphi - \varphi_ {\mathrm{sm}})} = \frac {T}{\sin \varphi_ {\mathrm{sm}}}
$$

解得

$$
T = m g \frac {\sin \varphi_ {\mathrm{sm}}}{\sin (\varphi - \varphi_ {\mathrm{sm}})} = \frac {m g}{\cos \varphi} \frac {\mu}{\tan \varphi - \mu}\tag{⑧}
$$

其中已利用 $\mu = \tan \varphi_{\mathrm{sm}}$ 。联立方程①、⑧，消去 $T$ ，得

$$
\tan \varphi = \mu \left(1 + \frac {2 m}{M}\right)
$$

由此，同理得到静平衡时环 A、B 间的最大距离 x 的表达式⑦。

【练习 7-15】质量为 m 的物体静止于倾角为 $\theta$ 的固定斜面上，物体与斜面之间的滑动摩擦系数为 $\mu_{k}$ 。试问在下列两种情况下，要使物体匀速滑动，至少要加多大的外力以及这个外力的方向：1）向下滑动；2）向上滑动。

分析与解 我们采用滑动摩擦角进行求解。

1）讨论物体向下滑动应区分两种情况：（i） $\mu_{k} > \tan \theta$ ；（ii） $\mu_{k} < \tan \theta$ 。因为它代表所施外力的两种不同方向。分别画出物体受力图如图7-练15(a)、(b)所示。

(i) $\mu_{k} > \tan\theta$ , 如图 7-练 15(a) 所示当物体匀速下滑时, 受摩擦力和斜面支承力的合力为 $F$ ，与法向夹角为滑动摩擦角 $\varphi_{\mathrm{k}}$ ，因向下滑动，摩擦力和支承力的合力 $F$ 指向图中法向的右侧，方向是确定的。又由于 $\varphi_{\mathrm{k}} > \theta$ ，所以 $F$ 又在竖直方向的右侧。因物体向下匀速滑动，要求物体受力 $F$ 和外力 $T$ 的合力（矢量和）的大小等于 $mg$ ，方向与重力方向相反。从图7-练15(a)可以看出，满足上述要求的 $T$ 并非唯一，随 $T$ 的方向不同， $T$ 的大小也随之改变（为与 $F$ 的合力能平衡重力），当外力 $T$ 垂直于 $F$ 时， $T$ 值取最小，即

$$
T _ {\min} = m g \sin \left(\varphi_ {k} - \theta\right) = m g \left(\sin \varphi_ {k} \cos \theta - \sin \theta \cos \varphi_ {k}\right) = m g \frac {\mu_ {k} \cos \theta - \sin \theta}{\sqrt {1 + \mu_ {k} ^ {2}}}\tag{①}
$$

由图中得 T 与斜面的夹角为 $\varphi_{k}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/90cc597a6089e8a9a49dea41351283dd5f1378de33f6fa9a8ff2f2f3bf733c10.jpg)



(a) $\mu_{\mathrm{k}} > \tan \theta$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/52efcb95b52c470b2e0892b47a6a64c31ccecc43836a5cd4cb47234e19bdbae3.jpg)



(b) $\mu_{\lambda} < \tan \theta$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/e8e047501aaf5413fe5b39e4ee31d7a7eb1d35e911cb188a06f7fc49a26a841e.jpg)



(c)



图7-练15


（ii） $\mu_{\mathrm{k}} < \tan \theta$ ，如图7-练15(b)所示。同理分析， $\varphi_{\mathrm{k}} < \theta$ ，当外力 $T$ 垂直于 $F$ 时， $T$ 值最小，即

$$
T _ {\min} = m g \sin (\theta - \varphi_ {k}) = m g \frac {\sin \theta - \mu_ {k} \cos \theta}{\sqrt {1 + \mu_ {k} ^ {2}}}\tag{②}
$$

由图中得 T 与斜面的夹角为 $\varphi_{k}$ 。

以上两种情况可以统一由式①表示，当 $\mu_{k} > \tan\theta$ 时为正值，反之为负值。作用线均与斜面交 $\varphi_{k}$ 角，方向相反。

当 $\mu_{k}=\tan\theta$ 时，T=0，未加外力（加一无限小外力）就可以保持原来的运动状态，即保持原来匀速运动状态（向上、向下均可）。

2）物体向上滑动时的受力图，如图7-练15(c)所示。

物体所受滑动摩擦力与斜面支承力的合力为 F，由于物体向上匀速滑动，F 与斜面法向夹角等于静摩擦角 $\varphi_{k}$ ，F 的方向一定，而且要求物体受力 F 和所加外力 T 的合力（矢量和）的大小等于 mg，方向与重力方向相反。由图 7-练 15(c) 看出，满足要求的外力 T 并非唯一，随 T 的方向不同，T 的大小也随之改变。当外力 T 垂直于 F 时，T 值取最小，即

$$
T _ {\min} = m g \sin (\varphi_ {k} + \theta) = m g \frac {\mu_ {k} \cos \theta + \sin \theta}{\sqrt {1 + \mu_ {k} ^ {2}}}\tag{③}
$$

其方向与斜面交 $\varphi_{k}$ 角，如图 7-练 15(c) 所示。

注意 方程③适用于 $\varphi_{\mathrm{k}} + \theta < \pi /2$ 的情况，即 $\mu_{\mathrm{k}} < \cot \theta$ 。当 $\varphi_{\mathrm{k}} + \theta \geqslant \pi /2$ ，即 $\mu_{\mathrm{k}}\geqslant \cot \theta$ 时， $F$ 的方向指向水平或偏下。为保持物体在斜面上滑动， $T$ 无极小值。其物理意义是：在极限情况，当 $T = mg$ 竖直向上作用时，物体可以保持与斜面接触，但无法向力(摩擦力也就不存在)作用。当 $T$ 无限小偏离竖直方向(偏向右侧)，且 $T$ 大于 $mg$ 无限小量时，可以完成物体匀速向上滑动。在这个意义下，我们说，当 $\varphi_{\mathrm{k}} + \theta \geqslant \pi /2$ ，即 $\mu_{\mathrm{k}}\geqslant \cot \theta$ 时， $T$ 的最小值为

$$
T _ {\min} = m g
$$

方向竖直向上。

【练习7-16】长为 $l$ 的匀质重杆 $AB$ 的 $A$ 端能在一光滑的铅垂线上运动， $B$ 端能沿一条粗糙的水平直线运动，两条直线间的最短距离为 $a, a < l, B$ 端与水平直线间的静摩擦系数为 $\mu$ ，若 $l > a\sqrt{1 + \mu^2}, A$ 端高于 $B$ 端，证明杆在位置

$$
\arcsin \frac {a}{l} \leqslant \theta \leqslant \arccos \sqrt {\frac {l ^ {2} - a ^ {2} (1 + \mu^ {2})}{l ^ {2} (1 + 4 \mu^ {2})}}
$$

平衡。其中 $\theta$ 是 AB 杆与竖直向下直线间的夹角。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/41615094f1146dd8136a7d8dd4848cff07b22408fde76717b3c00cae81a88650.jpg)


分析与解 如图 7-练 16 所示, 取 Oxyz 坐标系, 光滑的铅垂轴为 z 轴, 粗糙的水平直线为位于 xy 平面上的 x = a 直线。设图中所示的杆的位置是能达到平衡的一个极限位置, 对应的 $\theta$ 角为最大值。易知, 当 B 在 x 轴上时, 对应的是最小的可使系统达到平衡的 $\theta$ 角, 它满足


图7-练16


$$
\sin \theta = \frac {a}{l} \text {即} \theta = \arcsin \frac {a}{l}
$$

这就是所证不等式的左式,我们的任务是要证明不等式的右式。

设杆的质量为 m 。图中画出了杆的受力情况。杆的平衡满足合力平衡方程和合力矩平衡方程，即有

$$
\sum F _ {x} = 0 \quad (\text {即} R _ {2} = N _ {2})\tag{①}
$$

$$
\sum F _ {y} = 0 \quad (\text {即} R _ {1} = f)\tag{②}
$$

$$
\sum f _ {z} = 0 \quad (\text {即} N _ {1} = m g)\tag{③}
$$

还有合力矩方程。容易判定，如果力矩方程中不含 $R_{1}, R_{2}$ ，那么方程①、②是多余的无用方程，因为我们的任务并不需要求解 $R_{1}, R_{2}$ 。

为了写不含 $R_{1}$ 、 $R_{2}$ 的力矩平衡方程，可以选相对 A 点的力矩平衡方程。此力矩平衡方程可以这样写：

$$
\sum M _ {A} = 0
$$

即

$$
\overrightarrow {A B} \times (- N _ {2} \boldsymbol {i} - f \boldsymbol {j} + N _ {1} \boldsymbol {k}) + \overrightarrow {A C} \times (- m g \boldsymbol {k}) = 0
$$

其中 $\overrightarrow{AC}=\overrightarrow{AB}/2$ ，将式③代入，改写为

$$
\overrightarrow {A B} \times (- N _ {2} i - f j + m g k - \frac {1}{2} m g k) = 0
$$

即

$$
\overrightarrow {A B} \times (- N _ {2} i - f j + \frac {1}{2} m g k) = 0\tag{④}
$$

其中

$$
\overrightarrow {A B} = \overrightarrow {A O} + \overrightarrow {O D} + \overrightarrow {D B} = - l \cos \theta k + a i + \sqrt {l ^ {2} \sin^ {2} \theta - a ^ {2}} j\tag{⑤}
$$

代入式④,得分量式前系数为零的三个分量方程

$$
\sqrt {l ^ {2} \sin^ {2} \theta - a ^ {2}} \cdot \frac {1}{2} m g - (- l \cos \theta) (- f) = \frac {1}{2} m g \sqrt {l ^ {2} \sin^ {2} \theta - a ^ {2}} - f l \cos \theta = 0\tag{⑥}
$$

$$
(- l \cos \theta) (- N _ {2}) - a \cdot \frac {1}{2} m g = N _ {2} l \cos \theta - \frac {1}{2} m g a = 0\tag{⑦}
$$

$$
a (- f) - \sqrt {l ^ {2} \sin^ {2} \theta - a ^ {2}} (- N _ {2}) = N _ {2} \sqrt {l ^ {2} \sin^ {2} \theta - a ^ {2}} - a f = 0\tag{⑧}
$$

本题第一步要求的是 $N_{1}, N_{2}, f$ ，并通过临界状态下的关系式

$$
\mu \sqrt {N _ {1} ^ {2} + N _ {2} ^ {2}} = f\tag{⑨}
$$

求出这个临界 $\theta$ 值。现在方程⑥、⑦、⑧中只有两个未知量 $N_{2}, f$ ，所以三个方程中只有两个是独立的。从方程⑥、⑦中分别解出

$$
f = \frac {m g}{2 l \cos \theta} \sqrt {l ^ {2} \sin^ {2} \theta - a ^ {2}}, N _ {2} = \frac {m g a}{2 l \cos \theta}
$$

再由方程①,得

$$
N _ {1} = m g
$$

代入方程⑨, 得

$$
(m g) ^ {2} + \left(\frac {m g a}{2 l \cos \theta}\right) ^ {2} = \frac {1}{\mu^ {2}} \left(\frac {m g}{2 l \cos \theta}\right) ^ {2} (l ^ {2} \sin^ {2} \theta - a ^ {2})
$$

$$
4 l ^ {2} \cos^ {2} \theta + a ^ {2} = \frac {1}{\mu^ {2}} (l ^ {2} \sin^ {2} \theta - a ^ {2}) = \frac {1}{\mu^ {2}} [ l ^ {2} (1 - \cos^ {2} \theta) - a ^ {2} ]
$$

整理得

$$
\cos^ {2} \theta = \frac {l ^ {2} - a ^ {2} (1 + \mu^ {2})}{(1 + 4 \mu^ {2}) l ^ {2}}
$$

即得本系统平衡时最大 $\theta$ 角为

$$
\theta = \arccos \sqrt {\frac {l ^ {2} - a ^ {2} (1 + \mu^ {2})}{l ^ {2} (1 + 4 \mu^ {2})}}
$$

由此得到题中欲证的右式。最后得

$$
\arcsin \frac {a}{l} \leqslant \theta \leqslant \arccos \sqrt {\frac {l ^ {2} - a ^ {2} (1 + \mu^ {2})}{l ^ {2} (1 + 4 \mu^ {2})}}
$$

## 7.3 平衡的稳定性

物体的平衡可以分为稳定平衡、不稳定平衡和随遇平衡。

## 7.3.1 平动平衡的稳定性

处在平衡状态的质点,当受到扰动时,会稍稍偏离平衡位置。这时产生的合外力有几种可能:一种可能是这个合力为回复力,即此合力有把质点拉回到原平衡位置的倾向,那么称原质点的平衡是稳定平衡;第二种可能是这个合力为推斥力,即此力有把质点推离原平衡位置的倾向,那么称原质点的平衡是不稳定平衡;第三种可能是这个合力等于零,既没有回复原位的倾向,又没有远离原位的倾向,那么称原质点的平衡是随遇平衡。例如,位于光滑碗底的质点处于稳定平衡状态；位于光滑圆球顶端的质点处于不稳定平衡状态，位于光滑水平面上的质点处于随遇平衡状态。

应该指出,一个质点可以在一个方向处于某种平衡状态,而在另一个方向处于另一个平衡状态。例如,一个质点位于内壁光滑的水平直管底部,对于平行于管轴方向的扰动,处于随遇平衡,对于垂直于管轴方向的扰动,则处于稳定平衡状态。

## 7.3.2 转动平衡的稳定性

相对固定轴可以转动的物体处于平衡时,若受到外界扰动而偏离平衡位置,产生合外力矩。如果合外力矩是一个回复力矩,即此合外力矩有把物体拉回原平衡位置的倾向,那么称原物体的平衡处于稳定的转动平衡状态。同样,可给出不稳定转动平衡状态和随遇转动平衡状态的定义。

## 7.3.3 无固定转轴物体平衡的稳定性

对于无固定转轴物体,当它受到外界扰动而偏离平衡位置时,会产生合外力和合外力矩。如果合外力是平动回复力,合外力矩是转动回复力矩,那么会有被拉回到平衡位置的倾向,则原物体的平衡位置处的平衡是稳定的。同样,可给出不稳定平衡和随遇平衡的定义。而且,物体可以在平动方面处于一种平衡状态,而在转动方面处于另一种平衡状态;对于同一种平动平衡状态,可以在一个方向上处于一种平衡状态,在另一个方向上处于另一种平衡状态。

【练习7-17】一块厚度为 $h$ 的匀质长方形物块，静止地放在半径为 $R$ 的半圆柱顶面上，如图7-练17(a)。设摩擦系数足够大，长方形物块与柱面不发生滑动。求此静止位置为稳定平衡的条件。当 $\theta$ 很小时，有关系： $\cos \theta \approx 1 - \theta^2 / 2, \sin \theta \approx \theta$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/85c782d7bab61678bf4b3959a1645b7a3eefaa0e89a2c7d12387ed9c616f01e9.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/f70afe80c945a0b410c40242e5ba474c478b1c07b1bcea066f9eef31a65be479.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/548a3a9d-1360-48ca-9aed-940846d48c80/5d7b9d2c2582f74121d278138a3ad758311d1c5db111b5d1b312cec620c1002e.jpg)



(c)



图7-练17


分析与解一 物体平衡位置为稳定平衡位置的条件是: 当此物体稍微偏离平衡位置时, 将受到指向平衡位置的合力作用(称为回复力), 使物体重新回到平衡位置。本题中, 可以这样判定, 即让物体稍微偏离平衡位置, 检查物体的重心是提高了, 还是下降了。如若提高(重力势能增加), 则物体将在重力作用下回复到原平衡位置(重力势能减小), 它是稳定平衡位置; 如若下降, 则此物体不再回复到原平衡位置, 而是进一步更加离开平衡位置, 它是不稳定平衡位置。下面依此作出判定。

设长方形物体稍微离开平衡位置,如图7-练17(b)所示,此时 $\theta$ 角很小,重心位置原高(离地面) $R+h/2$ ,变为