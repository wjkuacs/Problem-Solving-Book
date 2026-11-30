$$
\begin{array}{r l} y & = \left(R + \frac {h}{2}\right) \cos \theta + R \theta \sin \theta \approx \left(R + \frac {h}{2}\right) \left(1 - \frac {\theta^ {2}}{2}\right) + R \theta^ {2} \\ & = \left(R + \frac {h}{2}\right) - \frac {\theta^ {2}}{2} \left(R + \frac {h}{2}\right) + R \theta^ {2} = \left(R + \frac {h}{2}\right) + \frac {\theta^ {2}}{2} \left(R - \frac {h}{2}\right) \end{array}
$$

稳定平衡的条件为

$$
y - \left(R + \frac {h}{2}\right) > 0
$$

即

$$
\frac {\theta^ {2}}{2} (R - \frac {h}{2}) > 0
$$

解得稳定平衡的条件为

$$
R > \frac {h}{2} \quad \text {或} \quad h <   2 R
$$

分析与解二 设想长方形物块倾侧一小角 $\theta$ ，使其与半圆柱上接触点由 $A$ 移至 $B$ ，如图7-练17(c)所示， $B$ 与半圆柱中心 $O$ 的连线与铅垂线 $AO$ 的夹角等于 $\theta$ 。在此位置上，长方形物体在题文条件下，只能作过 $B$ 点且平行于柱轴方向的轴转动，而此时产生不为零力矩的外力仅为重力，重力的作用点在重心 $C$ ，方向铅垂向下。因而，只要过长方形物体重心 $C$ 的铅垂线在图中 $B$ 点右方，重力的力矩就将促使长方体有恢复原平衡位置的趋向，平衡是稳定的。由图中易知，重心 $C$ 点与长方形平衡时与柱面接触点 $A'$ 的连线与铅垂线夹角为 $\theta$ ，要使过 $C$ 点的重力作用线在 $B$ 点右方，只要满足

$$
\angle B C A ^ {\prime} = \theta^ {\prime} > \theta
$$

即可。因长方形倾侧中无滑动，所以

$$
\overline {{{A ^ {\prime} B}}} = \widehat {A B} = R \theta
$$

于是有

$$
\tan \theta^ {\prime} = \frac {R \theta}{\frac {h}{2}} = \frac {2 R \theta}{h}
$$

利用小角度近似，有 $\tan \theta^{\prime}\approx \theta^{\prime}$ ，稳定平衡条件为

$$
\theta^ {\prime} > \theta \quad \text {即} \quad \frac {2 R \theta}{h} > \theta
$$

解得稳定平衡条件为

$$
R > \frac {h}{2}
$$

【练习 7-18】截面为正方形的木棒水平地浮在水面上,为使木棒对于水平轴的扭转扰动呈稳定平衡,木棒的比重应为多大?

分析与解 设木棒截面边长为 $2a$ ，浸入水中深度为 $2b$ 。设想木棒倾侧一小角 $\theta$ ，如图7-练18所示。木棒重心为 $G$ ，未倾侧前浮心为 $B_0$ ，倾侧后浮心移动到 $B$ 。如果 $B$ 在过 $G$ 的铅垂线的右方，重力与浮力的力偶矩将使木棒恢复到原来正立位置，平衡就是稳定的。

如图建立 $x$ 坐标。原点取在水面与过 $G$ 的对称面的交点 $O$ 。这样，只要比较 $G$ 和 $B$ 的 $x$ 坐标就能判定平衡的稳定性。由图知， $G$ 和 $B_0$ 的 $x$ 坐标为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8d70411d6302f47e99be605f3bc48a5c59f622ed32c044fa90317e50585ee622.jpg)



图7-练18


$$
\begin{array}{l} {x _ {G} = - (2 b - a) \sin \theta \approx - (2 b - a) \theta} \\ {x _ {B _ {0}} = - b \sin \theta \approx - b \theta} \end{array}
$$

$B_{0}$ 为矩形 ABDE 的重心，而 B 则为梯形 $A^{\prime}B^{\prime}DE$ 的重心。梯形 $A^{\prime}B^{\prime}DE$ 可看成在矩形 ABDE 上增加一个 $\triangle OBB^{\prime}$ ，减去一个 $\triangle OAA^{\prime}$ 而成。矩形 ABDE 的面积为 $2a \cdot 2b = 4ab$ ， $\triangle OBB^{\prime}$ 和 $\triangle OAA^{\prime}$ 的面积相等，都等于

$$
\frac {1}{2} a \cdot a \tan \theta \approx \frac {1}{2} a ^ {2} \theta
$$

于是 $B$ 点的 $x$ 坐标为

$$
x _ {B} = \frac {4 a b \cdot x _ {B _ {0}} + \frac {1}{2} a ^ {2} \theta \cdot \frac {2}{3} a + \left(- \frac {1}{2} a ^ {2} \theta\right) \left(- \frac {2}{3} a\right)}{4 a b} = x _ {B _ {0}} + \frac {1}{6} \cdot \frac {a ^ {2} \theta}{b} = - b \theta + \frac {a ^ {2}}{6 b} \theta
$$

稳定平衡的条件为 $x_{B} > x_{G}$ ，即

$$
- b \theta + \frac {a ^ {2}}{6 b} \theta > - (2 b - a) \theta
$$

整理化简为

$$
6 b ^ {2} - 6 a b + a ^ {2} > 0
$$

解此二次方程, 得

$$
b > \frac {a}{3 - \sqrt {3}} \quad \text {或} \quad b <   \frac {a}{3 + \sqrt {3}}
$$

因而，为使木棒为稳定平衡，其比重 $r = b / a$ 为

$$
r > \frac {1}{3 - \sqrt {3}} \approx 0. 7 9 \quad \text {或} \quad r <   \frac {1}{3 + \sqrt {3}} \approx 0. 2 1
$$

【练习7-19】半径为 $R$ 的圆环绕其铅垂直径轴以不变的角速度 $\omega$ 匀速转动。两质量为 $m$ 的珠子用长为 $L = R$ 的轻杆相连，套在圆环上可以无摩擦地滑动，如图7-练19所示。试求轻杆在圆环上的平衡位置，用环心 $O$ 与杆心 $C$ 的连线与铅垂轴的夹角 $\theta$ 表示，并分析平衡的稳定性。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1d47b41c0c484f93b07b9e02c81f9ade53bbbf14913d953f03691b190718c44f.jpg)


分析与解 在随环转动的参照系中,杆与珠子系统的平衡成静平衡,杆的运动是绕环心并垂直于环面的水平轴(称 O 轴)的转动。在平衡时,作用在杆上的力有重力、环的支承力和惯性离心力。由于支承力沿环半径,对 O 轴无力矩,因此,只需考察重力力矩和离心力力矩的平衡。

图7-练19

当 OC 与铅垂轴成 $\theta$ 角时，重力相对 O 轴的力矩（取 $\theta$ 增大方向为正）为

$$
M _ {O} = - 2 m g \cdot O C \cdot \sin \theta = - 2 m g \cdot \frac {\sqrt {3}}{2} R \sin \theta = - \sqrt {3} m g R \sin \theta\tag{①}
$$

作用在上、下端珠子上的惯性离心力 $f_{1}, f_{2}$ 分别为

$$
f _ {1} = m \omega^ {2} R \sin (\theta + 3 0 ^ {\circ}), f _ {2} = m \omega^ {2} R \sin (\theta - 3 0 ^ {\circ})
$$

对于 $O$ 轴的力矩 $M_{1}, M_{2}$ 分别为

$$
M _ {1} = f _ {1} R \cos (\theta + 3 0 ^ {\circ}) = m \omega^ {2} R ^ {2} \sin (\theta + 3 0 ^ {\circ}) \cos (\theta + 3 0 ^ {\circ}) = \frac {1}{2} m \omega^ {2} R ^ {2} \sin (2 \theta + 6 0 ^ {\circ})\tag{②}
$$

$$
M _ {2} = f _ {2} R \cos (\theta - 3 0 ^ {\circ}) = m \omega^ {2} R ^ {2} \sin (\theta - 3 0 ^ {\circ}) \cos (\theta - 3 0 ^ {\circ}) = \frac {1}{2} m \omega^ {2} R ^ {2} \sin (2 \theta - 6 0 ^ {\circ})\tag{③}
$$

作用在杆上的合力矩为

$$
\begin{array}{r l} M & = - \sqrt {3} m g R \sin \theta + \frac {1}{2} m \omega^ {2} R ^ {2} [ \sin (2 \theta + 6 0 ^ {\circ}) + \sin (2 \theta - 6 0 ^ {\circ}) ] \\ & = - m R \sin \theta (\sqrt {3} g - \omega^ {2} R \cos \theta) \end{array}\tag{④}
$$

杆相对于环保持静止，要求合力矩 M=0，即

$$
m R \sin \theta (\sqrt {3} g - \omega^ {2} R \cos \theta) = 0
$$

解此方程,得杆的平衡位置:

当 $\frac{\sqrt{3}g}{\omega^2R} < 1$ ，即 $\omega^2 >\frac{\sqrt{3}g}{R}$ 时， $\left\{ \begin{array}{l}\theta_{1} = 0\\ \theta_{2} = \pi \\ \theta_{3} = \arccos \left(\frac{\sqrt{3}g}{\omega^{2}R}\right) \end{array} \right.$ 

当 $\frac{\sqrt{3}g}{\omega^2R}\geqslant 1$ ，即 $\omega^2\leqslant \frac{\sqrt{3}g}{R}$ 时， $\left\{ \begin{array}{l}\theta_{1} = 0\\ \theta_{2} = \pi \end{array} \right.$ 

由于 $\omega^2 = \frac{\sqrt{3}g}{R}$ 时， $\cos \theta = \frac{\sqrt{3}g}{\omega^2R} = 1, \theta = 0$ ，所以归于 $\theta_1 = 0$ ，而不写成 $\theta_3$ 。

讨论各平衡位置的稳定性,只需考察偏离各平衡位置后,所受合力矩的正负,看看是否回复到平衡位置。然后,我们在 $\theta$ 坐标轴上标上平衡位置,再在各平衡位置附近标上由合力矩表达式④确定的正负号。

当 $\omega^2 >\frac{\sqrt{3}g}{R}$ 时：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d2eb3ccf3e18d11bc4e6318484b0ee220fccc853235c0d29acdbf73713cb57ad.jpg)


当 $\omega^2\leqslant \frac{\sqrt{3}g}{R}$ 时：

根据以上各平衡位置附近合力矩的正负号表示,可以判定:

当 $\omega^2 > \frac{\sqrt{3}g}{R}$ 时, $\theta_3 = \arccos\left(\frac{\sqrt{3}g}{\omega^2R}\right)$ 是稳定平衡位置, 因为受到扰动而偏离 $\theta_3$ 时, 将受到回复到平衡位置的力矩; 同理, 当 $\omega^2 \leqslant \frac{\sqrt{3}g}{R}$ 时, $\theta_1 = 0$ 是稳定平衡位置; $\theta = \pi$ 的平衡位置属不稳定平衡位置。

## 7.4 流体静力学

## 7.4.1 静止流体内的压强

流体静力学是流体在静止不动时的理论。当流体静止时，就不可能存在任何切向力，否则它就会流动，即使是很黏稠的液体也是这样。因此，有第一个结论：在静止流体中任何物体，流体作用在物体表面上的力总是与表面垂直。

流体中任意取一个假想的面,对于静止流体,此面受来自两边的法向力,且相等。每单位面积受到的法向力称为压强,即

$$
p = \lim _ {\Delta s \rightarrow 0} \frac {\Delta F}{\Delta S}
$$

利用切向力为零的事实,可以证明第二个结论:静止流体中某点处的压强对于一切方向都相等。证明略。压强是一个标量。

若流体质量密度 $\rho$ 是一个常量，称此流体为不可压缩流体。在重力场中静止、不可压缩流体内，高度差为 h 的两不同点，压强差为 $\rho gh$ ，越深处压强越大。这是静止流体的第三个结论。

## 7.4.2 浮力和浮力中心

阿基米德原理告诉我们,浸在流体中的物体所受到的浮力等于物体所排开流体的重量。浮力的来源是流体对物体作用力的合力。设想用与物体形状、大小完全相同的流体代替物体,这部分流体处于静止状态,所以这部分流体的重力与周围流体给予的作用力合力必大小相等,方向相反,而后者就是原物体受到的浮力。由此可知,浮力必等于物体所排开流体的重量。

浮力的等效作用点称为浮心。显然，浮心位于与浸没在流体中的物体同形状、同体积的流体的重心处。浮心不是浸没在流体中物体的重心，只有在物体质量密度均匀时，浮心才与浸没在流体中的物体重心重合。

## 7.4.3 浮体平衡的稳定性

浮在流体表面的物体(浮体)所受浮力和物体本身的重力大小相等、方向相反，处于平衡状态。浮体平衡的稳定性将会依扰动方式的不同而不同。当外来的扰动引起竖直位置的偏离，其平衡是稳定平衡；当外来的扰动引起水平位置的偏离，其平衡是随遇平衡；当外来的扰动引起绕水平轴的转动，其平衡的稳定性应视具体情况而定。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/921b45b995ff2dd32d7e8434ae29e3da2c34ef2ab50221953771bc2c2649aba3.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/694b95fe8246818642163de970f80b0f6d821d34e0ab9faed7af48efef9fc556.jpg)



图7-8



(b)


如图 7-8(a) 为浮在水面上处于平衡状态的船体截面图，重心 G 和浮心 B 位于同一竖直线上。当船体侧向倾斜时，如图 7-8(b) 所示，G 的位置不变，B 的位置则向一侧偏离，浮力 $F_{B}$ 与重力 W 构成一对力偶。若由 $F_{B}$ 与 W 产生的力偶矩是一个恢复力矩，即此力偶矩促使船体恢复到原平衡位置，那么，扰动所引起的这种倾斜，其平衡是稳定平衡。若由 $F_{B}$ 与 W 产生的力偶矩使船体倾斜加剧，那么船体的平衡是不稳定平衡。

【练习7-20】质量密度为 $\rho$ 的液体中，有一任意形状、任意取向的平面，面积为 $S$ ，平面几何中心离水面的深度为 $h_{\mathrm{C}}$ 。求此平面所受液体的总压力为多大？

分析与解 平面的几何中心等于此平面在质量均匀分布时的质心。此平面上每一小面元在液体中所受压力的方向均与此面垂直，因此总压力可以数值相加得到。设第 i 个小面元的面积为 $\Delta S_{i}$ ，离液面深度为 $h_{i}$ ，则总压力可以写为

$$
F = \sum p _ {i} \Delta S _ {i} = \sum \rho g h _ {i} \Delta S _ {i} = \rho g S \frac {\sum h _ {i} \sigma \Delta S _ {i}}{\sigma S}
$$

其中 $\sigma$ 为质量均匀分布的平面质量面密度, 质心位置离液面深度 $h_{c}$ 可以表示为

$$
h _ {\mathrm{C}} = \frac {\sum h _ {i} \sigma \Delta S _ {i}}{\sigma S}
$$

所以得到此平面上受到液体的总压力为

$$
F = \rho g h _ {\mathrm{c}} S
$$

这个总压力与平面取向无关，仅与此平面几何中心的深度 $h_{c}$ 以及平面面积大小有关。

【练习7-21】在一深度为 $H$ 的容器中充满液体，液体密度从表面的 $\rho_0$ 到容器底的 $\rho$ 呈线性变化。液体里浸入两个体积同为 $V$ 的小球，小球间用一根长为 $l$ 、不可伸长的轻细绳连接，第一个小球密度为 $\rho_1$ ，第二个小球密度为 $\rho_2$ 。两小球静止于如图7-练21所示位置。求绳中张力。

分析与解 为了求绳中张力 $T$ ，必须分别写出两小球的平衡方程

$$
\begin{array}{r l} & F _ {\text {浮1}} - T - m _ {1} g = 0 \\ & F _ {\text {浮2}} + T - m _ {2} g = 0 \end{array}\tag{①}
$$

其中 $m_{1} = \rho_{1}V, m_{2} = \rho_{2}V$ 。式②减去式①，得

② 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/6290810861b1b45dde4808cf3ae2a1346a92a47ff48d54ed802bbad08be21172.jpg)


$$
F _ {\text {浮} 2} - F _ {\text {浮} 1} + 2 T + (\rho_ {1} - \rho_ {2}) V g = 0\tag{③}
$$

因为流体密度随深度变化,所以浮力也随深度变化。写出流体密度随深度变化的函数关系

图7-练21

$$
\rho_ {x} = \rho_ {0} + \frac {x}{H} (\rho - \rho_ {0})\tag{④}
$$

此式 $\rho_{x} - x$ 是线性关系，且 $x = 0$ 时密度为 $\rho_0, x = H$ 时密度为 $\rho$ 。由此，可以得到体积为 $V$ 的物体在深度为 $x$ 处的浮力表达式

$$
F _ {\text {浮} x} = \rho_ {x} V g\tag{⑤}
$$

设球1、球2的深度分别为 $x_{1}, x_{2}$ ，有

$$
x _ {2} - x _ {1} = l\tag{⑥}
$$

联立式③、④、⑤、⑥，解得张力

$$
T = \frac {1}{2} \left[ \left(\rho_ {2} - \rho_ {1}\right) V g - \left(F _ {\text {浮} 2} - F _ {\text {浮} 1}\right) \right]
$$

$$
\begin{array}{l} = \frac {1}{2} \left[ \left(\rho_ {2} - \rho_ {1}\right) V g - \frac {x _ {2} - x _ {1}}{H} \left(\rho - \rho_ {0}\right) V g \right] \\ = \frac {1}{2} V g \left[ \left(\rho_ {2} - \rho_ {1}\right) - \frac {l}{H} \left(\rho - \rho_ {0}\right) \right] \end{array}\tag{⑦}
$$

【练习7-22】如图7-练22所示，容器中盛有密度为 $\rho_0$ 的液体，并放有一种体积为 $V$ ，密度为 $\rho$ 的物块。图7-练22(a)中物体浮于液体表面，图7-练22(b)中物体被一根绳子连接在容器底部，使物块淹没在液体之中。假设两种情况都让容器以加速度 $a$ 竖直向上运动。问

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/48b267226f2db8582e74269814db8d5301983715528ff92aeea3aec0f9ce5a81.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2f7605f4023d69551a16ac1ad7f268e675b879809f19e7dc80f1162fcdd99f3c.jpg)


1) 图 7-练 22(a) 中物块将如何运动?


(a)



(b)


2) 图 7-练 22(b) 中物块与容器底部相连的绳子中张力为多大？(设 $\rho_{0} > \rho$ )


图7-练22


分析与解 1）物块相对液面不产生运动。这是因为以容器作为参照系，此物体的视重为 $m(g + a)$ ，而物体排开液体的视重为 $\rho_0(g + a)V'$ 。当 $a = 0$ 时，令 $mg = \rho_0gV''$ 

即 $m = \rho_0V''$ ；当 $a \neq 0$ 时，有

$$
m (g + a) = \rho_ {0} (g + a) V ^ {\prime} \quad \text {即} \quad m = \rho_ {0} V ^ {\prime}
$$

因此，有

$$
V ^ {\prime} = V ^ {\prime \prime} = \frac {m}{\rho_ {0}}
$$

即，物体在液体中的体积维持不变，物体相对液面不产生运动。

2) 静止时 $(a = 0)$ , 绳中张力为

$$
T _ {0} = \rho_ {0} g V - \rho g V
$$

容器以 a 加速上升时，物块视重为 $\rho(g+a)V$ ，排开液体的视重为 $\rho_{0}(g+a)V$ 。绳中张力为

$$
\begin{array}{r l} T & = \rho_ {0} (g + a) V - \rho (g + a) V \\ & = \rho_ {0} g V \left(1 + \frac {a}{g}\right) - \rho g V \left(1 + \frac {a}{g}\right) = T _ {0} \left(1 + \frac {a}{g}\right) \end{array}
$$

【练习7-23】如图7-练23(a)，杯中盛有密度均匀的混合液体，密度为 $\rho$ 。经过一段时间后变为密度分别为 $\rho_{1},\rho_{2}(\rho_{2} > \rho_{1})$ 的两层均匀液体如图7-练23(b)。设总体积不变，则杯内底面所受的液体的压强是否有变化？若有变化，如何变化？试证明你的结论。

分析与解一 此题结论是压强变大。证明如下：

由于两种情况下大气压强未变,可以不加考虑。只要考虑两种情况下液体产生的压强。

设变化前液高为 H，变化后上下两层液高分别为 $H_{1}$ 、 $H_{2}$ 。为证压强变化，只需证明

$$
\rho_ {1} g H _ {1} + \rho_ {2} g H _ {2} - \rho g H > 0 \quad \text {即} \quad \rho_ {1} H _ {1} + \rho_ {2} H _ {2} - \rho H > 0\tag{①}
$$

式①可利用体积不变和质量不变证明。设混合液体的平均截面积为 $\bar{S}$ ，变化后分成上、下两层液体的平均截面积分别为 $\bar{S}_{1}$ 、 $\bar{S}_{2}$ ，体积不变的条件为

$$
H \overline {{S}} = H _ {1} \overline {{S}} _ {1} + H _ {2} \overline {{S}} _ {2}
$$

则

$$
\rho H \overline {{{S}}} = \rho H _ {1} \overline {{{S}}} _ {1} + \rho H _ {2} \overline {{{S}}} _ {2}\tag{②}
$$

质量不变的条件为

$$
\rho H \overline {{{S}}} = \rho_ {1} H _ {1} \overline {{{S}}} _ {1} + \rho_ {2} H _ {2} \overline {{{S}}} _ {2}\tag{③}
$$

联立式②、③，得

$$
(\rho - \rho_ {1}) H _ {1} \overline {{{S}}} _ {1} = (\rho_ {2} - \rho) H _ {2} \overline {{{S}}} _ {2}\tag{④}
$$

利用 $\overline{S}_1 > \overline{S}_2$ ，得

$$
(\rho_ {2} - \rho) H _ {2} > (\rho - \rho_ {1}) H _ {1}\tag{⑤}
$$

即

$$
\rho_ {1} H _ {1} + \rho_ {2} H _ {2} > \rho (H _ {1} + H _ {2}) = \rho H
$$

这个结论,就是式①。

所以判定压强增大是正确的。

分析与解二 由于大气压强相同,可不加考虑。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e403720a3b43c8b8028280d4994d39ce30c60eebd9c1d32bbac08e26c7ee504d.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/19644886ea746ba1a76547d5468d14f56aa9baf76a8744afa6e851e6bee28830.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/b6ba54f41f798d5f7a3957b820668e891f94d36b46ce606db3890e33b838d3da.jpg)



(c)



图7-练23


易知, 图 7-练 23(a) 中杯内底面的压强为

$$
p _ {1} = \rho g H
$$

两不同密度 $(\rho_{1}$ 和 $\rho_{2})$ 液体分离后，用图7-练23(c)示之，易看出两侧部分平均密度 $\rho'' < \rho$ ，因为这部分液体含密度小的 $\rho_{1}$ 的份额比图7-练23(a)中含 $\rho_{1}$ 的份额多。因此，中间部分平均密度 $\rho' > \rho$ 。所以杯底面的压强变为

$$
p _ {2} = \rho^ {\prime} g H > \rho g H = p _ {1}
$$

于是得

$$
p _ {2} > p _ {1}
$$

即杯底压强变大。

【练习7-24】如图7-练24(a)所示的容器中，盛有密度为 $\rho$ 的液体，想像在此液体中有一个半径为 $R$ 的球面，球心 $O$ 离液面的深度为 $H$ 。为讨论方便起见，设液面上受到的大气压为零。

1) 过球心 $O$ 的一个水平截面把球面分成上、下两个半球面。求球面外的液体对上、下两个半球面的压力各为多大？

2) 在 1) 中所取水平截面上取一条直径, 过此直径再作一截面, 与水平截面交角为 $\theta$ , 如图 7-练 24(b) 所示。这个截面把球面也分成两个半球面, 求图中左上半球面上受到球外液体的压力。

分析与解 1) 先讨论球面外的液体对上半球面的压力。

根据半球面的对称性知,球外液体对上半球面的压力必向下。再取上半球面和水平截面所包含的半球形液体作为研究对象,此半球体受上半球面上球外液体的压力 $f_{1}$ 、重力、水平截面下向上的液体压力,三力共同作用使上半球体达到平衡,得方程


(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/828b14282d9de36fff62165049e0ea6e3ff2754d6610c379a6bec7fa829074a2.jpg)



(a)


$$
f _ {1} + \frac {2}{3} \pi R ^ {3} \rho g = \rho g H \cdot \pi R ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/5dd9604be633981e109880ff5307c429f27d389ae6d29cbc087b53034e17c31a.jpg)



图7-练24


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/54a6dea4b1dc4aa795a63544936bbdff6b1e7b1c557cbd2bd04606ab82521409.jpg)



(c)


求得上半球面受到球外液体的压力

$$
f _ {1} = \rho g \pi R ^ {2} \left(H - \frac {2}{3} R\right)
$$

同理可得下半球面受到球外液体的压力

$$
f _ {2} = \rho g \pi R ^ {2} \left(H + \frac {2}{3} R\right)
$$

2) 如图 7-练 24(c) 所示, 所求半球形液体受到半球面外侧液体的压力 $F$ (设其水平分力和竖直分力分别为 $F_{1}$ 和 $F_{2}$ )、重力、大圆截面外侧液体作用力 $f$ 。其中重力 $mg = 2\pi R^{3} \rho g / 3$ , 截面上的力 $f = \rho g H \cdot \pi R^{2}$ (此结果的证明见【练习 7-16】)。分别写出半球体所受水平方向和竖直方向分力的平衡方程

$$
f \sin \theta = F _ {1}, \quad f \cos \theta = F _ {2} + m g
$$

解得

$$
F _ {1} = \rho g H \cdot \pi R ^ {2} \cdot \sin \theta , F _ {2} = \rho g H \cdot \pi R ^ {2} \cos \theta - \frac {2}{3} \pi R ^ {3} \rho g
$$

则半球面上受到球外液体的合压力为

$$
F = \sqrt {F _ {1} ^ {2} + F _ {2} ^ {2}} = \rho g \pi R ^ {2} \sqrt {H ^ {2} - \frac {4}{3} R H \cos \theta + \frac {4}{9} R ^ {2}}
$$

半球面上受到球外液体合压力的方向用与竖直方向偏转的角度 $\varphi$ 表示，则

$$
\tan \varphi = \frac {F _ {1}}{F _ {2}} = \frac {H \sin \theta}{H \cos \theta - \frac {2}{3} R}
$$

## 7.5 例题

【例题7-1】如图7-例1(a)所示，等重的两小木块由一根不可伸长的轻绳相连，放在倾角为 $\alpha$ 的斜面上。两木块与斜面的静摩擦系数分别为 $\mu_{1}$ 和 $\mu_{2}$ ，已知 $\mu_{1} > \mu_{2}, \tan \alpha = \sqrt{\mu_{1} \mu_{2}}$ 。求绳子与斜面上的最大倾斜线之间的夹角 $\theta$ 应满足什么限制，它们才能在斜面上保持静止。

分析与解 此题许多书都有转述,有的给出题解,有的作为习题给出答案,但结论大多不完整。这里给出详细求解。

一个物体能够静止在斜面上,其静摩擦系数应满足条件 $\mu\geq\tan\alpha$ 。根据题文所给条件,可

以判定：

1) 因 $\mu_{1} > \mu_{2}$ 和 $\tan \alpha = \sqrt{\mu_{1} \mu_{2}}$ , 可知 $\mu_{1} > \tan \alpha, \mu_{2} < \tan \alpha$ 。木块 1 能够单独在斜面上保持静止, 而木块 2 不能。

2) 当连接木块 1 和木块 2 的轻绳松弛时, 木块 2 将沿斜面下滑, 直至绳被拉直。因此, 系统一旦能够达到静平衡, 木块 1 必在高处, 而木块 2 在低处。

3) 容易判定, 在斜面上的最大倾斜线与绳子夹角 $\theta$ 足够大 (比如 $\theta$ 接近 $\pi / 2$ ) 时, 木块 2 不能保持静止, 将向 $\theta$ 角减小方向滑动。而在 $\theta$ 很小 (比如 $\theta = 0$ ) 时, 可以证明*, 两木块作为整体沿斜面最大倾斜线方向无滑动, 保持静止。所以在 $\theta$ 从 0 到足够大的值之间必有一个临界位置, 使木块 2 处于将滑未滑的临界状态, 木块 2 受到的静摩擦力达最大静摩擦力。这个临界位置如图 7-例 1(a) 所示, 对应的受力图如图 7-例 1(b) 所示, 图中虚线 $MN$ 为斜面上最大倾斜线的方向。

4）系统在倾斜面上处于临界平衡时， $m_{2}$ 必须处于临界平衡， $m_{1}$ 未必（即 $m_{1}$ 可能达临界，也可能还未达临界）。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/9205e4e5c9caa595f8eda003a54eca67f965f3cf4055b70f6f08954c0de293f1.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/28c74e0637a0920c77e0165014f515f93228e892119dffc641d5ea2e77eb3335.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/9e0ecc8b4adb6b75a07103d2eefe7baa36431fb02d023c68d57c4e9e47447809.jpg)



(c)



图7-例1


所以,我们先考察处于临界静平衡状态下的 $m_{2}$ , 其上作用有三个力: 重力在 MN 方向分力 $mg\sin\alpha$ ; 绳中张力 T; 临界状态下的静摩擦力 $(f_{2})_{\max} = \mu_{2}mg\cos\alpha$ 。而且, 因为 $\tan\alpha > \mu_{2}$ , 所以 $mg\sin\alpha > \mu_{2}mg\cos\alpha$ 。

利用 $m_2$ 受力平衡，作受力的矢量图，如图7-例1(c)所示。使 $\vert OA\vert = mg\sin \alpha$ ，方向与MN平行。再以 $O$ 为圆心， $\mu_{2}mg\cos \alpha$ 为半径作圆， $A$ 点必在圆外。过 $A$ 点作圆 $O$ 的切线 $AB,B$ 为切点。三力平衡的条件是三个力矢量首尾相接构成封闭三角形。图7-例1(c)中 $\overrightarrow{OA}$ 为重力在MN方向的分力，大小方向均确定，是一个常力；静摩擦力的矢量末端在 $O$ 点，因其大小一定，所以矢量始端必在圆 $O$ 上；剩下绳的张力，始端在 $A$ 点，末端在圆 $O$ 上，与静摩擦力矢量的始端重合。应该指出，静摩擦力矢量的始端不能高于切点 $B$ 。如若高于 $B$ ，那么静摩

$$
2 m g \sin \alpha \leqslant \frac {1}{2} (\mu_ {1} + \mu_ {2}) \cdot 2 m g \cos \alpha = \mu_ {1} m g \cos \alpha + \mu_ {2} m g \cos \alpha
$$

擦力方向表示了木块2有缩短绳的运动趋势，这与事实不符。

那么如何决定 $m_2$ 上作用的静摩擦力矢量的始端(即张力矢量的末端)在圆 $O$ 上的位置呢？这需进一步考察木块1。为了便于考察木块1的受力，在图7-例1(c)中相对于 $A$ 点作一个与圆 $O$ 对称的圆 $O'$ 。

若作用在木块2上的张力矢量(其方向为绳的取向)末端在切点 $B$ ，则张力大小为 $\vert AB\vert = T_0, \vert BO\vert = (f_2)_{\max}$ 。因 $BO \perp AB$ ，所以 $BO$ 垂直于绳子。 $T_0$ 是木块2处于临界的可能的最大张力，对应的 $\theta_0$ 是绳与 $MN$ 的最大交角。

这种平衡是否可能,可以用图7-例1(c)中的 $f_{1}$ (即 $|B^{\prime}O|$ )与 $(f_{1})_{\max}$ 作比较加以判定:

（i）若 $f_{1} > (f_{1})_{\max}$ ，即要求提供的 $f_{1}$ 大于可能提供的最大静摩擦力，则在绳子与 $MN$ 方向夹角为 $\theta_0$ 时，木块1不能保持平衡。

（ii）若 $f_{1} \leqslant (f_{1})_{\max}$ ，在绳子与 $MN$ 方向夹角为 $\theta_0$ 时，木块1可以保持平衡。

如果属情况（ii），那么保持系统平衡的最大 $\theta$ 角是 $\theta_0$ ；如果属情况（i），我们将继续寻找 $\theta_1$ 角，使 $f_1(\theta_1) = (f_1)_{\max}$ 。系统达平衡时，绳子与 $MN$ 方向夹角必须小于或等于这个 $\theta_1$ 角。

为求 $f_{1}$ ，先确定 $T_{0}$ 和 $\theta_0$ 。由图7-例1(c)可知

$$
\begin{array}{r l} T _ {0} & = \sqrt {(O A) ^ {2} - (B O) ^ {2}} = \sqrt {(m g \sin \alpha) ^ {2} - (\mu_ {2} m g \cos \alpha) ^ {2}} \\ & = m g \cos \alpha \sqrt {\tan^ {2} \alpha - \mu_ {2} ^ {2}} = m g \cos \alpha \sqrt {\mu_ {1} \mu_ {2} - \mu_ {2} ^ {2}} \\ \sin \theta_ {0} & = \frac {\mu_ {2} m g \cos \alpha}{m g \sin \alpha} = \frac {\mu_ {2}}{\tan \alpha} = \sqrt {\frac {\mu_ {2}}{\mu_ {1}}} \end{array}
$$

为了在 $\theta_0$ 位形处系统保持平衡，由图7-例1(c)所示，要求 $|B'O| = f_1$ 达到的数值，可从三角形 $OB'A$ 求得

$$
\begin{array}{r l} f _ {1} ^ {2} & = (m g \sin \alpha) ^ {2} + T _ {0} ^ {2} + 2 m g \sin \alpha \cdot T _ {0} \cos \theta_ {0} \\ & = (m g \sin \alpha) ^ {2} + (m g \cos \alpha) ^ {2} (\mu_ {1} \mu_ {2} - \mu_ {2} ^ {2}) + 2 m g \sin \alpha \cdot m g \cos \alpha \sqrt {\mu_ {1} \mu_ {2} - \mu_ {2} ^ {2}} \cdot \sqrt {1 - \frac {\mu_ {2}}{\mu_ {1}}} \\ & = (m g \cos \alpha) ^ {2} \left[ \mu_ {1} \mu_ {2} + (\mu_ {1} \mu_ {2} - \mu_ {2} ^ {2}) + 2 \sqrt {\mu_ {1} \mu_ {2}} \sqrt {(\mu_ {1} \mu_ {2} - \mu_ {2} ^ {2}) (1 - \frac {\mu_ {2}}{\mu_ {1}})} \right] \\ & = (m g \cos \alpha) ^ {2} (4 \mu_ {1} \mu_ {2} - 3 \mu_ {2} ^ {2}) \end{array}
$$

这个结果,还可从图7-例1(c)中 $\triangle OB^{\prime}B$ 中求得

$$
\begin{array}{r l} f _ {1} ^ {2} = | O B ^ {\prime} | ^ {2} & = | B B ^ {\prime} | ^ {2} + | O B | ^ {2} = (2 T _ {0}) ^ {2} + (\mu_ {2} m g \cos \alpha) ^ {2} \\ & = 4 (m g \cos \alpha) ^ {2} (\mu_ {1} \mu_ {2} - \mu_ {2} ^ {2}) + (\mu_ {2} m g \cos \alpha) ^ {2} = (m g \cos \alpha) ^ {2} (4 \mu_ {1} \mu_ {2} - 3 \mu_ {2} ^ {2}) \end{array}
$$

又有木块1的最大静摩擦力

$$
(f _ {1}) _ {\max} ^ {2} = \mu_ {1} ^ {2} (m g \cos \alpha) ^ {2}
$$

利用前面给出的系统能否达静平衡的判据：

若 $f_{1} \leqslant (f_{1})_{\max}$ ，在绳子与 MN 方向夹角 $\theta_{0}$ 时，木块 1 可以保持平衡。这个条件可以写成

$$
(m g \cos \alpha) ^ {2} (4 \mu_ {1} \mu_ {2} - 3 \mu_ {2} ^ {2}) \leqslant \mu_ {1} ^ {2} (m g \cos \alpha) ^ {2}
$$

$$
\mu_ {1} ^ {2} - 4 \mu_ {1} \mu_ {2} + 3 \mu_ {2} ^ {2} \geqslant 0 \quad \text {即} \quad (\mu_ {1} - \mu_ {2}) (\mu_ {1} - 3 \mu_ {2}) \geqslant 0
$$

在 $\mu_{1} > \mu_{2}$ 的条件下，其解为

$$
\mu_ {1} \geqslant 3 \mu_ {2}
$$

若 $f_{1} \geqslant (f_{1})_{\max}$ ，在绳子与 $MN$ 方向夹角 $\theta_0$ 时，木块1不能平衡。这个条件可以写成

→ 

$$
\begin{array}{r l} & {(m g \mathrm{cos} \alpha) ^ {2} (4 \mu_ {1} \mu_ {2} - 3 \mu_ {2} ^ {2}) > \mu_ {1} ^ {2} (m g \mathrm{cos} \alpha) ^ {2}} \\ & {\mu_ {1} ^ {2} - 4 \mu_ {1} \mu_ {2} + 3 \mu_ {2} ^ {2} <   0 \quad \text {即} \quad (\mu_ {1} - \mu_ {2}) (\mu_ {1} - 3 \mu_ {2}) <   0} \end{array}
$$

其解为

$$
\mu_ {2} <   \mu_ {1} <   3 \mu_ {2}
$$

此时需在 $\theta < \theta_0$ 的某一个 $\theta_{1}$ 角作为木块1达临界平衡的临界角。下面求这个临界的 $\theta_{1}$ 角。在此 $\theta_{1}$ 角，有 $f_{1}(\theta_{1}) = (f_{1})_{\max}$ 。

利用木块 1、2 达临界时的受力图 7-例 1(c) 中两个三角形 $\triangle AB_{1}O$ 和 $\triangle AB_{1}^{\prime}O$ ，有

$$
\begin{array}{l} \left(\mu_ {2} m g \cos \alpha\right) ^ {2} = (m g \sin \alpha) ^ {2} + T _ {1} ^ {2} - 2 m g \sin \alpha \cdot T _ {1} \cos \theta_ {1} \\ \left(\mu_ {1} m g \cos \alpha\right) ^ {2} = (m g \sin \alpha) ^ {2} + T _ {1} ^ {2} + 2 m g \sin \alpha \cdot T _ {1} \cos \theta_ {1} \end{array}
$$

两式分别相加、相减，得

$$
\begin{array}{l} \left(\mu_ {1} ^ {2} - \mu_ {2} ^ {2}\right) (m g \cos \alpha) ^ {2} = 4 m g \sin \alpha \cdot T _ {1} \cos \theta_ {1} \\ \frac {1}{2} \left(\mu_ {1} ^ {2} + \mu_ {2} ^ {2}\right) (m g \cos \alpha) ^ {2} = (m g \sin \alpha) ^ {2} + T _ {1} ^ {2} \end{array}
$$

联立求解得到

$$
T _ {1} = \frac {\sqrt {2}}{2} (m g \cos \alpha) (\mu_ {1} - \mu_ {2}), \quad \cos \theta_ {1} = \frac {\sqrt {2}}{4} \frac {\mu_ {1} + \mu_ {2}}{\sqrt {\mu_ {1} \mu_ {2}}}
$$

这个结果说明：当 $\mu_{2} < \mu_{1} < 3\mu_{2}$ 时，为使系统保持平衡，绳的倾斜角 $\theta$ 应满足

$$
\theta \leqslant \theta_ {1} = \arccos \left(\frac {\sqrt {2}}{4} \frac {\mu_ {1} + \mu_ {2}}{\sqrt {\mu_ {1} \mu_ {2}}}\right)
$$

最后结论:为使系统在斜面上保持静止,绳子与斜面上的最大倾斜线之间的夹角应满足当 $\mu_{1}\geqslant3\mu_{2}$ 时, $\theta\leqslant\arcsin\sqrt{\frac{\mu_{2}}{\mu_{1}}}$ ; 当 $\mu_{2}<\mu_{1}<3\mu_{2}$ 时, $\theta\leqslant\arccos\left(\frac{\sqrt{2}}{4}\frac{\mu_{1}+\mu_{2}}{\sqrt{\mu_{1}\mu_{2}}}\right)$ 

【例题7-2】半径为 $R$ 、质量为 $m$ 的两根相同的圆柱体相互接触并排对齐置放在水平桌面上。用一个无盖、无端板、足够高的刚性空盒（即有上、左、右三块板组成）将两圆柱倒扣在盒下，盒的两侧板长度与柱长相等且与柱轴平行，两侧板间距等于 $4R$ ，保持与柱体无形变接触，如图7-例2(a)所示。今取一质量也为 $m$ ，半径为 $r$ 的第三根同样长度的柱体，长度方向对齐，置放在前两根柱上方。设各柱体间以及柱体与盒侧板间的静摩擦系数均为 $\mu$ 。若 $r$ 取值为： $0 < r \leqslant (\sqrt{2} - 1)R$ ，用手轻轻竖直向上提刚性盒均能将三根柱体一起提起来，问 $\mu$ 至少应为多大？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/cb95580bd67ce62dd93cef860537b2b1841f0751b4d92566152f59ddce3f9884.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/fe256593ac8c1cc231ca6fe348deb6fdd566d3dbe533da35454031c45e910e35.jpg)



(b)



图7-例2


分析与解 在未放第三根柱体前,下面两柱间以及柱与盒侧板间均无相互作用,这是因为它们之间的接触为无形变接触。当放上第三根柱体后，上、下柱体间，下柱与侧柱间均产生挤压，发生相互作用，而两下柱间仍无相互作用。

提刚性盒, 三根柱体一并提起, 上、下柱体的受力分析示于图 7-例 2(b) 中 (由于对称性只画一个下圆柱受力), 下柱体在与侧板和上柱体的接触面上有相互作用, 其中切向为静摩擦力, 法向为正压力, 再加柱体本身的重力。图 7-例 2(b) 中, 上柱体由于对称性, 左下柱体对其作用力未画出。注意, 下柱体在与上柱体接触面上受到的切向摩擦力方向如图 7-例 2(b) 中所示, 以保证下柱体不发生转动。为了描述方便, 图 7-例 2(b) 中引进参量 $\theta$ , 它由 $r$ 的取值决定, 即

$$
\cos \theta = \frac {R}{R + r}\tag{①}
$$

考察在某个 $\theta$ 下, 处于临界状态时的 $\mu$ 值。为此, 先判定下柱体的两个接触面 (与上圆柱的接触面 A 和与侧板的接触面 B) 哪个接触面先达临界状态, 即若发生相对滑动, 是哪个接触面先发生。

利用图 7-例 2(b) 中下柱体受力分析, 相对圆心 $O_{1}$ 写出力矩平衡方程, 直接得

$$
f _ {1} = f _ {2}\tag{②}
$$

再相对两接触面 A、B 处的切向交点 E，写出力矩平衡方程

$$
N _ {1} \cdot \overline {{{E B}}} = N _ {2} \cdot \overline {{{E A}}} + m g \cdot \overline {{{O _ {1} B}}}
$$

注意到 $\overline{EB} = \overline{EA}$ ，得

$$
N _ {1} > N _ {2}
$$

则

$$
\frac {f _ {1}}{N _ {1}} <   \frac {f _ {2}}{N _ {2}}
$$

此式说明,当两接触面静摩擦系数 $\mu$ 相同时,上、下柱之间接触面 A 先达临界。所以在系统达临界平衡状态时,有关系

$$
f _ {2} = \mu N _ {2}, \quad f _ {1} <   \mu N _ {1}\tag{③}
$$

三柱体作为整体，竖直方向力平衡得

$$
f _ {1} = \frac {3}{2} m g = f _ {2}\tag{④}
$$

利用图 7-例 2(b) 中上柱体竖直方向力平衡方程

$$
2 N _ {2} \sin \theta = m g + 2 f _ {2} \cos \theta\tag{⑤}
$$

联立方程④、⑤，解得

$$
N _ {2} = \frac {1 + 3 \cos \theta}{2 \sin \theta} m g\tag{⑥}
$$

将式④、⑥代入式③，得到

$$
\mu = \frac {f _ {2}}{N _ {2}} = \frac {3 \sin \theta}{1 + 3 \cos \theta}\tag{⑦}
$$

在本题 $\theta$ 范围内， $\mu$ 随 $\theta$ 的增加而单调增加，所以，为得临界平衡状态， $\theta$ 应取可能的最大值，由式①得到此最大的 $\theta$ 满足

$$
\cos \theta = \frac {R}{R + (\sqrt {2} - 1) R} = \frac {\sqrt {2}}{2} \quad \text {即} \quad \theta = 4 5 ^ {\circ}
$$

代入式⑦,得到系统在 $0<r\leqslant(\sqrt{2}-1)R$ 时均能达平衡时的最小 $\mu$ 值为

$$
\mu = \frac {3}{7} (3 - \sqrt {2})
$$

因此，在竖直上提刚性盒时能将三根柱体一起提起来， $\mu$ 应满足

$$
\mu \geqslant \frac {3}{7} (3 - \sqrt {2})
$$

【例题 7-3】质量为 m、长为 l 的均质细杆 AB 一端 A 置于粗糙地面（可视为铰链连接），

另一端 B 斜靠在墙上, 如图 7-例 3 所示。自 A 至墙引垂线 AO, 已知 $\angle OAB = \alpha$ , 杆 B 端与墙面的摩擦系数为 $\mu$ 。求杆 B 端不至滑下时, 杆与 AO 所在平面与铅垂面的最大倾角 $\theta$ 以及此刻墙对杆 B 端的支承力 N。

分析与解 设图 7-例 3 为临界状态时的系统位形, 坐标 Oxyz 如图中所示。Oyz 为墙面, O 为过 A 在墙上的垂足, z 轴铅直向上。杆上受力为三维空间受力。若 B 端在墙上滑动, 将画出一个以 O 为圆心, $l \sin \alpha$ 为半径的半圆, 如图中虚线所示。杆 B 端受摩擦力 f 与圆相切, 且与 y 轴交 $\theta$ 角, 还受支承力 N, 指向 x 轴正向。杆上 A 端受力未知, 图中未画出。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/6423a9e708f055c088dd97e22a7077a4dc371801f344fc69d65fd630dff61863.jpg)



图7-例3


尽管一开始我们并不知道如何写平衡方程会使求解简化。但可以试着写出转动方程，使与题无关的未知力不要出现在方程中。先写出杆上受力对 AO 轴的力矩平衡方程，方程中不出现 A 端受到的未知力，B 端受到的支承力 N 的力矩为零，只有 B 端受到的摩擦力 f 和重力 mg 对 AO 轴有力矩，平衡方程

$$
m g \cdot \frac {1}{2} \overline {{{D O}}} = f \cdot l \sin \alpha\tag{①}
$$

又

$$
\overline {{D O}} = l \sin_ {\alpha} \cdot \sin \theta\tag{②}
$$

联立解得

$$
m g \sin \theta = 2 f\tag{③}
$$

由于 f 未知, 此式还不能得到角 $\theta$ 。由于图中所示为临界状态, f 与 N 有关系

$$
f = \mu N\tag{④}
$$

经分析, 再写出对 A 点的铅直轴 AE 的力矩平衡方程。同样, 杆上 A 端未知力不出现在方程中, 重力 mg 不产生力矩, 只有 B 端受到的支承力 N 和摩擦力在 y 方向分力对轴 AE 有力矩, 平衡方程为

$$
N \cdot \overline {{{D O}}} = f \cos \theta \cdot l \cos \alpha\tag{⑤}
$$

联立方程②、④、⑤，得

$$
\tan \theta \cdot \tan \alpha = \mu \quad \text {即} \quad \theta = \arctan (\mu \cdot \cot \alpha)\tag{⑥}
$$

联立方程③、④、⑥，得到支承力表达式：

$$
N = \frac {m g}{2 \mu} \sin \theta = \frac {m g}{2 \mu} \cdot \frac {1}{\sqrt {1 + \cot^ {2} \theta}} = \frac {m g}{2 \sqrt {\mu^ {2} + \tan^ {2} \alpha}}
$$

【例题 7-4】如图 7-例 4(a) 所示, 倾角为 $\theta$ 的斜劈置于水平地面上, 斜面上放一物块 A, 物块与斜面间的静摩擦系数为 $\mu$ 。令斜劈沿水平方向加速运动, 要求物块 A 相对斜劈静止。求斜劈加速度的允许范围。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3d7bdebdae547688adc1a96de910c9c2ad4917e0fab03c13f9ca76df1f5bd017.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/22e7194e08d054e536a7693fa9eaacc2db65e05904564cfb5c83c509e5f69433.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f0835de42501d861202ac03dccf31ddc52ca1276a9217e4d79e1e0a43cf20940.jpg)



(c)



图7-例4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/b383f6403affafa5241d487db66fe415534f067ebef5aebfccb8760ef70be319.jpg)



(d)


分析与解 在此利用摩擦角进行求解, 它是摩擦角在动力学问题中应用的实例。由于题中没有给出 $\mu$ 与 $\theta$ 的明确关系, 我们先按 $\mu < \tan\theta$ , 即 $\varphi_{sm} < \theta$ , 进行求解, 最后再作出讨论。

因物块 A 相对斜劈静止时,两者加速度相同,因此,只要确定物块 A 的加速度范围,它就是斜劈加速度的允许范围。

若所取加速度较小,物块会有向下运动趋势,A 所受静摩擦力沿斜面向上,如图 7-例 4(b)所示。图中 F 为 A 受到劈的支承力 N 和静摩擦力 $f_{s}$ 的合力, $\varphi_{s}$ 为静摩擦角。A 在 F 和重力 mg 的合力作用下作水平加速度为 a 的加速运动,即

$$
m g \tan (\theta - \varphi_ {s}) = m a \quad \text {即} \quad a = g \tan (\theta - \varphi_ {s})\tag{①}
$$

若所取加速度较大,物体会有向上运动趋势,A 所受静摩擦力沿斜面向下,如图 7-例 4(c) 所示,图中 F 为 A 受到劈的支承力 N 和静摩擦力 $f_{s}$ 的合力, $\varphi_{s}$ 为静摩擦角。A 在 F 和重力 mg 的合力作用下作水平加速度为 a 的加速运动,即

$$
m g \tan (\theta + \varphi_ {\mathrm{s}}) = m a \quad \text {即} \quad a = g \tan (\theta + \varphi_ {\mathrm{s}})\tag{②}
$$

要求物块 A 不滑动, 必须满足条件

$$
\varphi_ {\mathrm{s}} \leqslant \varphi_ {\mathrm{sm}} = \arctan \mu\tag{③}
$$

综合以上三式,得到加速度 a 的范围

$$
g \tan (\theta - \varphi_ {\mathrm{sm}}) \leqslant a \leqslant g \tan (\theta + \varphi_ {\mathrm{sm}})\tag{④}
$$

讨论:( i )当 $\theta + \varphi_{sm} = 90^{\circ}$ 时, 方程④中的上限为无限大, 说明对任意大的向右的加速度, 物块 A 都不会沿斜面往上滑动; 当 $\theta + \varphi_{sm} > 90^{\circ}$ 时, 说明物块 A 所受静摩擦时的静摩擦角不必达 $\varphi_{sm}$ , 就有

$$
\theta + \varphi_ {\mathrm{s}} = 9 0 ^ {\circ}
$$

系统可以用向右无限大加速度，A 也不会沿斜面向上滑动。设

$$
\theta + \alpha = \frac {\pi}{2}
$$

其中 $\alpha$ 为斜劈中 $\theta$ 的余角，如图7-例4(d)中所示。当

$$
\theta + \varphi_ {\mathrm{sm}} \geqslant 9 0 ^ {\circ}
$$

时，即

$$
\varphi_ {\mathrm{sin}} \geqslant \alpha
$$

此种情况，在劈参照系中，由于自锁，物块 A 不会往斜上方滑动。

所以，在 $\theta +\varphi_{\mathrm{sm}}\geqslant 90^{\circ}$ 时，方程④改写为

$$
a \geqslant g \tan (\theta - \varphi_ {\mathrm{sin}})
$$

物块 A 就不会在斜面上滑动。

（ii）当 $\theta -\varphi_{\mathrm{sm}} < 0$ ，即 $\mu >\tan \theta$ 时， $g\tan (\theta -\varphi_{\mathrm{sm}}) < 0$ 。这表示，当加速度为零时，物块 $A$ 不会自动滑下。在此条件下，当加速度向左时，且满足

$$
\mid a \mid \leqslant g \mid \tan (\theta - \varphi_ {\mathrm{sm}}) \mid
$$

物块 A 也不会沿斜面滑动。

（iii）本问题的最后结论为：

$$
\begin{array}{l l} {g \tan (\theta - \varphi_ {\mathrm{sm}}) \leqslant a  ,} & {\theta + \varphi_ {\mathrm{sm}} \geqslant 9 0 ^ {\circ}} \\ {g \tan (\theta - \varphi_ {\mathrm{sm}}) \leqslant a \leqslant g \tan (\theta + \varphi_ {\mathrm{sm}})  ,} & {\theta + \varphi_ {\mathrm{sm}} <   9 0 ^ {\circ}} \end{array}
$$

不管 $\tan \theta > \mu$ ，还是 $\tan \theta < \mu$ 都正确。

【例题 7-5】质量为 M 的均匀梯子，一端靠在竖直墙上，静摩擦系数为 $\mu_{1}$ 。另一端置于水平地面上，静摩擦系数为 $\mu_{2}$ 。一个质量为 m 的人沿梯缓慢往上爬，为保证人的安全，梯子应如何放置？

分析与解 为保证人的安全, 当人爬到梯顶时, 梯子应不会滑倒。

当梯子保持平衡时,梯子相对作为一体的墙和地面保持静止。当 $\theta$ 逐渐减小时,一旦发生滑动,梯子两端将同时滑动,因此,在梯子处于将滑未滑时,两接触处的静摩擦力都达到最大值。

在临界状态时受力分析如图 7-例 5 所示。梯子所受重力 Mg，人爬到梯子顶端时受重力 mg，两力平行，合力方向仍竖直向下，合力大小为 $(M + m)g$ ，作用点 D 满足

$$
m \cdot \overline {{A D}} = M \cdot \overline {{O D}}\tag{①}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3905dfee0f1b1f7909d6a25e1bf31057af8c32c439ab5c293f6dbd3461dcb723.jpg)


梯子两端 A、B 受到墙面和地面的力分别为 $F_{A}$ 、 $F_{B}$ ，它们均为支承力和最大静摩擦力的合力。 $\varphi_{1}$ 和 $\varphi_{2}$ 满足

$$
\mu_ {1} = \tan \varphi_ {1}, \quad \mu_ {2} = \tan \varphi_ {2}\tag{②}
$$

图7-例5

在此临界状态,梯子受三个力: $(M+m)g、F_{1}、F_{2}$ ,达平衡要求三力汇交于一点,即图中的P点。

利用方程①得

$$
\frac {\overline {{A D}}}{\overline {{O D}}} = \frac {M}{m}
$$

由此推得

$$
\frac {\overline {{A D}}}{\overline {{A B}}} = \frac {M}{2 (M + m)}, \quad \frac {\overline {{B D}}}{\overline {{A B}}} = \frac {M + 2 m}{2 (M + m)}
$$

即

$$
\overline {{{A B}}} = \frac {2 (M + m)}{M} \overline {{{A D}}} = \frac {2 (M + m)}{M + 2 m} \overline {{{B D}}}
$$

则

$$
\overline {{{H B}}} = \frac {2 (M + m)}{M} \overline {{{H C}}} = \frac {2 (M + m)}{M + 2 m} \overline {{{B C}}}\tag{③}
$$

再由图中几何关系写出临界状态下 $\theta$ 满足的关系：

$$
\begin{array}{r l} \tan \theta & = \frac {\overline {{H A}}}{\overline {{H B}}} = \frac {\overline {{P C}} - \overline {{P Q}}}{\overline {{H B}}} \\ & = \frac {M + 2 m}{2 (M + m)} \cdot \frac {\overline {{P C}}}{\overline {{B C}}} - \frac {M}{2 (M + m)} \cdot \frac {\overline {{P Q}}}{\overline {{H C}}} \\ & = \frac {M + 2 m}{2 (M + m)} \cdot \frac {1}{\tan \varphi_ {2}} - \frac {M}{2 (M + m)} \tan \varphi_ {1} \\ & = \frac {2 m + M (1 - \mu_ {1} \mu_ {2})}{2 \mu_ {2} (M + m)}. \end{array}\tag{④}
$$

其中已利用式③。为了保证人的安全，梯子与地面的交角 $\theta$ 应满足

$$
\frac {\pi}{2} > \theta \geqslant \arctan \left[ \frac {2 m + M \left(1 - \mu_ {1} \mu_ {2}\right)}{2 \mu_ {2} (M + m)} \right]
$$

讨论：（i）当 $m = 0$ 时，即只有梯子。没有人爬上梯子，梯子不滑倒， $\theta$ 应满足

$$
\frac {\pi}{2} > \theta \geqslant \arctan \left(\frac {1 - \mu_ {1} \mu_ {2}}{2 \mu_ {2}}\right)
$$

（ii）当 $m = 0, \mu_{1} = 0$ 时，即只有梯子，墙又光滑，梯子不滑倒， $\theta$ 应满足

$$
\frac {\pi}{2} > \theta \geqslant \arctan \frac {1}{2 \mu_ {2}}
$$

（iii）当 $\mu_{1}=0$ 时，即墙光滑，为保证人在梯子上的安全， $\theta$ 应满足

$$
\frac {\pi}{2} > \theta \geqslant \arctan \frac {2 m + M}{2 \mu_ {2} (M + m)}
$$

【例题7-6】如图7-例6(a)，有两根不可伸长的柔绳，长度分别为 $l_{1}$ 和 $l_{2}$ 。它们的下端在 $C$ 点相连接，并悬挂一质量为 $m$ 的重物。上端分别与质量可忽略的小圆环 $A, B$ 相连。圆环套在圆形水平横杆上。 $A, B$ 可在横杆上滑动，它们与横杆间的静摩擦系数分别为 $\mu_{1}$ 和 $\mu_{2}$ 。已知 $l_{1}$ 和 $l_{2}$ 的数值，且 $l_{1} < l_{2}$ 。试求 $\mu_{1}$ 和 $\mu_{2}$ 的各种取值情况下，此系统处于静力平衡时两环间的距离 $AB$ 。

分析与解 此题是 1999 年第 16 届全国中学生物理竞赛决赛题。这里利用最大静摩擦角处理。

（1）因已知 $l_{1} < l_{2}$ ，则当 $A, C$ 和重物在同一竖直线时，系统平衡。将 $B$ 沿杆右移直至 $BC$ 绳拉直，系统一直保持平衡。此种情况与 $\mu_{1}, \mu_{2}$ 的取值无关。 $AB$ 满足

$$
0 \leqslant A B \leqslant \sqrt {l _ {2} ^ {2} - l _ {1} ^ {2}}\tag{①}
$$

(2) 在 $BC$ 被拉直后, 若继续右移一极小距离 $\Delta x$ , 如图 7-例 6(b) 所示, 则绳 $BC$ 中将出现张力。 $C$ 点右移, $AC$ 将倾斜, 其中张力也将改变。(i) 若 $\mu_1 = 0, A$ 环将在 $AC$ 张力作用下滑动, 直至 $A, C, m$ 在新的竖直线保持平衡。(ii) 若 $\mu_1 \neq 0$ , 因 $BC$ 中存在张力, 若

$$
\mu_ {2} \leqslant \tan \alpha_ {2}
$$

B 环将不能停于新位置,必定滑回无张力的拉直状态。即当

$$
\mu_ {1} \neq 0, \quad \mu_ {2} \leqslant \tan \alpha_ {2} = \frac {\sqrt {l _ {2} ^ {2} - l _ {1} ^ {2}}}{l _ {1}} = \sqrt {\left(\frac {l _ {2}}{l _ {1}}\right) ^ {2} - 1}
$$

时，系统平衡位置只能是 A、C、m 在竖直线上，两环距离仍满足方程①。

(3) 当 $\mu_{1} \neq 0, \mu_{2} > \tan \alpha_{2} = \sqrt{\left(\frac{l_{2}}{l_{1}}\right)^{2} - 1}$ 时，设 $\mu_{1} = \tan \varphi_{1}, \mu_{2} = \tan \varphi_{2}, \varphi_{1}, \varphi_{2}$ 分别为环 $A$ 、环 $B$ 的最大静摩擦角。在 $B$ 向右移动过程中，有三种可能的 $AB$ 达最大的临界平衡状态：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/750df207d86db7c648e4146dc9515017192b0ff4c5190e652091fbd4d84089b1.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0c95d18609d2cd308794e584cbbae90712c286cf295d7913904c96ab919c107b.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/733ffa3fd2388c2a4afd95e0d862616cf370f94f5c6a973942a11f4f386cad6e.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/ca028b7d608a9288e3e9cde29cee9e8d005273285898ac9f1c2775e615ede723.jpg)



图7-例6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e8781821aca87c37f5e8e6bb9c5c20d663cbe7e5f2ffb5b94de35e6c6e062bc5.jpg)



(e)


1) 如图 7-例 6(c) 所示, 当 A 环达临界状态时 $(\alpha_{1}=\varphi_{1})$ , B 环还未达临界 $(\alpha_{2}<\varphi_{2})$ ;

2）如图7-例6(d)所示，当 $B$ 环达临界状态时 $(\alpha_{2} = \varphi_{2})$ ， $A$ 环还未达临界 $(\alpha_{1} <   \varphi_{1})$ 

3）如图7-例6(e)所示，环 $A, B$ 同时达临界状态 $(\alpha_{1} = \varphi_{1}, \alpha_{2} = \varphi_{2})$ 。

以上为三种可能的临界状态,再右移 B,系统将失去平衡。

分别计算两环距离的临界值。

（i）如图7-例6(c)，利用几何关系：

$$
\begin{array}{r l} {h \tan \alpha_ {1}} & {= \sqrt {l _ {1} ^ {2} - h ^ {2}} \quad \text {即} \quad h ^ {2} = \frac {l _ {1} ^ {2}}{1 + \tan^ {2} \alpha_ {1}} = \frac {l _ {1} ^ {2}}{1 + \mu_ {1} ^ {2}}} \\ {h \tan \alpha_ {2}} & {= \sqrt {l _ {1} ^ {2} - h ^ {2}} \quad \text {即} \quad h ^ {2} = \frac {l _ {2} ^ {2}}{1 + \tan^ {2} \alpha_ {2}}} \end{array}
$$

联立得

$$
1 + \tan^ {2} \alpha_ {2} = \left(\frac {l _ {2}}{l _ {1}}\right) ^ {2} (1 + \mu_ {1} ^ {2})
$$

利用 $\alpha_{2} < \varphi_{2}, \tan \alpha_{2} < \mu_{2}$ , 得

$$
\frac {l _ {2} ^ {2}}{1 + \mu_ {2} ^ {2}} <   \frac {l _ {1} ^ {2}}{1 + \mu_ {1} ^ {2}}\tag{②}
$$

因此，这第（i）种情况改写为： $\mu_{1}\neq 0,\mu_{2} > \sqrt{\left(\frac{l_{2}}{l_{1}}\right)^{2} - 1}$ ，且满足方程②，此时为使系统平衡，

$AB$ 满足

$$
\begin{array}{r l} A B & \leqslant h \tan \alpha_ {1} + h \tan \alpha_ {2} = h \left(\mu_ {1} + \sqrt {\left(\frac {l _ {2}}{l _ {1}}\right) ^ {2} (1 + \mu_ {1} ^ {2}) - 1}\right) \\ & = \frac {1}{\sqrt {1 + \mu_ {1} ^ {2}}} (l _ {1}, \mu_ {1} + \sqrt {l _ {2} ^ {2} + \mu_ {1} ^ {2} l _ {2} ^ {2} - l _ {1} ^ {2}}). \end{array}\tag{③}
$$

（ii）如图7-例6(d)，利用相同的证明，这种情况改写为： $\mu_{1}\neq 0,\mu_{2} > \sqrt{\left(\frac{l_{2}}{l_{1}}\right) - 1}$ ，且满足方程

$$
\frac {l _ {2} ^ {2}}{1 + \mu_ {2} ^ {2}} > \frac {l _ {1} ^ {2}}{1 + \mu_ {1} ^ {2}}\tag{④}
$$

根据同样的证明,此时为使系统平衡,AB 满足

$$
A B \leqslant \frac {1}{\sqrt {1 + \mu_ {2} ^ {2}}} (l _ {2} \mu_ {2} + \sqrt {l _ {1 .} ^ {2} + \mu_ {2} ^ {2} l _ {1} ^ {2} - l _ {2} ^ {2}})\tag{⑤}
$$

（iii）如图7-例6(e)，利用相同的证明，这种情况改写为： $\mu_{1}\neq 0,\mu_{2} > \sqrt{\left(\frac{l_{2}}{l_{1}}\right)^{2} - 1}$ ，且满足方程

$$
\frac {l _ {1} ^ {2}}{1 + \mu_ {1} ^ {2}} = \frac {l _ {2} ^ {2}}{1 + \mu_ {2} ^ {2}}
$$

根据同样证明,此时为使系统平衡,AB 满足

$$
A B \leqslant h (\tan \alpha_ {1} + \tan \alpha_ {2}) = h (\mu_ {1} + \mu_ {2}) = \frac {l _ {2}}{\sqrt {1 + \mu_ {2} ^ {2}}} (\mu_ {1} + \mu_ {2})
$$

或

$$
A B \leqslant \frac {l _ {1}}{\sqrt {1 + \mu_ {1} ^ {2}}} (\mu_ {1} + \mu_ {2})
$$

【例题 7-7】正截面为正方形的长方体匀质木料放在水中, 若其长边始终平行于水面, 试问:

1）木料浮在水上的平衡条件；

2）木料对称地浮在水上，且只有一条长边没于水中，讨论平衡状态的稳定性。

分析与解 1）设木料和水的密度分别为 $\rho$ 和 $\rho_0$ ，木料能浮于水上平衡的第一个条件显然是

$$
\rho <   \rho_ {0}
$$

设匀质木料长方体的正截面正方形边长为 2a，木料浸入水中部分正截面面积为 S，则木料浮于水上平衡的第二个条件显然是

$$
S = 4 a ^ {2} \frac {\rho}{\rho_ {0}}
$$

设通过匀质木料长方体中间的正截面如图 7-例 7(a) 所示, 其中 O 为木料的重心, C 为浮力中心。木料浮于水上平衡的第三个条件显然是: O 点和 C 点在同一条铅垂线上。

2) 木料对称地浮在水上,且只有一条长边浸于水中的平衡状态,如图 7-例 7(b) 所示,此

时一定满足下列关系：

$$
S <   2 a ^ {2}, \quad \rho <   \frac {\rho_ {0}}{2}\tag{①}
$$

将木料绕质心 O 作不大的顺时针偏转(以保证只有一条长边没于水中), 新的没于水中部分的浮力中心 C 如果向右偏转, 将会产生绕 O 点的逆时针回复力矩, 使木料有回复到原平衡位置的趋势, 木料的平衡是稳定平衡。如果浮心向左偏转, 将产生绕 O 点的顺时针力矩, 使木料继续作顺时针转动, 有远离平衡位置的趋势, 木料的平衡是不稳定平衡。如果 C 不偏转, 木料将继续保持平衡, 此时木料处于随遇平衡状态。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/5ca3494570b2879b35a96c8e9d6fd7a1f5c7c9d175723ea1663d3e2ca92d595b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/25200db98b2e4d5f3ffa6a7407459bdc5fa67087a2ae57c787345a46b3baf4bf.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a6062823280cfb85d8696aa9c42c90d961d10e39717ec9d4ecba2a0ee856f78f.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/386c8ccd0d4b08aa797fac778c8363179fb3d94f935e58cc66381e713092929b.jpg)



(d)



图7-例7


利用图 7-例 7(c) 讨论平衡的稳定性。图中所示位置为木料对平衡位置稍有偏离，但仍只有一条长边没于水中。其中浮力中心 C 应位于没入水中三角形三边中线的交点。

由图 7-例 7(c) 中所示, 有关系式

$$
\tan \varphi = \frac {p}{q}, \quad \tan \varphi^ {\prime} = \frac {a - \frac {q}{3}}{a - \frac {p}{3}}\tag{②}
$$

对于平衡位置有

$$
p _ {0} = q _ {0}, \quad \tan \varphi = \tan \varphi^ {\prime}, \quad \varphi = \varphi^ {\prime}\tag{③}
$$

即 C、O 在同一竖直线上。设木料顺时针作一小偏转， $p_{0}$ 、 $q_{0}$ 变为 p、q，此偏转导致

$$
p <   q
$$

由于对称性，p>q 的情况可以同样讨论。

在 p<q 的条件下, 如果浮力中心 C 向右侧偏移, 即 $\varphi^{\prime}<\varphi$ , 则原平衡位置为稳定平衡位置; 如果 C 向左偏移, 即 $\varphi^{\prime}>\varphi$ , 则原平衡位置为不稳定平衡位置; 如果 C 不偏移, 继续保持

$O, C$ 为同一竖直方向，即 $\varphi' = \varphi$ ，则原平衡位置为随遇平衡位置。分别用数学表达式写出这三种可能情况：

$$
\varphi^ {\prime} <   \varphi , \quad \text {即} \quad \tan \varphi^ {\prime} <   \tan \varphi \Rightarrow \frac {a - \frac {q}{3}}{a - \frac {p}{3}} <   \frac {p}{q} \Rightarrow (a - \frac {p}{3}) p > (a - \frac {q}{3}) q\tag{④}
$$

$$
\varphi^ {\prime} > \varphi \quad \text {即} \quad \tan \varphi^ {\prime} > \tan \varphi \Rightarrow (a - \frac {p}{3}) p <   (a - \frac {q}{3}) q\tag{⑤}
$$

$$
\varphi^ {\prime} = \varphi \quad \text {即} \quad \tan \varphi^ {\prime} = \tan \varphi \Rightarrow (a - \frac {p}{3}) p = (a - \frac {q}{3}) q\tag{⑥}
$$

这种变换的意义是由 $\varphi'$ 和 $\varphi$ 的关系作为平衡稳定性的判据，改变成用 $p, q$ 关系作为平衡稳定性的判据。为说明判据的使用，引入与式④、⑤、⑥左右边关系式相同的一个函数：

$$
y = \left(a - \frac {x}{3}\right) x, \quad x <   2 a\tag{⑦}
$$

画出 $y - x$ 曲线，如图7-例7(d)所示，这是一条抛物线，对称轴为 $x = 3a / 2$ 。

另外，式④、⑤、⑥中的 $p$ 和 $q$ 都是对平衡位置 $p_0, q_0 (p_0 = q_0)$ 的小偏移，在 $p < q$ 的条件下，写出

$$
p = p _ {0} - \Delta p, \quad q = q _ {0} + \Delta q\tag{⑧}
$$

其中 $\Delta p$ 和 $\Delta q$ 均为绝对值。

利用函数⑦,分三种情况讨论:

( i )令 $p_{0}=q_{0}=\frac{3}{2}a$ 

利用水和木料质量密度 $\rho_{0}$ 和 $\rho$ ，以及平衡条件 $S = 4a^{2}\rho/\rho_{0}$ ，给出在此种情况下 $\rho_{0}$ 和 $\rho$ 的关系，有

$$
\rho_ {0} = \frac {3 2}{9} \rho\tag{⑨}
$$

这里已利用 $S = p_0q_0 / 2 = 9a^2 /8$ 。偏转后没入水中三角形面积 $S$ 不变，所以

$$
p q = p _ {0} q _ {0}\tag{⑩}
$$

联立方程⑧和⑩，以及 $p_0 = q_0$ ，得到

$$
\Delta q = \frac {q _ {0}}{p _ {0} - \Delta p} \Delta p > \Delta p
$$

依据 $y - x$ 曲线的对称性，从 $x = \frac{3}{2} a$ 朝两侧偏离量大者 $y$ 值小，因此有

$$
\left(a - \frac {p}{3}\right) p > \left(a - \frac {q}{3}\right) q
$$

此式即关系式④,它对应于

$$
\varphi^ {\prime} <   \varphi
$$

则原平衡为稳定平衡。

(ii) 令 $p_0 = q_0 > \frac{3}{2} a$ 

同样可给出 $\rho_0$ 和 $\rho$ 的关系，有

$$
\rho_ {0} <   \frac {3 2}{9} \rho
$$

当然， $\rho_0$ 不能太小，还应满足方程①的条件：

$$
\rho_ {0} > 2 \rho
$$

依据 $y - x$ 曲线，现在的 $p_0$ 和 $q_0$ 相当于曲线上 $x$ 在 $3a / 2$ 和 $2a$ 之间， $p = p_0 - \Delta p$ 在 $p_0$ 左方， $q = q_0 + \Delta q$ 在 $q_0$ 右方，前者的 $y$ 值比 $p_0$ 处大，后者的 $y$ 值比 $q_0$ 处小（注意 $p_0 = q_0$ ），所以有

$$
\left(a - \frac {p}{3}\right) p > \left(a - \frac {q}{3}\right) q
$$

仍对应于

$$
\varphi^ {\prime} <   \varphi
$$

则原平衡为稳定平衡。

(iii) 令 $p_0 = q_0 < \frac{3}{2} a$ 

同样，对应于 $\rho_{0}$ 和 $\rho$ 的关系为

$$
\rho_ {0} > \frac {3 2}{9} \rho
$$

依据 $y - x$ 曲线，现在 $p_0$ 和 $q_0$ 相当于在曲线上 $x = 3a / 2$ 的左侧， $p = p_0 - \Delta p$ 在 $p_0$ 左方， $q = q_0 + \Delta q$ 在 $q_0$ 右方，前者的 $y$ 值比 $p_0$ 处小，后者的 $y$ 值比 $q_0$ 处大（注意 $p_0 = q_0$ ），所以有

$$
\left(a - \frac {p}{3}\right) p <   \left(a - \frac {q}{3}\right) q
$$

此式即关系式⑤,它对应于

$$
\varphi^ {\prime} > \varphi
$$

则原平衡为不稳定平衡。

所得结论归纳如下：

当 $p_0 = q_0 \geqslant 3a / 2$ ，或 $2\rho < \rho_0 \leqslant 32\rho / 9$ 时，原平衡为稳定平衡；

当 $p_0 = q_0 < 3a / 2$ ，或 $\rho_0 > 32\rho /9$ 时，原平衡为不稳定平衡。

【例题7-8】如图7-例8(a)所示，半径为 $R$ 的匀质球浮在密度分别为 $\rho_{1}$ 和 $\rho_{2}$ 的分层液体界面处。设 $\rho_{1} = \rho_{0}, \rho_{2} = 4\rho_{0}$ ，匀质球的密度 $\rho = (10 - 3\sqrt{2})\rho_{0} / 4$ 。求当球保持静止时，球心 $O$ 与分层液体界面间的距离为多大？

分析与解 设球保持静止时, 球心 O 与分层液体界面间的距离为 x 。由于 $\rho < (\rho_{1} + \rho_{2}) / 2$ , 所以球心 O 在界面以上。

如图 7-例 8(b)，利用球上、下部分密度分别为 $\rho_{1}$ 、 $\rho_{2}$ 内的球缺体积表达式

$$
V _ {1} = \frac {2}{3} \pi R ^ {2} (R + x) + \frac {1}{3} \pi x (R ^ {2} - x ^ {2})
$$

$$
V _ {2} = \frac {2}{3} \pi R ^ {2} (R - x) - \frac {1}{3} \pi x (R ^ {2} - x ^ {2})
$$

设球上部表面受到密度为 $\rho_{1}$ 的液体的向下压力为 $F_{1}$ ，利用假想的密度为 $\rho_{1}$ 的这部分球体的平衡，建立方程

$$
F _ {1} + \rho_ {1} V _ {1} g = \rho_ {1} g H \cdot \pi (R ^ {2} - x ^ {2})
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/685d7eff2f3717fe4e0b1cfdbf5ada001f0c450ed00527f41aa84118d42c6941.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/7aea9e2987498350bd693322f9a9093574af6db0f79613017ab5948bce168e90.jpg)



(b)



图7-例8


此处 $H$ 为液面至两液分界面的距离。解得

$$
F _ {1} = \rho_ {1} g \left[ \pi H \left(R ^ {2} - x ^ {2}\right) - \frac {2}{3} \pi R ^ {2} (R + x) - \frac {1}{3} \pi x \left(R ^ {2} - x ^ {2}\right) \right]
$$

设球下部表面受到密度为 $\rho_{2}$ 的液体的向上压力为 $F_{2}$ ，利用假想的密度为 $\rho_{2}$ 的这部分球体的平衡，建立方程

$$
\begin{array}{r l} F _ {2} & = \rho_ {2} V _ {2} g + \rho_ {1} g H \cdot \pi (R ^ {2} - x ^ {2}) \\ & = \rho_ {2} g \left[ \frac {2}{3} \pi R ^ {2} (R - x) - \frac {1}{3} \pi x (R ^ {2} - x ^ {2}) \right] + \rho_ {1} g H \pi (R ^ {2} - x ^ {2}) \end{array}
$$

以球作为对象,写出平衡方程

$$
F _ {2} = F _ {1} + \frac {4}{3} \pi R ^ {3} \rho g
$$

代入 $F_{1}, F_{2}$ , 整理得

$$
x ^ {3} - 3 R ^ {2} x + 2 R ^ {3} \cdot \frac {\rho_ {1} + \rho_ {2} - 2 \rho}{\rho_ {2} - \rho_ {1}} = 0
$$

代入 $\rho_{1},\rho_{2},\rho$ ，即

$$
x ^ {3} - 3 R ^ {2} x + \sqrt {2} R ^ {3} = 0
$$

改写成

$$
\begin{array}{l} x ^ {3} - 2 R ^ {2} x - R ^ {2} x + \sqrt {2} R ^ {3} = 0 \\ x (x ^ {2} - 2 R ^ {2}) - R ^ {2} (x - \sqrt {2} R) = 0 \\ (x - \sqrt {2} R) (x ^ {2} + \sqrt {2} R x - R ^ {2}) = 0 \end{array}
$$

因 $x < R$ ，所以

$$
x ^ {2} + \sqrt {2} R x - R ^ {2} = 0
$$

解出 $x > 0$ 的合理解，得

$$
x = \frac {- \sqrt {2} R + \sqrt {2 R ^ {2} + 4 R ^ {2}}}{2} = \frac {\sqrt {2}}{2} (\sqrt {3} - 1) R \approx 0. 5 2 R
$$

【例题7-9】有一半径为 $R$ 的圆柱体水平地横架在空中，有质量分别为 $m_{1}$ 和 $m_{2}(m_{1} = 2m_{2} = 2m)$ 的两个小物块(视为质点)用长为 $\pi R / 2$ 的不可伸长的柔软细线相连，成为一个系统。质点与圆柱表面的静摩擦系数 $\mu<1$ ，系统横跨在圆柱上， $m_{1}$ 在右边，细线紧贴在圆柱面上，与圆柱表面无摩擦。横截面如图 7-例 9(a) 所示。

令圆柱绕轴线沿顺时针方向极缓慢地旋转,直至柱上系统将要开始滑落。由此位置再极缓慢地沿逆时针方向转动圆柱体。问转过多大角度后,系统开始从左边滑落?(角度可用三角函数表示)

分析与解 先确定起始位置 $\theta_{1}$ 。受力分析示于图 7-例 9(b)，因细线长为 $\pi R/2$ ，两质点至圆柱中心的连线必成直角。两质点平衡方程为

$$
2 m g \cos \theta_ {1} = T + \mu N _ {1}, \quad 2 m g \sin \theta_ {1} = N _ {1}, \quad m g \cos \theta_ {1} = N _ {2}, \quad T = m g \sin \theta_ {1} + \mu N _ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3c7411d19a3cf4d9b4ecf3fd7eda9b481377f6f5d6ce6bd757fb851fb78c6db7.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3104052cdf41bfe321ea49643e42ab35fb16fb3d0f215864c0f2d45f6a7a7259.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/951715e70cea30962cc74fed7f107f5f14209233e63471c39c7386dbf73815a0.jpg)



(c)



图7-例9


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3c43f686293e7be43b183e1db62147d34b5537a8298d7b74ebe6dce28e4b860e.jpg)



(d)


解得

$$
\tan \theta_ {1} = \frac {2 - \mu}{2 \mu + 1}\tag{①}
$$

再确定末态位置 $\theta_{2}$ 。同样作受力分析，示于图 7-例 9(c)，写出两质点平衡方程

$2mg\sin\theta_{2}=N_{1},\quad2mg\cos\theta_{2}=T-\mu N_{1},\quad mg\cos\theta_{2}=N_{2},\quad mg\sin\theta_{2}=T+\mu N_{2}$ 解得

$$
\tan \theta_ {2} = \frac {2 + \mu}{1 - 2 \mu}\tag{②}
$$

对式②应加注意。依题 $\mu < 1$ ，而式②中可知，当 $\mu < 1/2$ ，无问题；当 $\mu = 1/2, \theta_2 = \pi/2$ ，也无问题；当 $\mu > 1/2$ （同时 $\mu < 1$ ）。式②为负值，前面的推导已不能成立，需重新求解末位置。这种情况 $m_1$ 的末位置已越过竖直方向， $m_2$ 将竖直悬挂。作受力分析，示于图7-例9(d)，写出两质点平衡方程

$$
2 m g \cos \theta = N _ {1}, 2 m g \sin \theta + T = \mu N _ {1}, m g = T
$$

联立得方程

$$
2 \sin \theta + 1 = 2 \mu \cos \theta
$$

两边除以 $\cos \theta$ ，再利用 $1 / \cos \theta = \sqrt{1 + \tan^2\theta}$ ，化简得方程

$$
3 \tan^ {2} \theta - 8 \mu \tan \theta + (4 \mu^ {2} - 1) = 0
$$

解得

$$
\tan \theta = \frac {4}{3} \mu - \frac {1}{3} \sqrt {4 \mu^ {2} + 3}\tag{③}
$$

此式的正确性可以间接作一验证，即 $\mu = 1 / 2$ 时， $\theta = 0$ 。

由以上式①、②、③得到结论：圆柱体转过的角度 $\Delta \theta$ 分别为：

当 $\mu = \frac{1}{2}$ 时， $\Delta \theta = \frac{\pi}{2} - \arctan \frac{3}{4} = \arctan \frac{4}{3}$ ;

当 $\mu < \frac{1}{2}$ 时， $\Delta \theta = \arctan \frac{2 + \mu}{1 - 2\mu} - \arctan \frac{2 - \mu}{1 + 2\mu}$ ;

当 $\mu >\frac{1}{2}$ (同时依题意 $\mu <  1$ )时，

$$
\begin{array}{r l} \Delta \theta & = \theta + \frac {\pi}{2} - \arctan \theta_ {1} \\ & = \frac {\pi}{2} + \arctan \left(\frac {4}{3} \mu - \frac {1}{3} \sqrt {4 \mu^ {2} + 3}\right) - \arctan \frac {2 - \mu}{1 + 2 \mu} \\ & = \arctan \frac {1 + 2 \mu}{2 - \mu} + \arctan \left(\frac {4}{3} \mu - \frac {1}{3} \sqrt {4 \mu^ {2} + 3}\right) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2ff372d06f5b9b89dc304beec19b5476c98baf3b05bce42ba31d7ef851295ab7.jpg)


【例题 7-10】许多相同的匀质板彼此堆置,每一块板都比下面的一块伸长一段,如图 7-例 10。设每块板长为 2l,求在这些板能处于平衡情况下各板伸出的极限长度。


图7-例10


分析与解 设有 n 块同长的匀质板。设想先放最高的那块板，然后逐一往下叠放。为使第一块板能平衡地放在第二块板上，第二块右端必须放在第一块板重心之右，在临界情况下，可使之恰好在重心正下方。

同理,第三块板右端必须放在第一、二块板共同重心的正下方,等等。

如图所示,各板右端的 x 坐标的极限位置分别为: $x_{1}, x_{2}, \cdots, x_{n}$ 。利用求质心的方法,依次得:

$$
\begin{array}{l} x _ {1} = l \\ x _ {2} = \frac {x _ {1} + (x _ {1} + l)}{2} = x _ {1} + \frac {1}{2} l \\ x _ {3} = \frac {2 x _ {2} + (x _ {2} + l)}{3} = x _ {2} + \frac {1}{3} l \\ \dots \dots \\ x _ {n} = \frac {(n - 1) x _ {n - 1} + (x _ {n - 1} + l)}{n} = x _ {n - 1} + \frac {1}{n} l \end{array}
$$

因此，各板伸出的极限长度依次为

$$
l, \quad \frac {1}{2} l, \quad \frac {1}{3} l, \quad \dots , \quad \frac {1}{n} l
$$

【例题7-11】三条长度分别为 $l_{1}, l_{2}, l_{3}$ 的线绳系在一重量等于 $W$ 的均匀三角形板的三个顶点上，线绳的另一端合系于一固定点 $O'$ ，三角板不在竖直平面内，如图7-例11(a)所示。试证明三条线绳中的张力分别等于 $kWl_{1}, kWl_{2}, kWl_{3}$ ，其中

$$
k = \left[ 3 (l _ {1} ^ {2} + l _ {2} ^ {2} + l _ {3} ^ {2}) - (a ^ {2} + b ^ {2} + c ^ {2}) \right] ^ {- 1 / 2}
$$

式中 $a, b, c$ 分别为三角形板的三边长，设线绳不能伸长。

分析与解 显然,系统静平衡时,三角形板的中心 O 一定位于悬挂点 $O'$ 的正下方。

为了写出三角形板的受力平衡方程,先标出三根线绳对三角形三顶点的作用力方向:

$$
l _ {1} = \overrightarrow {A O ^ {\prime}}, \quad l _ {2} = \overrightarrow {B O ^ {\prime}}, \quad l _ {3} = \overrightarrow {C O ^ {\prime}}
$$

设三线绳中张力记为

$$
\boldsymbol {F} _ {i} = \lambda_ {i} \boldsymbol {l} _ {i} (i = 1, 2, 3)\tag{①}
$$

则三角形板受力平衡方程为

$$
\boldsymbol {F} _ {1} + \boldsymbol {F} _ {2} + \boldsymbol {F} _ {3} + \boldsymbol {W} = 0\tag{②}
$$

其中令 $W = -\beta m, m = \overrightarrow{OO'}$ 。以上 $\lambda_1, \lambda_2, \lambda_3, \beta$ 均为未知常量。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/b29baf29e8511ff7a61921760e7724fba836031e3c2c9645abdb194c9f0cf725.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0b66347aed7f152c8649f3b4572681548848a0753243c93ce89f4941fc1a8149.jpg)



(b)



图7-例11


由于方程②中 $F_{1}, F_{2}, F_{3}$ 不平行，为处理方便，引进新的矢量：

$$
\overrightarrow {O A} = r _ {1}, \quad \overrightarrow {O B} = r _ {2}, \quad \overrightarrow {O C} = r _ {3}
$$

且

$$
\boldsymbol {r} _ {1} + \boldsymbol {r} _ {2} + \boldsymbol {r} _ {3} = 0\tag{③}
$$

改写 $F_{i}$ 为

$$
F _ {i} = \lambda (m - r _ {i})\tag{④}
$$

代入方程②, 得

$$
\lambda_ {1} (\boldsymbol {m} - \boldsymbol {r} _ {1}) + \lambda_ {2} (\boldsymbol {m} - \boldsymbol {r} _ {2}) + \lambda_ {3} (\boldsymbol {m} - \boldsymbol {r} _ {3}) - \beta \boldsymbol {m} = 0\tag{⑤}
$$

利用式③,改写式⑤为

$$
\left(\lambda_ {3} - \lambda_ {1}\right) r _ {1} + \left(\lambda_ {3} - \lambda_ {2}\right) r _ {2} + \left(\lambda_ {1} + \lambda_ {2} + \lambda_ {3} - \beta\right) m = 0\tag{⑥}
$$

有题给条件:三角形板不在竖直平面内,其意是 $r_{1}$ 、 $r_{2}$ 、 $m$ 不在同一平面内,即三个矢量中任意一个都不能用其余两个线性表示出来(即线性无关),或说,它们的线性组合只有在各自的系数均为零的条件下才会等于零。因此由方程⑥可以得到

即

$$
\lambda_ {3} = \lambda_ {1}, \quad \lambda_ {3} = \lambda_ {2}, \quad \lambda_ {1} + \lambda_ {2} + \lambda_ {3} = \beta
$$

$$
\left. \begin{array}{l} \lambda_ {1} = \lambda_ {2} = \lambda_ {3} = \lambda \\ \beta = 3 \lambda \end{array} \right\}\tag{⑦}
$$

由此可得

$$
W = - 3 \lambda m \Rightarrow W = 3 \lambda m \Rightarrow \lambda = \frac {W}{3 m}\tag{⑧}
$$

因此表达式①可以写成

$$
F _ {i} = \lambda_ {i} l _ {i} = \frac {1}{3 m} W l _ {i}\tag{⑨}
$$

即线绳内张力与它们各自的长度成正比,下面需证明

$$
k = \frac {1}{3 m}
$$

设 $\triangle ABC$ 三边长分别为 $a, b, c$ 。在此三边上的中线长分别为 $\rho_{a}, \rho_{b}, \rho_{c}$ 。利用图7-例11(b)，有

$$
a ^ {2} = b ^ {2} + c ^ {2} - 2 b c \cos A\tag{⑩}
$$

再利用 $\triangle AA' B$ ，有

$$
(2 \rho_ {a}) ^ {2} = b ^ {2} + c ^ {2} + 2 b c \cos A\tag{⑪}
$$

联立式⑩、⑪，得

$$
4 \rho_ {a} ^ {2} = 2 (b ^ {2} + c ^ {2}) - a ^ {2}\tag{⑫}
$$

同理可得

$$
4 \rho_ {b} ^ {2} = 2 (c ^ {2} + a ^ {2}) - b ^ {2}\tag{⑬}
$$

$$
4 \rho_ {c} ^ {2} = 2 (a ^ {2} + b ^ {2}) - c ^ {2}\tag{⑭}
$$

式⑫、⑬、⑭三式左右分别相加，得

$$
4 (\rho_ {a} ^ {2} + \rho_ {b} ^ {2} + \rho_ {c} ^ {2}) = 3 (a ^ {2} + b ^ {2} + c ^ {2})\tag{⑮}
$$

再利用图 7-例 11(a) 中几何关系, 有

$$
\begin{array}{r l} l _ {1} ^ {2} + l _ {2} ^ {2} + l _ {3} ^ {2} & = (m - r _ {1}) ^ {2} + (m - r _ {2}) ^ {2} + (m - r _ {3}) ^ {2} \\ & = 3 m ^ {2} + r _ {1} ^ {2} + r _ {2} ^ {2} + r _ {3} ^ {2} + 2 m \cdot (r _ {1} + r _ {2} + r _ {3}) \\ & = 3 m ^ {2} + \left(\frac {2}{3}\right) ^ {2} (\rho_ {a} ^ {2} + \rho_ {b} ^ {2} + \rho_ {c} ^ {2}) \end{array}
$$

代入式⑮, 得

$$
l _ {1} ^ {2} + l _ {2} ^ {2} + l _ {3} ^ {2} = 3 m ^ {2} + \frac {4}{9} \cdot \frac {3}{4} (a ^ {2} + b ^ {2} + c ^ {2}) = 3 m ^ {2} + \frac {1}{3} (a ^ {2} + b ^ {2} + c ^ {2})
$$

即

$$
9 m ^ {2} = 3 \left(l _ {1} ^ {2} + l _ {2} ^ {2} + l _ {3} ^ {2}\right) - \left(a ^ {2} + b ^ {2} + c ^ {2}\right)
$$

所以得到

$$
k = \frac {1}{3 m} = \left[ 3 (l _ {1} ^ {2} + l _ {2} ^ {2} + l _ {3} ^ {2}) - (a ^ {2} + b ^ {2} + c ^ {2}) \right] ^ {- 1 / 2}
$$

因此，依式⑨，三根线绳中的张力分别为

$$
F _ {1} = k W l _ {1}, \quad F _ {2} = k W l _ {2}, \quad F _ {3} = k W l _ {3}
$$

【例题 7-12】天梯被看成一条长度达千万层楼高的质量均匀分布的缆绳，它由一种高强度、很轻的特种材料制成，由传统的太空飞船运到太空，然后慢慢垂到地球表面。最后达到这样的状态和位置：天梯本身呈直线状；其上端指向太空，下端刚与地面接触但与地面之间无相互作用；整个天梯相对地球静止不动。如果只考虑地球对天梯的万有引力，试求此天梯的长度。已知地球半径 $R_{0}=6.37\times10^{6}m$ ，地球表面处的重力加速度 $g=9.80m/s^{2}$ 。

分析与解一 要使天梯由地面伸向太空,与地面之间无相互作用力,且相对地球静止不动,这样的天梯的下端只能位于赤道上某处,且天梯与该处地球表面垂直,并与地球同步转动。

如图7-例12所示。

下面采用质心运动定理求解。

设天梯质量线密度为 $\lambda$ ，天梯受到的地球引力的合力为

$$
F = \sum_ {i = 1} ^ {n} f _ {i} = \sum_ {R _ {0}} ^ {R _ {l}} G \frac {M \lambda \mathrm{d} r}{r ^ {2}} = G M \lambda \left(\frac {1}{R _ {0}} - \frac {1}{R _ {l}}\right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/5aeba51c903bcfafd68b734a8fb63108bdddf369ff296727ced9bda3584a0bce.jpg)


① 

图7-例12

天梯质量

$$
m = \lambda (R _ {l} - R _ {0})\tag{②}
$$

天梯质心距地心距离

$$
r _ {\mathrm{C}} = R _ {0} + \frac {R _ {l} - R _ {0}}{2}\tag{③}
$$

由质心运动定理，有

$$
F = m r _ {\mathrm{C}} \left(\frac {2 \pi}{T}\right) ^ {2}\tag{④}
$$

其中 T 为地球自转周期，联立式①、②、③、④得

$$
G M \lambda \left(\frac {1}{R _ {0}} - \frac {1}{R _ {l}}\right) = \lambda \left(R _ {l} - R _ {0}\right) \left(R _ {0} + \frac {R _ {l} - R _ {0}}{2}\right) \left(\frac {2 \pi}{T}\right) ^ {2}
$$

整理化简得

$$
\left(R _ {l} - R _ {0}\right) \left(R _ {l} ^ {2} + R _ {0} R _ {l} - \frac {G M T ^ {2}}{2 \pi^ {2} R _ {0}}\right) = 0
$$

舍去 $R_{l} = R_{0}$ 的不合理解，得

$$
R _ {l} ^ {2} + R _ {0} R _ {l} - \frac {G M T ^ {2}}{2 \pi^ {2} R _ {0}} = 0
$$

利用 $GM = R_0^2 g$ ，得

$$
R _ {l} ^ {2} + R _ {0} R _ {l} - \frac {R _ {0} g T ^ {2}}{2 \pi^ {2}} = 0\tag{⑤}
$$

从中解得合理解

$$
R _ {l} = \frac {- R _ {0} + \sqrt {R _ {0} ^ {2} + \frac {2 R _ {0} g T ^ {2}}{\pi^ {2}}}}{2}\tag{⑥}
$$

代入 $R_{0}=6.37\times10^{6}m$ 、 $T=8.64\times10^{4}s$ ，得

$$
R _ {l} = 1. 5 0 \times 1 0 ^ {8} \mathrm{m}\tag{⑦}
$$

天梯长度为

$$
L = R _ {l} - R _ {0} = 1. 4 4 \times 1 0 ^ {8} \mathrm{m}\tag{⑧}
$$

分析与解二 在地球参照系中分析。设想天梯在外力作用下向下拉一点点，由于初始时天梯处于平衡状态，只要很小的力就可以使其离开原来的平衡位置。因此在一级近似下，这个过程中外力做功等于零。从做功角度看，整条天梯的这个无限小位移等价于天梯质量为 $\Delta m$ 的一无限小部分缓慢地从顶端移到底端并发生了 $\Delta m$ 的引力势能的变化和惯性离心力势能的变化，有方程

$$
W = - G M \Delta m \left(\frac {1}{R _ {0}} - \frac {1}{R _ {l}}\right) + \left[ - \frac {1}{2} \Delta m \omega^ {2} R _ {0} ^ {2} - \left(- \frac {1}{2} \Delta m \omega^ {2} R _ {l} ^ {2}\right) \right]
$$

$$
\begin{array}{l} = - G M \Delta m \frac {R _ {l} - R _ {0}}{R _ {0} R _ {l}} + \frac {1}{2} \Delta m \omega^ {2} (R _ {l} ^ {2} - R _ {0} ^ {2}) \\ = (R _ {l} - R _ {0}) \left(\frac {- G M}{R _ {0} R _ {l}} + \frac {R _ {l} + R _ {0}}{2} \omega^ {2}\right) \Delta m = 0 \end{array}
$$

除去 $R_{l} = R_{0}$ 的不合理解，得方程

$$
\frac {G M}{R _ {0} R _ {l}} = \frac {R _ {l} + R _ {0}}{2} \left(\frac {2 \pi}{T}\right) ^ {2}
$$

再代入 $GM = R_{0}^{2}g$ ，整理得方程⑤，以下与“分析解一”相同。

【例题7-13】长为 $l$ 的匀质细直杆一端放在水平地面上，同时杆斜搁在半径为 $r$ 的匀质圆柱上，如图7-例13(a)所示。三个接触处 $A, D, B$ 处的摩擦系数均为 $\mu$ 。证明：

1）如果 $r < l\mu < \frac{1 + \mu^2}{1 - \mu^2} r$ ，则平衡时杆与地面的最大倾角

$$
\alpha = 2 \arctan \mu
$$

2）如果 $l\mu > \frac{1 + \mu^2}{1 - \mu^2} r$ ，则当平衡时最大倾角 $\alpha$ 由下列方程确定：

$$
l \cos \alpha \left(1 + \frac {1}{\mu} \tan \frac {\alpha}{2}\right) \tan \frac {\alpha}{2} = 2 r
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/95759ee04657b6ae39bbcd4a48dd8d5b359391cccc6b8627eef86d0c13c5536d.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/56bed2fcbc0f7185f9e3f09d6a6205888b9f7ead84e3ae83083215a0c6cb1296.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/49eadbe79e45f5bfda207b4fbf96b65458a377c14fa6d00611f9d84bda6b8a77.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c8a3b2bebfeb697ec73535a2a55e84f4eccedcc14bfbc089de0322ddf4216f3e.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3d32968284510bd6e4e59581ff8dd96ca05701bcf91a8a3c01172c9458bc1705.jpg)



(e)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0642abe503cf65e839308c950614ac43e8705a3ba98e2278b97248ed1982f656.jpg)



(f)



图7-例13


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2d8e0e942f97bb6cbc8d36704389d3bb82224fa3eab73caccf05f9ff36ccc6c6.jpg)



(g)


分析与解 本题系统有两个物体: 圆柱体和细直杆。

先讨论圆柱体的静平衡，以便了解平衡时圆柱体的受力情况。由图7-例13(b)知，圆柱体受三个力，由于圆柱体受到的作用在柱心的重力 G 和与地接触点 D 处受到的地面作用力 $R_{D}$ 均通过 D 点，柱体上受到的三个力欲达平衡必须汇交于一点 D。这就决定了圆柱体 B 点上受到的作用力 $R_{B}$ 必须通过 D 点。

那么作用在 D 点的 $R_{D}$ 作用力方向如何？看图 7-例 13(c)。圆柱体达静平衡，则作用在柱体上的力相对于 A 点或 O 点的力矩为零。此时 $R_{B}$ 和 $R_{D}$ 均用两个分力表示： $R_{D} = N_{D} + f_{D}, R_{B} = N_{B} + f_{B}$ 。

由于 $\sum M_{O} = 0$ ，得

$$
f _ {B} = f _ {D}
$$

由 $\sum M_A = 0$ ，得

$$
N _ {B} + G = N _ {D} \Rightarrow N _ {D} > N _ {B}
$$

由图7-例13(e)看出， $B$ 点处的摩擦角一定大于 $D$ 点处的摩擦角。在 $\mu$ 相同的条件下， $B, D$ 两接触处一旦发生滑动， $B$ 点一定先滑动；或者说，当圆柱达临界平衡状态，一定是 $B$ 处先达临界状态（将滑未滑状态）。

再讨论细直杆的静平衡。由于细直杆与外界有两个接触处 A 和 B，当系统处在临界平衡状态时，有可能 A 处先达临界状态，也有可能 B 处先达临界状态，如何讨论？在这种情况下，往往从各种临界状态中选择一个特殊的、可作比较的临界状态，先对它作出讨论，然后对其它的临界状态，分别与其比较，给出讨论。

本题系统, 选择 $A$ 、 $B$ 两接触点同时达临界平衡的那个状态作为特殊的、可作比较的临界状态。设 $\mu = \tan \varphi$ , 并利用图7-例13(f), 图中杆在 $B$ 点受到圆柱的作用力是圆柱受到杆作用力的反作用力, 其方向也通过 $D$ 点, $B$ 点处于临界状态, $\angle DBO = \beta = \varphi_{\mathrm{sm}}$ 。杆在 $A$ 点受到地面作用力方向 $AE$ 与法向 $AA'$ 交角也有 $\angle A'AE = \beta = \varphi_{\mathrm{sm}}$ 。 $\varphi_{\mathrm{sm}}$ 为对应于 $\mu$ 的最大静摩擦角。

杆在 A、B 两点作用力方向交于 E 点，因杆受力也只有三个，杆达平衡，杆受到的第三个力(重力)必通过 E 点，重力方向与杆交于 C 点，这个 C 点就是杆的重心。因此，这种特殊的临界平衡状态，必定有确定的杆长 $l_{0}$ 。利用图 7-例 13(f) 中的几何关系，有

$$
l _ {0} = 2 \overline {{{A C}}} = \frac {\overline {{{A D}}}}{\cos \alpha} = \frac {r}{\tan \frac {\alpha}{2}} \cdot \frac {1}{\cos \alpha}
$$

又有 $\alpha = 2\beta = 2\varphi_{\mathrm{sm}},\cos \alpha = \cos 2\beta = 2\cos^2\beta -1 = \frac{2}{1 + \tan^2\beta} -1 = \frac{1 - \mu^2}{1 + \mu^2}$ ，代入得

$$
l _ {0} = \frac {r}{\mu} \frac {1 + \mu^ {2}}{1 - \mu^ {2}}
$$

1) 当杆长 $l < l_0$ 时，图7-例13(f)中杆重心 $C$ 将沿杆下移至 $C_1$ ，过 $C_1$ 的竖直线将达三力汇交点 $E_1$ ，以保证杆达平衡。这时接触点 $B$ 的摩擦角仍为 $\beta = \varphi_{\mathrm{sm}}$ ，而接触点 $A$ 的摩擦角变小，所以系统平衡不会被打破。但是，考虑到杆长不能太短，以保证杆能搁在圆柱上。杆长的最小值不能小于

$$
A B = \frac {r}{\tan \frac {\alpha}{2}} = \frac {r}{\mu}
$$

所以取 $l$ 长度满足

$$
\frac {r}{\mu} <   l <   \frac {r}{\mu} \frac {1 + \mu^ {2}}{1 - \mu^ {2}}
$$

即

$$
r <   l \mu <   \frac {1 + \mu^ {2}}{1 - \mu^ {2}} r
$$

此时本题系统保持静平衡的临界状态,对应的杆与地面间的最大倾角 $\alpha = 2\beta = 2\varphi_{sm} = 2\arctan\mu$ 。

2）在图7-例13(f)中容易看出，当 $l > l_0$ 时，杆的重心将沿杆向上移动到 $C_2$ ，三力交点将变为 $E_{2}$ ，虽然这时 $B$ 点处摩擦角仍为 $\beta = \varphi_{\mathrm{sm}}$ ，但是 $A$ 点处的摩擦角变大，超过最大静摩擦角 $\varphi_{\mathrm{sm}}$ ，系统静平衡被破坏。

当杆长 $l > l_0$ 时，可能的临界平衡状态只能如图7-例13(g)所示，此时 $A$ 点处达临界接触而 $B$ 点处未达临界接触。有

$$
\alpha = 2 \theta <   2 \varphi_ {\mathrm{sm}} (\varphi_ {\mathrm{sm}} \text {为最大静摩擦角})
$$

利用图中几何关系,有

$$
\overline {{{A D}}} = \overline {{{A F}}} + \overline {{{F D}}} = \overline {{{A F}}} \left(1 + \frac {\overline {{{F D}}}}{\overline {{{A F}}}}\right)
$$

其中

$$
\overline {{{A D}}} = \frac {r}{\tan \frac {\alpha}{2}}, \quad \overline {{{A F}}} = \overline {{{A C}}} \cos \alpha = \frac {l}{2} \cos \alpha , \quad \frac {\overline {{{F D}}}}{\overline {{{A F}}}} = \frac {\overline {{{F D}}}}{\overline {{{E F}}}} \cdot \frac {\overline {{{E F}}}}{\overline {{{A F}}}} = \frac {\tan \theta}{\tan \varphi_ {\mathrm{sm}}} = \frac {1}{\mu} \tan \frac {\alpha}{2}
$$

代入几何关系

$$
{\frac {r}{\tan {\frac {\alpha}{2}}}} = {\frac {l}{2}} \cos \alpha \left(1 + {\frac {1}{\mu}} \tan {\frac {\alpha}{2}}\right)
$$

得到

$$
l \cos \alpha \left(1 + \frac {1}{\mu} \tan \frac {\alpha}{2}\right) \tan \frac {\alpha}{2} = 2 r
$$

这就是当杆长满足

$$
l \mu > \frac {1 + \mu^ {2}}{1 - \mu^ {2}} r
$$

条件时杆与地面最大倾角 $\alpha$ 所满足的方程。

## 习题7

7-1 半径为 R、质量为 $M_{1}$ 的均匀圆球与质量为 $M_{2}$ 的重物 E 分别用细绳 AD 和 ACE 悬挂于 A 点，并处于平衡，如图 7-习 1 所示。已知悬点 A 到球心 O 的距离为 L，不考虑绳的质量和绳与球的摩擦，试求悬挂圆球的绳 AD 与竖直方向 AB 的夹角 $\theta$ 。

7-2 如图 7-习 2 所示, 三根相同的轻杆用光滑铰链连接并固定在位于同一水平线上的 A、B 两点。A、B 间的距离是杆长的 2 倍, 铰链 C 上悬挂一质量为 m 的重物。问为使杆 CD保持水平,在铰链 D 上应施的最小力应为多大?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/62fb2405ff0acc657a77e0e559dffa99d5db852c8ecd7f749de181c7cb450917.jpg)



图7-习1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/59fd71698f271245e9bdcd0adc73a9eb52aeb17e0a11c7d78f12f9327da92990.jpg)



图7-习2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/84986744ac653f7e087e6208740f3885d0a550831fd7265a8b256a3b610beab9.jpg)



图7-习3


7-3 相同的两个匀质光滑球 A 和 B 由两根相同长度的绳悬于固定点 O。两球同时又支持一个等重的匀质光滑球 C，且两根绳不与 C 接触，如图 7-习 3 所示。试求平衡时，绳与竖直线间的夹角 $\alpha$ 和球 A 与球 C 球心连线与竖直线夹角 $\beta$ 之间应满足的关系。

7-4 许多相同的正三角形板,彼此使其一边平行地彼此叠放,每一块板都比下面一块板伸出一段。求在这些叠放着的板能处于平衡的情况下,各伸出段的极限长度。设三角形边长为 a。

7-5 如图 7-习 5 所示, 两个相同的均质圆柱半径各为 r, 重量均为 P, 置于水平面上。它们的中心用不可伸长的绳子相连, 绳长为 2r, 初始时绳中张力为零。在两圆柱上放了半径为 R、重为 Q 的第三个均质圆柱。求:

1) 绳子张力；

2）圆柱对水平面的压力；

3）圆柱间彼此的压力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/796efbe81cdcca58503e8e1d9e6e98c7a3bb03715ac41e48041ebc99786ac4ef.jpg)



图7-习5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a0e79aad27815eff57f3386892ab9b41db26d40e74c375b20c6c2e6e65622494.jpg)



图7-习6


7-6 如图 7-习 6 所示, 两个相同的光滑半球, 半径都为 $r$ , 重量均为 $Q/2$ , 两半球球心相距 $b$ , 放在静摩擦系数 $\mu = 1/2$ 的水平面上。在两半球上放半径为 $r$ 、重为 $Q$ 的球。三球心在同一竖直面内。求在平衡状态下两半球球心间距离 $b$ 的最大值。

7-7 如图 7-习 7 所示, 两木板 AO 和 BO 用铰链连接在 O 点。两板间放有均质圆柱, 其轴线 $O_{1}$ 平行于铰链的轴线; 这两轴线都是水平的, 并在同一铅垂面内。由于 A 点和 B 点作用两个相等而反向的水平力 P, 使木板紧压圆柱。已知圆柱的重量为 Q, 半径为 r; 圆柱对木板的摩擦系数为 $\mu; \angle AOB = 2\alpha; AB = a$ ，问力 $P$ 的数值应适合何种条件，圆柱方能处于平衡？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/4ad0a48d5a72d9e0b012fcf75ea8ae2410940308def473646bc7eddab875fd02.jpg)



图7-习7


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f1ddf7f85c9ca74ff7e1ccc781c296e56f0aca153c73368828800983adf95562.jpg)



图7-习8


7-8 如图 7-习 8 所示, 一根质量为 $m$ 、长为 $l$ 、粗细均匀的匀质木棍, 其两端用两段平行的、相同的、可移动的细圆棒 $A$ 、 $B$ 水平地支撑着。设木棍与细圆棒之间的静摩擦系数为 $\mu_{\mathrm{s}}$ 、动摩擦系数为 $\mu_{\mathrm{k}}$ 。今缓慢地移动 $A$ 、 $B$ , 使木棍在细圆棒 $A$ 或 $B$ 上滑动, 最后在木棍的质心会合。求在此过程中移动 $A$ 、 $B$ 做了多少功? (已知 $\mu_{\mathrm{k}} / \mu_{\mathrm{s}} = k < 1$ )

7-9 如图 7-习 9 所示, 三个完全相同的小球, 重均为 G, 半径均为 R = 10 厘米, 匀质板 AB 长 l = 100 厘米, 重 2G, 板 A 端用光滑铰链固定在竖直墙上, 板 B 端用细绳水平拉住, 板与墙之间夹角为 $60^{\circ}$ 。设所有接触面间均无摩擦, 试求水平绳中张力 T。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/5f5db6e38b7ff184a3fc0b3b192649fed35052e5c04874816b5273ca7a81e05d.jpg)



图7-习9


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a5231835963d10c4c722e577e25d0e37e777ea5c366e92dcf5058841188fdac4.jpg)



图7-习10


7-10 如图 7-习 10 所示,有一木板可绕其下端的水平轴转动,转轴位于一竖直墙上。开始时,木板与墙面的夹角为 $15^{\circ}$ ,在夹角中放一正圆柱形木棍,截面半径为 $r$ ,在木板外侧加一力 $F$ 使其保持平衡,在木棍端面上画一竖直向上的箭头,已知木棍与墙面之间和木棍与木板之间的静摩擦系数分别为 $\mu_{1}=1.00,\mu_{2}=1/\sqrt{3}\approx0.577$ 。若板缓慢地减小所加的力 $F$ ,使夹角 $\theta$ 慢慢地增大,木棍下落,问当夹角 $\theta$ 张到 $60^{\circ}$ 时,木棍端面上的箭头指向什么方向?

7-11 如图 7-习 11 所示,两根位于竖直平面内的均质棒的底端彼此相靠地搁在光滑地板上,其上端分别靠在一竖直而光滑的墙上,其重量分别为 $P_{1}$ 和 $P_{2}$ 。求平衡时两棒的水平倾角 $\alpha_{1}$ 与 $\alpha_{2}$ 的关系。

7-12 如图 7-习 12 所示, 杆 AB 用两条水平绳 AD 和 BC 维持在倾斜位置, 杆一端 A 倚在墙上, 绳 AD 在墙面内。杆另一端 B 搁在水平地面上, A 点和 C 点在墙面的同一竖直线上,绳 BC 在水平地面上。已知杆 AB 的质量 M=8 千克， $\angle ABC=\angle BCE=60^{\circ}$ ，杆与水平地面和墙面的摩擦忽略不计。试求两绳中张力 $T_{A}$ 和 $T_{B}$ ，两平面对杆的正压力 $N_{A}$ 和 $N_{B}$ 。（取 g=10 米/秒 $^{2}$ ）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8be7271806d86b37374b818b589d4b920db00d8f7a413df1892c8492658075c3.jpg)



图7-习11


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8330386dd95298d1ee4d7ffdf831c3b85bdcbca9c9dfff143c8ca6530aa6fb97.jpg)



图7-习12


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/15b3124dc373ee86c65d31168789c37fa746265f2c316b1353e9722f9cb12b59.jpg)



图7-习13


7-13 如图 7-习 13 所示, 有一均质杆 AB, A 端放在粗糙的水平地面上, B 端则用绳拉住。设杆与地面的摩擦系数为 $\mu$ , 杆与地面的交角 $\alpha = 45^{\circ}$ , 问当用力拉住的绳子与水平线夹角 $\varphi$ 多大时, 杆开始向右滑动?

7-14 两根长 $2l$ 、线密度相同的均质细棒以光滑铰链 $C$ 连接两棒端点，架在一个半径为 $r$ ，其轴为水平的光滑圆柱上，两棒在垂直于圆柱轴的竖直平面内保持平衡。试求两棒之间的夹角 $\varphi$ 满足的关系式。

7-15 1) 如图 7-习 15 所示, 长 $2l$ 重 $P$ 的均匀棒在铅垂平面内处于平衡状态, 其两端靠在相互垂直的两光滑斜面上。已知一个斜面与水平面交 $\alpha$ 角, 求棒与水平方向所成的角 $\theta_{1}$ 以及 $AO$ 的距离。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/08861d7782f5d09ab388b9b876679bbf31bc523b7b6a05c21eefabc29eb7329c.jpg)


2) 若各接触面的摩擦角均为 $\varphi$ ，求平衡时 AB 杆与斜面 BO 的交角 $\theta_{2}$ 。

图7-习15

7-16 五根质量与长度均相同的匀质细棍用质量与线度均可

忽略的光滑铰链两两首尾相接连成一个五边形,今将其一个顶点悬挂在天花板下,试求平衡时此五边形的五个顶角。又若在最下边的细棍中点再悬挂一重物,能否使五根细棍形成一个等腰三角形?

7-17 如图 7-习 17 所示, 在木地板上竖一梯子, 梯子两臂 AB 和 AC 的中点用绳 ED 连接起来，绳子不可伸长。在绳中张力超过 $F = 98$ 牛顿时，绳子将被拉断。如果在铰接处的梯子顶点站着一个质量 $M = 70$ 千克的人，梯子对地板的摩擦系数为 $\mu = 0.65$ ，试计算梯子两臂的张角多大时，绳子将被拉断。设力的分布是对称的，梯子质量可以忽略。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/ff0828ae98f5f4a7529f52268670f931be577a9680ce55aadbc669d1e1294208.jpg)



图7-习17


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2e095fd9389875aaecbcc8cec871747e26fc5ec4c0105bec13bd002716357cd1.jpg)



图7-习18


7-18 如图 7-习 18 所示,有一质量为 m=50 千克的杆,竖立在水平地面上,杆与地面的最大静摩擦系数为 $\mu=0.3$ 。杆的上端被固定在地面上的绳索拉住,绳与杆的夹角 $\theta=30^{\circ}$ 。

1) 若以水平力 $F$ 作用在杆上, 作用点到地面的距离 $h$ 为杆长 $L$ 的 $2/5$ , 要使杆不滑倒, 则力 $F$ 最大不能超过多少?

2）若将作用点移到 $h = \frac{4}{5} L$ 处时，情况如何？

7-19 如图 7-习 19 所示, 两根完全相同的匀质杆 OA 和 AB, 长度均为 l, 重量均为 Q。两杆光滑铰接于 A, 杆 OA 的另一端又铰接于固定点 O, 杆 AB 的 B 端则搁在地板上。当 OA 与竖直线成 $\alpha$ 角, AB 与水平线成 $\beta$ 角时, 此系统正好要开始向左滑动。试求地板对杆 AB 的静摩擦系数 $\mu$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/24946b95fd8f87d0a0bcf594611e6d9f7d2c97effa9f92a8c6879ef6b1647f36.jpg)



图7-习19


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/6dfe3040af7464dc60249cb432639a01524a5dd70b3514450063f3f4d7777ab5.jpg)



$\left| \leftarrow 4 \text{ 米} \rightarrow \right| \leftarrow 4 \text{ 米} \rightarrow \left| \leftarrow 4 \text{ 米} \rightarrow \right|$



图7-习20


7-20 有一桥桁架,如图 7-习 20 所示。试求杆 GE、GC、EC 上受的力,并指出每根杆受到的是拉力还是压力。设 D 处轮子与地摩擦可略,桁架本身重可略而不计。

7-21 如图 7-习 21 所示, 一架匀质梯子, 重为 P, 长为 2l, 上端靠在光滑墙上, 下端置于粗糙地面上。梯与地面间的摩擦系数为 $\mu$ 。体重为 $P_{1}$ 的人攀登到距梯下端 h 的地方, 梯与水平面交角为 $\varphi$ 。问为使梯子不滑动, $\mu$ 、 $\varphi$ 、h 各应满足什么条件?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/007e35ea22e2a88de8b09caf5a07e2ddeb0cfd26ae656b058a2dfc59afba34f9.jpg)



图7-习21


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0abb2a024f5b901d06c0c23b6a891a6f642146615bf97f32901f2c44539b6013.jpg)



图7-习22


7-22 如图 7-习 22 所示, 用一根细线悬挂一根长为 $l_{0}$ 的均匀细木杆, 置于足够大的水桶内水平面上方。当水桶缓慢上升时, 细木杆逐渐浸入水中。当木杆浸入水中超过一定深度 $l$ 时, 木杆开始倾斜, 求 $l$ 多大? 已知木杆的质量密度为 $\rho$ , 水的质量密度为 $\rho_{0}$ , 且 $\rho < \rho_{0}$ 。

7-23 半径为 R 的刚性球固定在水平桌面上, 有一个质量为 M 的圆环状均匀弹性细绳圈, 原长 $2\pi a, a = R/2$ , 绳圈的弹性系数为 k 。将绳圈水平放置在球上, 并使其在重力作用下保持在一个水平静力平衡位置。忽略摩擦。

1）设平衡时绳圈长 $2\pi b, b = \sqrt{2} a$ ，求弹性系数 $k$ （用 $M, R$ 及重力加速度 $g$ 表示）；

2）设 $k = \frac{Mg}{2\pi^2R}$ ，求绳圈的最后平衡位置及长度。

7-24 装有水的容器内浮着一块冰，冰用细线拴住，如图 7-习 24 所示，线中张力 F = 10

牛顿。容器横截面积 S=100 厘米 $^{2}$ 。如果冰溶解，容器中水面变化多少？

7-25 一个均匀的大球浮在水面上, 其表面的四分之一露出水面。求此球材料的密度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1c2e773c753664c9053bef1631fbeaa88904786191be875ee8c2754c455cdb93.jpg)


7-26 石质水库底有一边长为 $a = 2$ 米的立方体，其材料密度是水密度的7倍。现在想用一装置把立方体从水库底提上来，该装置采用吸盘的原理，如图7-习26所示，即把一边长为 $a$ 的正方形吸盘紧扣在立方体的上表面，抽走吸盘内的空气直至压强 $p = 0$ 。问能不能借助这个装置把立方体慢慢拉到水面？如果不能，在什么深度立方体脱离吸盘？已知大气压强 $p_0 = 10^5$ 帕， $g = 10$ 米/秒²， $\rho_{\text{水}} = 10^3$ 千克/米³。


图7-习24


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/76567c90d445a3c13e054c139e30d4aed0947e025a0cbb6ccd68ba47ba7c474f.jpg)



图7-习26


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/646ae5e534e977b4569d6beb26c40af6a37c4ef86c08f273d2b8bc366cb446cf.jpg)



图7-习27


7-27 一个质量为 $m$ 的碗，反扣在装满水的较大密闭容器底部。碗的形状是半径为 $R$ 、高也为 $R$ 的圆柱，再挖出一个半径同样是 $R$ 的半球形空穴，如图7-习27所示。在空穴里充满水银。水银密度为 $\rho_1$ ，水密度为 $\rho$ ，碗密度为 $\rho_0$ 。将水从容器里慢慢地抽出，试确定：

1) 在水柱高度 $h$ 为何值时，碗内水银开始从它的下边流出来？

2) 假定从容器里把水全部抽出, 空穴里水银的高度 $h_{1}$ 为多少?

7-28 两光滑墙面相互垂直。在墙面 B 上离墙面 A 距离 s 处，有一光滑的钉子。将一长度为 2l、质量为 M 的均匀杆的一端抵在墙 A 上，杆身斜置于钉子上。使杆位于垂直于墙面 A 的竖直平面内。求平衡时杆与水平面所成的角 $\theta$ 。

7-29 在质量为 $m$ ，边长为 $a$ 的正方形板的一个顶点上系一根绳，绳的长度也是 $a$ ，其另一端与光滑墙面相连。把板的另一顶点靠在墙上，使绳与板平面处在同一与墙面垂直的竖直平面内，如图 7-习 29 所示。求平衡时绳中张力。

7-30 长为 $2a$ 、重为 $P$ 的匀质直杆 $AB$ 倚放在水平面上及半径为 $r$ 的固定圆柱面上，如图7-习30所示。杆与水平面及圆柱面之间的摩擦系数均为 $\mu$ ，杆与圆柱轴线保持垂直。求能使直杆处于平衡状态的最大 $\alpha$ 角。

7-31 一个干净的大玻璃缸里的水形成一个透镜形状,如图 7-习 31 所示。计算凹透镜中心和边缘的高度差 h 。已知水的表面张力系数 $\gamma=0.037N/m$ 。设水与玻璃间完全浸润。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1cdbf1ad2b0f414e55bf43d1dbeeb83541c1eab8a2842e18d6c165e91ffcf90d.jpg)



图7-习29


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1f4f127d08a78254f64edcc1055c83f832dea918c624979c74720602b19fd47d.jpg)



图7-习30


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/ba653cb47bc1969224c7c722f4bc7ad8a52fd9e7e27fd9cf843c537c8719d094.jpg)



图7-习31


7-32 如图 7-习 32 所示, 正方形轻质刚性水平桌面由四条完全相同的轻质细桌腿 1、2、3、4 支撑于桌角 A、B、C、D 处, 桌腿竖直立在水平的粗糙刚性地面上。已知桌腿受力后将产生微小弹性形变。现于桌面中心点 O 至桌角 A 的连线 OA 上某点 P 施加一竖直向下的力 F, 令 $\overline{OP}/\overline{OA}=c$ , 求桌面对桌腿 1 的压力 $F_{1}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/05026d594d64cf46b5ebd2c1d31f518060dbb1bd8e7f4b65f99fa1ede089bba3.jpg)



图7-习32


## 第8章 振动

本章研究质点的机械振动,它是牛顿第二定律的应用。为什么把振动单列一章进行详细研究呢?

学习物理学,通常把课程分成一系列科目,如力学、电磁学、原子物理、量子力学等等。但是,有一个值得注意的事实:在物理学的不同领域,或不同科目中,往往出现相同的数学方程。这就导致,不同的运动动力学过程,存在着某些类似的运动形态。例如,声波的传播与光波的传播就是这样。因此,对一个领域中某种现象的深入研究有利于扩大到对另一些领域的了解。这一章将要讨论的机械振动,就属于这种情况。

我们研究弹簧上物体的运动,或小幅摆动的单摆,或别的简谐振动装置,实际上我们是在研究一种方程,这种方程在物理学或其它学科中反复出现:电路中电荷的振荡,音叉的振动,原子发出可见光时原子内电子的类似振荡;甚至,调节温度的恒温器伺服系统的操作过程,以及树林中啄木鸟和虫子的数量服从的动态变化等等,都存在一个彼此相似的方程式。这就是我们要详细研究机械振动的原因。

简谐振动是最简单的机械振动,任何一个复杂的振动都可以处理成许多简谐振动的合成。只要了解了简谐振动,也就能了解一切振动。鉴于此,我们在本章讨论的振动,主要是简谐振动,而且多是一维简谐振动。

## 8.1 简谐振动的判定

一个质点的运动是否为一维简谐振动,我们通常采用如下各种判定方法:

(1) 如果一个质点在运动中所受的合外力是一个简谐力

$$
F = - k x\tag{8.1}
$$

即，合外力的大小与位移成正比，方向与位移方向相反，那么我们称这个质点的运动是简谐振动。比例系数 $k$ 称为弹簧系数，或称倔强系数。

(2) 如果一个质点的运动方程有如下形式

$$
x = A \cos (\omega t + \varphi)\tag{8.2}
$$

即，质点的位移随时间的变化是一个简谐函数，显然此质点的运动为简谐振动。

(3) 如果一个质点的动力学方程可以写成

$$
a + \omega^ {2} x = 0\tag{8.3}
$$

其中 $\omega^{2}$ 为正的实数，则质点的运动是一个简谐振动。

(4) 如果质点在运动过程中具有形式为 $(kx^{2}/2)$ 的势能，且

$$
\frac {1}{2} m v ^ {2} + \frac {1}{2} k x ^ {2} = E\tag{8.4}
$$

其中 $v = \lim_{\Delta t\to 0}\frac{\Delta x}{\Delta t}$ ，则质点的运动必为简谐振动。

应该说明：

（i）以上各判定简谐振动的方法是完全等价的。

（ii）以上各表达式中 x 既可以是线量(线位移)，又可是角量(角位移)，对应的速度可以是线速度或角速度，对应的加速度可以是线加速度或角加速度。

下面分别讨论。

## 8.1.1 简谐振动的第一个判定方法——弹性力判定法

根据弹性力表达式(8.1)，容易判定 $F = -kx^{3}$ 不是弹性力，质点在此合力作用下不会作简谐振动。尽管此力属回复力，但不是弹性回复力，它与位移的三次方成正比。那么

$$
F = - k x + G\tag{8.5}
$$

(其中 G 为常量)是不是弹性力？它与式(8.1)的弹性力有何不同？

把式(8.5)改写为

$$
F = - k x + G = - k \left(x - \frac {G}{k}\right) = - k X
$$

这说明此力的形式与式(8.1)相同, 是一个弹性力, 因为它与位移 X 成正比, 方向与 X 方向相反。不同的是平衡点作了移动, 由原来 x = 0 移到 x = G/k 。一个常见的例子是, 竖直悬挂的弹簧下挂一重物, 物体受弹力和常力(重力)的共同作用, 此系统是一个谐振动系统。

值得提请注意的是,当用能量关系处理问题时,如果弹性势能的计算是从弹簧的自然长度作起点考虑位移大小,那么重力势能必须考虑。如果弹性势能的计算是从弹簧的弹力和重力共同作用的平衡点(即新的平衡点)作起点考虑位移大小,那么新势能已经计及重力势能。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3e8d04cf3a4d935086cf6eff1d90ffb56d6e510de8e61c6769a231c5a3d5a74d.jpg)


再看一个例子,如图 8-1 所示,一个水平放置的简谐振子,如果物块与水平面间有摩擦,设滑动摩擦系数和静摩擦系数均为 $\mu$ 。那么这个系统的运动是不是简谐运动?

图8-1

从长时间而言,这个系统中物块的振幅将越来越小,显然不能把长时间的运动(指能产生多个来回往复运动)称为简谐运动。如果开始时把物

块向右拉离平衡位置，并有足够大的位移(在弹性限度内)，那么，当释放此物，让其从右向左运动，此段运动中物块受到的合力为

$$
F _ {1} = - k x + \mu m g\tag{8.6}
$$

它是弹力与常力之和,应该说这是一个弹性力,这段运动是简谐运动。如果此物从左边向右边运动时,物块所受合力变为

$$
F _ {2} = - k x - \mu m g\tag{8.7}
$$

它也是弹力与常力之和,这一段运动也是简谐运动。两者不同的是, $F_{1}$ 作用下物体的简谐运动平衡点在

$$
x _ {1} = \frac {\mu m g}{k}\tag{8.8}
$$

$F_{2}$ 作用下物体的简谐运动平衡点在

$$
x _ {2} = - \frac {\mu m g}{k}\tag{8.9}
$$

物体在来回运动中，交替改变平衡点，由 $x_{1} \rightarrow x_{2} \rightarrow x_{1} \rightarrow \cdots$ ，在平衡点的不断变化中，振幅越来

越小，直至停止运动。

【练习8-1】在一个很轻的细皮筋上竖直悬挂一个小锤，因而使皮筋伸长了 $\Delta x_0 = 10$ 厘米。把小锤从平衡位置竖直方向挪开一小位移，计算这个小锤竖直小振动的周期。假定皮筋作用在小锤上的力可用下式表示：

$$
\boldsymbol {F} = - k _ {1} \Delta x - k _ {2} (\Delta x) ^ {3}.
$$

此处 $\Delta x$ 表示皮筋的长度比原长的增加值，而常数 $k_{1}$ 和 $k_{2}$ 的值分别为

$$
k _ {1} = 2 9 4 (\text { 牛   顿 } / \text { 米 }), \quad k _ {2} = 9 8 0 0 (\text { 牛   顿 } / \text { 米 } ^ {3})
$$

分析与解 设小锤离平衡位置的小位移为 $\xi$ ，则悬挂小锤的皮筋长度比原长的增加值为

$$
\Delta x = \Delta x _ {0} + \xi
$$

小锤受重力和皮筋作用力的共同作用,其合力为

$$
\begin{array}{r l} & {F = m g - k _ {1} (\Delta x _ {0} + \xi) - k _ {2} (\Delta x _ {0} + \xi) ^ {3}} \\ & {\quad = m g - k _ {1} \Delta x _ {0} - k _ {2} (\Delta x _ {0}) ^ {3} - [ k _ {1} + 3 k _ {2} (\Delta x _ {0}) ^ {2} ] \xi - 3 k _ {2} \Delta x _ {0} \cdot \xi^ {2} - k _ {2} \xi^ {3}} \end{array}
$$

对于小位移，可把式中含 $\xi^{2}$ 和 $\xi^{3}$ 的项忽略。再利用平衡位置受力平衡的条件

$$
m g = k _ {1} \Delta x _ {0} + k _ {2} (\Delta x _ {0}) ^ {3}
$$

合力 $F$ 改写为

$$
\boldsymbol {F} = - \left[ k _ {1} + 3 k _ {2} (\Delta x _ {0}) ^ {2} \right] \boldsymbol {\xi}
$$

这是一个与小位移 $\xi$ 成正比、方向与位移方向相反的弹性力，所以系统作简谐运动。运动圆频率 $\omega$ 满足

$$
\omega^ {2} = \frac {k _ {1} + 3 k _ {2} (\Delta x _ {0}) ^ {2}}{m}
$$

其中 m 为小锤质量。因题文中 m 未给出，应从平衡条件求出

$$
m = \frac {k _ {1} \Delta x _ {0} + k _ {2} (\Delta x _ {0}) ^ {3}}{g}
$$

因此，系统简谐运动周期为

$$
T = 2 \pi \sqrt {\frac {k _ {1} \Delta x _ {0} + k _ {2} (\Delta x _ {0}) ^ {3}}{g [ k _ {1} + 3 k _ {2} (\Delta x _ {0}) ^ {2} ]}}
$$

代入各项数据,得

$$
T = 0. 5 2 (\text { 秒 })
$$

【练习8-2】如图8-练2所示，一根弹性系数为 $k$ 的轻弹簧，一端系在天花板上，另一端系一厚度为 $b$ 、质量为 $M$ 的木块，竖直悬挂平衡时的竖直位置在 $O$ 点。有一质量为 $m$ 的子弹以 $v_{0}$ 速度竖直向上射向木块，子弹或射入木块，或穿透木块。在子弹射入或穿透木块过程中，受到木块的阻力为一常量 $F$ 。试求木块第一次向上运动过程中速度可能达到的最大值，以及相应的子弹速度 $v_{0}$ 应满足的条件。

已知子弹进入木块内不会引起木块质量的变化,重力不计,且有

$$
k b \geqslant 2 F, \quad \frac {m}{M} \geqslant \frac {5}{4}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/eeb63ace59560a51ca2e64c390f046df456de8f3daf3a4a5d47babea4e183a45.jpg)


分析与解 当子弹进入木块以后, 子弹将以不变的力 F 作用在木块上。若木块在达到最大速度之前, 此力 F 并不消失(即子弹一直处在木块内的相

图8-练2

对运动状态), 木块上受到两个力的作用: 弹力和子弹给予木块的力 $F$ 。由于 $F$ 为常力, 所以木块仍将作竖直方向的简谐振动。又因为弹力的平衡位置在 $O$ 点, 所以另加的恒力 $F$ 将会把平衡位置上移至 $O'$ 点, $O$ 和 $O'$ 之间距离满足

$$
\overline {{O O ^ {\prime}}} = \frac {F}{k}\tag{①}
$$

题文所求木块第一次向上运动过程中速度可能达到的最大值 $v_{max}$ ，就是木块在新平衡位置 $O'$ 处的速度值。依照木块绕 $O'$ 点振动应满足的能量关系

$$
\frac {1}{2} k \overline {{O O ^ {\prime 2}}} = \frac {1}{2} M v _ {\max} ^ {2}
$$

解得

$$
v _ {\max} = \sqrt {\frac {k}{M}} \overline {{{O O ^ {\prime}}}} = \frac {F}{\sqrt {k M}}\tag{②}
$$

以上结论是基于:木块达 $O^{\prime}$ 之前, 子弹一直处于在木块内运动之中。若子弹速度过小, 木块未达 $O^{\prime}$ 点, 子弹已停在木块内; 或者, 若子弹速度过大, 木块未达 $O^{\prime}$ 点, 子弹已穿透木块。以上情况均不能使木块达到上述可能达到的最大速率 $v_{max}$ 。

为了确定子弹初速 $v_{0}$ ，先求出木块自开始向上运动到 $O'$ 所经历的时间

$$
t = \frac {1}{4} T = \frac {1}{4} \cdot 2 \pi \sqrt {\frac {M}{k}} = \frac {\pi}{2} \sqrt {\frac {M}{k}}\tag{③}
$$

首先，子弹的初速必须足够大，即

$$
v _ {0} - a _ {m} t \geqslant v _ {\max}
$$

其中 $a_{m} = F / m$ ，为子弹进入木块中作匀减速运动的加速度绝对值。则 $v_{0}$ 应满足

$$
v _ {0} \geqslant v _ {\max} + a _ {m} t
$$

代入式②、③等，得

$$
v _ {0} \geqslant \frac {F}{\sqrt {k M}} + \frac {\pi F}{2 m} \sqrt {\frac {M}{k}}\tag{④}
$$

其次，子弹的初速度不能过大，即在 $t$ 时间内的位移不能超过 $\overline{OO'} + b$ ，即

$$
v _ {0} t - \frac {1}{2} a _ {m} t ^ {2} \leqslant \overline {{{O O ^ {\prime}}}} + b
$$

得

$$
v _ {0} \leqslant \frac {\overline {{{O O ^ {\prime}}}} + b}{t} + \frac {1}{2} a _ {m} t
$$

代入式①、②、③，整理得

$$
v _ {0} \leqslant \frac {8 m F + 8 m k b + M F \pi^ {2}}{4 \pi m \sqrt {k M}}\tag{⑤}
$$

因此， $v_{0}$ 有解的条件为

$$
\frac {F}{\sqrt {k M}} + \frac {\pi F}{2 m} \sqrt {\frac {M}{k}} \leqslant \frac {8 m F + 8 m k b + M F \pi^ {2}}{4 \pi m \sqrt {k M}}
$$

整理后得

$$
8 m F - M F \pi^ {2} + 8 m k b - 4 \pi m F \geqslant 0\tag{⑥}
$$

根据题文给的条件 $kb \geqslant 2F$ ，有

$$
8 m k b > 4 \pi m F\tag{⑦}
$$

根据题文给的另一条件 $\frac{m}{M} \geqslant \frac{5}{4}$ , 有

$$
8 m F > M F \pi^ {2}\tag{⑧}
$$

由式⑦、⑧，可以判定式⑥成立。所以子弹初速 $v_{0}$ 应满足的条件为

$$
\frac {F}{\sqrt {k M}} + \frac {\pi F}{2 m} \sqrt {\frac {M}{k}} \leqslant v _ {0} \leqslant \frac {8 m F + 8 m k b + \pi^ {2} M F}{4 m \pi \sqrt {k M}}
$$

而木块可于 $O'$ 处达最大可能速度为式②。

【练习8-3】一根未被固定的质量为 $m$ 的匀质弹簧，在作用其一端的恒力 $F$ 作用下沿光滑水平面运动。若将此弹簧一端固定在天花板上悬挂起来，则弹簧此时长度比运动时短。如图8-练3所示。为使弹簧长度与恒力 $F$ 作用下水平运动时相等，问在弹簧下端应挂质量 $M$ 为多少的重物？

分析与解 因弹簧有质量,在恒力作用下,虽一端未被固定,仍会有伸长。但由于弹簧各处张力不同,伸长也不均匀。因匀质弹簧质量均匀变化,张力也均匀变化(线性变化),其总伸长量相当于弹簧受到平均张力 F/2 时的伸长量,即

$$
\frac {F}{2} = k \Delta l\tag{①}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/389ac9ce20897a5f9a2b73dcb08cdab37460ba2d4777793361c17e0392c4ace1.jpg)


弹簧竖直悬挂时,由于自身有质量,将有伸长。弹簧在自身重力作用下,弹簧中的张力是均匀变化的,各部分伸长也将均匀变化。同样可以利用平均张力(mg/2)作用下计算伸长量,即

图8-练3

$$
\frac {1}{2} m g = k \Delta l ^ {\prime}
$$

依题意， $\Delta l^{\prime}<\Delta l$ ，再加质量为M的物体后，如果伸长量变为 $\Delta l$ ，则有关系

$$
\frac {1}{2} m g + M g = k \Delta l\tag{②}
$$

联立式①、②，得

$$
M = \frac {1}{2 g} (F - m g)
$$

## 8.1.2 简谐振动的第二个判定方法——运动方程判定法

简谐运动,顾名思义,其运动方程为一简谐函数

$$
x = A \cos (\omega t + \varphi)
$$

其中 $\omega$ 是圆频率,也称固有圆频率,由系统本身决定,与初始条件无关。振幅 A 和初相位 $\varphi$ 由初始条件决定。 $\omega t + \varphi$ 称为 t 时刻的相位。

简谐运动是一个不均匀运动,既不是匀速运动,也不是匀加速运动。如果存在一种方法,借助于均匀的运动可以把这种不均匀运动(简谐运动)描述出来,那是最好不过了。由于人们对圆周运动的了解,很容易想到可以用均匀的圆周运动(匀速圆周运动)来描述简谐运动,这就是通常采用的参考圆法,或称旋转矢量法。

我们把谐振动的振幅 A 作为矢量 A 的大小, A 的原点与 x 轴坐标原点重合, 然后以圆频率作为不变的角速度, 自初相位 $\varphi$ 处开始逆时针旋转, 那么矢量 A 在旋转时, 其端点在 x 轴上投影点的运动就是一个振幅为 A、初相角为 $\varphi$ 的简谐振动。图 8-2 中分别画出了位移、速度、加速度在旋转矢量图中的表示, 表达式分别为

$$
x = A \cos (\omega t + \varphi)\tag{8.10}
$$

$$
v = - \omega A \sin (\omega t + \varphi)\tag{8.11}
$$

$$
a = - \omega^ {2} A \cos (\omega t + \varphi)\tag{8.12}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1ddae400e89ac0e08a0255bca775f57a209ff877e327ff0ff05d41461ab1ab9d.jpg)



(a) $x = A\cos (\omega t + \varphi)$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/024b803687bbd21f8d702b03a52de53282dc44d02763ba6defa341c9d4566fd9.jpg)



(b) $v = -\omega A \sin (\omega t + \varphi)$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/5db6bbba0253e1af4e320cdfe11e749367a72f2a9880881392def813affbb830.jpg)



(c) $a = \omega^2 A\cos (\omega t + \varphi)$



图8-2


容易看出，速度振幅、加速度振幅分别为

$$
v _ {m} = \omega A\tag{8.13}
$$

$$
a _ {m} = \omega^ {2} A\tag{8.14}
$$

前面已提及，振幅 $A$ 和初相角 $\varphi$ 由初始条件确定。设 $t = 0$ 时， $x(0) = x_0, v(0) = v_0$ ，代入方程(8.10)、(8.11)，得

$$
x _ {0} = A \cos \varphi , v _ {0} = - \omega A \sin \varphi
$$

解得

$$
A = \sqrt {x _ {0} ^ {2} + \left(\frac {v _ {0}}{\omega}\right) ^ {\frac {2}{\omega}}}\tag{8.15}
$$

$$
\tan \varphi = - \frac {v _ {0}}{\omega x _ {0}}\tag{8.16}
$$

这里提请注意,有人把关系式(8.16)改写为

$$
\varphi = \arctan \left(- \frac {v _ {0}}{\omega x _ {0}}\right)\tag{8.17}
$$

而表达式(8.16)和(8.17)中， $\varphi$ 的取值范围不同，前者 $\varphi$ 在 $(- \pi, \pi)$ 内，后者 $\varphi$ 在 $(- \pi / 2, \pi / 2)$ 内。因此，通常不能用式(8.17)表示 $\varphi$ 。其次，表达式(8.16)，应该有两个 $\varphi$ 值满足条件，然后从两个 $\varphi$ 中判定其中之一满足问题需要。而表达式(8.17)只有一个 $\varphi$ 值满足条件，但有可能不满足问题的需要。为了能正确应用表达式(8.17)，只需在建立 $x$ 坐标（ $x$ 轴取向）时，使 $x_0 > 0$ 就可以了。因为 $x_0 > 0$ ，其初相角必定在第I或第IV象限内。

很有意思,我们可以从式(8.10)和(8.11),而不需由高等数学,推得两个数学关系式

$$
\Delta \cos \theta = - \sin \theta \Delta \theta\tag{8.18}
$$

$$
\Delta \sin \theta = \cos \theta \Delta \theta\tag{8.19}
$$

请读者自行给出证明。

简谐运动还可以用 x-t 图表示。如果已知运动方程

$$
x = A \cos (\omega t + \varphi)
$$

由方程中参量求出运动周期

$$
T = \frac {2 \pi}{\omega}
$$

然后依图8-3画出右边矩形，此矩形长、宽分别为 $T$ 和 $2A$ ，如图分成8小块，以及标出时间轴正向。然后在矩形中画上余弦函数的一个周期。至此， $A$ 和 $\omega$ 均已确定，为得到 $x - t$ 图只需选择适当的 $x$ 轴，使初相角等于 $\varphi$ 。方法如下：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/9568d2f9d586aa97abddd06aa7acf747f96c1a8322450bfa73082a44cf7cd61b.jpg)



图8-3


在时间 $t$ 轴的左侧延长线上取一点作为圆心，以 $A$ 为半径作一个圆，过圆心向上为 $x$ 轴。由 $x$ 轴逆时针方向旋转 $\varphi$ 角，画矢径 $A$ ，过 $A$ 的端点、平行于 $t$ 轴作直线交右图中曲线，得两个交点 $P$ 和 $Q$ 。右图中的 $x$ 轴必过 $P$ 点或 $Q$ 点。为判定 $x$ 轴究竟过其中哪一点，可由左图 $A$ 矢量下一时刻在 $x$ 轴上投影值变大或变小确定。图8-3中 $A$ 端点在 $x$ 轴投影值将渐小，所以右图中应取 $P$ 点。过 $P$ 点垂直于 $t$ 轴的直线就是 $x$ 轴。在此 $x - t$ 平面上的这段余弦曲线就是简谐振动方程 $x = A\cos (\omega t + \varphi)$ 的 $x - t$ 图。图中只画出一个周期，其它周期可以延伸得到。

如果已知 $x - t$ 图的曲线, 要求写出运动方程, 可以由已知的 $x - t$ 曲线图, 取出一个周期, 再依上面分析的方法, 不难给出运动方程。

## 8.1.3 简谐振动的第三个判定方法——动力学方程判定法

式(8.3)是由动力学方程加上弹性力表达式直接推得。我们知道,方程

$$
a + \omega^ {2} x = 0
$$

中圆频率 $\omega$ 由系统确定。因此，在不知道初始条件的情况下，可以从这个方程直接得到系统的运动周期

$$
T = \frac {2 \pi}{\omega}\tag{8.20}
$$

这个周期也称系统的固有振动周期。我们早已熟知，谐振子的振动周期和单摆小摆动周期分别为

$$
T = 2 \pi \sqrt {\frac {m}{k}}\tag{8.21}
$$

$$
T = 2 \pi \sqrt {\frac {l}{g}}\tag{8.22}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f5bbcff5f35c2f4773550e0f94f3aea2b963afc6d7fa865b22ab9b6e23d96d63.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/33908e5588da430781a129026179725e763118daf35480d302bab28b88b3f39f.jpg)



(b)


我们举一个例子,如图 8-4(a) 所示为一个比重计。设比重计质量为 m, 所在液体的质量密度为 $\rho$ , 平衡时在截面积为 S 的等截面玻璃杆上与液面相平处作一标记。建立 x 坐标, 原点在液面处, 竖直向上为 x 轴正向。假设比重计在上下振动时, 除了浮力外液体不产生其它阻力。讨论比重计上下振动是一个什么运动, 其周期为多大。

图8-4

设比重计在上下振动运动中某一时刻如图 8-4(b) 所示, 杆上标记的位置坐标为 x 。与平衡时重力和浮力相抵作比较, 比

重计所受重力未变，浮力减小了，减小量为 $\rho Sxg$ ，因此，此时合力向下。写出动力学方程

$$
m a = - \rho S x g
$$

改写为

$$
a + \frac {\rho g S}{m} x = 0\tag{8.23}
$$

与方程(8.3)相比知道

$$
\omega^ {2} = \frac {\rho g S}{m}\tag{8.24}
$$

由此方程知，比重计上下运动为简谐振动，振动周期为

$$
T = \frac {2 \pi}{\omega} = 2 \pi \sqrt {\frac {m}{\rho g S}}\tag{8.25}
$$

显然，由受力表达式 $F = -\rho S g x$ 也可以判定比重计的上下运动是简谐振动。

【练习8-4】一个大容器中装有互不相溶的两种液体，它们的密度分别为 $\rho_{1}$ 和 $\rho_{2}$ ( $\rho_{1} < \rho_{2}$ )。现让一长为 $L$ 、密度为 $(\rho_{1} + \rho_{2}) / 2$ 的均匀木棍，竖直地放在上面的液体内，其下端离两液体分界面的距离为 $3L / 4$ ，由静止开始下落。试计算木棍到达最低处所需的时间。假定由于木棍运动而产生的液体阻力可以忽略不计，且两液体都足够深，保证木棍始终都在液体内部运动，既未露出液面，也未与容器底相碰。

分析与解 木棍从静止开始下落,直至达最低处的运动,可以分段进行讨论。

1）木棍由静止开始下落，直至棍下端抵达两液界面。这一阶段，木棍在密度为 $\rho_{1}$ 的液体中竖直向下运动。木棍受到重力 $(\rho_{1} + \rho_{2})LSg / 2$ ，受到浮力 $\rho_{1}LSg$ ，其中 $S$ 为木棍横截面积。应用牛顿定律，求得木棍下落加速度为

$$
a _ {1} = \frac {1}{\frac {1}{2} (\rho_ {1} + \rho_ {2}) L S} \left[ \frac {1}{2} \left(\rho_ {1} + \rho_ {2}\right) L S g - \rho_ {1} L S g \right] = \frac {\rho_ {2} - \rho_ {1}}{\rho_ {2} + \rho_ {1}} g\tag{①}
$$

木棍下落 3L/4 时，棍下端抵达两液界面，设所需时间为 $t_{1}$ ，则 $t_{1}$ 满足

$$
\frac {3}{4} L = \frac {1}{2} a _ {1} t _ {1} ^ {2}\tag{②}
$$

$$
t _ {1} = \sqrt {\frac {3 (\rho_ {2} + \rho_ {1}) L}{2 (\rho_ {2} - \rho_ {1}) g}}\tag{③}
$$

2）木棍下端进入密度为 $\rho_{2}$ 的下面液体后，用 $L^{\prime}$ 表示木棍在上面液体中的长度。此时木棍受到重力不变，仍为 $(\rho_{1} + \rho_{2})LSg / 2$ ，浮力为 $\rho_{1}L^{\prime}Sg + \rho_{2}(L - L^{\prime})Sg$ 。当 $L^{\prime} = L$ 时，浮力小于重力；当 $L^{\prime} = 0$ 时，浮力大于重力，可见有一个 $L^{\prime} = L_{0}^{\prime}$ ，使木棍受到的合力为零。这个 $L_0^\prime$ 满足

$$
\frac {1}{2} \left(\rho_ {1} + \rho_ {2}\right) L S g = \rho_ {1} L _ {0} ^ {\prime} S g + \rho_ {2} \left(L - L _ {0} ^ {\prime}\right) S g\tag{④}
$$

解得

$$
L _ {0} ^ {\prime} = \frac {L}{2}\tag{⑤}
$$

即木棍中点处于两液交界处时，木棍受力平衡。

取一坐标,其原点位于两液交界面上,竖直向上为 z 轴正向。当木棍中点的坐标 z=0 时,木棍受合力为零。当木棍中点坐标为 z 时,木棍受合力为

$$
\begin{array}{r l} & - \frac {1}{2} (\rho_ {1} + \rho_ {2}) L S g + \left[ \rho_ {1} \left(\frac {L}{2} + z\right) S g + \rho_ {2} \left(\frac {L}{2} - z\right) S g \right] \\ & = - (\rho_ {2} - \rho_ {1}) S g z \\ & = - k z \end{array}\tag{⑥}
$$

这个合力是准弹性力。式中

$$
k = \left(\rho_ {2} - \rho_ {1}\right) S g\tag{⑦}
$$

木棍在这一阶段的运动方程是一个谐振动方程

$$
- k z = \frac {1}{2} \left(\rho_ {1} + \rho_ {2}\right) L S a _ {z}
$$

即

$$
\begin{array}{l} a _ {z} + \omega^ {2} z = 0 \\ \omega^ {2} = \frac {2 k}{(\rho_ {1} + \rho_ {2}) L S} = \frac {2 (\rho_ {2} - \rho_ {1}) g}{(\rho_ {2} + \rho_ {1}) L} \end{array}\tag{⑧}
$$

得谐振动周期

$$
T = 2 \pi \sqrt {\frac {(\rho_ {2} + \rho_ {1}) L}{2 (\rho_ {2} - \rho_ {1}) g}}\tag{⑨}
$$

应该提请注意,为保证木棍受力为准弹性力,只限于木棍与两液界面相截,且截面不变的情况,即木棍应同时在两液中运动。因此,在木棍下端未达两液界面或木棍上端向下运动中已离界面的运动不属简谐运动。

为确定木棍同时在两液体中运动时间,必须考察木棍这段不满一个周期的简谐运动。先求振动振幅 A。

木棍下端刚进入下面液体时,即刚进入简谐运动状态时,木棍中点的初始位移 $z_{0}=L/2$ , 初始速度

$$
v _ {0} = a _ {1} t _ {1}\tag{⑩}
$$

利用 $A^2 = z_0^2 + v_0^2 / \omega^2$ 得到

$$
A = L\tag{⑪}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1e8b9e357b20034661c5f8378d896970046e79379cbb5b7bda1a396d10a56c3a.jpg)


如图8-练4所示，木棍下端由两液界面向下运动到上端抵达界面，相当于木棍中心由 $z =$ 


图8-练4


$L / 2$ 到 $z = -L / 2$ 。由图中知， $\theta = 30^{\circ}$ ，所以木棍经历的时间等于一个周期的1/6，即

$$
t _ {2} = \frac {1}{6} T = \frac {\pi}{3} \sqrt {\frac {\left(\rho_ {2} + \rho_ {1}\right) L}{2 \left(\rho_ {2} - \rho_ {1}\right) g}}\tag{⑫}
$$

3）从木棍全部浸入下面液体开始，受力情况的分析和1)中类似，只是浮力大于重力，所作的运动为匀减速运动，加速度值与 $a_{1}$ 一样大小，速度由v变到0。其过程正好相反。所用时间

$$
t _ {3} = t _ {1}\tag{⑬}
$$

4）总时间为

$$
t = t _ {1} + t _ {2} + t _ {3} = \frac {6 \sqrt {6} + \sqrt {2} \pi}{6} \sqrt {\frac {\left(\rho_ {2} + \rho_ {1}\right) L}{\left(\rho_ {2} - \rho_ {1}\right) g}}\tag{⑭}
$$

【练习8-5】如图8-练5(a)所示，质量为 $m$ 的均匀木板对称地放在两个滚柱上。两滚柱轴线间的距离 $l$ ，其中一个和板的滑动摩擦系数为 $\mu$ ，而另一个和板无摩擦。用一个弹性系数为 $k$ 的弹簧将板连接在竖直墙壁上。当板处于平衡位置时，弹簧处于自然长度，木板中心点位于两滚柱之间中点。令不光滑的滚柱快速旋转起来。问摩擦系数 $\mu$ 为多大时，可以作简谐振动？振动频率多大？

分析与解 滚柱未转动时木板弹簧系统处于静平衡状态。设此时木板中心点为 x 轴坐标原点。当木板相对此平衡位置有位移 x 时，木板水平方向受力有：弹力 - kx，滚柱（其中有摩擦的一个滚柱）和木板间的摩擦力。

讨论滚柱对木板的摩擦力，再建立方程。

先确定木板在位移 x 时，左、右两滚柱对木板的支承力 $N_{左}$ 、 $N_{右}$ [示于图 8-练 5(b) 中]，有

$$
N _ {\text {左}} + N _ {\text {右}} = m g, \quad N _ {\text {左}} \left(\frac {l}{2} + x\right) = N _ {\text {右}} \left(\frac {l}{2} - x\right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c4b62bd6b8a3092360acd6f80a6bdcae040d1f6fd875b019dda935b0b9a5cd41.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/34db0f0c585ceb900ea07535e8325342dac0a2edb0fe8bf977a19bdda0aec6da.jpg)



(b)



图8-练5


解得

$$
N _ {\text {右}} = \frac {1}{2} m g + \frac {m g}{l} x, N _ {\text {左}} = \frac {1}{2} m g - \frac {m g}{l} x
$$

由于题中未给定哪个滚柱转动(有摩擦)，以及怎样转动，必须分别加以讨论。左、右两滚柱分别按顺、逆时针转动情况下的摩擦力表达式为

$$
f _ {\text {左}} ^ {\text {顺}} = \mu N _ {\text {左}} = \frac {1}{2} \mu m g - \frac {\mu m g}{l} x, f _ {\text {右}} ^ {\text {顺}} = \mu N _ {\text {右}} = \frac {1}{2} \mu m g + \frac {\mu m g}{l} x
$$

$$
f _ {\text {左}} ^ {\text {逆}} = - \mu N _ {\text {左}} = - \frac {1}{2} \mu m g + \frac {\mu m g}{l} x, f _ {\text {右}} ^ {\text {逆}} = - \mu N _ {\text {右}} = - \frac {1}{2} \mu m g - \frac {\mu m g}{l} x
$$

在确定木板的运动是否为简谐运动以及简谐运动频率时, 常力(与位移 x 无关的常力) 只改变平衡位置, 可以不加考虑。因此, 以上四种情况下的摩擦力归纳起来可以只考虑两种摩擦力:

$$
- \frac {\mu m g}{l} x, \quad \frac {\mu m g}{l} x
$$

前者由左滚柱顺时针旋转或右滚柱逆时针旋转产生,后者由左滚柱逆时针旋转或右滚柱顺时针旋转产生。因此,在去除常力的条件下,木板的动力学方程为

$$
m a _ {x} = - k x \pm \mu \frac {m g}{l} x = - \left(k \mp \frac {\mu m g}{l}\right) x
$$

结论 1) 在不光滑左轮顺时针旋转或不光滑右轮逆时针旋转时, 无论 $\mu$ 为何值 (当然 $\mu > 0$ ), 都将作简谐振动, 振动频率为

$$
\omega_ {1} = \sqrt {\frac {k}{m} + \frac {\mu g}{l}}
$$

2）如果上述旋转反向，只有在

$$
k - \frac {\mu m g}{l} > 0 \quad \text {即} \quad \mu <   \frac {k l}{m g}
$$

时，才作简谐振动，振动频率为

$$
\omega_ {2} = \sqrt {\frac {k}{m} - \frac {\mu g}{l}}
$$

【练习8-6】有一质量为 $m$ 的小球，串在竖直放置的不动的半径为 $R$ 的光滑圆环上，并用一根倔强系数为 $k$ ，原长也是 $R$ 的弹簧连接，弹簧的另一端固定在圆环最高点 $A$ 上。若小球从与 $A$ 点相距为原长（即 $R$ )的 $B$ 点静止地下滑，如图8-练6所示。

1）要使小球不能通过圆环最低点时，弹簧的倔强系数 k 应满足什么条件？

2) 若 $k = mg / R$ ，求在小球下滑过程中对圆环的压力。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c45c1726d67ddfd7f2484b61a77cd9357496a4782524c82c48c16bc613d806b9.jpg)


分析与解 1) 小球沿光滑圆环下滑的过程中, 只有重力和弹力做功, 所以机械能守恒。为求小球不能通过圆环最低点 C 时, k 满足的条件, 可求小球达 C 点且速度为零的临界状态的 k 值。

图8-练6

小球从 B 点静止下滑，抵达 C 点又静止，动能不变，弹性势能转换成重力势能，即

$$
m g (2 R - R \cos 6 0 ^ {\circ}) = \frac {1}{2} k (2 R - R) ^ {2}
$$

解得

$$
k = \frac {3 m g}{R}\tag{①}
$$

由此可知，当 $k \geqslant 3mg/R$ 时，小球不能通过圆环最低点 C。

2）我们可以通过小球的运动，求出环对小球的作用力，然后得到小球对环的作用力。

仍利用小球在运动中满足机械能守恒定律。设小球滑到圆环上任意一点 D 时，速度大小为 v，弹簧与竖直方向夹角为 $\theta$ 。联系 B、D 点两状态，写出机械能守恒方程

$$
m g \left[ (2 R - R \cos 6 0 ^ {\circ}) - (R - R \cos 2 \theta) \right] = \frac {1}{2} m v ^ {2} + \frac {1}{2} k (2 R \cos \theta - R) ^ {2}
$$

其中 $k = mg / R$ 。由此式解得小球在 $D$ 点的速度 $\pmb{v}$ 满足

$$
v ^ {2} = 2 g R (2 \cos \theta - 1)\tag{②}
$$

利用小球在圆环上运动的法向动力学方程

$$
N + F \cos \theta - m g \cos 2 \theta = \frac {m v ^ {2}}{R}\tag{③}
$$

其中 F 为弹力, 表达为

$$
F = k (2 R \cos \theta - R) = m g (2 \cos \theta - 1)\tag{④}
$$

联立方程②、③、④，解得环对小球作用力

$$
\begin{array}{r l} N & = \frac {m v ^ {2}}{R} + m g \cos 2 \theta - F \cos \theta \\ & = 2 m g (2 \cos \theta - 1) + m g (2 \cos^ {2} \theta - 1) - m g (2 \cos^ {2} \theta - \cos \theta) \\ & = m g (5 \cos \theta - 3) \end{array}\tag{⑤}
$$

根据牛顿第三定律，小球运动中对圆环的作用力 $N^{\prime}$ 的大小等于 $N$ ，方向与 $N$ 相反。

讨论（i）由结论式⑤可知：当 $\cos \theta_0 = 3 / 5$ 时， $\theta_0 \approx 53.1^\circ, N = 0$ ；当 $\theta < \theta_0$ 时， $N > 0$ ，即 $N$ 方向指向圆心， $N'$ 离开圆心；当 $\theta > \theta_0$ 时， $N < 0$ ，即 $N$ 方向离开圆心， $N'$ 指向圆心。

（ii）由于系统的对称性以及 $k = mg / R < 3mg / R$ ，即弹簧较软，小球将滑过 $C$ 点，在另一半圆环作对称运动。当 $\theta = 0$ 时，即 $C$ 点，速度最大， $v_{\max} = \sqrt{2gR}$ ，同时 $N$ 也取最大， $N_{\max}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e7223eb6dbb9fc9dbbb839b56d394a472c9ca253c9eedfe3cf5332f31525eb8e.jpg)


=2mg; 当 $\theta=60^{\circ}$ 时, 那小球在 B 点及其对称点, 速度为零。


图8-练7


【练习8-7】三个等质量物块静止地放在光滑平面上，排成一直线， $m_{1} = m_{2} = m_{3} = m$ ，其中 $m_{2}$ 和 $m_{3}$ 用弹性系数为 $k$ 的弹簧相连，并保持自然长度（如图8-练7所示）。当 $m_{1}$ 以速度 $\pmb{v}$ 与 $m_{2}$ 相碰后(完全非弹性碰撞)，求：

1) 物块 $m_{3}$ 的最大动能；

2) 物块 $m_{2}$ 的最小动能；

3) 当 $m_{1}$ 、 $m_{2}$ 、 $m_{3}$ 以相同速度前进时弹簧的压缩量 $\Delta l$ 。

分析与解 $m_{1}$ 、 $m_{2}$ 作完全非弹性碰撞后瞬间， $m_{1}$ 、 $m_{2}$ 的共同速度

$$
u _ {1 2} = \frac {1}{2} v
$$

$m_{3}$ 仍处于静止状态。由此求得质心速度

$$
v _ {\mathrm{C}} = \frac {1}{3} v
$$

注意,此时弹簧还保持自然长度。设此长度为 $l_{0}$ , 则此瞬间质心离 $(m_{1} + m_{2})$ 为 $l_{0}/3$ , 离 $m_{3}$ 为 $2l_{0}/3$ 。由于系统不受水平方向外力, 所以质心将以 $v_{c}$ 作匀速运动。与此同时, 在质心系中 $(m_{1} + m_{2})$ 将在 $l_{0}/3$ 作为自然长度的那段弹簧的弹性力作用下作简谐振动, $m_{3}$ 将在 $2l_{0}/3$ 作为自然长度的另一段弹簧的弹性力作用下作简谐振动。

碰后瞬间， $(m_{1} + m_{2})$ 相对质心的速度

$$
u _ {1 2} ^ {\prime} = \frac {1}{2} v - \frac {1}{3} v = \frac {1}{6} v
$$

$m_{3}$ 相对质心的速度

$$
u _ {3} ^ {\prime} = - \frac {1}{3} v
$$

这两个速度值(取绝对值)都是相对质心的最大速度值,因为它们是弹簧没有伸长或压缩时的速度值。因此,很容易得到1)、2)中的结论:

1） $m_{3}$ 的最大动能为 $\frac{1}{2} m\left(\frac{1}{3} v + \frac{1}{3} v\right)^2 = \frac{2}{9} mv^2$ 

2） $m_{2}$ 的最小动能为 $\frac{1}{2} m\left(\frac{1}{3} v - \frac{1}{6} v\right)^2 = \frac{1}{72} mv^2$ 

3) 由于系统质心速度 $v_{\mathrm{C}} = v / 3$ 不变，所以若 $m_{1}, m_{2}, m_{3}$ 以相同速度前进，其速度也必为 $v / 3$ 。系统此时总动能为

$$
\frac {1}{2} (3 m) \left(\frac {1}{3} v\right) ^ {2} = \frac {1}{6} m v ^ {2}
$$

这个动能也就是系统质心动能。而系统的初始动能为 $mv^{2}/2$ 。在 $m_{1}$ 、 $m_{2}$ 作完全非弹性碰撞中损失的机械能为

$$
\frac {1}{2} m v ^ {2} - \frac {1}{2} (2 m) \left(\frac {1}{2} v\right) ^ {2} = \frac {1}{4} m v ^ {2}
$$

由能量关系

$$
\frac {1}{2} m v ^ {2} = \frac {1}{4} m v ^ {2} + \frac {1}{6} m v ^ {2} + \frac {1}{2} k (\Delta l) ^ {2}
$$

其中 $\Delta l$ 为三质点速度相同时的弹簧压缩量, 解得

$$
\Delta l = \sqrt {\frac {m}{6 k}} \cdot v
$$

【练习8-8】一摆钟，在北京走时准确，求移至上海后一昼夜的走时误差是多少？设摆钟可视为单摆，北京的重力加速度 $g_{1} = 9.800$ 米/秒²，上海的重力加速度 $g_{2} = 9.794$ 米/秒²。

分析与解 设钟摆的摆长为 L，摆钟放在北京的振动周期

$$
T _ {1} = 2 \pi \sqrt {\frac {l}{g _ {1}}}
$$

一昼夜时间 $t = 24 \times 3600$ 秒，全振动次数

$$
N _ {1} = \frac {t}{T _ {1}} = \frac {t}{2 \pi} \sqrt {\frac {g _ {1}}{L}}
$$

摆钟移至上海后，摆动周期

$$
T _ {2} = 2 \pi \sqrt {\frac {L}{g _ {2}}}
$$

一昼夜全振动次数

$$
N _ {2} = \frac {t}{T _ {2}} = \frac {t}{2 \pi} \sqrt {\frac {g _ {2}}{L}}
$$

因为 $g_{1}>g_{2}$ ，所以 $N_{1}>N_{2}$ 。摆钟移至上海后在一昼夜之内减少的全振动次数为

$$
\Delta N = N _ {1} - N _ {2} = \frac {t}{2 \pi} \left(\sqrt {\frac {g _ {1}}{L}} - \sqrt {\frac {g _ {2}}{L}}\right)
$$

经一昼夜，走时误差为

$$
\begin{array}{r l} \Delta t & = \Delta N \cdot T _ {1} = \frac {t}{2 \pi} \left(\sqrt {\frac {g _ {1}}{L}} - \sqrt {\frac {g _ {2}}{L}}\right) \cdot 2 \pi \sqrt {\frac {L}{g _ {1}}} = t \left(1 - \sqrt {\frac {g _ {2}}{g _ {1}}}\right) \\ & = 2 4 \times 3 6 0 0 \left(1 - \sqrt {\frac {9 . 7 9 4}{9 . 8 0 0}}\right) = 2 6. 5 (\text {秒}) \end{array}
$$

即移至上海后，钟摆一昼夜约慢26.5秒。

## 8.1.4 简谐振动的第四个判定方法——能量判定法

我们以弹簧振子为例，写出机械能守恒表达式。振子的动能和势能分别为

$$
E _ {\mathrm{k}} = \frac {1}{2} m v ^ {2} = \frac {1}{2} m \omega^ {2} A ^ {2} \sin^ {2} (\omega t + \varphi)\tag{8.26}
$$

$$
E _ {\mathrm{p}} = \frac {1}{2} k x ^ {2} = \frac {1}{2} k A ^ {2} \cos^ {2} (\omega t + \varphi)\tag{8.27}
$$

利用 $k = m\omega^{2}$ ，得弹簧振子的总机械能为

$$
E = E _ {\mathrm{k}} + E _ {\mathrm{p}} = \frac {1}{2} m \omega^ {2} A ^ {2}\tag{8.28}
$$

总机械能为一个不随时间变化的常量。即，弹簧振子的机械能守恒。如图 8-5 所示。其值与振幅平方成正比，与角频率平方成正比。

通常，在解题时，弹簧振子的机械能写成：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2a8186ba79b26bff39bf06da5bb2738c268d0f97959f05b8d67c1f548ecf8e82.jpg)



图8-5


(1) 动能为零时的最大势能

$$
E = \frac {1}{2} k A ^ {2}\tag{8.29}
$$

(2) 势能为零时的最大动能

$$
E = \frac {1}{2} m v _ {\mathrm{m}} ^ {2} = \frac {1}{2} m \omega^ {2} A ^ {2}\tag{8.30}
$$

(3) 运动中机械能守恒

$$
E = \frac {1}{2} m v ^ {2} + \frac {1}{2} k x ^ {2}\tag{8.31}
$$

而且,我们把式(8.31)作为系统是否作简谐运动的判定式。由此式可以立即得到系统固有圆频率

$$
\omega^ {2} = \frac {k}{m}\tag{8.32}
$$

对于谐振子，x 和 v 分别代表线位移和线速度，m 和 k 分别代表振子的质量和弹簧的弹性系数。对于其它的弹性系统，x 和 v 可以是代表角位移和角速度，也可以是别的对应物理量。我们将在题目中看到具体实例。

【练习8-9】悬挂在同一高度的两根不可伸长的轻质绳，绳长均为 $l$ ，下面挂一质量为 $M$ 的光滑匀质薄平板。平板中央有一质量为 $m$ 的光滑小木块。开始系统处于静止悬挂状态，两绳互相平行。如图8-练9(a)所示。而后在两绳平面内给平板一个小的水平速度 $v_{0}$ ，此板即作小角摆动。求小摆动的周期。（提示：当 $\theta$ 很小时，有近似式 $\sin \theta \approx \theta, \cos \theta \approx 1 - \theta^2 / 2$ ）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c1323950793017fa81f3e7d9643cd9cbb26f582ee7088d76e8812ccd6c47c9d7.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/33bd61454d8ddcb70a8af3942cac7eafac2128d365ece232e9013e11672ea2ac.jpg)



(b)



图8-练9


分析与解 此系统在运动中除重力做功外, 其它外力均不做功, m 和 M 间的内力也不做功, 所以系统是一个机械能守恒的保守系统。

又由于 m 和 M 间无水平力, 所以 M 在摆动时, m 只作上、下运动, 而且 m 的上、下运动速度与 M 的竖直运动速度分量相等。

M 在摆动中, 由于绳长相等, M 只作平动, M 的运动可用 M 上的一点代表(刚体平动时, 刚体上所有质点的运动状态相同)。

利用图 8-练 9(b) 写出系统在运动中的动能和势能。系统动能为

$$
E _ {\mathrm{k}} = \frac {1}{2} M v ^ {2} + \frac {1}{2} m (v \sin \theta) ^ {2} \approx \frac {1}{2} M v ^ {2} + \frac {1}{2} m v ^ {2} \cdot \theta^ {2} \approx \frac {1}{2} M v ^ {2} = \frac {1}{2} M l ^ {2} (\dot {\theta}) ^ {2}
$$

此处由于摆动的角 $\theta$ 为小角度，所以略去 $\theta^2$ 项。系统势能为

$$
E _ {\mathrm{p}} = (M + m) g l (1 - \cos \theta) \approx \frac {1}{2} (M + m) g l \theta^ {2}
$$

系统机械能 E 守恒, 有

$$
E = \frac {1}{2} M l ^ {2} (\dot {\theta}) ^ {2} + \frac {1}{2} (M + m) g l \theta^ {2}
$$

这个表达式与简谐振子能量表达式相同,因此系统的小角度摆动是一个简谐运动。而且振动角频率 $\omega$ 满足

$$
\omega^ {2} = \frac {(M + m) g l}{M l ^ {2}} = \frac {M + m}{M} \cdot \frac {g}{l}
$$

系统摆动周期

$$
T = 2 \pi \sqrt {\frac {M l}{(M + m) g}}
$$

【练习8-10】一个半径为 $R$ 的刚性轻圆环，环上一点悬挂在与环平面垂直的水平光滑转轴上，环平面处在竖直平面内。

1) 如图 8-练 10(a) 所示, 过 P 点直径两侧圆环上对称点 A 和 B 各固定一质量同为 m 的质点, $\angle AOP = \angle BOP = \varphi$ 。

2) 如图 8-练 10(b) 所示, 与直径 $PP'$ 成 $\varphi$ 角的另一条直径 $AB$ 两端 $A$ 点和 $B$ 点各固定一质量同为 $m$ 的质点。

设圆环只能在环平面内绕 P 点摆动, 求以上两系统绕 P 点小角度摆动的周期。(提示: 当


(b)


$\theta$ 很小时, $\cos \theta \approx 1 - \theta^2 / 2)$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/4947f5a11b067476aacde58a5d234c8d9c17c3849e92557dc2b9e20c7172dc63.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f7db852563c314b1fde184641f02d15fb68f0e51830b6bc6e7f464931acc18b0.jpg)



图8-练10


分析与解 1）系统在绕 P 点摆动运动中，机械能守恒。设摆动中，角位置为 $\theta$ ，角速度为 $\dot{\theta}$ ，则系统的动能 $E_{k}$ 和势能 $E_{p}$ 的表达式分别为

$$
\begin{array}{l} E _ {\mathrm{k}} = 2 \cdot \frac {1}{2} m v ^ {2} = m \left(2 R \sin \frac {\varphi}{2} \cdot \dot {\theta}\right) ^ {2} = 4 m R ^ {2} \sin^ {2} \frac {\varphi}{2} (\dot {\theta}) ^ {2} \\ E _ {\mathrm{p}} = 2 m g R (1 - \cos \varphi) (1 - \cos \theta) \approx m g R (1 - \cos \varphi) \cdot \theta^ {2} \end{array}
$$

机械能守恒表达式为

$$
\frac {1}{2} \left(8 m R ^ {2} \sin^ {2} \frac {\varphi}{2}\right) (\dot {\theta}) ^ {2} + \frac {1}{2} [ 2 m g R (1 - \cos \varphi) ] \theta^ {2} = E
$$

依式(8.31)可以判定系统的小角度摆动是简谐运动。依式(8.32)知，固有圆频率 $\omega$ 满足

$$
\omega^ {2} = \frac {2 m g R (1 - \cos \varphi)}{8 m R ^ {2} \sin^ {2} \frac {\varphi}{2}} = \frac {g}{2 R}
$$

得小角度摆动周期

$$
T = 2 \pi \sqrt {\frac {2 R}{g}}
$$

讨论 所得周期仅与环半径有关,与两相同质点所在对称位置的 $\varphi$ 角无关。因此,若在同一环上有多对对称质点,相当于具有相同平衡位置的多个摆动周期相同的摆固连在一起的一个系统,其摆动周期将不会改变。进一步,若题中环是一个匀质分布的金属环,绕 $P$ 点在环平面内作小角度摆动,其周期仍不变,即 $T = 2\pi \sqrt{\frac{2R}{g}}$ 。

2）同样，系统摆动中机械能守恒。运动中系统的动能和势能的表达式分别为

$$
\begin{array}{r l} E _ {\mathrm{k}} & = \frac {1}{2} m v _ {A} ^ {2} + \frac {1}{2} m v _ {B} ^ {2} \\ & = \frac {1}{2} m \left(2 R \cos \frac {\varphi}{2} \cdot \dot {\theta}\right) ^ {2} + \frac {1}{2} m \left(2 R \sin \frac {\varphi}{2} \cdot \dot {\theta}\right) ^ {2} \\ & = \frac {1}{2} (4 m R ^ {2}) (\dot {\theta}) ^ {2} \\ E _ {\mathrm{p}} & = 2 m g R (1 - \cos \theta) = \frac {1}{2} (2 m g R) \theta^ {2} \end{array}
$$

机械能守恒表达式为

$$
\frac {1}{2} (4 m R ^ {2}) (\dot {\theta}) ^ {2} + \frac {1}{2} (2 m g R) \theta^ {2} = E
$$

依式(8.31)可以判定系统小角度摆动是简谐运动。依式(8.32)知，固有圆频率 $\omega$ 满足

$$
\omega^ {2} = \frac {2 m g R}{4 m R ^ {2}} = \frac {g}{2 R}
$$

得小角度摆动周期

$$
T = 2 \pi \sqrt {\frac {2 R}{g}}
$$

讨论 （i）与 1) 小题中系统得到的周期相同；

（ii）与1)小题中讨论相似，也有推论：匀质金属圆环绕 $P$ 点在环平面内作小角度摆动，其周期仍为 $T = 2\pi \sqrt{\frac{2R}{g}}$ ；

（iii）进一步引申：1)小题中轻质圆环和相对直径 $PP'$ 对称的两质点系统，可以换成质量分布相对于 $PP'$ 轴对称的金属环；2)小题中轻质圆环和与 $PP'$ 交 $\varphi$ 角的直径两端的质点系统，可以换成质量分布相对环心O中心对称的金属环。当绕P点小角度摆动时，均有相同的摆动周期。

【练习8-11】单自由度系统谐振动频率的确定。

对于单自由度系统,其运动参量选为 q(通常也称广义坐标,它代表通常采用的单自由度变量 x、 $\theta$ 等),其运动方程写为

$$
q = q (t)
$$

如果系统只受保守力作用,且动能和势能分别表示为

$$
E _ {\mathrm{k}} = \frac {1}{2} f (q) \dot {q} ^ {2}, \quad V = V (q)
$$

而且存在稳定平衡位置 $q = q_{0}$ ，则系统在此稳定平衡位置附近作微振动的角频率为

$$
\omega = \sqrt {\frac {V ^ {\prime \prime} (q _ {0})}{f (q _ {0})}}
$$

试给出证明。

分析与解 因系统只受保守力作用,由机械能守恒得方程

$$
\frac {1}{2} f (q) \dot {q} ^ {2} + V (q) = E\tag{①}
$$

将动能中系数 $f(q)$ 和势能 $V(q)$ 均在 $q = q_0$ 附近展开，有

$$
f (q) = f \left(q _ {0}\right) + \frac {1}{1 !} f ^ {\prime} \left(q _ {0}\right) \left(q - q _ {0}\right) + \frac {1}{2 !} f ^ {\prime \prime} \left(q _ {0}\right) \left(q - q _ {0}\right) ^ {2} + \frac {1}{3 !} f ^ {\prime \prime \prime} \left(q _ {0}\right) \left(q - q _ {0}\right) ^ {3} + \dots\tag{②}
$$

$$
V (q) = V \left(q _ {0}\right) + \frac {1}{1 !} V ^ {\prime} \left(q _ {0}\right) \left(q - q _ {0}\right) + \frac {1}{2 !} V ^ {\prime \prime} \left(q _ {0}\right) \left(q - q _ {0}\right) ^ {2} + \frac {1}{3 !} V ^ {\prime \prime \prime} \left(q _ {0}\right) \left(q - q _ {0}\right) ^ {3} + \dots\tag{③}
$$

代入方程①, 并略去动能中、势能中二级以上小量。在动能中, 已有 $\dot{q}^2$ 为二级小量, 所以 $f(q)$ 只需取零级小量 $f(q_0)$ ; 在势能中, 考虑到平衡位置有 $V'(q_0) = 0$ , 所以只需取到二级小量

$\frac{1}{2} V''(q_0)(q - q_0)^2$ 。得方程

$$
\frac {1}{2} f (q _ {0}) \dot {q} ^ {2} + V (q _ {0}) + \frac {1}{2} V ^ {\prime \prime} (q _ {0}) (q - q _ {0}) ^ {2} = E\tag{④}
$$

此式对 $t$ 求一次导数，得

$$
f (q _ {0}) \ddot {q} + V ^ {\prime \prime} (q _ {0}) (q - q _ {0}) = 0
$$

因系统在 $q = q_{0}$ 处是稳定平衡位置，所以 $V''(q_{0}) > 0$ 。最后得系统角频率

$$
\omega = \sqrt {\frac {V ^ {\prime \prime} (q _ {0})}{f (q _ {0})}}
$$

由此可得稳定位置附近小振动的周期

$$
T = 2 \pi \sqrt {\frac {f (q _ {0})}{V ^ {\prime \prime} (q _ {0})}} \quad (\text {证毕})
$$

说明:本题是单自由度稳定保守系统求小振动频率的一个范例。其中也用到了泰勒展开级数。此法应用频繁,能够解决利用初等方法极其繁琐的问题。请记住它。

【练习 8-12】在水平弹性振动膜上撒些细砂。振动膜在竖直方向以频率 $\nu = 500Hz$ 作简谐振动。细砂相对振动膜的平衡位置向上跳起高度 h = 3mm，求振动膜的振幅。

分析与解 设弹性振动膜作谐振动方程为

$$
x = A \sin \omega t\tag{①}
$$

其中 $\omega=2\pi\nu, A$ 为待求的振幅。

细砂跳起之前跟着弹性振动膜一起振动,砂子受力有:砂子的重力 mg 以及弹性膜的支持力 N。写出动力学方程(向上为正方向)

$$
N - m g = m a\tag{②}
$$

当弹性振动膜支持力 N=0 时，也正是砂子跳起的时刻，设为 $t_{0}$ ，此时弹性振动膜高度、速度、加速度分别为

$$
h _ {0} = A \sin \omega t _ {0}\tag{③}
$$

$$
v _ {0} = A \omega \cos \omega t _ {0}\tag{④}
$$

$$
a = - g = - A \omega^ {2} \sin \omega t _ {0}\tag{⑤}
$$

砂子与弹性膜分离时 $(t_{0})$ ，砂子加速度a=-g（分离条件），速度为 $v_{0}$ ，随后细砂竖直上抛，设可达高度为 $h(=3\mathrm{mm})$ ，得方程

$$
h - h _ {0} = \frac {v _ {0} ^ {2}}{2 g}\tag{⑥}
$$

得

$$
h = h _ {0} + \frac {v _ {0} ^ {2}}{2 g} = A \sin \omega t _ {0} + \frac {(A \omega \cos \omega t _ {0}) ^ {2}}{2 g}\tag{⑦}
$$

利用方程⑤,有

$$
\sin \omega t _ {0} = \frac {g}{A \omega^ {2}}
$$

代入式⑦, 得

$$
h = \frac {g}{\omega^ {2}} + \frac {A ^ {2} \omega^ {2}}{2 g} \left(1 - \frac {g ^ {2}}{A ^ {2} \omega^ {4}}\right) = \frac {g}{2 \omega^ {2}} + \frac {A ^ {2} \omega^ {2}}{2 g}
$$

从中解得

$$
A = \frac {1}{\omega^ {2}} \sqrt {2 g h \omega^ {2} - g ^ {2}} = \frac {1}{(2 \pi \nu) ^ {2}} \sqrt {2 g h (2 \pi \nu) ^ {2} - g ^ {2}} = 7. 7 \times 1 0 ^ {- 5} \mathrm{m} = 0. 0 7 7 \mathrm{mm}
$$

【练习8-13】桌面上有一质量为 $m$ 的小球，其上连接一根劲度系数为 $k$ 的竖直轻弹簧。开始时弹簧处于原长 $l_{0}$ 状态，其上端在外力作用下，以速度 $v_{0}$ 匀速向上运动，如图8-练13(a)所示。试求从弹簧上端开始运动到弹簧第一次达最大伸长过程中，作用于弹簧上端的力所做的功。

分析与解 把本题系统从 t=0 弹簧处于原长状态起,一直到弹簧第一次达最大伸长过程止的几个状态示意图画出如下:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/bc3c7c27568a1f93ce4c797fb2327389c82e2534e6096846ba163894e32661ea.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/fc4018eda9c359d27c893204ac314784a9d6cff25166bfaf29d83e91b6d32c50.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/45d834d9b324e5dd1ef4790e1049a17698b2e4f91229f18e5666c34f0e5d13d4.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1c0fb53e2ecf16e8d0a94d89c5f120ad00bbb0ad3f1d6c06f55579e52739df0a.jpg)



(d)



图8-练13


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a6dddb76999890c28f9079956f31ac06029135fb7a652381fabfead36db08d27.jpg)



(e)


其中: 图 8-练 13(a) 为初始状态; 图 8-练 13(b) 表示在桌面参照系 S 中, 作用于弹簧上端向上的作用力, 提升高度

$$
x _ {0} = \frac {m g}{k}\tag{①}
$$

小球将离桌面未离桌面；在图8-练13(c)中，为便于讨论，改取弹簧上端向上速度为 $v_{0}$ 的动参照系 $(S')$ ，重新画出图8-练13(b)的示意图， $S'$ 系中弹簧上端静止，下端小球以速度 $v_{0}$ 向下运动， $S'$ 系也是惯性系。

图 8-练 13(d) 表示 $S'$ 系中, 以弹簧上端为不动的悬挂点, 下端小球作谐振动达最低点 (即第一次达最大伸长), 振幅为 A, 利用 $S'$ 系中机械守恒方程

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} k A ^ {2}
$$

得

$$
A = v _ {0} \sqrt {\frac {m}{k}}\tag{②}
$$

完成这次伸长 $A$ 所做经历时间

$$
\Delta t = \frac {1}{4} T = \frac {1}{4} \times 2 \pi \sqrt {\frac {m}{k}}\tag{③}
$$

图 8-练 13(e) 是 $S'$ 系中的图 8-13 练 (d)，重新在桌面系 S 中画出的示意图， $S'$ 系中的弹簧长度为 $l_{0} + x_{0} + A$ ，弹簧的上端点，回到桌面 $S$ 系便上升了 $v_{0}\Delta t$ ，它离桌面距离为 $v_{0}\Delta t + l_{0} + x_{0}$ ，所以弹簧下端小球离桌面距离为

$$
v _ {0} \Delta t + l _ {0} + x _ {0} - (l _ {0} + x _ {0} + A) = v _ {0} \Delta t - A\tag{④}
$$

小球速度为 $v_{0}$ 。

比较图 8-练 13(a) 和 8-练 13(e)，便知上端拉力所做的功等于图 8-练 13(e) 中系统所增加的能量。增加的能量包括：小球的动能，小球的重力势能，弹簧的弹性势能，即

$$
W = \frac {1}{2} m v _ {0} ^ {2} + m g (v _ {0} \Delta t - A) + \frac {1}{2} k (x _ {0} + A) ^ {2}\tag{⑤}
$$

代入式①、②、③，得到作用于弹簧上端的力所做的功

$$
W = m v _ {0} ^ {2} + \frac {1}{2} \pi m g v _ {0} \sqrt {\frac {m}{k}} + \frac {1}{2 k} (m g) ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/586102803a9505a7af50d202f679d296252604c173956b88623c29cedebf029d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/dd3754cc44117ca6241378c82a36f3695e72a2232c3259374e1e650266027914.jpg)


【练习8-14】如图8-练14(a)所示，一个质量为 $m$ 的小球连接两个相同的、自然伸长的、弹性系数为 $k$ 的轻弹簧。弹簧的另一端都固定起来，并且两个弹簧位于一条直线上。现在把小球向垂直于弹簧初始直线方向上拉开 $1\mathrm{cm}$ ，然后释放。后续的小球振动周期为2s。求拉开的距离为 $2\mathrm{cm}$ 时，小球的振动周期。弹簧的自然长度 $l_0 \gg 1\mathrm{cm}$ 。重力忽略不计。


图8-练14


分析与解 从题中所问发现,本题系统的振动周期将会随振幅的不同而改变。这显然不是一个谐振系统。到底是一个什么系统?应设法导出小球运动方程,然后作出判定,再回答题中问题。

如图 8-练 14(b) 所示, 令小球沿垂直于弹簧初始直线方向运动的位移为 $x(l_{0} \gg x)$ , 计算作用于小球上的合力 F。

此时伸长后的弹簧长度为

$$
l = \sqrt {l _ {0} ^ {2} + x ^ {2}} \approx l _ {0} + \frac {x ^ {2}}{2 l _ {0}}\tag{①}
$$

因此弹簧内的张力为

$$
F _ {\text {弹簧}} = k \cdot \frac {x ^ {2}}{2 l _ {0}}\tag{②}
$$

所以,作用在小球上指向平衡位置的合力为

$$
F = - 2 F _ {\text { 弹簧 }} \sin \theta \approx - 2 \cdot k \frac {x ^ {2}}{2 l _ {0}} \cdot \frac {x}{l _ {0}} = - \frac {k}{l _ {0} ^ {2}} x ^ {3}\tag{③}
$$

小球的运动方程为

$$
m \ddot {x} = - \frac {k}{l _ {0} ^ {2}} x ^ {3}\tag{④}
$$

此式右边是一个恢复力,但不是弹性恢复力。方程④不是线性方程,是一个非线性方程,不能用初等方法求解。好在要解决题中设定的问题,并不需要精确求解此方程。

下面用两种方法回答题中问题。

（i）量纲分析法。方程④改写成

$$
\ddot {x} = - \frac {k}{m l _ {0} ^ {2}} x ^ {3} = - C x ^ {3}\tag{⑤}
$$

444 

首先分析本题的周期可能跟什么因素有关。第一，假如本题中的非线性力 $-Cx^{3}$ ，改成 -kx/m 弹性力，系数 k/m 是决定谐振动周期的唯一因素。现在 $-Cx^{3}$ 中的 C，尽管不会是决定周期的唯一因素，但应与周期相关，这个联想应该说是合理的。第二，由题文中可以判定，周期与振幅相关。由于题中提示忽略重力，所以不必与重力加速度相联系，看起来周期与其它因素联系不上了。

这里把周期与 C 和振幅 A 建立关系,从量纲来看写成

$$
T \propto C ^ {\alpha} \times A ^ {\beta} \quad \left(C = \frac {k}{m l _ {0} ^ {2}}\right)\tag{⑥}
$$

其中 $\alpha, \beta$ 为待求的常数。把式⑥写成

$$
\begin{array}{r l} s & = [ T ] = [ C ] ^ {\alpha} \cdot [ A ] ^ {\beta} \\ & = \left(\frac {1}{\mathrm{kg} \cdot \mathrm{m} ^ {2}} \cdot \mathrm{kg} \cdot \frac {\mathrm{m}}{\mathrm{s} ^ {2}} \cdot \mathrm{m} ^ {- 1}\right) ^ {\alpha} \cdot \mathrm{m} ^ {\beta} \\ & = \left(\frac {1}{\mathrm{m} ^ {2} \mathrm{s} ^ {2}}\right) ^ {\alpha} \cdot \mathrm{m} ^ {\beta} \\ & = \mathrm{m} ^ {- 2 \alpha + \beta} \mathrm{s} ^ {- 2 \alpha} \end{array}
$$

得

$$
\left\{ \begin{array}{l} - 2 \alpha + \beta = 0 \\ - 2 \alpha = 1 \end{array} \right. \Rightarrow \left\{ \begin{array}{l} \alpha = - \frac {1}{2} \\ \beta = - 1 \end{array} \right.
$$

即

$$
T \propto \frac {1}{A}
$$

因此，当振幅增加为原来的2倍(2cm)时，其周期将变为原来的一半(1s)。

（ii）由于量纲分析中相关变量的选择有一定的随意性。为了确定上述结论的无可争议性，现给出另一解法——能量法。

尽管本题系统所得小球运动方程是一个非线性方程，给求解带来困难。但是就其系统本身仍属弹性系统，所以可以利用机械能守恒方程处理。在这个方程中因为包含速度 $v = dx/dt$ ，所以就有可能从方程中求出时间 t，得周期 T 的表达式。

从方程①中,可以得到在小球位移 x 时的弹簧伸长量 $\Delta l = \frac{x^{2}}{2l_{0}}$ , 当 x 达振幅 A 时, 弹簧达最大伸长量 $(\Delta l)_{\max} = \frac{A^{2}}{2l_{0}}$ 。可以肯定, 当弹簧达最大伸长时, 小球的速度必为零。由此写出机械能守恒方程

$$
2 \times \frac {1}{2} k \left(\frac {A ^ {2}}{2 l _ {0}}\right) ^ {2} = 2 \times \frac {1}{2} k \left(\frac {x ^ {2}}{2 l _ {0}}\right) ^ {2} + \frac {1}{2} m v ^ {2}
$$

化简为

$$
\frac {k A ^ {4}}{4 l _ {0} ^ {2}} = \frac {k x ^ {4}}{4 l _ {0} ^ {2}} + \frac {1}{2} m v ^ {2}
$$

于是有

$$
v = \frac {\mathrm{d} x}{\mathrm{d} t} = \frac {1}{l _ {0}} \sqrt {\frac {k}{2 m}} \sqrt {A ^ {4} - x ^ {4}}
$$

在 $x$ 坐标从 $0 \to A$ 的四分之一周期内（速度为正），写出

$$
\sum_ {0} ^ {T / 4} \mathrm{d} t = l _ {0} \sqrt {\frac {2 m}{k}} \sum_ {0} ^ {A} \frac {\mathrm{d} x}{\sqrt {A ^ {4} - x ^ {4}}} = l _ {0} \sqrt {\frac {2 m}{k}} \frac {1}{A} \sum_ {0} ^ {A} \frac {\mathrm{d} \frac {x}{A}}{\sqrt {1 - \frac {x ^ {4}}{A ^ {4}}}}
$$

令 $z = x / A$ ，则

$$
\frac {T}{4} = \frac {l _ {0}}{A} \sqrt {\frac {2 m}{k}} \sum_ {0} ^ {1} \frac {\mathrm{d} z}{\sqrt {1 - z ^ {4}}}
$$

可以肯定此式中 $\sum_{0}^{1}\frac{\mathrm{d}z}{\sqrt{1 - z^4}}$ 是一个未定的纯数，所以有结论：振动周期与振幅成反比。由此，得到与量纲分析法相同的结论，振幅变为原来的2倍时，周期变为原来的 $1 / 2$ （即1s）。

注： $\sum_{0}^{1}\frac{\mathrm{d}z}{\sqrt{1 - z^4}} = 1.31$ 。

【练习 8-15】 长雪橇在十分光滑的冰面上匀速滑行。之后滑上沥青马路，滑行到雪橇长度一半便停了下来。此后，猛然一推，使雪橇获得相同的初速度，滑行一段距离后又停下来。求在第一种和在第二种情况下减速时间之比以及减速路程之比。

分析与解 设雪橇是一块匀质长板，长为 l，质量为 m，在冰面上滑行速度为 $v_{0}$ ，如图8-练15所示。雪橇与沥青马路间摩擦系数为 $\mu$ 。设雪橇滑上沥青马路的位置由雪橇前端进入沥青马路的位移 x 计。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0dbf18e428c9d3abe8768035c4cbe48eff2f27042219e582b3070c75ca14b4a1.jpg)


(i) 雪橇进入沥青马路, 运动方程为

$$
m a = - \mu g \frac {m}{l} x\tag{①}
$$


图8-练15


其解为

$$
x (t) = x _ {1} \sin \omega_ {0} t, \quad v (t) = x _ {1} \omega_ {0} \cos \omega_ {0} t
$$

其中 $x_{1}=l/2$ 为振幅， $\omega_{0}=\sqrt{\frac{\mu g}{l}}$ 。

（ii）当 $x(t_{1})=x_{1}$ 时，雪橇停止，全部动能消耗在克服摩擦力做功上。依动能定理

$$
\frac {1}{2} m v _ {0} ^ {2} = \bar {f} _ {1} \cdot x _ {1} = \left(\frac {1}{2} \mu g \frac {m}{l} x _ {1}\right) x _ {1} = \frac {\mu m g x _ {1} ^ {2}}{2 l}
$$

$$
x _ {1} = \frac {v _ {0}}{\omega_ {0}}
$$

其中 $\overline{f_{1}}$ 为一路上所受的平均摩擦力。从雪橇刚滑上马路到第一次停下，经历的时间

$$
t _ {1} = \frac {1}{4} T = \frac {\pi}{2} \sqrt {\frac {l}{\mu g}} = \frac {\pi}{2 \omega_ {0}}
$$

一路上减速路程即为 $x_{1}=l/2$ 。

（iii）此后猛然一推，使雪橇得到的初速同样是 $v_{0}$ ，以后雪橇在全部进入马路之前的滑行仍满足方程①(可以预知,在相同初速 $v_{0}$ 下,第二次减速过程中,所受摩擦力大,所以停下时滑行距离将小于 $x_{1}=l/2$ ),方程的解写为

$$
\overline {{{x}}} (t) = \overline {{{x _ {1}}}} \sin \omega_ {0} t, \quad \overline {{{v}}} = \overline {{{x _ {1}}}} \omega_ {0} \cos \omega_ {0} t
$$

其中 $\overline{x_{1}}$ 为振幅,是第二次停下时的坐标。

为了求第二次减速通过的路程和经历的时间,可以认为雪橇在 x=0 处以速度 $u_{0}$ 开始滑上马路,通过路程 $x_{1}$ 时,具有速度 $v_{0}$ ,于是同样可得

$$
\frac {1}{2} m u _ {0} ^ {2} = \overline {{{f}}} _ {2} \cdot \overline {{{x}}} _ {1} = \frac {\mu m g \overline {{{x}}} _ {1} ^ {2}}{2 l} (\text {注意} \overline {{{f}}} _ {2} \text {为平均摩擦力,} \overline {{{x}}} _ {1} \text {为振幅})
$$

$$
\overline {{x}} _ {1} = \frac {u _ {0}}{\omega_ {0}}
$$

又， $u_{0}$ 还满足

$$
\frac {1}{2} m u _ {0} ^ {2} - \frac {1}{2} m v _ {0} ^ {2} = \overline {{f}} _ {1} \cdot x _ {1} = \frac {\mu m g x _ {1} ^ {2}}{2 l} = \frac {1}{2} m v _ {0} ^ {2}
$$

从中解得

$$
u _ {0} ^ {2} = 2 v _ {0} ^ {2} \quad \text {即} \quad u _ {0} = \sqrt {2} v _ {0}
$$

所以

$$
\overline {{x _ {1}}} = \frac {u _ {0}}{\omega_ {0}} = \frac {\sqrt {2} v _ {0}}{\omega_ {0}} = \sqrt {2} x _ {1}
$$

从猛然一推雪橇，到雪橇停下来，雪橇通过的路程为

$$
x _ {2} = \overline {{{{x _ {1}}}}} - x _ {1} = (\sqrt {2} - 1) \frac {v _ {0}}{\omega_ {0}}
$$

结论:1) 第一、二种情况下减速路程之比为

$$
x _ {1}: x _ {2} = 1: (\sqrt {2} - 1)
$$

2）当初速 $u_{0} = \sqrt{2} v_{0}$ 时，设雪橇在 $\overline{t_1}$ 时间内滑行路程 $\overline{x_1}$ ，速度变为零，即

$$
0 = \sqrt {2} v _ {0} \cos \omega \overline {{t _ {1}}}
$$

解得

$$
\overline {{{t _ {1}}}} = \frac {\pi}{2 \omega}
$$

在 $t_{1}^{\prime}$ 时间内，滑行路程 $x_{1}^{\prime}$ ，速度达 $v_{0}$ ，即

$$
v _ {0} = \sqrt {2} v _ {0} \cos \omega t _ {1} ^ {\prime}
$$

解得

$$
t _ {1} ^ {\prime} = \frac {\pi}{4 \omega_ {0}}
$$

所以第二种情况减速时间为

$$
t _ {2} = \overline {{{{t _ {1}}}}} - t _ {1} ^ {\prime} = \frac {\pi}{2 \omega_ {0}} - \frac {\pi}{4 \omega_ {0}} = \frac {\pi}{4 \omega_ {0}}
$$

两种情况下，减速时间之比为

$$
t _ {1}: t _ {2} = \frac {\pi}{2 \omega_ {0}}: \frac {\pi}{4 \omega_ {0}} = 2: 1
$$

## 8.2 简谐振动的合成

## 8.2.1 同方向、同频率两简谐振动的合成

当一个物体同时参与同方向(均为 x 方向)、同频率(同为 $\omega$ )两个振动时,它的位移应为两个振动位移的代数和,即

$$
x _ {1} = A _ {1} \cos (\omega t + \varphi_ {1})\tag{8.33}
$$

$$
x _ {2} = A _ {2} \cos (\omega t + \varphi_ {2})\tag{8.34}
$$

$$
x = x _ {1} + x _ {2} = A _ {1} \cos (\omega t + \varphi_ {1}) + A _ {2} \cos (\omega t + \varphi_ {2})
$$

用旋转矢量法或代数法都可以得到

$$
x = A \cos (\omega t + \varphi)\tag{8.35}
$$

其中

$$
A = \sqrt {A _ {1} ^ {2} + A _ {2} ^ {2} + 2 A _ {1} A _ {2} \cos (\varphi_ {2} - \varphi_ {1})}\tag{8.36}
$$

$$
\tan \varphi = \frac {A _ {1} \sin \varphi_ {1} + A _ {2} \sin \varphi_ {2}}{A _ {1} \cos \varphi_ {1} + A _ {2} \cos \varphi_ {2}}\tag{8.37}
$$

当 $\varphi_{2} - \varphi_{1} = 2k\pi ,k$ 为整数，即两分振动的位相差等于 $2\pi$ 的整数倍时，有

$$
A = A _ {1} + A _ {2}\tag{8.38}
$$

此时合振动最强，称振动相长。当 $\varphi_{2} - \varphi_{1} = (2k + 1)\pi$ ，即两分振动的位相差等于 $\pi$ 的奇数倍时

$$
A = \left| A _ {1} - A _ {2} \right|\tag{8.39}
$$

此时合振动最弱，称振动相消。一般情况， $A$ 介于 $A_{1} + A_{2}$ 与 $\left|A_{1} - A_{2}\right|$ 之间。

## 8.2.2 同方向、不同频率两简谐振动的合成

若一个物体同时参与两个同方向、不同频率的两个简谐振动，如

$$
x _ {1} = A _ {1} \cos (\omega_ {1} t)\tag{8.40}
$$

$$
x _ {2} = A _ {2} \cos (\omega_ {2} t)\tag{8.41}
$$

由于 $\omega_{1} \neq \omega_{2}$ , 只要时间起点选取适当, 总可以取 $\varphi_{1} = \varphi_{2} = 0$ 。为讨论方便, 在上两式中取 $A_{1} = A_{2} = A$ , 则合振动为

$$
\begin{array}{r l} x & = x _ {1} + x _ {2} = A \left[ \cos \left(\omega_ {1} t\right) + \cos \left(\omega_ {2} t\right) \right] \\ & = 2 A \cos \left[ \left(\frac {\omega_ {1} - \omega_ {2}}{2}\right) t \right] \cos \left[ \left(\frac {\omega_ {1} + \omega_ {2}}{2}\right) t \right] \end{array}\tag{8.42}
$$

对于两分振动频率比起两频率之差大得多时，即 $|\omega_1 - \omega_2| \ll \omega_1$ 或 $\omega_2$ 时，可以把式(8.42)这个合振动看成是一个随时间缓慢变化的振幅为 $2A\left|\cos \left[\left(\frac{\omega_1 - \omega_2}{2}\right)t\right]\right|$ ，角频率为 $\frac{\omega_1 + \omega_2}{2}$ 的振动。显然，这不是严格意义上的谐振动，如图8-6所示。这种振幅周期性变化的振动，被称为拍。拍的频率 $\nu$ 应该是三角函数 $\cos \left(\frac{\omega_1 - \omega_2}{2} t\right)$ 的频率的两倍，因为振幅是

正值。

$$
\nu = 2 \cdot \frac {1}{2 \pi} \left(\frac {\left| \omega_ {1} - \omega_ {2} \right|}{2}\right) = \left| \nu_ {1} - \nu_ {2} \right|\tag{8.43}
$$

即，拍频等于两分振动频率之差。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/cee83c17cab8390c3ddafc5f24c3ef48fcab3499fa40cc7920528b0587a247af.jpg)



(a) $A_{1} = A_{2}$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/10f8252a3ea7ddecf077cf63b6c9c7f51f14fb14297887b70258d271ff6c57bd.jpg)



(b) $A_{1} \neq A_{2}$



图8-6


## 8.2.3 互相垂直的两个简谐振动的合成

若一物体同时参与两个互相垂直的分振动，为讨论方便起见，设两分振动频率相同，即

$$
x = A _ {x} \cos (\omega t + \varphi_ {x})\tag{8.44}
$$

$$
y = A _ {y} \cos (\omega t + \varphi_ {y})\tag{8.45}
$$

消去时间 $t$ 后得轨道方程

$$
\frac {x ^ {2}}{A _ {x} ^ {2}} + \frac {y ^ {2}}{A _ {y} ^ {2}} - \frac {2 x y}{A _ {x} A _ {y}} \cos (\varphi_ {x} - \varphi_ {y}) = \sin^ {2} (\varphi_ {x} - \varphi_ {y})\tag{8.46}
$$

当 $\varphi_{x} - \varphi_{y} = \pm \pi /2$ 时，通常为一个正椭圆（在 $A_{x} = A_{y}$ 时为一圆）；当 $\varphi_{x} - \varphi_{y} = k\pi$ 时，为一直线。方程(8.46)在一般情况下是一个斜椭圆。读者可以作为练习，给出证明。

## 8.3 阻尼振动、受迫振动和共振

## 8.3.1 阻尼振动

振动系统在阻尼介质中振动时,由于介质的阻力作用,使振动能量不断损耗,振动振幅将不断减小。这种振动称为阻尼振动。

设介质阻力与速度一次方成正比,与速度方向相反(黏滞阻力),即 $f_{阻} = -cv$ 。(c 称为阻力系数),振动系统的动力学方程可以写为

$$
m a = - k x - c v
$$

改写为

$$
m a + c v + k x = 0\tag{8.47}
$$

若阻力系数很小,系统振动振幅减小缓慢,在完成多个往复准周期(严格意义上是非周期运动)运动后才停止振动。这种阻尼振动的特点是:(i)振动振幅不断减小;(ii)振动周期(即准周期)比无阻尼时稍长。

若阻力系数很大,振动系统在初始离开平衡位置后,由于弹力和阻力的共同作用,缓慢地直接回到平衡位置而静止。

## 8.3.2 受迫振动和共振

振动系统在周期性强迫力(策动力)作用下,以强迫力的频率(而不是原振动系统的固有频率)为频率的振动,叫做受迫振动。

振动系统在通常情况下均受阻尼作用, 现在又加一个周期性强迫力 $F = F_{0} \cos \omega t$ , 所以此系统动力学方程可以写成

$$
F = m a + c v + k x\tag{8.48}
$$

其中 $k / m = \omega_0^2$ ，是系统自身的固有振动圆频率，而 $\omega$ 是周期性强迫力的圆频率。

设原振动系统静止，加上周期性强迫力后，系统开始振动。在起动阶段，平均单位时间强迫力输入的能量(通过做功)一定比阻尼力在单位时间内消耗的能量要大(因这阶段系统速度还小，振幅还小，阻力也小)。经一段时间后由于系统能量增大，振动也大，阻尼必随之增大。当平均输入功率与阻尼消耗功率相等时，系统将作稳定的振动。这个事实也可以通过方程(8.48)给出说明。

方程(8.48)两边同乘速度 v, 得

$$
F \cdot v = m v a + c v ^ {2} + k x v = m v \frac {\Delta v}{\Delta t} + k x \frac {\Delta x}{\Delta t} + c v ^ {2} = \frac {\Delta \left(\frac {1}{2} m v ^ {2} + \frac {1}{2} k x ^ {2}\right)}{\Delta t} + c v ^ {2}\tag{8.49}
$$

其中 Fv 为外力所做的功率,由于 F 和 v 均随时间变化,我们可以采用在一段时间的平均功率处理,同样右式最后一项 $cv^{2}$ 也处理成同一时间段内的平均值。又,右式第一项是系统的机械能随时间的变化率,当系统振动达到稳定时,系统机械能不随时间变化,此项为零。因此,可由式(8.49)得到

$$
\overline {{F v}} = r \overline {{v ^ {2}}}\tag{8.50}
$$

即强迫力输入的能量全部因阻尼耗散。

由式(8.50)易判定,当强迫力的频率越接近系统的固有频率时,强迫力 F 与位移方向一致的机会就越多,单位时间内输入的能量就越多,阻尼耗散的能量会在较大的速度状态下得以平衡,所以系统稳定振动能量会更大。因此,可以断定,当强迫力的频率等于系统固有频率时,系统将有最大的振动振幅。这种现象称为共振。强迫力的频率偏离系统的固有频率越大,振幅则越小。

## 8.4 例题

【例题8-1】在水平地面上两个带弹簧缓冲器的小车，质量分别为 $m_{1}$ 和 $m_{2}, m_{2}$ 不动，

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/6b0cca16291a49429a786f3f0810b9efe2dad3f5fc4e9b9cef1540dcbcd9bbd7.jpg)



图8-例1


$m_{1}$ 以速度 $v_{0}$ 与 $m_{2}$ 相撞，如图 8-例 1 所示。已知缓冲器弹簧的质量不计，倔强系数分别为 $k_{1}$ 和 $k_{2}$ 。各处摩擦均不计，求两车相碰的过程中弹簧的最大弹力 $F_{m}$ 。

分析与解 当两车相碰达共同速度时,两弹簧压缩量最大,弹力也达最大。在这过程中,两小车系统质心动能不变,相对于质心的系统动能由初始不为零变为零。这部分动能损耗转变成

两弹簧的弹性势能。

我们可以先求两小车相碰达共同速度,计算出动能的损失。也可以直接写出动能的损失正好就是等效一体问题的动能,即

$$
- \Delta E _ {\mathrm{k}} = \frac {1}{2} \mu v _ {0} ^ {2} = \frac {1}{2} \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} v _ {0} ^ {2}\tag{①}
$$

这部分动能全部转成弹性势能。设两弹簧的最大压缩量分别为 $x_{1}$ 和 $x_{2}$ ，则

$$
F _ {\mathrm{m}} = k _ {1} x _ {1} = k _ {2} x _ {2}\tag{②}
$$

两弹簧势能之和为

$$
\frac {1}{2} k _ {1} x _ {1} ^ {2} + \frac {1}{2} k _ {2} x _ {2} ^ {2} = \frac {1}{2} \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} v _ {0} ^ {2}\tag{③}
$$

联立式②和③,得

$$
\frac {F _ {\mathrm{m}} ^ {2}}{k _ {1}} + \frac {F _ {\mathrm{m}} ^ {2}}{k _ {2}} = \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}} v _ {0} ^ {2}
$$

得弹簧的最大弹力为

$$
F _ {\mathrm{m}} = \sqrt {\frac {k _ {1} k _ {2}}{k _ {1} + k _ {2}} \cdot \frac {m _ {1} m _ {2}}{m _ {1} + m _ {2}}} v _ {0}
$$

【例题8-2】如图8-例2所示，质量为 $m$ 的物体可沿竖直轨道 $A, B$ 上下运动，物体正下方置一轻弹簧。物体与轨道间的最大静摩擦力与滑动摩擦力都是 $f = mg / 2$ 。设物体在距弹簧为 $d$ 的高度处由静止自由下落。试求：

1）物体下落达到的最低位置与弹簧倔强系数 $k$ 的关系；

2）物体由最低位置第一次回弹的高度与 $k$ 的关系。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/47028f8c2c7daac9de1a94d772fb9a433f27b1ba789d0b6bd339e595ebb2968a.jpg)


分析与解 1）设物体下落达最低位置用此时弹簧压缩量 s 表示。由功能原理

图8-例2

$$
\frac {1}{2} k s ^ {2} - m g (d + s) = - \frac {1}{2} m g \cdot (d + s)\tag{①}
$$

得

$$
s = \frac {m g + \sqrt {m ^ {2} g ^ {2} + 4 k d m g}}{2 k}\tag{②}
$$

此式即为所求之关系。

2）物体下落到最低位置时速度为零，如果此时物体能被弹回，必有

$$
k s > m g + \frac {1}{2} m g \quad \text {即} \quad s > \frac {3 m g}{2 k}\tag{③}
$$

这是物体能被弹回的条件。

下面分别讨论：

（i）当 $s \leqslant \frac{3mg}{2k}$ ，物体将不会被弹回。代入 $s$ 表达式②，解得 $k$ 应满足的关系

$$
k \leqslant \frac {3 m g}{4 d}
$$

（ii）当 $k > \frac{3mg}{4d}$ 时，物体将被弹回。若弹回所达高度弹簧仍处于压缩状态，此时弹簧压缩量设为 $s'$ 。仍设物体静止下落处的重力势能为零。由功能原理，有

$$
\left[ \frac {1}{2} k s ^ {\prime 2} - m g \left(s ^ {\prime} + d\right) \right] - \left[ \frac {1}{2} k s ^ {2} - m g (d + s) \right] = - \frac {m g}{2} \left(s - s ^ {\prime}\right)
$$

得

$$
s ^ {\prime} = \frac {5 m g - \sqrt {m ^ {2} g ^ {2} + 4 k d m g}}{2 k}\tag{④}
$$

由此得到反弹高度

$$
h _ {1} = s - s ^ {\prime} = \frac {\sqrt {m ^ {2} g ^ {2} + 4 k d m g} - 2 m g}{k}\tag{⑤}
$$

这里因 $s' > 0$ ，可以求得 $k$ 应满足的条件

$$
k <   \frac {6 m g}{d}\tag{⑥}
$$

（iii）当 $s' = 0$ 时，上面式④、⑤仍可使用。此时

$$
k = \frac {6 m g}{d}\tag{⑦}
$$

联立式④、⑤、⑦，得

$$
h _ {1} = \frac {d}{2}\tag{⑧}
$$

（iv）当 $k > \frac{6mg}{d}$ 时，由于弹簧不能拉伸，必须重新利用功能原理确定回弹高度与 $k$ 的关系。弹簧恢复原长后，物体将脱离弹簧继续向上运动，设 $s''$ 为脱离弹簧后物体继续上升的高度，有

$$
- m g (d - s ^ {\prime \prime}) - \left[ \frac {1}{2} k s ^ {2} - m g (d + s) \right] = - \frac {1}{2} m g (s + s ^ {\prime \prime})
$$

得

$$
s ^ {\prime \prime} + s = \frac {k s ^ {2}}{3 m g}
$$

而由式①得

$$
d + s = \frac {k s ^ {2}}{m g}
$$

因而

$$
s ^ {\prime \prime} + s = \frac {(d + s)}{3}
$$

反弹高度为

$$
h _ {2} = s ^ {\prime \prime} + s = \frac {d}{3} + \frac {m g + \sqrt {m ^ {2} g ^ {2} + 4 k d m g}}{6 k}\tag{⑨}
$$

若 k 不断增大, $h_{2}$ 将减小, 直至趋于 d/3。

【例题8-3】如图8-例3所示， $A$ 是一个小球， $B$ 是均匀刚性薄球壳。假设 $A$ 与 $B$ 的碰撞是完全弹性的，B 与桌面的碰撞是完全非弹性的。已知球壳 B 的质量为 m，内半径为 a，放置在水平的、无弹性的桌面上，小球 A 的质量也为 m，通过一自然长度为 a 的柔软的弹性轻绳悬挂在球壳内壁的最高处。弹性轻绳被拉长时相当于倔强系数为 k 的弹簧，且 ka = 9mg/2。起初将小球 A 拉到球壳内的最低点处，然后轻轻释放。试详细地、定量地讨论小球以后的运动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/eb41ee2d9110f6ff5952b6b3cbca250ca0989b3ce45c0097f5d7f34304eab66f.jpg)


分析与解 这里分各阶段分析。


图8-例3


1）小球在球最低点，弹性绳具有弹性势能

$$
E _ {\mathrm{p}} = \frac {1}{2} k a ^ {2} = \frac {9}{4} m g a
$$

自此释放小球，在弹性力作用下，小球克服重力向上运动，到达球壳中心时，弹性势能转化为重力势能 mga 和动能。小球到达球壳中心后的运动是竖直上抛运动。设小球到达球壳内部最高点时的速度为 $v_{0}$ ，则利用能量关系有

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} k a ^ {2} - 2 m g a = \frac {9}{4} m g a - 2 m g a = \frac {1}{4} m g a
$$

解得

$$
v _ {0} = \sqrt {\frac {1}{2} g a}
$$

2）小球到达球壳内部最高点后与球壳发生完全弹性碰撞，碰后，小球速度为零，球壳速度为 $v_{0}$ ，方向向上。

3) 碰后, 小球 $A$ 自由下落, 球壳 $B$ 作竖直上抛运动。取 $y$ 轴竖直向上为正, 原点在桌面上, $g$ 为重力加速度绝对值, 则在时刻 $t, A$ 和 $B$ 的速度和位置分别为

$$
\begin{array}{r l} & v _ {A} = - g t, \quad y _ {A} = 2 a - \frac {1}{2} g t ^ {2} \\ & v _ {B} = v _ {0} - g t, \quad y _ {B} = 2 a + v _ {0} t - \frac {1}{2} g t ^ {2} \quad (\text {球壳最高点为代表}) \end{array}
$$

$B$ 上升到最高点又回到桌面(即 $y_{B} = 2a$ ) 经历时间为

$$
t _ {1} = \frac {2 v _ {0}}{g}
$$

在这段时间内， $A$ 下降至

$$
y _ {A} = 2 a - \frac {1}{2} g \left(\frac {2 v _ {0}}{g}\right) ^ {2} = a
$$

即当 B 落到桌面时, A 刚好到达 B 的中心, 绳刚拉直, 这时 A 的速度

$$
v _ {A} = - g t = - 2 v _ {0}
$$

负号表示方向向下。

注意 有人担心在 $(0, t_{1})$ 时间内，是否在某一时刻绳子已经拉直？答案是否定的，这是因为在此时间内， $A$ 和 $B$ 间的距离可以一般表示为

$$
y _ {B} - y _ {A} = \left(2 a + v _ {0} t - \frac {1}{2} g t ^ {2}\right) - \left(2 a - \frac {1}{2} g t ^ {2}\right) = v _ {0} t
$$

这是一个随时间增长的量，在 $0 \to t_1$ 时间内， $t_1$ 时刻距离最大。

4) 小球 $A$ 开始以大小为 $2v_{0}$ 的速度从球壳中心 $O$ 向下运动，在运动过程中， $A$ 除受重力作用外，还受绳的弹力作用。 $A$ 在两力共同作用下，仍作简谐运动，平衡点将下移至 $O'$ ， $\overline{OO'}$ 满足

$$
\overline {{O O ^ {\prime}}} = \frac {m g}{k} = \frac {2}{9} a
$$

这个简谐振动的圆频率为

$$
\omega = \sqrt {\frac {k}{m}} = \sqrt {\frac {9 g}{2 a}}
$$

振动周期为

$$
T = \frac {2 \pi}{\omega} = 2 \pi \sqrt {\frac {2 a}{9 g}} = \frac {2}{3} \pi \sqrt {\frac {2 a}{g}}
$$

利用谐振动的能量关系,有

$$
\frac {1}{2} k X ^ {2} = \frac {1}{2} k (\overline {{{{O O ^ {\prime}}}}}) ^ {2} + \frac {1}{2} m (2 v _ {0}) ^ {2} \quad \text {即} \quad X ^ {2} = (\overline {{{{O O ^ {\prime}}}}}) ^ {2} + \frac {m}{k} (2 v _ {0}) ^ {2} = (\overline {{{{O O ^ {\prime}}}}}) ^ {2} + \left(\frac {2 v _ {0}}{\omega}\right) ^ {2}
$$

其中 X 为振幅。代入 $\overline{OO'}$ 、 $\omega$ 、 $v_{0}$ 的表达式，得

$$
X = \frac {2}{9} \sqrt {1 0} a
$$

因

$$
X + \overline {{{O O ^ {\prime}}}} = \frac {2}{9} \sqrt {1 0} a + \frac {2}{9} a <   a
$$

所以小球不会与球壳最低点发生碰撞。

若以 $O'$ 为坐标原点，竖直向下为 x 轴正向，t=0 时，x=X，初速为零。小球 A 的谐振动可表示成

$$
x = X \cos \omega t
$$

其中初位相 $\varphi=0$ 。本题描述了小球自 O 点向下运动达最大 x，再返回到 O 点。这一段是一个不完整周期的谐振动。这一段经历的时间设为 $t_{2}$ ，则

$$
- \overline {{{O O ^ {\prime}}}} = X \cos \left(\omega \cdot \frac {1}{2} t _ {2}\right)
$$

$$
\cos \frac {1}{2} \omega t _ {2} = - \frac {\overline {{{O O ^ {\prime}}}}}{X} = - \frac {1}{\sqrt {1 0}}
$$

$$
t _ {2} = \frac {2}{\omega} \left(\pi - \arccos \frac {1}{\sqrt {1 0}}\right) = \frac {2}{3} \sqrt {\frac {2 a}{g}} \left(\pi - \arccos \frac {1}{\sqrt {1 0}}\right)
$$

小球 A 达 O 点的速度, 由能量关系得, 其方向向上, 大小为 $2v_{0}$ 。

5) 小球 $A$ 自 $O$ 点向上的运动是以 $2v_{0}$ 为初速的竖直上抛运动。运动中其位置和速度为

$$
y _ {A} = a + 2 v _ {0} t - \frac {1}{2} g t ^ {2}, \quad v _ {A} = 2 v _ {0} - g t
$$

设 $A$ 上升到最高点的时间为 $t_3$ ，则由 $v_A = 0$ ，得

$$
t _ {3} = \frac {2 v _ {0}}{g} = \sqrt {\frac {2 a}{g}}
$$

454 

上升的最大高度

$$
y _ {A \max} = a + 2 v _ {0} t _ {3} - \frac {1}{2} g t _ {3} ^ {2} = a + 2 v _ {0} \cdot \frac {2 v _ {0}}{g} - \frac {1}{2} g \cdot \frac {4 v _ {0} ^ {2}}{g ^ {2}} = a + \frac {2 v _ {0} ^ {2}}{g} = 2 a
$$

即小球 A 刚好上升到球壳内部最高点，这时 A 的速度 $v_{A}=0$ ，所以，A 不与球壳发生碰撞。

以后小球又作自由落体运动，到达球壳中心 O 时，速度为 $2v_{0}$ ，此后开始作谐振动。

6) 小球的运动具有周期性, 在球壳中心以上属于竖直抛体运动; 在 O 点以下属于谐振动。往返一次经历的时间为

$$
t _ {2} + 2 t _ {3} = \frac {2}{3} \sqrt {\frac {2 a}{g}} \left(\pi - \arccos \frac {1}{\sqrt {1 0}}\right) + 2 \sqrt {\frac {2 a}{g}}
$$

【例题8-4】光滑水平面上放一个质量为 $M$ 的框架，两完全相同的轻质弹簧（弹性系数为 $k$ ）把质量为 $m$ 的滑块安装在框架内，滑块可在框架内、水平光滑内表面滑动。如图8-例4所示。在滑块处于框架内中心位置状态下，框架以速度 $v_{0}$ 向左滑动，并与墙作瞬时完全非弹性碰撞（设框架和墙间无吸附力），求：

1) 框架与墙接触后，滑块偏离中心的最大距离；

2）由框架与墙接触直至脱离所经历时间；

3）在框架脱离墙后的运动中，弹簧的最大压缩量；

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c7637064ad4ee58af4b0f68224f00467f627b1b1d36559b647792f5ab20ec421.jpg)


4) 框架在远离墙的运动中的最大速度。

分析与解 当框架以速度 $v_{0}$ 向左滑动过程中, 滑块处在框架内中心位置状态, 两弹簧是否拉伸对本问题无关。

图8-例4

1) 框与墙发生完全非弹性碰撞，框静止，滑块 m 继续以速度 $v_{0}$ 向左运动。设滑块在弹簧力作用下，偏离中心的最大距离为 $x_{0}$ ，则滑块动能全部转换成弹性势能，有

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} (2 k) x _ {0} ^ {2}
$$

解得滑块偏离中心最大距离

$$
x _ {0} = \sqrt {\frac {m}{2 k}} v _ {0}\tag{①}
$$

2）当框架与墙接触开始，滑块向左偏离框架中心，直至滑块回到框架中心，框架才开始离开墙面（将离未离）。这期间需时等于滑块振动半个周期，即

$$
t = \frac {T}{2} = \pi \sqrt {\frac {m}{2 k}}
$$

3）当框架脱离墙面，向右运动过程中，系统质心向右作匀速运动，与此同时滑块与框架作相对运动。当弹簧压缩量达最大时，滑块与框架将以相同速度运动。

解法一 先算出弹簧压缩最大时，m 和 M 的共同速度 V，有

$$
m v _ {0} = (M + m) V \quad \text {即} \quad V = \frac {m}{M + m} v _ {0}\tag{②}
$$

设此时的弹簧最大压缩量为 x（事实上，两弹簧一个拉伸一个压缩，其大小均为 x），依动能定理有

$$
\frac {1}{2} m v _ {0} ^ {2} = \frac {1}{2} (M + m) V ^ {2} + \frac {1}{2} (2 k) x ^ {2}
$$

解得

$$
x = \sqrt {\frac {M m}{2 k (M + m)}} v _ {0}\tag{③}
$$

解法二 当弹簧压缩最大时,质心运动动能不变,初始时等效一体问题的相对动能全部转变为弹性势能,有

$$
\frac {1}{2} \mu v _ {0} ^ {2} = \frac {1}{2} (2 k) x ^ {2}
$$

解得

$$
x = \sqrt {\frac {\mu}{2 k}} v _ {0} = \sqrt {\frac {M m}{2 k (M + m)}} v _ {0}
$$

与式③的结果相同。

4) 框架在远离墙的运动中的最大速度一定等于质心运动速度 $V$ (即 $m$ 和 $M$ 在最大压缩时的共同速度) 加上 $M$ 相对质心的最大速度 $\frac{m}{M + m} v_0$ , 即

$$
(V _ {M}) _ {\max} = V + \frac {m}{M + m} v _ {0} = \frac {2 m}{M + m} v _ {0}
$$

【例题8-5】在高塔中有一电梯，一个轻质弹簧的一端固定在电梯的顶棚上，另一端悬挂一个质量为 $m = 1$ 千克的小球，使原长为 $l = 1$ 米的弹簧伸长了 $\Delta l = 9.81$ 厘米。在某一时刻 $(t = 0)$ ，电梯从高塔顶部开始以 $g / 2(g = 9.81$ 米/秒²)的加速度降落，电梯下降了 $t_1 = \pi$ 秒时间后，给电梯施加阻力，使以匀减速下行，向上加速度也为 $g / 2$ ，直至 $t_2$ 时刻电梯停下为止。试在时间 $(0, t_2)$ 范围内画出弹簧伸长量 $l - l_0$ 随时间 $t$ 的变化曲线。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/425b3ed0210c318e53c1df365fbddc31d038dc350567a3dbd4d139d68aa11241.jpg)



图8-例5


分析与解 利用电梯在静止条件下被拉长的数据,直接得到弹簧的倔强系数

$$
k = \frac {m g}{\Delta l}
$$

而且，在电梯匀加速或匀减速运动中不变。

当电梯作匀加速下降时，由于加速度为 g/2，在电梯参照系中的视重

$$
G _ {1} = m g - \frac {1}{2} m g = \frac {1}{2} m g
$$

平衡位置已经改变。相对新平衡位置弹簧的伸长设为 $\Delta l_{1}$ ，则

$$
\frac {1}{2} m g = k \Delta l _ {1}
$$

电梯初始加速下落时，小球在新平衡位置下方， $\Delta l - \Delta l_{1} = \Delta l_{1}$ 处。这意味着小球将作振幅为 $\Delta l_{1}$ 的谐振动，振动的平衡位置较静止电梯中的平衡位置下降了 $\Delta l/2$ 。

由于振动周期仅决定于小球质量 m 和弹簧的倔强系数 k，所以周期未变，仍为

$$
T = 2 \pi \sqrt {\frac {m}{k}} = 2 \pi \sqrt {\frac {m}{\frac {m g}{\Delta l}}} = 2 \pi \sqrt {\frac {\Delta l}{g}}
$$

代入题给的 $\Delta l$ 和 g 的数值, 得

$$
T = 0. 2 \pi (\text { 秒 })
$$

可见，在 $(0, t_{1} = \pi)$ 的时间内，小球完成5次完全的振动。 $t_{1}$ 时刻小球的位置仍然是弹簧伸长 $\Delta l$ 的位置，小球的速度仍然为零。

当时间从 $t_{1}$ 开始小球继续下落,但加速度是向上 g/2 时,在此时电梯参照系中,看到小球的视重 $G_{2}$ 为:

$$
G _ {2} = m g + \frac {1}{2} m g = \frac {3}{2} m g
$$

平衡位置也已改变。相对新平衡位置弹簧的伸长设为 $\Delta l_{2}$ ，则

$$
\frac {3}{2} m g = k \triangle l _ {2} \quad \text {即} \quad \triangle l _ {2} = \frac {3 m g}{2 k} = \frac {3}{2} \triangle l
$$

这意味着电梯在匀减速运动初始时刻，小球处在新平衡位置上方 $\Delta l / 2$ （即 $3\Delta l / 2 - \Delta l$ ）处，且初速度为零。小球在此参照系中作谐振动，初速为零，振幅为 $\Delta l / 2$ ，周期仍为 $T$ 。因此，在 $(t_1, t_2)$ 时间内小球完成5次完全振动。在 $t_2$ 时刻，电梯停止运动，小球速度也为零。

图8-例5所示为 $(0,t_2)$ 时间内弹簧伸长量 $l - l_0$ 随时间 $t$ 的变化。

【例题8-6】如图8-例6所示，质量为 $M$ 的箱内悬一弹性系数为 $k$ 的弹簧，弹簧下端系一质量为 $m(m = M)$ 的小球，弹簧原长为 $l_0$ ，箱内上、下底间距为 $l$ 。初始时箱底离地面高度为 $h$ ，并静止。小球在弹力和重力作用下达平衡。某时，箱子自由下落，落地时与地作完全非弹性碰撞。设箱着地时，弹簧长度正好与初始未下落时的弹簧长度相等。求：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8b88b84b1326b4e3abaeaa4f4fd39d374a9f5f8bfd0a5010489d0c1372de8cb0.jpg)


## 1) $h$ 的最小值为多大？

2) 在 1) 的条件下, 当箱子着地后, 小球不会与箱底碰撞的最小 $l$ 值。

图8-例6

分析与解 箱子未下落时,弹簧伸长量 $\Delta l_{1}$ 满足

$$
\Delta l _ {1} = \frac {m g}{k}\tag{①}
$$

当箱子自由下落时,系统质心将作加速度为 g 的自由落体运动。由于箱子与小球质量相等,即 m = M,可以认为质心始终处于弹簧中点。在质心系中由于质心加速引起的惯性力与外力之和(这里只有重力)平衡,因此 m 和 M 在质心系中只受弹簧弹力作用。m 和 M 各在半根弹簧作用下相对质心作谐振动,对应的弹性系数均为

$$
k _ {1} = 2 k\tag{②}
$$

振动周期均为

$$
T = \frac {2 \pi}{\omega} = 2 \pi \sqrt {\frac {m}{k _ {1}}} = 2 \pi \sqrt {\frac {\Delta l _ {1}}{2 g}}\tag{③}
$$

这里已利用式①。由于箱子着地时，弹簧长度正好与初始未下落时的弹簧长度相等，说明下落过程中， $m$ 和 $M$ 均经历了 $n$ （自然数）个振动周期，即

$$
t _ {n} = n T \quad (n = 1, 2, \dots)\tag{④}
$$

## 1) $h$ 的最小值为

$$
h = \frac {1}{2} g t _ {1} ^ {2} = \frac {1}{2} g T ^ {2} = \pi^ {2} \Delta l _ {1} = \frac {\pi^ {2} m g}{k}
$$

2) 一旦箱子着地并处于静止, 小球将在整个弹簧的弹力和重力的共同作用下作简谐振动, 即在弹力与重力作用的静平衡位置附近作简谐振动。由于箱子刚着地时弹簧长度与箱子未下落时相等, 因此, 箱子刚着地时, 小球正好于此平衡位置。但此时小球的速度为

$$
v = g T = 2 \pi g \sqrt {\frac {\Delta l _ {1}}{2 g}}
$$

则小球振动的振幅 $\Delta l_{2}$ 满足

$$
\frac {1}{2} k (\Delta l _ {2}) ^ {2} = \frac {1}{2} m v ^ {2}
$$

解得

$$
\Delta l _ {2} = \sqrt {2} \pi \Delta l _ {1}
$$

当小球刚接触箱底而未发生碰撞时， $l$ 应满足

$$
l = l _ {0} + \Delta l _ {1} + \Delta l _ {2} = l _ {0} + \Delta l _ {1} (1 + \sqrt {2} \pi) = l _ {0} + \frac {m g}{k} (1 + \sqrt {2} \pi)
$$

【例题8-7】半径为 $R$ 的圆在直线 $MN$ 上作纯滚动，圆上 $P$ 点的轨迹为一滚线，设滚线顶点(最低点)取作坐标原点， $x, y$ 轴如图8-例7(a)所示。

1）试写出轨迹上任一点 $P$ （用圆滚动角 $\varphi$ 表示)的坐标；

2) 若用一金属线弯成图中滚线形状, 固定在竖直平面内, y 轴铅直向上。设滚线上套一珠子, 珠子可以在滚线上无摩擦地滑动。试证明, 此珠子绕平衡位置的摆动是一个简谐振动, 且摆动中珠子离平衡位置 O 的距离 s 不必受小摆动限制。并求出小珠摆动周期。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/cb9f82ca45dcda44bb87c5baacadca0b6f5ac76e5e80fa57afdee189324f80d5.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/86a54b94ef0d9f79118fe9a74618728c6eb483295f94c2234453eb6dead82fbf.jpg)



图8-例7



(b)


这里给出的摆动被称为等时摆动。它与单摆的等时性相比，此处不受摆幅大小的限制。提示： $\Delta \sin \varphi = \cos \varphi \Delta \varphi, \Delta \cos \varphi = -\sin \varphi \Delta \varphi$ 。

分析与解 1) 从图 8-例 7(a) 中可以看出, 当 P 在坐标原点 O 时, $\varphi = 0$ ; 当 P 达 $(x, y)$ 时, 圆滚过 $\varphi$ 角, $\widehat{AD} = \overline{BD}$ 。P 点的坐标为

$$
x = R (\varphi + \sin \varphi)\tag{①}
$$

$$
y = R (1 - \cos \varphi)\tag{②}
$$

2）由于这个系统是一个保守系统，机械能守恒，所以在此利用能量方法判定珠子的运动。

设珠子的质量为 m，在重力作用下沿滚线作绕 O 点的摆动。珠子的位置 P 用离 O 点距离 s 表示，向右为正。运动中，珠子的机械能 E 守恒，有方程

$$
\frac {1}{2} m \left(\frac {\Delta s}{\Delta t}\right) ^ {2} + m g y = E\tag{③}
$$

与简谐振子的机械能守恒表达式

$$
\frac {1}{2} m v ^ {2} + \frac {1}{2} k x ^ {2} = E\tag{④}
$$

比较,若式③中重力势能可以改写成正比于 $s^{2}$ , 即

$$
m g y \propto s ^ {2}
$$

那么我们所讨论的珠子运动就是简谐振动，振动周期也可以直接仿简谐振子周期得到，有

$$
T = 2 \pi \sqrt {\frac {m}{k}}\tag{⑤}
$$

下面确定 $y$ 与 $s$ 的关系，利用

$$
\begin{array}{r l} (\Delta s) ^ {2} & = (\Delta x) ^ {2} + (\Delta y) ^ {2} = \left[ R (\Delta \varphi + \Delta \sin \varphi) \right] ^ {2} + \left[ - R \Delta \cos \varphi \right] ^ {2} \\ & = \left[ R \Delta \varphi (1 + \cos \varphi) \right] ^ {2} + \left[ R \sin \varphi \Delta \varphi \right] ^ {2} \\ & = 2 R ^ {2} (\Delta \varphi) ^ {2} (1 + \cos \varphi) = 4 R ^ {2} (\Delta \varphi) ^ {2} \cos^ {2} \left(\frac {\varphi}{2}\right) \end{array}
$$

因 $\Delta s > 0$ ，所以得

$$
\Delta s = 2 R \cos \frac {\varphi}{2} \cdot \Delta \varphi
$$

从坐标原点到 P 点, 曲线长度为

$$
\begin{array}{r l} s = & \sum \Delta s = 2 R \sum_ {\varphi = 0} ^ {\varphi} \cos \frac {\varphi}{2} \Delta \varphi = 4 R \sum \cos \frac {\varphi}{2} \cdot \Delta \frac {\varphi}{2} \\ = & 4 R \sum \Delta \sin \frac {\varphi}{2} = 4 R \sin \frac {\varphi}{2} \end{array}\tag{⑦}
$$

此结果说明,从 $\varphi=0$ 到 $\varphi=\pi$ 的半支摆线的线长为 4R,则一支摆线的线长为 8R。又利用 y 的表达式

$$
y = R (1 - \cos \varphi) = 2 R \sin^ {2} \frac {\varphi}{2} = 2 R \cdot \left(\frac {s}{4 R}\right) ^ {2} = \frac {s ^ {2}}{8 R}\tag{⑧}
$$

此处运算已利用式⑦。将式⑧代入式③，得

$$
\frac {1}{2} m \left(\frac {\Delta s}{\Delta t}\right) ^ {2} + \frac {1}{2} \left(\frac {m g}{4 R}\right) s ^ {2} = E\tag{⑨}
$$

式⑨表示珠子在滚线上的摆动是简谐振动，且对 $s$ 没有大小的限制，只要在此滚线上摆动即

可。再仿简谐振子周期公式⑤，得珠子在滚线上运动的周期

$$
T = 2 \pi \sqrt {\frac {m}{\frac {m g}{4 R}}} = 2 \pi \sqrt {\frac {4 R}{g}}\tag{⑩}
$$

注意（i）我们在运动学例题中讨论了滚线上各点的曲率半径， $O$ 点处的曲率半径正好是 $4R$ ，因此，在摆幅小时，式⑩表示与单摆的周期相同。由于单摆的摆长 $4R$ 保持不变，因此圆弧与 $MN$ 交点的 $x$ 坐标为 $2\sqrt{3} R$ ，而摆线与 $MN$ 交点的 $x$ 坐标为 $\pi R$ ，有

$$
2 \sqrt {3} R > \pi R
$$

图8-例7(b)中给出了两条曲线的比较。

（ii）为了复习切向动力学方程，下面对第2)小题，再给出一种解法。参阅图8-例7(a)，写出 $P$ 点在运动中的切向动力学方程

$$
m \frac {\mathrm{d} v}{\mathrm{d} t} = - m g j \cdot e _ {\tau}\tag{⑪}
$$

由于轨道法向支持力没有切向分量,所以方程中不出现。其中 $e\tau$ 为轨道切向单位矢量。利用珠子 P 的运动速度,写出

$$
e _ {\tau} = \frac {\boldsymbol {v}}{v} = \frac {v _ {x} \boldsymbol {i} + v _ {y} \boldsymbol {j}}{v}\tag{⑫}
$$

代入式⑪得

$$
m \frac {\mathrm{d} v}{\mathrm{d} t} = - m g \mathbf {j} \cdot \frac {1}{v} \left(v _ {x} \mathbf {i} + v _ {y} \mathbf {j}\right) = - m g \frac {v _ {y}}{v} = - m g \frac {\mathrm{d} y}{\mathrm{d} s}
$$

利用 $\mathrm{dy} = R\sin \varphi \mathrm{d}\varphi ,\mathrm{ds} = 2R\cos \frac{\varphi}{2}\mathrm{d}\varphi$ ，代入得

$$
m \frac {\mathrm{d} v}{\mathrm{d} t} = - m g \frac {R \sin \varphi \mathrm{d} \varphi}{2 R \cos \frac {\varphi}{2} \mathrm{d} \varphi} = - m g \sin \frac {\varphi}{2}
$$

再利用 $s = 4R\sin \frac{\varphi}{2}$ 代入得

$$
m \frac {\mathrm{d} v}{\mathrm{d} t} = - m g \cdot \frac {s}{4 R} = - \frac {m g}{4 R} s
$$

这是谐振动方程。珠子运动周期为

$$
T = 2 \pi \sqrt {\frac {4 R}{g}}
$$

这个结论与式⑩相同。

【例题8-8】圆柱体浮标的小运动。某种海上浮标由一个轻质实心圆柱体和一根刚性匀质细杆连接而成。圆柱体的半径为 $a$ ，长度为 $l$ ，质量均匀分布，密度为 $\rho$ 。细杆的质量等于圆柱体的质量，长度等于圆柱体的直径，密度远大于海水密度（海水密度记为 $\rho_0$ ）。设浮标处于图8-例8(a)所示平衡位置。

1）试导出图中 $\theta$ 角与 $\rho/\rho_{0}$ 之间的关系。设细杆体积很小，忽略不计。

2) 若浮标因受到某种干扰而竖直下压了一个小量，从而在其平衡位置附近上、下振动，如图8-例8(b)所示。试确定这种竖直方向振动的角频率，结果用 $a, g$ 和 $\theta$ 表达（其中 $g$ 为重力

加速度）。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8dd61a91f60f0609ea3ce8f36548d2a2021e5a254b4112eac3948006eaa1fa41.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/ba123af641d4a493fd42e8adbac927d0a64761218d1f4b3076ed6236cd25909c.jpg)



(b)



图8-例8


分析与解 1) 因为浮标总质量(包括圆柱体和细杆)为

$$
M = 2 \pi a ^ {2} l \rho
$$

而浮标排开水的体积小于 $\pi a^2 l$ ，排开水的质量小于 $\pi a^2 l\rho_0$ ，由图8-例8(a)中所示，必有

$$
\pi a ^ {2} l \rho_ {0} > 2 \pi a ^ {2} l \rho \quad \text {即} \quad \rho_ {0} > 2 \rho
$$

利用几何知识易得排开水的体积为

$$
V = l a ^ {2} (\theta - \sin \theta \cos \theta)
$$

此式中 $\theta$ 取值范围为: $0 < \theta < \pi$ 。利用平衡条件, 浮标重量等于水的浮力, 即

$$
2 \pi a ^ {2} l \rho = l a ^ {2} (\theta - \sin \theta \cos \theta) \rho_ {0}
$$

得到 $\theta$ 与 $\rho / \rho_0$ 的关系为

$$
\frac {\rho}{\rho_ {0}} = \frac {1}{2 \pi} (\theta - \sin \theta \cos \theta) = \frac {1}{2 \pi} \left(\theta - \frac {1}{2} \sin 2 \theta\right)
$$

2) 取水面为竖直向上 $z$ 轴的坐标原点, 平衡时与水平面同高的圆柱上一点为代表点 (可取在过柱中心竖直方向的直径上的点), 当浮标上、下振动时, 可用此代表点的坐标进行描述。设运动中浮标的坐标为 $z$ (代表点的坐标)。由于浮标重力不变, 当 $z$ 为正时, 浮力减小, 合力为负。则重力和浮力的合力为

$$
\begin{array}{r l} F = - \left\{l a ^ {2} (\theta - \sin \theta \cos \theta) - l a ^ {2} [ (\theta - \Delta \theta) - \sin (\theta - \Delta \theta) \cos (\theta - \Delta \theta) ] \right\} & \rho_ {0} g \\ = - \rho_ {0} g l a ^ {2} \left\{\Delta \theta - [ \sin \theta \cos \theta - \sin (\theta - \Delta \theta) \cos (\theta - \Delta \theta) ] \right\} \end{array}
$$

在小振动情况下， $\Delta \theta \ll 1$ 。利用三角函数公式以及 $\sin \Delta \theta \approx \Delta \theta, \cos \Delta \theta \approx 1$ ，并略去二级小量，化简得

$$
F = - \rho_ {0} g l a ^ {2} \cdot 2 \sin^ {2} \theta \Delta \theta = - 2 a \rho_ {0} l g \sin \theta \cdot z
$$

这里已利用: $a\Delta\theta\cdot\sin\theta=z$ 。这是一个与z成正比,方向与z方向相反的线性恢复力(此处又称准弹性力)。浮标的动力学方程为

$$
M a _ {z} = - (2 a \rho_ {0} l g \sin \theta) z
$$

振动角频率为

$$
\omega = \sqrt {\frac {2 a \rho_ {0} l g \sin \theta}{M}} = \sqrt {\frac {g \sin \theta}{\pi a} \cdot \frac {\rho_ {0}}{\rho}}
$$

将 1) 中结论代入, 最后得

$$
\omega = \sqrt {\frac {2 g \sin \theta}{a (\theta - \sin \theta \cos \theta)}}
$$

【例题8-9】内半径 $R = 30\mathrm{cm}$ 的薄圆筒 $O$ ，水平固定放置。半径为 $r = 10\mathrm{cm}$ 、质量为 $m^{\prime}$ 的匀质圆环 $O_{1}$ ，可以在薄圆筒内作纯滚动。质量为 m 的质点 A 固连在圆环 $O_{1}$ 的边缘上。当圆环 $O_{1}$ 处于薄圆筒 O 的最低位置时，质点 A 处于圆环的最高位置。设 $OO_{1}$ 与向下竖直线的夹角为 $\theta$ ，如图 8-例 9 所示。试求以下两种情况下圆环的稳定平衡位置 $\theta$ 以及圆环在此平衡位置附近微振动的周期 T：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/9d41c0eebadf99ebad8f07755253901e62565f42c0e9f8609082d3860d5c860f.jpg)



图8-例9


1) 当 $m' = 2m$ 时；

2) 当 $m = 2m'$ 时。

分析与解 过圆环中心 $O_{1}$ 作一条竖直线 $O_{1}A'$ ，它与 $O_{1}A$ 夹角为 $\varphi$ ，它是圆环从 $O_{1}A$ 的竖直位置运动到图示位置转过的绝对转角。根据

纯滚条件, $\theta$ 和 $\varphi$ 有关系

$$
R \theta = r (\theta + \varphi) \quad \text {即} \quad (R - r) \dot {\theta} = r \dot {\varphi}
$$

由题给数据, $R=3r=30cm$ ,有

$$
\varphi = 2 \theta \quad \text {或} \quad \dot {\varphi} = 2 \dot {\theta}\tag{①}
$$

本题是一个保守系统,采用能量法处理。

(i) 系统动能

$$
\begin{array}{r l} T & = \frac {1}{2} m ^ {\prime} (r ^ {2} \dot {\varphi} ^ {2}) + \frac {1}{2} m ^ {\prime} (r ^ {2} \dot {\varphi} ^ {2}) + \frac {1}{2} m \left(2 r \cos \frac {\theta + \varphi}{2}\right) ^ {2} \dot {\varphi} ^ {2} \\ & = 4 m ^ {\prime} r ^ {2} \dot {\theta} ^ {2} + 8 m r ^ {2} \cos^ {2} \frac {3 \theta}{2} \cdot \dot {\theta} = \frac {1}{2} f (\theta) \dot {\theta} ^ {2} \end{array}
$$

其中

$$
f (\theta) = 8 \left(m ^ {\prime} + 2 m \cos^ {2} \frac {3 \theta}{2}\right) r ^ {2}\tag{②}
$$

这里在写圆环动能时利用了: 圆环在不动的表面作纯滚动时, 环心动能等于相对环心转动动能。

系统势能(设 O 点处重力势能为零)

$$
\begin{array}{r l} V & = - m ^ {\prime} g (R - r) \cos \theta + [ - m g (R - r) \cos \theta + m g r \cos \varphi ] \\ & = - (m ^ {\prime} + m) g (R - r) \cos \theta + m g r \cos \varphi \\ & = - 2 (m ^ {\prime} + m) g r \cos \theta + m g r \cos 2 \theta . \end{array}\tag{③}
$$

（ii）求解受力为零的平衡位置。

$$
F = - \frac {\mathrm{d} V}{\mathrm{d} \theta} = - V ^ {\prime} (\theta) = - 2 g r [ (m ^ {\prime} + m) \sin \theta - m \sin 2 \theta ]
$$

$$
= - 2 g r \sin \theta [ (m ^ {\prime} + m) - 2 m \cos \theta ]\tag{④}
$$

$$
V ^ {\prime \prime} (\theta) = 2 g r [ (m ^ {\prime} + m) \cos \theta - 2 m \cos 2 \theta ] (\text {后面待用})\tag{⑤}
$$

$$
F = 0 \quad \text {即} \quad \sin \theta [ (m ^ {\prime} + m) - 2 m \cos \theta ] = 0
$$

求得平衡位置：

$$
\theta_ {1} = 0\tag{⑥}
$$

$$
\theta_ {2} = \pi
$$

$$
\theta_ {3} = \arccos \frac {m ^ {\prime} + m}{2 m}\tag{⑦}
$$

⑧ 

存在 $\theta_{3}$ 的条件为 $|\cos \theta_3| \leqslant 1$ ，则 $m' \leqslant m$ 。

（iii）讨论平衡位置的稳定性。

利用式⑤, 分别计算。

$$
V ^ {\prime \prime} (\theta_ {1}) = V ^ {\prime \prime} (0) = 2 g r [ (m ^ {\prime} + m) - 2 m ] = 2 g r (m ^ {\prime} - m)\tag{⑨}
$$

当 $m' = 2m$ ，即 $m' > m$ 时， $V''(\theta_{1}) > 0, \theta = \theta_{1}$ 是稳定平衡位置；当 $m = 2m'$ ，即 $m' < m$ 时， $V''(\theta_{1}) < 0, \theta = \theta_{1}$ 为不稳定平衡位置。

$$
V ^ {\prime \prime} (\theta_ {2}) = V ^ {\prime \prime} (\pi) = 2 g r [ - (m ^ {\prime} + m) - 2 m ] = - 2 g r (m ^ {\prime} + 3 m) <   0\tag{⑩}
$$

不管是 $m' = 2m$ ，还是 $m = 2m'$ ， $\theta = \theta_2$ 均为不稳定平衡位置。

$$
\begin{array}{r l} V ^ {\prime \prime} (\theta_ {3}) & = V ^ {\prime \prime} \left(\arccos \frac {m ^ {\prime} + m}{2 m}\right) \\ & = 2 g r \left\{(m ^ {\prime} + m) \frac {m ^ {\prime} + m}{2 m} - 2 m \left[ 2 \frac {(m ^ {\prime} + m) ^ {2}}{4 m ^ {2}} - 1 \right] \right\} \\ & = \frac {g r}{m} (3 m + m ^ {\prime}) (m - m ^ {\prime}) \end{array}\tag{⑪}
$$

根据式⑧的说明,平衡位置 $\theta_{3}$ 只能在 $m^{\prime}\leqslant m$ 时存在,这里又有在 $m^{\prime}<m$ 条件下 $V^{\prime\prime}(\theta_{3})>0$ ,所以在 $\theta_{3}$ 平衡是稳定的。

结论是，在 $m' > m$ 时， $\theta = \theta_0 = 0$ 是稳定平衡位置；在 $m' < m$ 时， $\theta = \theta_3 = \arccos \frac{m' + m}{2m}$ 是稳定平衡位置。

（iv）稳定平衡位置附近的小振动。

在 $m' = 2m$ 条件下，由式⑨、②分别得

$$
V ^ {\prime \prime} (0) = 2 g r (m ^ {\prime} - m) = 2 m g r\tag{⑫}
$$

$$
f (0) = 8 \left(m ^ {\prime} + 2 m\right) r ^ {2} = 3 2 m r ^ {2}\tag{⑬}
$$

利用式⑯、⑰、⑱得圆频率、周期分别为

$$
\omega = \sqrt {\frac {V ^ {\prime \prime} (0)}{f (0)}} = \sqrt {\frac {2 m g r}{3 2 m r ^ {2}}} = \sqrt {\frac {g}{1 6 r}}\tag{⑭}
$$

$$
T = 2 \pi \sqrt {\frac {1 6 r}{g}} = 2. 5 4 (\mathrm{s})\tag{⑮}
$$

在 $m=2m'$ 条件下，稳定平衡位置

$$
\theta = \theta_ {3} = \arccos \frac {m ^ {\prime} + m}{2 m} = \arccos \frac {3}{4} = 0. 7 2 3 (\mathrm{rad})\tag{⑯}
$$

再由⑪、②分别得

$$
V ^ {\prime \prime} \left(\theta_ {3}\right) = \frac {g r}{m} \left(3 m + m ^ {\prime}\right) \left(m - m ^ {\prime}\right) = \frac {g r}{2 m ^ {\prime}} \cdot 7 m ^ {\prime 2} = \frac {7}{2} m ^ {\prime} g r\tag{⑰}
$$

$$
f \left(\theta_ {3}\right) = 8 \left(m ^ {\prime} + 2 m \cos^ {2} \frac {3 \theta_ {3}}{2}\right) r ^ {2} = 8 m ^ {\prime} r ^ {2} \left(1 + 4 \cos^ {2} \frac {3 \theta_ {3}}{- 2}\right)\tag{⑱}
$$

圆频率、周期分别为

$$
\omega = \sqrt {\frac {V ^ {\prime \prime} \left(\theta_ {3}\right)}{f \left(\theta_ {3}\right)}} = \sqrt {\frac {\frac {7 m ^ {\prime} g r}{2}}{8 m ^ {\prime} r ^ {2} \left(1 + 4 \cos^ {2} \frac {3 \theta_ {3}}{2}\right)}} = 4. 7 6\tag{⑲}
$$

$$
T = \frac {2 \pi}{\omega} = 1. 3 2 (\mathrm{s})\tag{⑳}
$$

【例题8-10】在水平桌面上，质量分别为 $M$ 和 $m$ 的两物块由一个劲度系数为 $k$ 的弹簧相连。物块与桌面间的摩擦系数均为 $\mu$ 。开始时，弹簧处于原长 $l_0, m$ 静止，而 $M$ 以 $v_0 = \sqrt{\frac{6Mmg^2\mu^2}{k(M + m)}}$ 的速度拉伸弹簧。如图8-例10(a)所示。试求：当弹簧达最大拉伸时的伸长量。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/bb21c714ad241afc5adec062c53c439593ffa7b139ae413b809b39816b7304e4.jpg)


分析与解 在 M 以速度 $v_{0}$ 拉伸弹簧时, m 可能被拉动, 也可能未被拉动。对两种情况分别讨论。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/4a45cd1056ec23b571f547478d0281064841aead3b9df9e7ef376b1a8fa010fd.jpg)


(1) m 始终不动。此时弹簧的最大伸长量满足

$$
l \leqslant \frac {\mu m g}{k}\tag{①}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e6508278949b5f3603cab14f6cf79114116f776bd3bb7d01b62c9b9e068dc67b.jpg)



图8-例10


在弹簧拉伸过程中,满足机械能守恒

$$
\frac {1}{2} M v _ {0} ^ {2} = \frac {1}{2} k l ^ {2} + \mu M g l\tag{②}
$$

代入 $v_{0}^{2} = \frac{6Mmg^{2}\mu^{2}}{k(M + m)}$ ，求解方程②，有

$$
\begin{array}{l} l ^ {2} + \frac {2 \mu M g}{k} l - \frac {M}{k} \cdot \frac {6 M m g ^ {2} \mu^ {2}}{k (M + m)} = 0 \\ l ^ {2} + \frac {2 \mu M g}{k} l - \frac {6 m}{M + m} \left(\frac {\mu M g}{k}\right) ^ {2} = 0 \end{array}
$$

得合理解

$$
l = \frac {\mu M g}{k} \left(\sqrt {\frac {M + 7 m}{M + m}} - 1\right)\tag{③}
$$

这就是 $m$ 始终不动条件下弹簧最大拉伸时的伸长量。

把式③代入式①, 得

$$
\frac {\mu M g}{k} \left(\sqrt {\frac {M + 7 m}{M + m}} - 1\right) \leqslant \frac {\mu m g}{k}
$$

化简,整理得

$$
\frac {M + 7 m}{M + m} \leqslant \left(\frac {M + m}{M}\right) ^ {2}
$$

从中解得

$$
M \leqslant m\tag{④}
$$

由此可以得到，当 $M > m$ 时， $m$ 将被拉动。

(2) 当 M > m 时, m 被拉动。这种情况, 可以分成两个阶段:

(i) 从初始状态, 到 m 达将动未动状态;

（ii）m 从将动未动状态，到弹簧拉伸量达最大 l 时的状态，这种状态就是 M、m 以相同速度向右运动的状态。

第(i)阶段, 设 m 刚达将动未动状态时, M 的速度达 $v'$ , 如图 8-例 10(b) 所示。根据机械能守恒, $v'$ 满足方程

$$
\frac {1}{2} M v ^ {\prime 2} = \frac {1}{2} M v _ {0} ^ {2} - \frac {1}{2} k \left(\frac {\mu m g}{k}\right) ^ {2} - \mu M g \frac {\mu m g}{k}\tag{⑤}
$$

第（ii）阶段，考虑到在桌面系中利用联系初、末态的动量定理，因难于确定经历时间，无法计算外力的冲量；利用联系初、末态的动能定理，因难于确定作为外力的两个摩擦力各自的位移，无法计算外力做功。所以改用质心系处理，质心系的优点是：质心系是一个零动量系，并且两摩擦力的两个位移有确定的关系；在质心系中使用动能定理时，可以不考虑质心有无加速度运动，也可以写出两摩擦力做的功，便于使用动能定理。

质心系中，在相同时间间隔 $\Delta t$ 内，设 m 和 M 的位移大小分别为 $\Delta x$ 和 $\Delta \bar{X}$ ，方向相反。因质心系是一个零动量系，得关系

$$
m \Delta x = M \Delta \bar {X}\tag{⑥}
$$

再看在桌面系中,这个运动阶段,摩擦力方向相同。在质心系中有相同的结论。因此,在本阶段运动的整个过程中,两摩擦力做功之和为

$$
W = \sum (\mu m g \Delta x - \mu M g \Delta \bar {X}) = 0\tag{⑦}
$$

这里已利用式⑥。再利用在质心系中联系初末态的功能原理，得

$$
\frac {1}{2} \frac {M m}{M + m} v ^ {\prime 2} + \frac {1}{2} k \left(\frac {\mu m g}{k}\right) ^ {2} = \frac {1}{2} k l ^ {2}\tag{⑧}
$$

其中左式第一项为初态时质心系中的动能, 右式中因为 m、M 共同速度前进, 相对质心动能为零, 没有动能项。

联立式⑤、⑧，代入 $v_{0}^{2}$ ，消去 $v^{\prime 2}$ ，解出最大拉伸时的伸长量

$$
l = \frac {\mu m g}{k (M + m)} \sqrt {5 M ^ {2} - M m}\tag{⑨}
$$

式⑨的第二种解法:由第一种解法的分析中已知,在桌面系中不便于使用动量定理和动能定理,但可以使用动力学方程处理。下面给出这种处理。如图8-例10(c)所示,分别写出m和M的动力学方程

$$
m a _ {1} = k \left(x _ {2} - x _ {1} - l _ {0}\right) - \mu m g\tag{⑩}
$$

$$
M a _ {2} = - k \left(x _ {2} - x _ {1} - l _ {0}\right) - \mu M g\tag{⑪}
$$

联立式⑩、⑪，写出 $m \times$ 式(11) $-M \times$ 式(10)，得

$$
M m \left(a _ {2} - a _ {1}\right) = - k (m + M) \left(x _ {2} - x _ {1} - l _ {0}\right)\tag{⑫}
$$

令 $x = x_{2} - x_{1} - l_{0}$ （弹簧伸长量）， $a = a_{2} - a_{1}$ （ $M$ 相对 $m$ 的相对加速度），代入方程⑫，得

$$
\frac {M m}{M + m} a = - k x\tag{⑬}
$$

这是 M 相对 m 运动的二体动力学方程, 是一个谐振动方程, 其解为

$$
x = A \cos (\omega t + \varphi), \quad v = - \omega A \sin (\omega t + \varphi), \quad \omega^ {2} = \frac {(M + m) k}{M m}
$$

其中 $A, \varphi$ 为待定常量，且 $A$ 为弹簧的最大伸长量[即方程⑧或⑨中的 $l$ ]。

利用初始条件： $t = 0$ 时， $x(0) = \mu mg / k, v(0) = v'$ 。代入 $x, v$ 的表达式，得

$$
\frac {\mu m g}{k} = A \cos \varphi , \quad v ^ {\prime} = - \omega A \sin \varphi
$$

得最大拉伸量 $l$ 满足

$$
l ^ {2} = A ^ {2} = \left(\frac {\mu m g}{k}\right) ^ {2} + \left(- \frac {v ^ {\prime}}{\omega}\right) ^ {2} = \left(\frac {\mu m g}{k}\right) ^ {2} + v ^ {\prime 2} \frac {M m}{k (M + m)}
$$

方程两边均乘 $k / 2$ ，得

$$
\frac {1}{2} k l ^ {2} = \frac {1}{2} k A ^ {2} = \frac {1}{2} k \left(\frac {\mu m g}{k}\right) ^ {2} + \frac {1}{2} \frac {M m}{M + m} v ^ {\prime 2}\tag{⑭}
$$

这就是方程⑧。后面的计算与第一种解法相同。所以最大伸长量 l 的表达式与式⑨相同。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c167441fde4d389e2241319518e521927dd2e2e3d79b7f421dc70f8af3e47f68.jpg)



图8-例11


【例题8-11】质量分别为 $M, m, m$ 的三个小球 $P, A_{1}, A_{2}$ 在光滑水平面上沿一直线静止放置， $A_{1}, A_{2}$ 间有一弹性系数为 $k$ 的轻弹簧连接。初始时，弹簧处于自然长度状态， $P$ 球对准 $A_{1}$ 作初速 $v_{0}$ 的匀速运动，如图8-例11所示。 $P$ 与 $A_{1}$ 发生弹性碰撞后，观察到 $P, A_{1}$ 两球间发生一次相遇不相碰事件。试求 $M / m$ 为多大？（给出3位有效数字）

分析与解 所谓相遇不相碰事件是指 $P, A_{1}$ 运动中某时

刻到达同一位置、相对速度为零的一个状态。

如图 8-例 11 所示, 设 $P, A_{1}$ 相碰点作为三球连线方向 x 轴的坐标原点, 相碰时刻取为 t = 0。

(i) P 与 $A_{1}$ 弹性碰撞, 分别写出动量、动能守恒方程

$$
M v _ {0} = M v _ {P} + m v _ {1} (0)\tag{①}
$$

$$
\frac {1}{2} M v _ {0} ^ {2} = \frac {1}{2} M v _ {P} ^ {2} + \frac {1}{2} m v _ {1} ^ {2} (0)\tag{②}
$$

联立解得

$$
v _ {P} = \frac {M - m}{M + m} v _ {0}, \quad v _ {1} (0) = \frac {2 M}{M + m} v _ {0}\tag{③}
$$

$P$ 球尔后的运动坐标和速度分别为

$$
x _ {P} = v _ {P} t = \frac {M - m}{M + m} v _ {0} t, \quad v _ {P} = \frac {M - m}{M + m} v _ {0}\tag{④}
$$

（ii）考察碰后弹性系统。设系统质心为 C，因系统不受水平外力，所以 C 将作匀速直线运动。易知质心 C 的速度

$$
v _ {C} = \frac {1}{2} v _ {1} (0) = \frac {M}{M + m} v _ {0}\tag{⑤}
$$

$A_{1}$ 球沿 $x$ 方向相对 $C$ 的初速度

$$
v _ {1} ^ {\prime} (0) = v _ {1} (0) - v _ {C} = \frac {M}{M + m} v _ {0}\tag{⑥}
$$

弹簧弹性系数为 k，从 $A_{1}$ 到 C 的一段弹簧的弹性系数为 $k'$ ，有

$$
k ^ {\prime} = 2 k\tag{⑦}
$$

$A_{1}$ 小球在弹簧系统质心系中作简谐振动, 方程为

$$
x _ {1} ^ {\prime} = A \cos (\omega t + \varphi), \quad \omega = \sqrt {\frac {k ^ {\prime}}{m}} = \sqrt {\frac {2 k}{m}}, \quad v _ {1} ^ {\prime} = - A \omega \sin (\omega t + \varphi)
$$

由初始条件： $t = 0$ 时， $x_{1}^{\prime}(0) = 0,v_{1}^{\prime}(0) = \frac{M}{M + m} v_{0}$ 得

$$
\left\{ \begin{array}{l} 0 = A \cos \varphi \\ \frac {M v _ {0}}{M + m} = - A \omega \sin \varphi \end{array} \right.
$$

从中解得

$$
A = \frac {v _ {1} ^ {\prime} (0)}{\omega} = \frac {M v _ {0}}{M + m} \sqrt {\frac {m}{2 k}}, \quad \varphi = - \frac {\pi}{2}
$$

代入 $x_{1}^{\prime}$ 的表达式，得

$$
x _ {1} ^ {\prime} = \frac {M v _ {0}}{M + m} \sqrt {\frac {m}{2 k}} \sin \sqrt {\frac {2 k}{m}} t\tag{⑧}
$$

由此可得 $A_{1}$ 小球在水平面参照系中沿 $x_{\mathrm{a}}$ 方向的运动坐标和速度分别为

$$
x _ {1} (t) = x _ {1} ^ {\prime} + v _ {C} t = \frac {M}{M + m} v _ {0} \left(\sqrt {\frac {m}{2 k}} \sin \sqrt {\frac {2 k}{m}} t + t\right)\tag{⑨}
$$

$$
v _ {1} (t) = \frac {\mathrm{d} x _ {1} (t)}{\mathrm{d} t} = \frac {M}{M + m} v _ {0} \left(\cos \sqrt {\frac {2 k}{m}} t + 1\right)\tag{⑩}
$$

（iii）设 $P$ 与 $A_{1}$ 相遇不相碰的时刻为 $t_0$ ，满足条件

$$
x _ {P} (t _ {0}) = x _ {1} (t _ {0}), \quad v _ {P} (t _ {0}) = v _ {1} (t _ {0})\tag{⑪}
$$

即

$$
\frac {M - m}{M + m} v _ {0} t _ {0} = \frac {M}{M + m} v _ {0} \left(\sqrt {\frac {m}{2 k}} \sin \sqrt {\frac {2 k}{m}} t _ {0} + t _ {0}\right)\tag{⑫}
$$

$$
\frac {M - m}{M + m} v _ {0} = \frac {M}{M + m} v _ {0} \left(\cos \sqrt {\frac {2 k}{m}} t _ {0} + 1\right)\tag{⑬}
$$

化简为

$$
\sin \sqrt {\frac {2 k}{m}} t _ {0} = - \frac {m}{M} \sqrt {\frac {2 k}{m}} t _ {0}\tag{⑭}
$$

$$
\cos \sqrt {\frac {2 k}{m}} t _ {0} = - \frac {m}{M}\tag{⑮}
$$

由式⑭、⑮可以判定 $\sqrt{\frac{2k}{m}} t_0$ 一定在第三象限。这两式还能等效地写为

$$
\left(- \frac {m}{M}\right) ^ {2} + \left(- \frac {m}{M} \sqrt {\frac {2 k}{m}} t _ {0}\right) ^ {2} = 1\tag{⑯}
$$

$$
\tan \sqrt {\frac {2 k}{m}} t _ {0} = \sqrt {\frac {2 k}{m}} t _ {0}\tag{⑰}
$$

由式⑯得

$$
\sqrt {\frac {2 k}{m}} t _ {0} = \sqrt {\left(\frac {M}{m}\right) ^ {2} - 1}\tag{⑱}
$$

代入式⑰,得

$$
\tan \sqrt {\left(\frac {M}{m}\right) ^ {2} - 1} = \sqrt {\left(\frac {M}{m}\right) ^ {2} - 1}\tag{⑲}
$$

由于 $\sqrt{\frac{2k}{m}} t_0$ 在第三象限，所以由式⑱知

$$
\pi <   \sqrt {\left(\frac {M}{m}\right) ^ {2} - 1} <   \frac {3}{2} \pi\tag{⑳}
$$

由式⑲和⑳，就可以在式⑳区间内利用计算器求出等同于式⑲的方程

$$
\tan x = x
$$

的解

$$
x = \sqrt {\left(\frac {M}{m}\right) ^ {2} - 1} = 4. 4 9 3 4
$$

最后解得

$$
\frac {M}{m} = 4. 6 0
$$

## 习题8

8-1 在光滑水平面上的两个小球质量为 $m_{1}$ 和 $m_{2}$ ，由一个轻的弹簧连接着。设小球只沿着弹簧轴线方向振动，当 $m_{1}$ 固定时， $m_{2}$ 每秒振动 $n$ 次。试求：

1) 当 $m_{2}$ 固定时, $m_{1}$ 每秒振动多少次?

2) 若 $m_{1}$ 和 $m_{2}$ 均是自由时，则它们每秒钟振动多少次？

8-2 如图 8-习 2 所示, 两个系统, 每个都是由两个质量均为 m 的相同物体组成, 两物间用弹性系数为 k 的弹簧相连。两系统以大小相同的恒定速度相向运动。运动中弹簧保持自然长度。某初始时刻, 两系统相距 L, 问再经过多长时间, 这两系统重新回到初始时刻的位置, 但速度相反。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8eda7f009ef7bc116d2c08a8050e0f33a77dd052fdeb96ee5c0fe584f85a7749.jpg)



图8-习2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/45e84e987f87a09733d1abe0d2bfbd396882f461579bb1288fa979e8b70f08a7.jpg)



图8-习3


8-3 如图 8-习 3 所示, 圆柱体半径为 $r$ , 高为 $h$ , 质量为 $m$ , 悬挂于竖直弹簧下端, 弹簧倔强系数为 $k$ 。初始时, 圆柱体的下半部 $h/2$ 浸在足够宽大的水池中处于静止。然后用外力使圆柱体沿竖直方向再没入水中一小段距离, 但不使全部没入, 撤去外力后, 圆柱体作什么运动? 周期多大? 忽略物体运动时水的各种阻力。设水的密度为 $\rho$ 。

8-4 如图 8-习 4 所示, 弹性系数为 k 的轻质弹簧一端与固定点 A 相连, 另一端系一质量为 $m_{1}$ 的物块 1, 物块 1 置于光滑的斜面上 (斜面倾角为 $\theta$ ), 并用轻绳经过一个定滑轮和一个动滑轮与固定点 B 相连。动滑轮下悬挂一质量为 $m_{2}$ 的物块 2。初始时, 系统保持静平衡。求当物块 2 受到竖直方向扰动后弹簧的振动周期。设两滑轮质量可略, 无阻力。

8-5 如图 8-习 5 所示, 倔强系数为 k 的弹簧上端固定, 下端与一质量为 M 的圆柱体相连, 圆柱体不转动。一根细柔绳跨过圆柱体, 两端各系质量为 $m_{1}$ 和 $m_{2}$ 的重物, 细绳子在圆柱体上无摩擦地滑动。弹簧和细绳的质量均可略而不计。试求上述系统中弹簧的振动周期 (两重物运动期间)。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/bd311d78be79eb0719a4e0fdf241044107adf1a6cdec6ec1835d5c24a1d16eda.jpg)



图8-习4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3a47b2f64f6c2da18bbbcc5e7f2b46eddffbe10b84d8fe0cca92601817f6a930.jpg)



图8-习5


8-6 一个倔强系数为 $k$ 的弹簧，下端固定在桌子上，上端固连一个托盘，以便盛物。托盘弹簧系统处于静止平衡，如图8-习6所示。今有一个小球置于托盘中，保持静平衡，弹簧被压缩了距离 $d$ ，然后再用力将小球向下压，使弹簧又压缩了距离 $c$ ，而且 $c > d$ （均在弹簧的弹性限度之内）。然后去掉外力，在弹力作用下，小球上升。求小球上升到最高点所需的时间。

8-7 如图 8-习 7 所示, 此装置中杆 AB 和弹簧质量不计。由图中标出的量求此系统作微小振动的固有周期。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e0ab8528dc3170ba13931740a869f81f064870a0032bd5ec6ad4c0b2b4e16e75.jpg)



图8-习6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3565b210afcdf5fc4a921d83095ebe2ab2b4b4d56b034e2e2a2bc3c723d5b3b7.jpg)



图8-习7


8-8 如图 8-习 8 所示, 固定斜面的倾角为 $30^{\circ}$ , 弹簧的倔强系数 $k = 100$ 牛顿/米, 其一端固定在斜面上端, 另一端与木块相连, 木块质量 $M = 1.0$ 千克。现先用手控制使木块静止于斜面上的 O 点, 此时弹簧恰处于无形变状态, 然后静止释放木块。设木块下滑过程中与斜面间的滑动摩擦系数 $\mu = 0.30$ , 求木块下滑过程中可达到的最大速度是多少? (取 g = 10 米/秒 $^{2}$ )

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/bdb0ad97fcba8defaa281022caa226a4646a2087f3b0ab450276e485202b7665.jpg)



图8-习8


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/b99311b38259e0114eeb9e25c509497031d595fec953e6fb79c7873ab737a041.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/476d88c6f2537d17a2825d5360b44cd1e17ee4c043064e2ed5ca7a56b263faf2.jpg)



图8-习9



(b)


8-9 如图 8-习 9(a) 所示, 一块正三角形的刚性轻质薄板, 边长为 a, 边 AB 两端悬挂于两固定点, C 点固定一质量为 m 的质点。薄板通过 A、B 处的光滑铰链可以在垂直于板平面无摩擦摆动: 求:

1）如图8-习9(a)，A、B点同高，求小摆动周期；

2）如图8-习9(b)， $A,B$ 高度不同， $AB$ 与水平方向成 $\varphi$ 角，求小摆动周期。

8-10 如图 8-习 10 所示, 在水平光滑桌面上有一光滑小孔 O, 一条倔强系数为 k 的轻而细的弹性绳穿过小孔 O, 绳的另一端固定于位于小孔 O 的正下方 A 点, 另一端系一质量为 m 的质点。弹性绳自然长度等于 OA, 现将质点沿桌面拉至 B 处 (设 OB = l), 并将质点沿垂直于 OB 方向给一水平速度 $v_{0}$ 。试求:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/6be748f866dab2cec22e7ef9a62d8a4186b9eb0b77f13fbcc23d1ba956cb5edd.jpg)



图8-习10


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/7c708197f82323286544fa602e594474398a3ec1fb7f712518df3c3a05f0d7a2.jpg)



图8-习11


1) 质点绕 $O$ 点转过 $90^{\circ}$ 至 $C$ 点所需的时间；

2) 质点到达 C 点时的速度及 C 点至 O 点的距离。

8-11 如图 8-习 11 所示, $PP'$ 为光滑水平导轨, 质量为 M 的物块置于此导轨上, 可以自由左右滑动。另有一摆长为 l、摆球质量为 m 的单摆悬挂于物块 M 上一点 O, 初始时, 手持 M 和 m, 使摆线与竖直方向成一小角度, 然后自由释放使系统运动。求此单摆小振幅摆动周期。

8-12 一质量为 $m$ 的物体置于光滑水平面上，并与一个劲度系数为 $k$ 的水平安置的轻质弹簧相连，弹簧另一端固定在墙面上。开始时，弹簧处于自然长度的状态，物体静止，若从某时起对此物体作用一个沿弹簧轴线方位的水平恒力 $F$ 。试问此恒力 $F$ 作用多长时间 $t$ ，当撤去 $F$ 后此刻物体静止。（阻力不计）

8-13 将一个弹性系数为 $k$ 的水平放置的弹簧一端固定在竖直墙上，另一端连接一质量为 $m$ 的物体。物体与地面的滑动摩擦系数为 $\mu$ 。在弹簧伸长到最大距离 $l$ 的瞬时，用手指弹此物体，使物体以速度 $v_{0}$ 开始向墙方向运动。假设振动是稳定的，并且弹簧回弹的最大伸长仍为 $l$ （设 $l > \mu mg / k$ ），试确定速度 $v_{0}$ 。

8-14 一根劲度系数为 $k$ 的轻弹簧水平放置，一端固定，另一端连接一个质量为 $m$ 的物块，放在水平桌面上。现将物块沿弹簧长度方向拉离平衡位置 $O$ ，使它到 $O$ 点距离为 $x_0$ 时静止释放。此后物体在平衡位置附近来回运动。由于摩擦，振动不断衰减。当物块第 $n$ 次速度为零时，恰好停在平衡位置处，求物块与桌面间的摩擦系数。

8-15 金字塔形(正四棱锥形)的冰山漂浮在海水中,平衡时,冰山底部呈水平,塔顶离水面高度为 h,试求冰山自身高度 H 和冰山在平衡位置附近作竖直方向小振动的周期 T。设冰

的密度为 $\rho$ ，海水的密度为 $\rho_{0}, \rho_{0} > \rho$ 。

8-16 自然长度为 $l_{0}$ 、劲度系数为 k 的轻弹簧，两端系质量均为 m=0.1 千克的点物体 A、B。现让此弹簧 A 端朝下，竖直地自由下落到水平桌面。开始下落时，A 距桌面的高度为 H=2 米，弹簧无伸长和压缩。A 与桌面发生弹性碰撞后跃离桌面。当 A 第二次接触桌面时，发现弹簧的压缩达到最大。求：

1) 弹簧劲度系数 k 的大小;

2) A 第二次与桌面接触时的速度。

8-17 如图 8-习 17 所示, 质量为 M 的 U 型槽盒置于光滑水平面上, 质量为 m 的物块用两根劲度系数均为 k 的轻质弹簧与 U 型槽盒左、右壁相连接, 系统初始静止。现施一水平恒力 F 作用于 U 型槽盒左外侧, 试求物块相对于槽的运动规律。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2cbd2cdde1f577e52c84892bc8bf333958334b2dd3d64b2d56371564889ed471.jpg)



图8-习17


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/49cdd87000d3f22511647254a559aeb078686f8243e4e1c0af4fa825643ca501.jpg)



图8-习18


8-18 两个大小相同的、平行的滚轮，以同样的转速按图 8-习 18 所示的方向旋转。在两滚轮上平放着一个均匀的台面，重量为 P，台面的中心和两个滚轮间距离的中心稍微错开一些。两个滚轮轴心的距离为 2l。滚轮和台面的摩擦系数为 $\mu$ 。试描述台面的运动。

8-19 长为 l 的轻质刚性杆，一端由一无摩擦的铰链悬挂于天花板上，另一端系一质量为

$m$ 的质点。当此系统作小角度摆动时，摆动周期为 $T_{0} = 2\pi \sqrt{\frac{l}{g}}$ 。今在刚性杆上离悬挂点距离 $x$ 处再固定一个质量同为 $m$ 的质点。如图8-习19所示。（当 $\theta \ll 1$ 时， $\cos \theta \approx 1 - \theta^2 / 2$ ）

1) 求此系统在小角度摆动时的摆动周期 T;

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/64bc6895e754c2c31ff92290a90c2dc771271cb1aea142b93228200e296b8653.jpg)


2） $x$ 取何值时，系统摆动周期取极小值。

8-20 放置在水平面上的两根完全相同的轻质弹簧与质量为 m 的物体组成弹性振子, 每根弹簧的劲度系数均为 k, 弹簧的一端固定在墙上, 另

图8-习19

一端与物体相接，物体与水平面间的静摩擦系数和滑动摩擦系数均为 $\mu$ 。当两弹簧恰为原长时，物体位于 O 点。现将物体向右拉离 O 点至 $x_{0}$ 处（不超过弹性限度），然后将物体由静止释放。如图 8-习 20 所示。设弹簧被压缩及拉伸时其整体不弯曲，一直保持在一直线上。现规定物体从最右端运动到最左端（或从最左端运动到最右端）为一个振动过程。求：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/620e6634d8d13b223455d572a7891aefc388167460b2b888eda197d079244377.jpg)



图8-习20


1）从释放到物体停止运动，物体共进行了多少个振动过程？

2) 从释放到物体停止运动, 物体共用了多少时间?

3) 物体最后停在什么位置?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/be953bd830b1f3721485ce447b505ace725453f39648ef75d9cf1108074d4711.jpg)


4) 整个过程中物体克服摩擦力做了多少功?

8-21 在两条柔软的弹性轻绳中间连着一个小球, 这两绳的另一端分别固定于同一竖直线上的 O 点和 $\dot{O}'$ 点, 如图 8-习 21 所示。已知上、下绳的倔强系数分别为 $k_{1}=8.0$ 牛顿/米和 $k_{2}=12.0$ 牛顿/米。小球静止时位于图中 C 点处, 这时上、下绳相对各自的自然长度分别伸长了 $l_{1}=0.080$ 米和 $l_{2}=0.030$ 米。现在将小球沿竖直方向下拉到与平衡位置 C 的距离 $l_{3}=0.080$ 米处, 然后轻轻释放。求小球从释放开始到第一次回到该释放点所需的时间。(取 g=10.0 米/秒 $^{2}$ )


图8-习21


8-22 一个球形肥皂泡，质量为 m，其内充有空气（不计空气质量），泡外为真空，平衡时半径为 $r_{0}$ 。由于受到扰动，肥皂泡作微小径向膨胀、收缩振动，求振动周期。设振动过程中，泡内空气温度保持不变。已知肥皂膜的表面张力

系数为 $\alpha$ 。

8-23 在光滑平面上自由放置一轻弹簧, 其左端固定, 右端系着物块 $P$ 。另一物块 $Q$ 在 $P$ 的右边与它紧靠, $Q$ 的质量是 $P$ 的 2.5 倍。 $P$ 与 $Q$ 的右边有一壁与弹簧垂直, 物块与此壁相距 $L = 14\pi / 13$ 厘米。今使 $P, Q$ 从原来位置向左移一段距离, 并令其处于静止状态后予以释放。已知 $P$ 在第一次通过平衡位置后

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f3e76e7a6993fe5371539d13f4447d1a6fc32504cdaa06d416d2441d490a5dfe.jpg)



图8-习23


完成一次完全振动时，与 Q 恰好发生第一次碰撞，假设所有碰撞均为完全弹性碰撞，且两物块的大小均可忽略不计。试求：

1) 开始时弹簧的压缩量 $L_{0}$ 为多大?

2) 在 $P, Q$ 第一次分离与第一次碰撞的时间内 $P$ 至两物块第一次分离点的最远距离是多少？

3) 在 $P, Q$ 第一次碰撞与第二次碰撞的时间内， $P$ 至两物块第一次分离点的最远距离是多少？

4) 图 8-习 23 给出了一条余弦曲线。试以物块第一次相碰时刻为计时起点，在图中画出 P 和 Q 的位移—时间图线，并标出 P、Q 第二次相碰的时刻。

8-24 一物质量 $m = 1.0\mathrm{kg}$ ，置于水平面上。物与水平面间的静摩擦系数和滑动摩擦系数均为 $\mu = 0.4$ 。如图8-习24所示。在原点有一完全弹性的墙，且物体始终受到 $F = -20x$ (N)的水平力， $x$ 的单位为米(m)。现将物体于 $x_{1} = 1.1\mathrm{m}$ 处静止释放，求：

1）物体从静止释放到停止不动，共经历了多少时间？

2）物体最后停在什么位置？

3) 物体克服摩擦力做了多少功?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/b0eda25f0411b2f286f5e70efdd22cb154a1a112a85a75eb709d2bbb3ae985f5.jpg)



图8-习24


8-25 质量为 $m$ 的物体由劲度系数为 $k$ 的轻弹簧固定在天花板上，开始时物体放在板 $P$ 上，弹簧未伸长，弹簧轴是竖直的，如图8-习25所示。求当板开始以加速度 $a$ 下降时，弹簧的最大伸长量 $L$ ，并作出函数 $L - a$ 的图像。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/16de3fb0115e60b2f0229a323879643e5a664ab035f62b2e7391b0e9c018f9a6.jpg)



图8-习25


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/4e87ee5c8a1e883210743d8e03d46ae7fb805460fa6b43364488511de5785b07.jpg)



图8-习26


8-26 两个半径不同的圆柱分别绕平行的水平轴反向转动，角速度均为 $\omega = 2\mathrm{rad / s}$ ，两轴间水平距离 $L = 4\mathrm{m}$ 。在 $t = 0$ 时刻，把匀质长直板垂直于轴放在两圆柱上，长直板处于水平位置且同时与两转动圆柱接触，而长直板的质心位于小半径 $(r = 0.25\mathrm{m})$ 圆柱轴的正上方，如图8-习26所示。试通过计算和作图说明从 $t = 0$ 起长直板的水平位移与时间的关系。摩擦系数 $\mu = 0.05$ ，滑动摩擦系数、静摩擦系数相同。

8-27 如图 8-习 27 所示, 以坐标原点 O 为悬挂点的一个单摆在坐标为 Oxy 的竖直平面内摆动, 两边用旋轮线

$$
x = a (\varphi - \sin \varphi), \quad y = a (1 - \cos \varphi)
$$

作为边线的挡板对单摆的摆长给以限制,其中 $\varphi$ 是产生旋轮线的滚动角。此“单摆”由不可伸长的轻线和摆锤构成,摆长为 4a。

1) 证明摆锤的轨迹是一条旋轮线。

2）证明摆锤的运动是与摆幅大小无关的简谐运动，并求其运动周期。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/424c41e6378ad0052ed367fe60c4e57d055bfff4e33458f3cf602559a0efb895.jpg)



图8-习27


# 第9章 波动

波动现象在整个物理学的许多领域均有涉及。虽然不同的波动，如声波、电磁波、物质波有着不同的机理，但有关波动的基本形态在物理学的各个分支中都有着广泛的应用。波动与振动密切相关，但波动不仅仅表现为在一处的振动，而且还把这种振动状态在空间中传播。

这里主要讨论机械波。

## 9.1 基本概念

## 9.1.1 机械波的形成、纵波和横波

我们知道形成机械波的条件有二:首先应有波源,其次应有传播媒介。这是因为波动是传播着的扰动,波源就是扰动源。传播媒介是由无数质量元组成的介质,扰动通过质量元之间的相互作用才得以传播。这个相互作用是推动扰动状态传播的动力,而质元质量使传播具有惯性,因此扰动状态传播的快慢由这样两个因素相互制约而确定的。

由于质量元之间的相互作用使介质局部范围产生小变形。因此这个作用力一般情况属于弹性力。由弹性力的带动所传播的波称为弹性波。在固体中有两类弹性波：一类是压缩波，或称纵波，固体、液体和气体中的声波属于这一类波；另一类是横波，固体中的质量元在垂直于波传播方向上的振动。地震波包含了这两类弹性波。应该指出，气体和液体中不能传播横波，这是因为在气体和液体中没有切向恢复力。

## 9.1.2 描述波动的几个物理量

如果波源的振动具有时间周期性,传播的波动则具有空间周期性。振动的时间周期性用周期描述,波动的空间周期性用波长描述。由波源所激发的在传播方向上所有质量元的振动频率(或振动周期)相同,离波源越远的质量元的振动位相越落后。

如果把波传播方向上各个质量元的平衡位置作为横坐标,每个质量元在同一时刻的位移(在纵波下是纵向位移,在横波下是横向位移)作为纵坐标,所画出的曲线称为该时刻的波形曲线。如果这条波形曲线是一条周期性曲线,那么每个周期的长度称为波长,用 $\lambda$ 表示。波长也是波扰动在振动—周期内传播的距离。对于简谐波,还是波传播方向上振动位相相差 $2\pi$ 的两点之间的距离。

由上小节分析知,波传播的速度决定于传播媒介的特性,对于弹性波,波的速度决定于媒质的弹性和惯性。波速是指单位时间内一定的振动相位所传播的距离,记为 v 。振动相位决定振动状态,所以波速还可以说是振动状态或位相传播的速度,又称相速度。应该指出,在传播方向上每个质量元只作绕平衡位置的振动,波动仅仅是振动状态向前传播。

波传播一个波长所需的时间称为周期,它与每个质量元的振动周期相同,用 T 表示。周期的倒数称为频率

$$
\nu = \frac {1}{T}\tag{9.1}
$$

频率 $\nu$ 与圆频率 $\omega$ 有关系

$$
\omega = 2 \pi \nu\tag{9.2}
$$

波的频率等于单位时间内波所传播的完整波的数目。波长 $\lambda$ 、波速 $v$ 、周期 $T$ 、频率 $\nu$ 间有关系：

$$
\lambda = v T\tag{9.3}
$$

$$
v = \lambda \nu\tag{9.4}
$$

## 9.1.3 波的几何描述

波从波源出发在媒介中向各个方向传播，把波源的扰动通过媒介传向四面八方，媒介中相同振动状态的点构成的面称为波阵面，或称波面。最前面的波阵面称为波前。波阵面是平面的波称为平面波，波阵面是球面的波称为球面波。波的传播方向称为波线。在各向同性媒质中波线与波阵面垂直。如图9-1和图9-2所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d7a94b056dd62fd5473591ac50954d19df1a5191d9288087853e4ba1c25f398e.jpg)



平面波的波阵面



图9-1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/821d66b48dd7b459f041f38b3f2f72e67374010f4bf25edb0ffc0b3447fc6797.jpg)



球面波的波阵面



图9-2


## 9.2 平面简谐波的运动学方程

## 9.2.1 运动方程的形式

如果波源的扰动是简谐振动,那么在媒介中传播的波称为简谐波。如果简谐波是沿着一个确定的方向传播,便称为平面简谐波。

我们的目的是要用数学形式描述这个前进中的波动, 即用一个数学表达式完整地描述波线上各质量元的位移 y 是如何随着其位置 x (平衡位置) 和时间 t 变化的。这个数学表达式称为平面简谐波的运动方程。

设一个沿正 x 方向传播的平面简谐波在某一时刻 t 的波形曲线, 如图 9-3 所示, 波速为 v 。它可以是无吸收的无限媒介中沿正 x 方向传播的平面压缩简谐波(纵波), 也可以是绳中正向传播的、波源作横向简谐振动的横波。图中 x 为波线上各质量元的平衡位置, y 为各质量元离平衡位置的位移。设 O 点处质量元的振动方程为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a555f7d13fc8cf3b4a309b861ea1bdce06d951ae702f0bf3eadce69c5c9cc0cc.jpg)



图9-3


$$
y _ {0} = A \cos \omega t\tag{9.5}
$$

现在要写出波线上任意一点 $x$ （指平衡位置)处的质量元在时刻 $t$ 的位移。

因为振动是由 O 点传播到 x 点，x 点在 t 时刻的状态一定是由 O 点在 t 以前某一时刻的振动状态传来。这个时刻可以由 O 点到 x 点的距离和传播速度 v 确定，即 t - x / v 时刻。所以 t 时刻 x 点处的位移为

$$
y = A \cos \omega \left(t - \frac {x}{v}\right)\tag{9.6}
$$

因为方程(9.5)中的 t 是 O 点振动过程中的任一时刻, 方程(9.6)中 x 又是波线上任一质量元的位置, 因此, 方程(9.6)描述了波线上任一位置 x 在任一时刻 t 的位移。这就是我们所寻求的平面简谐波的运动方程。方程(9.6)中 A 为振幅, $\omega$ 为圆频率, $\omega(t - x/v)$ 为相位。

利用方程(9.1)～(9.4)，方程(9.6)改写为

$$
y = A \cos 2 \pi \left(\frac {t}{T} - \frac {x}{\lambda}\right)\tag{9.7}
$$

$$
= A \cos 2 \pi \left(\nu t - \frac {x}{\lambda}\right)\tag{9.8}
$$

$$
= A \cos \frac {2 \pi}{\lambda} (x - v t)\tag{9.9}
$$

$$
= A \cos (\omega t - k x)\tag{9.10}
$$

最后一式中利用了 $k = 2\pi /\lambda ,k$ 称为波数，即 $2\pi$ 中波长的个数。

以上讨论中,虽然取 O 点振动方程中初相为零,但并不失去一般性,因为只要适当选取时间起点,总可以使初相为零。显然,如果 O 点振动方程中初相不为零,而为 $\varphi$ ,只要在以上各方程中相位上都加一个 $\varphi$ 也是可以的。

## 9.2.2 运动方程的理解

方程(9.6)中有三个可变量： $t, x, y$ 。对此方程的理解作如下讨论：

(1) 考察波线上一确定点 $x = x_{0}$ ，波动方程变为

$$
y = A \cos (\omega t + \varphi_ {1})\tag{9.11}
$$

其中 $\varphi_{1} = -kx_{0}$ 。这是 $x_0$ 处质量元的振动方程。

(2) 考察某确定时刻 $t = t_{0}$ ，波动方程变为

$$
y = A \cos (k x + \varphi_ {2})\tag{9.12}
$$

其中 $\varphi_{2} = -\omega t_{0}$ 。这是 $t_0$ 时刻的波形方程。

(3) 若 $x, t$ 均在变化, 那么波动方程 (9.6) 可表示不同时刻的不同波形, 即波形在传播。由方程 (9.9), 波动方程是 $(x - vt)$ 的函数, 如果考虑较后的一个时刻, 只需适当增加 $x$ 值就可以得到同样的位相 (对应同样的位移 $y$ )。例如, 若在 $t$ 时, $x$ 处的相位为

$$
\frac {2 \pi}{\lambda} (x - v t)
$$

那么为了找到 $t + \Delta t$ 时相同位相的位置 $x + \Delta x$ ，就得有

$$
x - v t = (x + \Delta x) - v (t + \Delta t)
$$

$$
\Delta x = v \Delta t
$$

这表示在时间间隔 $\Delta t$ 内，由 $x$ 开始以波速 $v$ 传播了 $\Delta x$ 距离。图9.4为波的传播示意图，图中实线为 $t$ 时刻波形，虚线为 $t + \Delta t$ 时刻波形。波传播方向为 $x$ 正向。

(4) 提请注意, 波速为波在媒介中传播的速度, 它是振动状态 (相位) 在媒介中的传播速度。它不同于波线上各质量元绕平衡位置的振动速度。前者对于均匀各向同性介质而言是一个常量, 而质量元的振动速度是时间的函数。

(5) 在图 9-3 中, 如果波沿 x 轴负向传播, 那么 x 点处的质量元的振动要早于 O 点的振动, 即 O 点处在时刻 t 的位相等于 x 点处在时刻 $(t + x/v)$ 的位相, 有方程

$$
y = A \cos \omega \left(t + \frac {x}{v}\right) = A \cos (\omega t + k x)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/304c7499e75336cf222b142219c41a99c4adb8d3cbb233688107205203211784.jpg)


(9.13) 


图9-4


这就是负向传播的平面简谐波运动方程。

【练习 9-1】空间有 A 和 B 两点，A 处有一作简谐振动的振源。当空间充有某种介质时，A 处的振动经过 0.5 秒传到 B 处，此后 A 和 B 两处的振动方向始终相反。当空间充有另一种介质时，A 处振动经过 0.6 秒传到 B 处，此后 A 和 B 两处的振动方向始终相同。试求该振源作简谐振动的最小可能频率。

分析与解 A 处振源的振动周期 T 是一个确定值, 因此, 在两种介质中向 B 处传播的波的周期相同。两次传播中满足的时间关系为

$$
k _ {1} T + \frac {1}{2} T = 0. 5 (\text { 秒 })\tag{①}
$$

$$
k _ {2} T = 0. 6 (\text {秒})\tag{②}
$$

其中 $k_{1}=0,1,2,\cdots,k_{2}=1,2,\cdots$ 。联立上述两式，消去 T，得

$$
6 k _ {1} + 3 = 5 k _ {2}\tag{③}
$$

为得到振源振动的最小频率,可求最大周期。又因 $k_{2}T=0.6$ 为定值,所以可求最小的 $k_{2}$ 。依式③知, $k_{2}$ 必为 3 的倍数,满足 $k_{2}$ 为最小正整数以及式①的值为

$$
k _ {2} = 3
$$

(与此同时, $k_{1}=2$ )代入式②,得

$$
T = 0. 2 (\text { 秒 })
$$

因此，振源的最小频率为

$$
f _ {\min} = 5 (\mathrm{Hz})
$$

【练习 9-2】 在弦线上有两个对称的正、负脉冲，沿相反方向行进，如图 9-练 2(a) 所示，某一瞬时，两脉冲相遇，弦上质点位移全部为零。试问，此后两波脉冲是否消失？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/4c414283f8d20cd51abd9e79e661c75f4b36a2ffa910acaa3d20a682b8973faf.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/14e9e752cb9a9d5085bb754191dd11a694d1449ecc32e5d61f1e24455d06af22.jpg)



(b)



图9-练2


分析与解 由波叠加原理知,当弦线上两个波脉冲同时存在时,弦线上任意一点的实际位移是每个波脉冲在弦线同一点产生位移的矢量和。鉴于此,当某一瞬时,互为对称的正、负脉冲沿反向行进而相遇时，弦线上全部质点的位移确实为零。

同样由波叠加原理，弦线上每一点的实际速度也是两波脉冲在同一点处质点引起的速度矢量和，它与此质点的实际位移为何值无关。如图9-练2(b)中所示，互为对称的正、负脉冲反向行进而相遇时，弦线上质点，包含相遇区域质点，均无位移，但是在 $O$ 点左侧（两脉冲相遇区域），例如在 $A$ 点，右行脉冲在 $A$ 处质点产生的速度向下，左行脉冲在 $A$ 处质点产生的速度也向下，因而 $A$ 处质点在该瞬时虽无位移，却有向下的速度。在 $O$ 与 $c$ 之间各质点的情况与 $A$ 相仿。同样，在 $O$ 点右侧，例如在 $B$ 点（以及 $O$ 点与 $D$ 点间的各质点），右行脉冲和左行脉冲产生的速度向上。因而在 $O$ 与 $D$ 间各质点在该瞬时虽无位移，却有向上速度。因此，过 $O$ 点以左各质点将产生向下位移， $O$ 点以右各质点将产生向上位移，即负脉冲将继续向左行进，正脉冲将继续向右行进，两个脉冲均不消失，保持独立行进。

【练习9-3】一平面简谐波以 $50\mathrm{m / s}$ 的速率沿 $x$ 轴负方向传播，在 $t = 1s$ 时的波形如图9-练3(a)所示。写出波的运动学方程，并画出 $t = 1s$ 时各质量元的 $\partial y / \partial t - x$ 图。其中 $\partial y / \partial t$ 表示 $x$ 不变时， $y$ 对时间的导数，即波线上 $x$ 处的振动速度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a72111bd552a5ef0b921f79539b7ec5d44cbd5c1ba58b2912b0aa92ccdd5c269.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/87fb388cea99931c39ee92301c260ef40561d98a79fb4e2acdaed8bf6dc7e13d.jpg)



图9-练3


分析与解 从图9-练3(a)中可以得到

$$
A = 1 0 \mathrm{mm} = 0. 0 1 \mathrm{m}, \quad \lambda = 2 0 \mathrm{m}
$$

又，题文告知

$$
v = 5 0 \mathrm{m/s} (\text {沿} - x \text {方向传播})
$$

因此可得

$$
\nu = \frac {v}{\lambda} = 2. 5 \mathrm{s} ^ {- 1}, \quad \omega = 2 \pi \nu = 5 \pi \mathrm{s} ^ {- 1}
$$

由以上信息可以形式上写出波的运动学方程(平面简谐波)为

$$
y = 0. 0 1 \cos \left[ 5 \pi \left(t + \frac {x}{5 0}\right) + \alpha \right]\tag{①}
$$

其中 $\alpha$ 待定。

由图9-练3(a)知， $t = 1\mathrm{s}$ 时在 $x = 0$ 处， $y = 0.005\mathrm{m},\partial y / \partial t > 0$ （即 $x = 0$ 处 $t = 1\mathrm{s}$ 时质点振动速度方向向上）。因此，由方程①得到

$$
0. 0 0 5 = 0. 0 1 \mathrm{cos} (5 \pi + \alpha) \quad \text {即} \quad 5 \pi + \alpha = \arccos \frac {0 . 0 0 5}{0 . 0 1} = \pm \frac {\pi}{3} + 2 n \pi
$$

又因为

$$
\left.\frac{\partial y}{\partial t}\right|_{\substack{x = 0\\ t = 1}} = -0.05\pi \sin (5\pi +\alpha) > 0
$$

可见， $5\pi + \alpha$ 在第四象限，即

$$
5 \pi + \alpha = - \frac {\pi}{3} + 2 n \pi
$$

从 $n$ 中选得合理值，得到

$$
\alpha = \frac {2}{3} \pi
$$

代入方程①,得波的运动学方程

$$
y = 0. 0 1 \cos \left[ 5 \pi \left(t + \frac {x}{5 0}\right) + \frac {2}{3} \pi \right]
$$

为了画出 $t = 1\mathrm{s}$ 时各质元的 $\partial y / \partial t - x$ 图，由式②得

$$
\begin{array}{r l} \frac {\partial y}{\partial t} & = 0. 0 5 \pi \cos \left[ 5 \pi \left(t + \frac {x}{5 0}\right) + \frac {2}{3} \pi + \frac {\pi}{2} \right] \\ & = 0. 0 5 \pi \cos \left[ 5 \pi \left(t + \frac {x}{5 0}\right) + \frac {7}{6} \pi \right] \end{array}
$$

代入 $t = 1\mathrm{s}$ ，得到波线上各处 $(x)$ 的振动速度 $\partial y / \partial t$ 为

$$
\begin{array}{r l} \frac {\partial y}{\partial t} \Big | _ {t = 1} & = 0. 0 5 \pi \cos \left(\frac {\pi}{1 0} x + 5 \pi + \frac {7}{6} \pi\right) \\ & = 0. 0 5 \pi \cos \left(\frac {\pi}{1 0} x + \frac {\pi}{6}\right) \end{array}
$$

$\partial y / \partial t - x$ 示意图如图9-练3(b)所示。曲线振幅为 $0.05\pi$ ，曲线空间周期(即波长)为 $20\mathrm{m}$ 。 $t = 1\mathrm{s}$ 时， $x = 0$ 处的振动速度

$$
\frac {\partial y}{\partial t} = 0. 0 5 \pi \cos \frac {\pi}{6} = 0. 0 4 3 3 \pi
$$

【练习9-4】在拉紧的弦线上传播一个脉冲

$$
y (x, t) = \frac {b ^ {3}}{b ^ {2} + (a x + u t) ^ {2}}
$$

其中 $a, b, u$ 均为正值常量。问：

1）此介质是色散介质吗？说明理由；

2）该脉冲速率多大？方向如何？

3）弦线上 x=0 处质元在 t=1s 时的振动速度。

分析与解 1) 此介质是无色散介质。

对于色散介质,不同频率的波在其中传播时有不同的波速。一个脉冲是由频率连续变化的无数简谐波叠加而成,由于不同频率的波的波速不同,随着时间的推移,脉冲形状在传播中将发生变化。而在无色散的介质中传播时,不同频率波的波速相同,脉冲的形状在传播中是不随时间变化的。

对于本题，t 时刻的脉冲形状为

$$
y (x, t) = \frac {b ^ {3}}{b ^ {2} + (a x + u t) ^ {2}}
$$

记住: 凡传播函数可以写成

$$
y (x, t) = f (\omega t \pm k x)
$$

而且 $\omega$ 和 $k$ 均为常数时，均不产生色散，其介质便是非色散介质。因为传播速度不随波长变化，本题 $y(x,t) = f\left[u\left(t + \frac{a}{u} x\right)\right]$ 。

2）本题表达式中反映传播速度的是

$$
a x + u t = \text {常量}
$$

$$
v = \frac {\mathrm{d} x}{\mathrm{d} t} = - \frac {u}{a}
$$

负号说明脉冲是向 $x$ 轴负方向传播的，速率为 $u / a$ 。在1)小题的解答中已得到此结论。

3) 弦线上 $x = 0$ 处质元的振动速度为

$$
\left. \frac {\partial y (x , t)}{\partial t} \right| _ {x = 0} = \frac {\mathrm{d} y (0 , t)}{\mathrm{d} t} = \frac {\mathrm{d}}{\mathrm{d} t} \left(\frac {b ^ {3}}{b ^ {2} + u ^ {2} t ^ {2}}\right) = - \frac {2 b ^ {3} u ^ {2} t}{(b ^ {2} + u ^ {2} t ^ {2}) ^ {2}}
$$

代入 $t = 1\mathrm{s}$ ，可以得到弦线上 $x = 0$ 处质元在 $t = 1\mathrm{s}$ 时的振动速度

$$
\left. \frac {\mathrm{d} y (0 , t)}{\mathrm{d} t} \right| _ {t = 1} = - \frac {2 b ^ {3} u ^ {2}}{(b ^ {2} + u ^ {2}) ^ {2}}
$$

【练习9-5】两个不同的音叉在完全相同的两段长绳上各自产生稳定的简谐波，振幅 $A_{1} = 2A_{2}$ ，波长 $\lambda_{1} = \lambda_{2} / 2$ 。设绳子除了与音叉交换能量外，不再与其它物体交换能量。求两音叉给予绳子的平均功率之比。

提示:以金属棒中传播声波为例,声波的能流密度 I(又称波的强度)为

$$
I = \frac {1}{2} \rho \omega^ {2} A ^ {2} v
$$

这可以设金属棒中传播的声波为余弦波，即

$$
y = A \cos \omega \left(t - \frac {x}{v}\right)
$$

则体积元 $\Delta V$ 中动能为

$$
E _ {\mathrm{k}} = \frac {1}{2} \Delta m \cdot \left(\frac {\partial y}{\partial t}\right) ^ {2} = \frac {1}{2} (\rho \Delta V) \omega^ {2} A ^ {2} \sin^ {2} \omega \left(t - \frac {x}{v}\right)
$$

利用金属棒特性,可以推导出势能 $E_{p}$ 的表达式相同(推导略),有

$$
E _ {\mathrm{p}} = \frac {1}{2} \rho \Delta V \cdot \omega^ {2} A ^ {2} \sin^ {2} \omega \left(t - \frac {x}{v}\right)
$$

$\Delta V$ 内总机械能为

$$
W = E _ {\mathrm{p}} + E _ {\mathrm{k}} = \rho \Delta V \cdot \omega^ {2} A ^ {2} \sin^ {2} \omega \left(t - \frac {x}{v}\right)
$$

能量密度为

$$
w = \frac {W}{\Delta V} = \rho \omega^ {2} A ^ {2} \sin^ {2} \omega \left(t - \frac {x}{v}\right)
$$

能量密度平均值为

$$
\overline {{{w}}} = \frac {1}{2} \rho \omega^ {2} A ^ {2}
$$

480 

能流密度为

$$
I = \overline {{{w}}} \cdot v = \frac {1}{2} \rho \omega^ {2} A ^ {2} v
$$

分析与解 设绳子截面积为 $S$ ，质量体密度为 $\rho$ ，线密度为 $\eta$ ，则

$$
\eta = \rho S
$$

波传播的平均功率

$$
\overline {{{P}}} = I S = \frac {1}{2} \rho \omega^ {2} A ^ {2} v \cdot S = \frac {1}{2} \eta \omega^ {2} A ^ {2} v
$$

两绳完全相同意味着 $\eta$ 相同，绳中张力 $T$ 相同，因而波的传播速度 $v = \sqrt{\frac{T}{\eta}}$ 相同。

今两音叉产生的两列简谐波，波长不同，而波速相同，可见频率不同：

$$
\frac {\omega_ {1}}{\omega_ {2}} = \frac {\nu_ {1}}{\nu_ {2}} = \frac {\frac {v}{\lambda_ {1}}}{\frac {v}{\lambda_ {2}}} = \frac {\lambda_ {2}}{\lambda_ {1}} = 2
$$

最后得两音叉给予绳子的平均功率之比为

$$
\begin{array}{r l} \frac {\overline {{P}} _ {1}}{\overline {{P}} _ {2}} & = \frac {\frac {1}{2} \eta \omega_ {1} ^ {2} A _ {1} ^ {2} v}{\frac {1}{2} \eta \omega_ {2} ^ {2} A _ {2} ^ {2} v} \\ & = \left(\frac {\omega_ {1}}{\omega_ {2}}\right) ^ {2} \left(\frac {A _ {1}}{A _ {2}}\right) ^ {2} = \left(\frac {\lambda_ {2}}{\lambda_ {1}}\right) ^ {2} \left(\frac {A _ {1}}{A _ {2}}\right) ^ {2} = 2 ^ {2} \cdot 2 ^ {2} = 1 6 \end{array}
$$

## 9.3 波的反射和折射

波动从一种媒质传到另一种媒质时，在两媒质的分界面上，波线方向(即传播方向)要发生变化，产生反射和折射现象。根据实验结果，可得到波动的反射定律和折射定律。此处讨论的媒质均为各向同性均匀媒质。

## 9.3.1 波的反射

设两媒质的分界面为 $MM'$ ，一平面波向界面 $MM'$ 传播，其中 $AO$ 为入射平面波的一条入射波线， $BO$ 为反射平面波中对应的一条反射波线， $NO$ 为 $O$ 点处的界面法线。如图9-5所示，图中 $i$ 和 $i'$ 为入射角和反射角。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d09b0ba77c7afff6f6eb3a329c263d7f9408377ed42066cc1600c763bde9bf2a.jpg)



图9-5


实验证实，入射波线、反射波线和法线在同一平面内，且反射角等于入射角，即

$$
i = i ^ {\prime}\tag{9.14}
$$

此结论称为反射定律。

## 9.3.2 波的折射

当波动从一种媒质传到另一种媒质界面产生反射的同时,通常波动还会通过界面进入另一种媒质。由于波动在两种媒质中的波速不同,在分界面上要发生折射现象。

如图 9-6 所示, AO 为入射平面波中一条入射波线, CO 为折射平面波中对应的一条折射波线, NO 为界面在 O 点的法线, 入射角为 i, 折射角为 r。设 $v_{1}$ 表示波动在第一种媒质(入射波动所在的媒质)中的波速, $v_{2}$ 表示波动在第二种媒质中的波速。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c1e42f04cd66fcc721424ae110c0f42d1683ed0e8e18a9bf520fd3acf7b63e73.jpg)



图9-6


实验证实,入射波线、折射波线和法线在同一平面内,且入射角的正弦与折射角的正弦之比等于波动在第一媒质中的波速与第二媒质中的波速之比 $n_{21}$ ,这个比值称为第二媒质对于第一媒质的相对折射率,即

$$
\frac {\sin i}{\sin r} = \frac {v _ {1}}{v _ {2}} = n _ {2 1}\tag{9.15}
$$

此结论称为折射定律。

由式(9.15)知，若 $v_{1} > v_{2}$ ，有 $r < i$ ；若 $v_{1} < v_{2}$ ，有 $r > i$ 。即，当波动从波速大的媒质折射到波速小的媒质中时，折射线折向法线；反之，则折离法线。

## 9.4 波的干涉和衍射

## 9.4.1 波的干涉

当几个波源产生的波在媒质中传播时,若这几个波在空间某一点处相遇,那么相遇点处质点的振动将是多个波所引起的分振动的合成,此质点在任一时刻的位移一定是多个波在该点所引起的各分位移的矢量和。

一般情况下，振幅、频率、相位以及振动方向等均不相同的几个波在媒质中某一点引起叠加振动时，情况复杂。一种简单而重要的情况，就是由两个频率相同、振动方向相同、相位相同或相位差恒定的波源所发出的波在媒质中各点的叠加。满足这些条件的两个波在空间任何一点相遇时，该点的两个分振动也是频率相同、振动方向相同、有恒定的相位差，但是对于空间不同点，这一相位差是逐点不同的。因此，在空间某些点，振动始终加强，而在另一些点，振动始终减弱或完全相消。这种现象称为干涉现象。产生干涉现象的波称为相干波，相应的波源称为相干波源。

设有两个相干波源 $S_{1}$ 和 $S_{2}$ ，有相同振动方向(y 方向)，振动方程分别为

$$
y _ {1 0} = A _ {1 0} \cos (\omega t + \varphi_ {1}), \quad y _ {2 0} = A _ {2 0} \cos (\omega t + \varphi_ {2})
$$

式中的 $\omega$ 为两波源振动的圆频率， $A_{10}$ 和 $A_{20}$ 为两波源振动的振幅， $\varphi_1$ 和 $\varphi_2$ 为两波源振动的初相位。根据相干波源的条件，可知两波源的相位差 $\varphi_2 - \varphi_1$ 是恒定的。从这两个波源发出的波在空间任一确定点 $P$ 相遇时， $P$ 处质点的振动可按同方向、同频率振动叠加计算。设 $P$ 点离开 $S_1$ 和 $S_2$ 的距离分别为 $r_1$ 和 $r_2$ ，如图9-7所示，并设这两个波到达 $P$ 点时的振幅分别为 $A_1$ 和 $A_2$ ，波长为 $\lambda$ ，那么按方程(9.10)， $P$ 点的两个分振动为

$$
y _ {1} = A _ {1} \cos \left(\omega t + \varphi_ {1} - \frac {2 \pi r _ {1}}{\lambda}\right), \quad y _ {2} = A _ {2} \cos \left(\omega t + \varphi_ {2} - \frac {2 \pi r _ {2}}{\lambda}\right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/44e07a2bff9ebdac6e3987a3633099002e465d0588c5963ec0124ed38a99c1b5.jpg)



图9-7


按简谐振动的合成公式(8.35)、(8.36)、(8.37)，有

$$
\begin{array}{l} y = y _ {1} + y _ {2} = A \cos (\omega t + \varphi) \\ A = \sqrt {A _ {1} ^ {2} + A _ {2} ^ {2} + 2 A _ {1} A _ {2} \cos \left(\varphi_ {2} - \varphi_ {1} - 2 \pi \frac {r _ {2} - r _ {1}}{\lambda}\right)} \\ \tan \varphi = \frac {A _ {1} \sin \left(\varphi_ {1} - \frac {2 \pi r _ {1}}{\lambda}\right) + A _ {2} \sin \left(\varphi_ {2} - \frac {2 \pi r _ {2}}{\lambda}\right)}{A _ {1} \cos \left(\varphi_ {1} - \frac {2 \pi r _ {1}}{\lambda}\right) + A _ {2} \cos \left(\varphi_ {2} - \frac {2 \pi r _ {2}}{\lambda}\right)} \end{array}
$$

因为两个相干波在空间任一点所引起的两个振动的相位差

$$
\Delta \varphi = \varphi_ {2} - \varphi_ {1} - 2 \pi \frac {r _ {2} - r _ {1}}{\lambda}
$$

是一个恒量, 可知每一点的合振幅 A 也是恒量, 空间各点将按同一频率振动。由合振幅 A 的表达式可知, 当满足

$$
\Delta \varphi = \varphi_ {2} - \varphi_ {1} - 2 \pi \frac {r _ {2} - r _ {1}}{\lambda} = 2 \pi k (k \text {为整数})\tag{9.16}
$$

的空间各点，合振幅最大， $A = A_{1} + A_{2}$ ；当满足

$$
\Delta \varphi = \varphi_ {2} - \varphi_ {1} - 2 \pi \frac {r _ {2} - r _ {1}}{\lambda} = \pi (2 k + 1) \quad (k \text {为整数})\tag{9.17}
$$

的空间各点,合振幅最小, $A=|A_{1}-A_{2}|$ ;不满足上述两条件的空间各点,其振幅介于最大和最小之间。

各种实验设计中, 常使 $\varphi_{1} = \varphi_{2}$ , 即相干波源同相位, 此时振幅最大值和最小值的空间点满足的条件分别改为

$$
\delta = r _ {1} - r _ {2} = k \lambda \quad (k \text {为整数})\tag{9.18}
$$

$$
\delta = r _ {1} - r _ {2} = (2 k + 1) \frac {\lambda}{2} \quad (k \text {为整数})\tag{9.19}
$$

其中 $\delta$ 称为波程差。

音叉发声时,音叉的两条腿各自作为声源发声,在周围空气介质中引起干涉。如果人耳在周围不停地缓慢移动位置会听到强弱不同的声音。

## 9.4.2 波的衍射

波动在传播路程中遇到障碍物时,能够绕过障碍物边缘前进,这种现象称为波的绕射或称波的衍射。干涉和衍射是波运动的重要特性。

为了定性解释波的衍射,需要介绍惠更斯原理。

波动的起源是波源的振动，波动的传播是由于媒介中质点间的相互作用。事实上，波动在传播过程中，已经被激发而振动的任何一点都可以看作新的波源。例如，水面上传播一波，在前进中遇障碍物 MN, MN 上有一小孔，小孔线度较波长 $\lambda$ 很小，如图 9-8 所示。这时，可以看到，穿过小孔的波呈圆形向前传播，与原来波的形状无关（平面波、球面波均可得到此结果）。这一事实告诉我们，可以把小孔作为新的波源。惠更斯总结了上述事实，于 1690 年提出了惠更斯原理：媒质中波动传到的各点，都可以看作是发射子波的波源，在波传播的后一时刻的波阵面是各子波的包迹面。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/5cc6acd4b2c0e79684ad82597183664d25feae75e8702cc519a65c123ad5631f.jpg)



图9-8


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/435a4e063d7aa6e9d1a0c02ba83d790f912ef6301faf09be88513fa802ef0879.jpg)



图9-9


我们再来看一个波绕过障碍物的衍射。如图9-9所示，设波阵面为直线的一个水面波向右传播，遇到平行于波阵面的障碍物MN，MN上有一宽为d的缝，d稍大于波长 $\lambda$ 。波动经过缝后，除了与缝的宽度 $d$ 相等的部分波阵面仍沿直线向右前进外，两端有弯曲形的波阵面。这就是水面波能够绕过缝边缘前进的绕射（衍射），而且发现，若缝的宽度 $d\gg \lambda$ ，那么波动经过缝后，波阵面的宽度几乎等于缝宽 $d$ ，几乎没有绕射现象；若缝的宽度 $d < \lambda$ ，那么缝后的波阵面接近圆形，即如图9-8的情况。一般来说，当波长越小（与障碍物比较），直进性越好，衍射越不明显。

如果在上述情形中,把波经过缝时的波阵面上各点看成发射子波的波源,画出各子波及其包迹线就可以看出绕射的实现。

## 9.5 驻波

驻波是一种特殊的干涉现象。驻波也是由两相干波叠加而成，不过还需满足振幅相同，传播方向相反。

设一列波沿 $x$ 轴正方向传播, 另一列波沿 $x$ 轴负方向传播, 选取共同的坐标原点和计时起点, 它们的波函数按式(9.10)分别写为

$$
\begin{array}{l} y _ {1} = A \cos (\omega t - k x) \\ y _ {2} = A \cos (\omega t + k x) \end{array}
$$

在两波相遇时,各质元的合位移应为

$$
\begin{array}{r l} y & = y _ {1} + y _ {2} = A \cos (\omega t - k x) + A \cos (\omega t + k x) \\ & = (2 A \cos k x) \cos \omega t = \left(2 A \cos \frac {2 \pi x}{\lambda}\right) \cos \omega t = \left(2 A \cos \frac {\omega}{v} x\right) \cos \omega t \end{array}\tag{9.20}
$$

这就是驻波方程。

驻波方程(9.20)告诉我们：

（1）驻波方程由两简谐因子组成。只与位置有关的因子称为振幅因子。只与时间有关的因子，称为简谐振动因子。前者与位置 $x$ 有关，与时间无关；后者与时间有关，与位置无关。因此，驻波波线上各质量元均以同一频率作简谐振动，但不同质量元的振幅随位置 $x$ 作周期性变化。如图9-10所示。与驻波不同，对于一组简谐行波，波线上每个质量元都以相同的振动频率、相同的振幅作简谐振动。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e052f9b24c98b2f0fac19016e92b45ff670da4341afdeb5f493bfe921a68c832.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/ebe24cb0654709cc76934c83dedf8824bca5d83800960085bb7918dc1d82b201.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0b7007ca0e46daaf71f729dd57afefed9273dae3802fd31df3d5cf7a85d3674d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f886ef02a0c00fe0f051bce73a88057acefee82262e8231889abdddd49258af0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/4e5a5dcca6060c80ce8469ee68cdb06ea92ccf5e973c24b909b65fcc401bde81.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/889d31940a7466d2dabf3410d0351333f94d7cf2fcdcf9cf412af1d6ee1afbf6.jpg)



图9-10


(2) 驻波中振幅达最大值 2A 的质元位置为

$$
x = \frac {n \lambda}{2}, \quad n = 0, \pm 1, \pm 2, \dots\tag{9.21}
$$

称为驻波的波腹；驻波中振幅为零的质元位置为

$$
x = \left(n + \frac {1}{2}\right) \frac {\lambda}{2}, \quad n = 0, \pm 1, \pm 2, \dots\tag{9.22}
$$

称为驻波的波节。位于波节处质元静止不动。

相邻两波腹间或相邻两波节间的距离由式(9.21)或(9.22)得到,均为 $\lambda/2$ ,而波节和邻近的波腹间距离为 $\lambda/4$ 。

(3) 由驻波方程可以看出, 对于两个相邻的波腹, 由式(9.21)知, 位置分别为 $n\lambda/2$ 和 $(n+1)\lambda/2$ , 对应的振幅因子, 由式(9.20)知, 分别为 $\cos n\pi$ 和 $\cos(n+1)\pi$ 。这说明两相邻波腹处质元的振动相位差 $\pi$ , 即相位相反。一般地说, 质元振动的相位决定于振幅因子 $2A\cos\frac{2\pi x}{\lambda}$ 的正负, 凡是振幅因子为正的各 $x$ 处振动相位都相同, 凡是相位因子为负的各 $x$ 振动相位也都相同, 但相位因子正负不同的两 $x$ 处的相位相反。换言之, 两相邻波节间的各质元具有相同的振动位相, 而每一波节两侧邻近各质元的振动位相相反。

（4）对于驻波而言，每一时刻都有一定的波形，如图9-10所示，这些波形的空间位置是以节点为标志驻定不动，只是各质元的位移大小和方向随时间作周期性变化。与波形驻定不动的驻波不同，对于一维简谐行波的波形会向一个方向不断前进。同时，从能量角度，我们粗略地说，驻波在运动时，动能主要集中在波腹附近，势能主要集中在波节附近。在驻波中不断进行着动能与势能之间的交换，即能量在波腹与波节之间的转移。与行波不同，这里没有能量的定向传递。

(5) 图 9-10(f) 为直线上形成的驻波的图形。以上讨论的各种结论均可从图中直观得到理解。

驻波可用实验演示,如图 9-11 所示。左边置一音叉,音叉末端系一水平细绳 AB,B 处有一刀形尖劈,可以左右移动,以便调节 AB 间距。绳中张力由秤盘中砝码调节。音叉振动,绳中产生波动,向右传播达 B 点,经 B 点反射产生反射波向左传播。这样,绳中入射波和反射波相互干涉,产生驻波。

这里应该指出,图 9-11 中驻波与我们前面讨论的两个自由相干波反方向传播形成的驻波有所不同,因为此处驻波在 A、B 两点均被约束。因此,我们应稍加说明:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/ff8365a2b0397bdeb3f623e4aae66f89feb49c60cf5ca3b03f34850620aa31f7.jpg)



图9-11


（i）由图9-11看出， $AB$ 长度必须满足

$$
A B = n \cdot \frac {\lambda}{2}\tag{9.23}
$$

否则将得不到稳定的驻波。在实验中，或调节 AB 的长度，或调节秤盘中砝码，即调节绳中张力 T。因为绳中传播波的波速为

$$
v = \sqrt {\frac {T}{\mu}}\tag{9.24}
$$

其中 $\mu$ 为绳的质量线密度。在音叉振动频率和绳的线密度 $\mu$ 一定的条件下，调节张力 T 即调节波长。

（ii）实验中，虽然不能保证入射波和反射波的振幅相等(能量总是会有损失)，但仍可近似称为驻波。

（iii）实验中 A、B 两点均为两种媒介的分界面，并且从实验中看出，均为波节。事实上，两种介质分界面处究竟是波节还是波腹将有多种因素确定。粗糙地说，在垂直入射情况下，当波从波疏媒质传播到波密媒质而在分界面处反射时，反射点将出现波节。在弹性波中，我们把质量密度 $\rho$ 与波速 v 的乘积 $\rho v$ （称为特性阻抗）较大的媒质称为波密媒质。应该指出，要在分界处出现波节，入射波和反射波在分界处的相位必须始终相反。又知，在同一波形上，相距半个波长的两点的相位相反。因此，在反射时引起相位相反的这种现象，在波动中称为半波损失。

如果把实验 9-11 改成手持一根竖直下垂的绳子,在其上端轻微抖动,就有一波从上端沿绳子向下传播,这个波在绳子的下端将出现自由端反射。若抖动绳子频率选择适当,也可在绳子上出现驻波,这时绳下端(自由端)将是波腹。

【练习9-6】共振法测空气中声速、如图9-练6(a)所示，频率为 $\nu$ 的振动着的音叉置于玻璃管上方，管中空气柱长度 $L$ ，可由两端开口玻璃管插入水中深浅进行调节得到。当 $L$ 值在调整过程中，由于声音的共鸣现象，会听到声音强弱不同。自 $L = 0$ 开始，玻璃管逐渐上提， $L$ 渐增，相继得到三次声强达极大，对应的 $L$ 值分别测得

$$
L = a, \quad d + a, \quad 2 d + a
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8e135fe1d240e365a37cdb7191db8c6c37a518de1d700998f9051e01b52fa5e3.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/88d14ce1d73f910cebfa842247fc341d5de039bcac513f1dde5187fc514e1902.jpg)



(b)



图9-练6


设 $\nu=1\ 080Hz, d=15.3cm$ 。试求空气中的声速。

分析与解 声音的强度达极大值时,表示音叉频率与管内空气柱的固有频率相同而发生共振,空气柱与水界面处反射形成波节(有半波损失)。然而,在空气柱上端开口端为自由端,共振时为波腹。画出三次声强达极大时的波形,如图9-练6(b)所示,有

$$
2 d = \lambda = \frac {v}{\nu}
$$

所以空气中声速为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/762a0e027e632ec6986f691312d22ff50a4fbba7e5f0148cb5dff334eedda20e.jpg)


$$
v = 2 d \nu = 2 \times 0. 1 5 3 \times 1 0 8 0 = 3 3 0 (\mathrm{m/s})
$$

【练习9-7】如图9-练7所示， $O$ 点处有一波源，沿 $x$ 轴向两边发射振幅为 $A$ 、角频率为 $\omega$ 的简谐波，波速为 $v$ 。 $BC$ 为波密介质的反射面，入射波在此被完全反射， $BC$ 位于 $x = -d$ 处，若 $d = \frac{5\lambda}{4} (\lambda$ 为波长)，求出 $x > -d$ 各处波动的数学表达式。设波源的初相位为零。


图9-练7


分析与解 $O$ 处波源发出的波的数学表达式为

$$
y _ {1} = \left\{ \begin{array}{l l} A \cos \left[ \omega \left(t - \frac {x}{v}\right) \right] & (x \geqslant 0) \\ A \cos \left[ \omega \left(t + \frac {x}{v}\right) \right] & (- d \leqslant x \leqslant 0) \end{array} \right.
$$

则被 $BC$ 反射的反射波的表达式为

$$
y _ {2} = A \cos \left[ \omega \left(t - \frac {x}{v}\right) + \alpha \right] (x \geqslant - d)
$$

(因完全反射,故振幅与 $\lambda$ 射波振幅相同。)

因入射波自波疏介质射向波密介质，在反射面处有半波损失，入射波和反射波在此的振动相位相反，有

$$
\left[ \omega \left(t - \frac {- d}{v}\right) + \alpha \right] - \omega \left(t + \frac {- d}{v}\right) = (2 n + 1) \pi
$$

从中解出 $\alpha$ ，有

$$
\begin{array}{r l} \alpha = (2 n + 1) \pi - \frac {2 \omega d}{v} & = (2 n + 1) \pi - \frac {2 \omega \cdot \frac {5}{4} \lambda \cdot T}{\lambda} \\ & = (2 n + 1) \pi - 5 \pi = 0 \quad (\text {取} n = 2, \text {得合理值}) \end{array}
$$

所以

$$
y _ {2} = A \cos \omega \left(t - \frac {x}{v}\right) (x \geqslant - d)
$$

最后写出结论：

在 $-d\leqslant x\leqslant 0$ 处，有

$$
y = y _ {1} + y _ {2} = A \cos \omega \left(t + \frac {x}{v}\right) + A \cos \omega \left(t - \frac {x}{v}\right) = 2 A \cos \frac {\omega x}{v} \cos \omega t
$$

在 $x \geqslant 0$ 处，有

$$
y = y _ {1} + y _ {2} = 2 A \cos \omega \left(t - \frac {x}{v}\right)
$$

【练习 9-8】 在弦线上传播的波,其表达式为

$$
y = 3 \cos \left[ 2 \pi \left(\frac {t}{0 . 1} - \frac {x}{1 0}\right) - \frac {\pi}{2} \right]
$$

为在弦线上形成驻波，在 $x = 1\mathrm{m}$ 处为波节。

1) 写出应叠加的波的表达式；

2) 写出形成的驻波的表达式；

3) 若弦线的线密度为 1.0g/cm，求相邻两波节之间的总能量。所给表达式中，x、y 均以 m 为单位，t 以 s 为单位。

分析与解 1) 要形成驻波, 叠加波的表达式应为

$$
y ^ {\prime} = 3 \cos \left[ 2 \pi \left(\frac {t}{0 . 1} + \frac {x}{1 0}\right) + \alpha \right]
$$

其中 $\alpha$ 待定。

在 $x = 1\mathrm{m}$ 处为波节，两波在此振动相位相反，即

$$
\left(2 \pi \times \frac {1}{1 0} + \alpha\right) - \left(- 2 \pi \times \frac {1}{1 0} - \frac {\pi}{2}\right) = (2 n + 1) \pi
$$

从中解出 $\alpha$ ，有

$$
_ \alpha = (2 n + 1) \pi - \frac {2}{5} \pi - \frac {\pi}{2} = \frac {1}{1 0} \pi (\text {取} n = 0)
$$

所以，应叠加的波为

$$
y ^ {\prime} = 3 \cos \left[ 2 \pi \left(\frac {t}{0 . 1} + \frac {x}{1 0}\right) + \frac {1}{1 0} \pi \right]
$$

2) 形成的驻波为

$$
\begin{array}{r l} y + y ^ {\prime} & = 3 \cos \left[ 2 \pi \left(\frac {t}{0 . 1} - \frac {x}{1 0}\right) - \frac {\pi}{2} \right] + 3 \cos \left[ 2 \pi \left(\frac {t}{0 . 1} + \frac {x}{1 0}\right) + \frac {\pi}{1 0} \right] \\ & = 6 \cos \left(\frac {\pi}{5} x + \frac {3}{1 0} \pi\right) \cos \left(2 0 \pi t - \frac {1}{5} \pi\right) \end{array}
$$

3) 由所给波的表达式可知, 波长为 $\lambda = 10\mathrm{m}$ , 相邻两波节之间的距离为 $\lambda / 2 = 5\mathrm{m}$ 。今 $x = 1\mathrm{m}$ 处为波节, $x = 6\mathrm{m}$ 处是相邻的一个波节。在相邻两波节间驻波的总能量保持不变。当弦线各点处于平衡位置时, 势能为零, 各点的速度大小达最大值。相邻两波节间的总能量等于这段弦线的总动能。

$x$ 处质元的最大速率为

$$
\left[ \frac {\partial (y + y ^ {\prime})}{\partial t} \right] _ {\max} = 6 \times 2 0 \pi \cos \left(\frac {\pi}{5} x + \frac {3}{1 0} \pi\right)
$$

这里 $\frac{\partial(y + y')}{\partial t}$ 表示在 $x$ 不变的条件下， $(y + y')$ 对时间 $t$ 求导，得到的是 $x$ 处的质元速度。这里已取最大值，即取与时间无关的速度振幅。

两波节间总能量为

$$
\begin{array}{r l} E & = \sum_ {1} ^ {6} \frac {1}{2} (\eta \mathrm{d} x) \left[ \frac {\partial (y + y ^ {\prime})}{\partial t} \right] _ {\max} ^ {2} \\ & = \frac {1}{2} \cdot \frac {1 . 0 \times 1 0 ^ {- 3}}{1 0 ^ {- 2}} (6 \times 2 0 \pi) ^ {2} \sum_ {1} ^ {6} \cos^ {2} \left(\frac {\pi}{5} x + \frac {3}{1 0} \pi\right) \mathrm{d} x \\ & = \frac {1}{2} \cdot 1 0 ^ {- 1} \times 3 6 \times 4 0 0 \pi^ {2} \times \frac {5}{2} \end{array}
$$

$$
= 1. 7 8 \times 1 0 ^ {4} (\mathrm{J})
$$

【练习9-9】一吉他弦线长 $80\mathrm{cm}$ ，其基频为 $400\mathrm{Hz}$ ，以此基频的振动使弦中的最大位移为 $2\mathrm{cm}$ ，如果弦中张力 $T_{0} = 10^{6}\mathrm{dyn}$ ，试问作用于弦支承端点的作用力垂直于弦平衡位置的分量的最大值有多大？

分析与解 沿弦的平衡位置取 x 轴, x = 0 和 x = l 两端可以近似为固定点(其中 x = 0 为支承点)。

弦作基频振动，有

$$
\nu = 4 0 0 \mathrm{Hz}, \quad \lambda = 2 l = 1. 6 \mathrm{m}, \quad \omega = 2 \pi \nu = 8 0 0 \pi \mathrm{s} ^ {- 1}, \quad v = \lambda \nu = 6 4 0 \mathrm{ms} ^ {- 1}
$$

弦上形成的在基频振动时的驻波方程为

$$
y = A \sin \frac {\omega}{v} x \cos \omega t
$$

由中点最大位移为 $2 \, cm = 0.02 \, m$ ，得

$$
A = 0. 0 2 (\mathrm{m}).
$$

作用于支承点的作用力的垂直于弦平衡位置的分量为

$$
F = T _ {0} \left. \frac {\partial y}{\partial x} \right| _ {x = 0} = T _ {0} A \frac {\omega}{v} \cos \omega t
$$

这个分量的最大值为

$$
F _ {\max} = T _ {0} A \frac {\omega}{v} = \frac {1 0 ^ {6}}{1 0 ^ {5}} \times 0. 0 2 \times \frac {8 0 0 \pi}{6 4 0} = 0. 7 9 (\mathrm{N})
$$

## 9.6 多普勒效应

人们都有这样的经验,当你站在铁路旁,火车向你迎面开来,继而远离而去,在此过程中,火车的汽笛声会由高尖的刺耳声音变为较为和缓低沉的声音。这是人耳在接收同一汽笛鸣叫声时,迎面而来的感受与远离而去的不同,前者人耳感受到更高的频率。同样,若火车静止,观察者运动,也会有类似的感受。这种由于波源或观察者相对介质运动而导致观察者所接收频率改变的现象被称为多普勒效应。

设波源、观察者以及它们的运动方向在同一直线上，并设观察者相对介质速度记为 v，指向波源为正；波源相对于介质的速度记为 u，指向观察者为正；介质中的波速为 V（在各向同性介质中，V 为恒量）。

（1）波源运动，观察者静止的情况，即 $u \neq 0, v = 0$ 。若波源、观察者相对媒质静止时，声音的频率为

$$
\nu = \frac {V}{\lambda}\tag{9.25}
$$

现在令波源运动,如图9-12所示,设波动周期为T,观察者在一个周期时间内接收到的波长为 $\lambda'=\lambda-uT$ ,因此,观察者接收到的频率为

$$
\nu^ {\prime} = \frac {V}{\lambda^ {\prime}} = \frac {V}{\lambda - u T} = \frac {V}{\lambda - \frac {u \lambda}{V}} = \frac {V}{\lambda (1 - \frac {u}{V})} = \frac {\nu}{1 - \frac {u}{V}}\tag{9.26}
$$

可见，当 $u > 0$ 时， $\nu^{\prime} > \nu$ 

(2) 波源静止, 观察者运动的情况, 即 $u = 0, v \neq 0$ 。在波源、观察者相对介质静止时, 声音频率 $\nu$ 表示观察者在单位时间内所接收到的完整波的数目。现在观察者相对介质运动, 速度为 $v$ , 如图9-13所示。因此在单位时间内接收完整波的数目为 $(V + v)/\lambda$ , 增加数为 $v/\lambda$ , 所以

$$
\nu^ {\prime} = \nu + \frac {v}{\lambda} = \nu + \nu \frac {v}{V} = \nu \left(1 + \frac {v}{V}\right)\tag{9.27}
$$

可见，当 $v > 0$ 时， $\nu' > \nu$ 。

(3) 波源和观察者同时运动的情况, 即 $u \neq 0, v \neq 0$ 。如果把波源运动导致观察者接收频率的改变, 看作除以一个压缩因子 $(1 - u / V)$ , 而观察者运动导致频率的改变, 看作乘以一个扩张因子 $(1 + v / V)$ , 那么, 两者同时运动, 就应该有表达式

$$
\nu^ {\prime} = \nu \frac {1 + \frac {v}{V}}{1 - \frac {u}{V}}.\tag{9.28}
$$

其中 $\nu = V/\lambda$ 为两者对介质均静止时波的频率。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e59fd34de954ed28656e7fea7d42126ad72bd1044825693fd33e83d69478c24f.jpg)



图9-12


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8a5c67a6836f35cb6ababed2b636ad361ec2f015fa7fcc426c3f354418b7b01e.jpg)



图9-13


如果运动速度不在连线上,只要考虑在连线方向的速度分量即可。

【练习 9-10】 火车路轨铺设在两个相距很远的山崖之间，两崖壁竖直、互相平行，路轨与崖壁垂直。在两崖间的一段路轨上，火车头正以匀速度 v 行进，并不断鸣笛。笛声频率为 f，声音在大气中传播速度为 V。问火车司机测得的回声频率为多大？

分析与解一 先设想在火车头运行的路轨延长线上,紧贴崖壁的静止观测者收到火车头直接传至的笛声频率。利用静止观测者收到的多普勒频率公式,立即写出,火车头前方和后方崖壁处两静止观测者收到的频率分别为

$$
f _ {1} = \frac {f}{1 - \frac {v}{V}}, \quad f _ {2} = \frac {f}{1 + \frac {v}{V}}
$$

这两频率的笛声在两崖壁间来回反射，因崖壁静止，所以频率不变，直至能量消耗完为止。

火车司机接收到的回声，有从前方传过来的频率为 $f_{1}, f_{2}$ 的回声，有从后方传过来的频率为 $f_{1}, f_{2}$ 的回声。火车司机测得从前方传播过来的回声频率为

$$
f _ {1} ^ {\prime} = f _ {1} (1 + \frac {v}{V}) = f \frac {1 + \frac {v}{V}}{1 - \frac {v}{V}} = f \frac {V + v}{V - v}, \quad f _ {2} ^ {\prime} = f _ {2} (1 + \frac {v}{V}) = f
$$

火车司机测得从后方传播过来的回声频率为

$$
f _ {1} ^ {\prime \prime} = f _ {1} (1 - \frac {v}{V}) = f, \quad f _ {2} ^ {\prime \prime} = f _ {2} (1 - \frac {v}{V}) = f \frac {1 - \frac {v}{V}}{1 + \frac {v}{V}} = f \frac {V - v}{V + v}
$$

综合以上结果,火车司机测得的回声频率共有三种不同频率,它们的大小分别为

$$
f \cdot \frac {V + v}{V - v}, \quad f, \quad f \cdot \frac {V - v}{V + v}
$$

分析与解二 我们采用镜像法处理。

如图 9-练 10(a) 所示, S 为崖壁, O 为紧贴崖壁的静止观测者。火车头 A 以匀速 v 接近崖壁, O 处测得直接抵达的笛声频率, 然后, 经静止崖壁反射, O 处测得相同的频率。这个由 O 测得的崖壁反射的笛声频率, 可以想像为崖壁另一边与 A 对称的一个虚声源 $A'$ 以火车头 A 同样的速度 v 向 O 开来, 虚声源 $A'$ 发出的到达观测者处的笛声频率, 与观测者应收到的笛声频率是完全一样的。因此, 实声源 A 加上反射崖壁 S 系统, 就可以用实声源 A 加上 S 表面镜面反射的虚声源 $A'$ 系统代替。这样, 在说到反射声音的时候, 就可以说从虚声源 $A'$ 直接到达观测者的声音。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d8000e68d76f5f6c6109a8d6c708297a382806716df46397d8cb2bfc5f217752.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/a8425fffb7eb5f66c44b8e20e67d08e16ad5de81abfdcdd608ac8d9cd7c5fe8c.jpg)



(b)



图9-练10


有了以上讨论,再解本题。如图9-练10(b)所示, $S_{1}$ 和 $S_{2}$ 为两平行崖壁,壁间A为实声源火车头,O为火车司机(观测者)。A相对于两崖壁的像为 $A_{1}$ 、 $A_{2}$ ， $A_{1}$ ， $A_{2}$ 相对于两崖壁的像为 $A_{1}^{\prime}$ 、 $A_{2}^{\prime}$ ， $A_{1}^{\prime}$ 、 $A_{2}^{\prime}$ 相对于两崖壁的像为 $A_{1}^{\prime\prime}$ 、 $A_{2}^{\prime\prime}$ ……由图9-练4(b)中可以看出,在观测者O(火车司机)看来,各虚声源的运动方向,相对于实声源A的运动方向,只有三种关系:相向行驶、相背行驶、同向行驶。因此,火车司机作为观测者,能够测得的笛声频率只有三种,依次为

$$
f \frac {V + v}{V - v}, \quad f \frac {V - v}{V + v}, \quad f
$$

## 9.7 声波

在弹性媒质中,如果波源所激起的弹性波的频率在20赫兹到 $2\times10^{4}$ 赫兹之间,就能引起人的听觉。在这一频率范围内的振动称为声振动,由声振动所激起的纵波称为声波。频率高于 $2\times10^{4}$ 赫兹( $2\times10^{4}\sim5\times10^{8}$ 赫兹)的弹性波称为超声波,频率低于20赫兹( $10^{-4}\sim20$ 赫兹)的弹性波称为次声波。在空气和水中传播的声波是纵波,在固体中传播的声波既可以是纵波,也可以是横波。声音的传播速度几乎与频率无关,因此人们所听到的声音的顺序与产生时的顺序相同。设想高频声音传得比低频声音快,那么人耳听到尖锐的噪声将会在柔和的乐音之前,这与事实不符。我们把波速与频率(或波长)无关的事实,称为无色散。另外,声音传播速度与介质的密度有关,所以声音的传播速度对于温度和压强的变化很敏感。

引起听觉的声波,不仅在频率上有一定的范围,而且在声强上也有一定的范围。声强即声波的能量流密度,是单位时间内通过垂直于声波传播方向的单位面积的声波能量。对于每个声波频率,声强都有上下两个限值,低于下限的声强(闻域)不能引起听觉,高于上限的声强(痛域)只能引起痛觉,也不能引起听觉。声强的上下限随频率而异。在1000赫兹频率时,一般正常人痛域为 $1(\mathrm{Wm}^{-2})$ ,闻域为 $10^{-12}(\mathrm{W}\cdot\mathrm{m}^{-2})$ 。通常把闻域作为声强的标准,记为 $I_{0}$ 。

人耳所感受到的响度，近似地与声强 $I$ 的对数成正比，用声强级 $L$ 来表示，即

$$
L = 1 0 \lg \frac {I}{I _ {0}}
$$

其单位为 dB(分贝)。式中 $I_{0}=10^{-12}W\cdot m^{-2}$ ，是 1000 赫兹时的闻域。用声强级 L 表示的响度范围为：0～120dB。现在人们关心噪声的污染问题，有的地方法令规定户外声音不得大于 100dB。

乐音是由周期性振动的声源所发出的动听悦耳的声音。噪声是由非周期性振动的声源所发出的嘈杂刺耳的声音。

乐音品质的好坏取决于响度、音调和音品。

乐器发出的声音有基音和泛音，泛音的频率值是基音频率值的整数倍。音调即基音频率的高低，基频高则音调高。

音品，通常称音色。一个乐器的音品，决定于泛音的分布、组成以及强弱。

## 9.8 例题

【例题 9-1】质量为 m 的一系列小球用劲度系数为 k 的相同的小弹簧等间隔(间隔为 d)地连成一排如图 9-例 1 所示。当左端小球作角频率为 $\omega$ 的左右简谐振动时，此振动将自左向右逐一传播，使各小球相继作同频率、同幅度的振动，求振动状态的传播速度。(设 $\omega^{2} \ll k/m$ )

分析与解 这是一个弹性媒质中传播纵波的被简化了的物理模型。

由于小球间弹簧作用力的有限特性以及每个小球的惯性,左端小球的振动状态将逐一向右传播,右边小球的振动状态将逐一落后于左边小球的振动状态,即传播速度为有限值。又由于系统的对称性,每个小球的振动状态比其相邻左边小球的振动状态落后相同的位相,设为 $\Delta\varphi$ 。每个小球在各自平衡位置附近的振动频率相同。又因系统无能量损耗,每个小球的振幅均相等。因此,我们可以把第n个小球的振动位移写成

$$
x _ {n} = A \cos (\omega t - n \Delta \varphi)\tag{①}
$$

其中 A 为振幅, $\omega$ 为角频率。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/229ef4d44afd1bf6a5d9078d1274473fb2488eb40a15416f690b590088440b83.jpg)



图9-例1


与此同时,我们还可以写出第 n 个小球的动力学方程

$$
m a _ {n} = k \left(x _ {n + 1} - x _ {n}\right) - k \left(x _ {n} - x _ {n - 1}\right) = k \left(x _ {n + 1} + x _ {n - 1}\right) - 2 k x _ {n}\tag{②}
$$

其中 $x_{n - 1}, x_n, x_{n + 1}$ 为第 $n - 1, n, n + 1$ 个小球在运动中的位移。第 $n$ 个小球在运动中受到相邻两小球间的弹性力作用（注意：这就是简化模型的特点，即第 $n$ 个小球不受较远小球的作用力，而且相邻小球间的作用力用弹性力近似）。将方程①代入动力学方程②，得

$$
\begin{array}{r l} & - m \omega^ {2} A \cos (\omega t - n \Delta \varphi) \\ & = k A \left\{\cos [ \omega t - (n + 1) \Delta \varphi ] + \cos [ \omega t - (n - 1) \Delta \varphi ] \right\} - 2 k A \cos (\omega t - n \Delta \varphi) \end{array}
$$

其中已利用 $a_{n} = -\omega^{2}A\cos (\omega t - n\Delta \varphi)$ 。再利用三角公式，整理得

$$
\begin{array}{r l} - m \omega^ {2} A \cos (\omega t - n \Delta \varphi) & = 2 k A \cos (\omega t - n \Delta \varphi) \cos \Delta \varphi - 2 k A \cos (\omega t - n \Delta \varphi) \\ & = - 2 k A (1 - \cos \Delta \varphi) \cos (\omega t - n \Delta \varphi) \end{array}\tag{③}
$$

为使式③在运动中任意时刻始终成立，即与时间 $t$ 无关，必须满足

$$
m \omega^ {2} = 2 k (1 - \cos \Delta \varphi)\tag{④}
$$

利用题文所给条件 $\omega^2 \ll k / m$ ，因而 $1 - \cos \Delta \varphi \ll 1$ ，则 $\Delta \varphi \ll 1$ 。所以

$$
1 - \cos \Delta \varphi \approx \frac {1}{2} (\Delta \varphi) ^ {2}
$$

代入式④, 得

$$
\Delta \varphi = \sqrt {\frac {m}{k}} \omega
$$

位相落后可以确定振动时间上的落后，即

$$
\Delta t = \frac {\Delta \varphi}{\omega} = \sqrt {\frac {m}{k}}
$$

因此，振动的传播速度为

$$
v = \frac {d}{\Delta t} = d \sqrt {\frac {k}{m}}
$$

由此, 可以说明, 质量越大(即惯性越大), 传播速度越慢; 弹簧 k 值越大(即弹簧越硬), 传播速度越快。

【例题9-2】一波脉冲沿弦以 $v = 20$ 厘米/秒的速度向右行进， $t = 0$ 时刻起，此波脉冲引起 $O$ 点一个沿垂直弦线方向的扰动，此扰动使 $O$ 点处质点的位移随时间的变化规律如图

9-例 2(a) 所示。弦右端固定，固定点离 O 点相距 20 厘米，如图 9-例 2(b) 所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0cff3fa346259b79da8907b4fe9495328ce5108442b1456d4551a9e8e219fb50.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e8d5e3d7a71453675b8d9c8b71ff6aacb230fae4200a1b980c1dc33796892a91.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/b563f2bcf770028af42aa4f2e1ae74f2503d8c2ce989892822769be08c1a1bbf.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/853334f813e01189dcfdf36b7e18768ade8d5e4e03dbe3134ce69a444a0c1047.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/f531fc01f6ad77c0c4277a6ac723c5f323ad4fbc0544dafdb2d471d15dc990af.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/9cb45f2b5e1af21e0dd3c8a9880bf7e06ddf7d3d7f8b938e61d1df36874e76e9.jpg)



图9-例2


1）画出 t=0.20, 1.05, 1.15 秒时弦上的脉冲波形；

2）画出弦上 $x = 19$ 厘米的 $P$ 点的位移与时间关系图。

分析与解 1）t=0.20 秒，O 点处扰动刚结束，扰动引起的波脉冲远未达固定端，没有反射波。

t=1.05秒和1.15秒时，已出现反射波。由于右端固定，反射波形状与入射波形状上、下和左、右均颠倒，以保证固定点振幅为零。弦上波形为入射波与反射波的叠加，示于图9-例2(c)中。

2）自 $t = 0.95$ 秒起， $x = 19$ 厘米的 $P$ 点开始受入射波扰动，其位移和时间关系如图9-例2(d)所示。自 $t = 1.05$ 秒起， $P$ 点又开始受反射波扰动，其位移和时间关系如图9-例2(e)所示。因此，P 点的合位移与时间关系如图 9-例 2(f) 所示。

【例题9-3】如图9-例3(a)所示，同一平面内三点： $O, A, B$ ，在此面内放置一刚性杆，杆中点在 $O$ ，杆可在平面内绕 $O$ 点调节方位。杆上离 $O$ 点两边等距离的两点 $S_{1}$ 和 $S_{2}$ 。假设 $S_{1}$ 和 $S_{2}$ 两点处各有一个振动方向相同，频率相同的波源，各向同性地向四周传播正弦简谐波。当杆在某一位置时， $S_{1}, S_{2}$ 传至 $A$ 点或 $B$ 点均产生波的叠加，若 $A$ 处振动最大时， $B$ 处正好振动最小(近乎零)。求在此情形下，杆上 $S_{1}$ 和 $S_{2}$ 的最小距离、杆的方位以及两波源振动的位相差。设 $\overline{OA}, \overline{OB}$ 远大于波长和杆长， $\angle AOB = \psi$ 。

分析与解 设杆上 $S_{1}$ 和 $S_{2}$ 的间距为 $l$ ，杆方向 $(S_{1}$ 指向 $S_{2})$ 与 $OB$ 的方向（ $O$ 指向 $B$ ）夹角为 $\alpha$ ，与 $OA$ 方向的夹角为 $\psi + \alpha$ ，如图(a)中所示。又设波源 $S_{1}$ 的振动位相落后于波源 $S_{2}$ 的振动位相 $\Delta \varphi$ ，因 $A$ 点离 $O$ 点很远，所以由 $S_{1}$ 和 $S_{2}$ 发出的波到达 $A$ 的波程差为

$$
\Delta = l \cos (\psi + \alpha)
$$

两波抵达 $A$ 的相位差为

$$
\Delta \varphi_ {A} = \frac {2 \pi}{\lambda} \cdot l \cos (\psi + \alpha) + \Delta \varphi
$$

同理，由 $S_{1}$ 和 $S_{2}$ 发出的波达 B 点的相位差为

$$
\Delta \varphi_ {B} = \frac {2 \pi}{\lambda} \cdot l \cos \alpha + \Delta \varphi
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/8e84998e8411705d5533ee6f8c9bb05e1d6dde21c0bdf31206401ff6e9256b5a.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/0a4b9d97335175be6db1dc289ee37c08f6cdad80a30e59697342a66b94f26622.jpg)



(b)



图9-例3


为了使 A 处振动最大时, B 处振动最小, 应有条件

$$
\Delta \varphi_ {A} - \Delta \varphi_ {B} = (2 n + 1) \pi \quad \text {即} \quad 2 \pi \frac {l}{\lambda} [ \cos (\psi + \alpha) - \cos \alpha ] = (2 n + 1) \pi
$$

利用三角公式改写为

$$
- 2 \pi \frac {l}{\lambda} \cdot 2 \sin \left(\alpha + \frac {\psi}{2}\right) \sin \frac {\psi}{2} = (2 n + 1) \pi
$$

解得 $S_{1}$ 和 $S_{2}$ 间距离

$$
l = - \frac {(2 n + 1) \lambda}{4 \sin \left(\alpha + \frac {\psi}{2}\right) \sin \frac {\psi}{2}}
$$

为使 $l$ 最小，有两种取法：

(i) $n = 0, \alpha + \psi / 2 = -\pi / 2$ ，由此得

$$
l _ {\min} = \frac {\lambda}{4 \sin \frac {\psi}{2}}, \quad \alpha = \alpha_ {1} = - \frac {\psi}{2} - \frac {\pi}{2}
$$

其中 $-\psi / 2$ 表示在 $\angle AOB$ 的平分线上，再加 $(- \pi / 2)$ 表示 $S_{1} S_{2}$ 的方向在图9-例3(a)中角平分线方向再逆时针转 $\pi / 2$ 的方向。如图9-例3(b)所示。

在这种条件下,为使 A 处振动最大,应满足

$$
\Delta \varphi_ {A} = 2 k \pi \quad \text {即} \quad \frac {2 \pi}{\lambda} \cdot l \cos (\psi + \alpha_ {1}) + \Delta \varphi = 2 k \pi
$$

因此， $S_{1}$ 和 $S_{2}$ 两振动的位相差满足

$$
\Delta \varphi = \Delta \varphi_ {1} = 2 k \pi - 2 \pi \cdot \frac {l}{\lambda} \cos (\psi + \alpha_ {1}) = 2 k \pi - 2 \pi \cdot \frac {\cos \left(\frac {\psi}{2} - \frac {\pi}{2}\right)}{4 \sin \frac {\psi}{2}} = 2 k \pi - \frac {\pi}{2}
$$

(ii) $n = -1, \alpha + \psi / 2 = \pi / 2$ ，由此得

$$
l _ {\min} = \frac {\lambda}{4 \sin \frac {\psi}{2}}, \quad \alpha = \alpha_ {2} = \frac {\pi}{2} - \frac {\psi}{2}
$$

这种情况表示 $S_{1}S_{2}$ 的方向在图9-例3(a)中角平分线方向再顺时针转 $\pi /2$ 的方向，即图9-例3(b)中 $S_{1}S_{2}$ 方向的反方向。即图(b)中， $S_{1}$ 和 $S_{2}$ 对调位置。

在这种条件下,为使 A 处振幅最大,应满足

$$
\Delta \varphi_ {A} = 2 k \pi \quad \text {即} \quad \frac {2 \pi}{\lambda} \cdot l \cos (\psi + \alpha_ {2}) + \Delta \varphi = 2 k \pi
$$

得 $S_{1}, S_{2}$ 两振动的位相差

$$
\Delta \varphi = \Delta \varphi_ {2} = 2 k \pi - 2 \pi \cdot \frac {l}{\lambda} \cos (\psi + \alpha_ {2}) = 2 k \pi - 2 \pi \frac {\cos \left(\frac {\pi}{2} + \frac {\psi}{2}\right)}{4 \sin \frac {\psi}{2}} = 2 k \pi + \frac {\pi}{2}
$$

以上 $l_{\min}$ 、 $\alpha$ 、 $\Delta\varphi$ 就是题文中所求。

【例题9-4】20世纪初曾提出一种地球模型，认为它是一个半径为 $R$ 的球体，向里至半径为 $R_{\mathrm{C}}$ 是一均匀的、各向同性的固态地幔，半径 $R_{\mathrm{C}}$ 以内的区域为液态，如图9-例4(a)所示。在地幔内地震纵波P和横波S的速度 $v_{\mathrm{P}}$ 和 $v_{\mathrm{S}}$ 均为恒量，在地心区内纵波具有恒速 $v_{\mathrm{CP}} < v_{\mathrm{P}}$ 而横波不能传播。

设在地球表面 E 处发生地震, 产生的地震波在地球内传播, 被设置在地表 X 处的地震仪接收到, E 与 X 间的角间距 $2\theta$ 为

$$
2 \theta = \angle E O X
$$

其中 $O$ 为地心。

1) 试证明, 沿直线穿过地幔的地震波到达 X 的时间(地震后的传播时间)为

$$
t = \frac {2 R \sin \theta}{v} \quad \left(\theta \leqslant \arccos \frac {R _ {\mathrm{C}}}{R} \text {的情形}\right)
$$

对 P 波, $v = v_{P}$ ; 对 S 波, $v = v_{S}$ 。

2）对 $\theta > \arccos(R_{\mathrm{c}}/R)$ 的 X 点，地震 P 波在地幔和地心界面上经两次折射后到达地震仪。试画出这种地震波 P 波的路径，并对 P 波求出 $\theta$ 与 i 间的关系式，这里 i 是地震 P 波在地幔与地心界面的入射角。

3) 利用下列数据和 2) 中所得结果, 画出 $\theta - i$ 图线: $R = 6370\mathrm{km}$ , $R_{\mathrm{C}} = 3470\mathrm{km}$ , $v_{\mathrm{P}} = 10.85\mathrm{km/s}$ , $v_{\mathrm{S}} = 6.31\mathrm{km/s}$ , $v_{\mathrm{CP}} = 9.02\mathrm{km/s}$ 。从此图的形状将得到什么物理结论? 试给出评述。画出 $0 \leqslant \theta \leqslant 90^{\circ}$ 范围内 P 波和 S 波的传播时间随 $\theta$ 而变的函数关系示意图。

4) E 处地震后, 某地震仪测得 S 波比 P 波晚到的时间为 2 分 11 秒, 试利用 3) 中给出的数据导出地震地点 E 与地震仪所在处之间的角间隔。

5) 在上述测量中, 观察者注意到在 P 波和 S 波到达后, 地震仪上还记录到另外两个相隔时间 6 分 37 秒的地震波。试解释这一结果, 并验证这与 4) 中所得角间隔确实相符。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/42065f00e8ba5554324df7c6b03bd29b07fbcc75122b7c03153334d67464cedc.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d37e1a13055fcf06dba1fc163733f1f9f2ad09957108d5ddc73f551baae51016.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/e1959a7b71ad7ab076b1ab2f697f18f59a72e65b30beb7fadebce8479bf6a3b4.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d136b99215ca57ff4670b508fb35c374e536fea1dd52a4f1237cf79d2a23485c.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/c4fedc9adc4234c9fbaeb373e36bdad8ecc78cb4c5713475d63a70b678bd284a.jpg)



(e)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/1cb419069e56cf4ebf6290838d2e156d8bce474a26c9745b368096b6f6e438f9.jpg)



(f)



图9-例4


分析与解 1) 如图 9-例 4(b) 所示, E 处产生的地震波沿直线穿过地幔到达 X 点, 传播距离为

$$
E X = 2 R \sin \theta
$$

传播时间

$$
t = \frac {2 R \sin \theta}{v}\tag{①}
$$

其中 v 为地震波的传播速度，对于 P 波， $v = v_{P}$ ; 对于 S 波， $v = v_{S}$ 。

由图 9-例 4(b) 易知, X 的最远位置在 $X'$ , $X'$ 与 E 的角间隔为

$$
2 \varphi = 2 \arccos \frac {R _ {\mathrm{c}}}{R}
$$

因此，式①中的 $\theta$ 应满足

$$
\theta \leqslant \varphi = \arccos \frac {R _ {\mathrm{c}}}{R} = 5 6. 9 9 ^ {\circ} \approx 5 7 ^ {\circ}\tag{②}
$$

此值由题给数据算得。

2) 对于 $\theta > \arccos(R_{\mathrm{C}} / R)$ 的地点 $X$ ，地震波将在地幔和地心界面上经两次折射后到达，只能传播 P 波，其传播路径如图 9-例 4(c) 中 $E \to A \to B \to X$ 所示。

由图9-例4(c)得

$$
\theta = \angle E O A + \angle A O C = (i - \alpha) + (9 0 ^ {\circ} - r)\tag{③}
$$

依折射定律

$$
\frac {\sin i}{\sin r} = \frac {v _ {\mathrm{P}}}{v _ {\mathrm{CP}}}
$$

得

$$
r = \arcsin \left(\frac {v _ {\mathrm{CP}}}{v _ {\mathrm{P}}} \sin i\right)\tag{④}
$$

再利用 $\Delta EOA$ 中正弦定理

$$
\frac {R _ {\mathrm{C}}}{\sin \alpha} = \frac {R}{\sin (\pi - i)} = \frac {R}{\sin i}
$$

得

$$
\alpha = \arcsin \left(\frac {R _ {\mathrm{c}}}{R} \sin i\right)\tag{⑤}
$$

将式④、⑤代入式③，得P波传播中 $\theta$ 和 $i$ 的关系式

$$
\theta = i - \arcsin \left(\frac {R _ {\mathrm{C}}}{R} \sin i\right) + 9 0 ^ {\circ} - \arcsin \left(\frac {v _ {\mathrm{CP}}}{v _ {\mathrm{P}}} \sin i\right)\tag{⑥}
$$

3) 根据所给数据, 改写式⑥为

$$
\theta = 9 0 ^ {\circ} + i - \arcsin (0. 5 4 4 7 \sin i) - \arcsin (0. 8 3 1 3 \sin i)\tag{⑦}
$$

此处利用表格法列出 $\theta$ 与 $i$ 的关系，然后用图画出。将 $i$ 从 $0^{\circ}$ 到 $90^{\circ}$ 依次代入式⑦，得到对应的 $\theta$ 值，列于表9-1中。从表中很容易发现在 $i = 50^{\circ}$ 左右， $\theta$ 有极小值。若在 $i = 50^{\circ}$ 周围更密集的 $i$ 角算出 $\theta$ 值，会发现，在 $i = 55^{\circ}$ 左右处，得 $\theta$ 的极小值

$$
\theta_ {\mathrm{min}} = 7 5. 5 8 ^ {\circ}\tag{⑧}
$$


表 9-1 $\theta$ 与 $i$ 的值关系


<table><tr><td>i</td><td>0°</td><td>10°</td><td>20°</td><td>30°</td><td>40°</td><td>50°</td><td>60°</td><td>70°</td><td>80°</td><td>90°</td></tr><tr><td>θ</td><td>90°</td><td>86.27°</td><td>82.74°</td><td>79.64°</td><td>77.21°</td><td>75.78°</td><td>75.81°</td><td>77.81°</td><td>82.61°</td><td>90.77°</td></tr></table>

利用表9-1中数据，并注意 $i = 55^{\circ}$ 时， $\theta = \theta_{\mathrm{min}}$ ，画出图9-例4(d)的 $\theta -i$ 图线。从以上分析可得到物理结论：

（i）用 $\theta$ 表示地震仪 $X$ 与地震发生地 $E$ 的相对位置。当 $0 \leqslant 2\theta \leqslant 2\arccos R_{C} / R = 113.98^{\circ}$ （即式②）时，地震波中的P波、S波均能沿直线穿过地幔传播。且因 $v_{\mathrm{P}} > v_{\mathrm{S}}$ ，所以它们的传播时间 $t_{\mathrm{P}} < t_{\mathrm{S}}$ ，即P波比S波先达 $X$ 。

（ii）当 $2\theta > 2\arccos R_{\mathrm{C}} / R$ 时，地震波穿过地心传播，由于地心为液体，只能传播纵波，地震仪上不能探测到地震横波。由图9-例4(d)知， $\theta$ 存在极小值 $\theta_{\min} = 75.58^{\circ}$ ，因此，在

$$
1 1 3. 9 8 ^ {\circ} <   2 \theta <   1 5 1. 1 6 ^ {\circ}\tag{⑨}
$$

X 处的地震仪不能测得经地幔和地心界面两次折射的地震纵波。这个区域被称地震纵波的盲区。当

$$
1 5 1. 1 6 ^ {\circ} \leqslant 2 \theta \leqslant 1 8 0 ^ {\circ}\tag{⑩}
$$

时,可测得经界面折射的纵波。

此时,依图 9-例 4(c),地震波达 X 处需要的时间 t 满足

$$
\frac {1}{2} t = \frac {\overline {{E A}}}{v _ {\mathrm{p}}} + \frac {\overline {{A C}}}{v _ {\mathrm{CP}}}\tag{⑪}
$$

其中

$$
\overline {{{A C}}} = R _ {\mathrm{C}} \cos r = R _ {\mathrm{C}} \sqrt {1 - \sin^ {2} r} = R _ {\mathrm{C}} \sqrt {1 - \left(\frac {v _ {\mathrm{CP}}}{v _ {\mathrm{P}}} \sin i\right) ^ {2}}\tag{⑫}
$$

利用余弦定理

$$
R ^ {2} = R _ {\mathrm{C}} ^ {2} + \overline {{{E A}}} ^ {2} + 2 R _ {\mathrm{C}} \overline {{{E A}}} \cos i
$$

解得

$$
\overline {{{E A}}} = \sqrt {R ^ {2} - R _ {\mathrm{C}} ^ {2} \sin^ {2} i} - R _ {\mathrm{C}} \sqrt {1 - \sin^ {2} i}\tag{⑬}
$$

将式⑫、⑬代入⑪，得

$$
\begin{array}{r l} t & = \frac {2 R _ {\mathrm{C}}}{v _ {\mathrm{P}}} \left[ \sqrt {\left(\frac {R}{R _ {\mathrm{C}}}\right) ^ {2} - \sin^ {2} i} - \sqrt {1 - \sin^ {2} i} \right] + \frac {2 R _ {\mathrm{C}}}{v _ {\mathrm{CP}}} \sqrt {1 - \left(\frac {v _ {\mathrm{CP}}}{v _ {\mathrm{P}}}\right) ^ {2} \sin^ {2} i} \\ & = \frac {2 R _ {\mathrm{C}}}{v _ {\mathrm{P}}} \left[ \sqrt {\left(\frac {R}{R _ {\mathrm{C}}}\right) - \sin^ {2} i} - \sqrt {\left(\frac {v _ {\mathrm{P}}}{v _ {\mathrm{CP}}}\right) ^ {2} - \sin^ {2} i} - \sqrt {1 - \sin^ {2} i} \right] \end{array}
$$

代入数据,得

$$
t = 6 3 9. 6 \left(\sqrt {3 . 3 7 0 - \sin^ {2} i} - \sqrt {1 . 4 4 7 - \sin^ {2} i} - \sqrt {1 - \sin^ {2} i}\right)\tag{⑭}
$$

将 $i$ 从 $55^{\circ}$ 到 $90^{\circ}$ 依次代入式⑭，就可计算出 $\theta$ 从 $75.58^{\circ}$ 到 $90.77^{\circ}$ 时P波达 $X$ 处需要的时间 $t$ 。利用同样的方法，对式①，可以导出 $\theta$ 从 $0^{\circ}$ 到 $56.99^{\circ}$ 时P波和S波到达 $X$ 需要的时间。以上结论画于图9-例4(e)中。

（iii）图9-例4(e)中，在 $0 \leqslant \theta \leqslant 56.99^{\circ}$ 之间，有两条曲线，分别为纵波与横波传播时间 $t$ 与 $\theta$ 的关系。这是很容易理解的。图9-例4(e)中，在 $75.58^{\circ} < \theta \leqslant 90^{\circ}$ 区域内，基本上有两条曲线，即同一个 $\theta$ ，地震仪会收到两次地震纵波信号。这是因为，依图9-例4(d)知，同一个 $\theta$ 有两个不同的 $i$ ，每个 $i$ 代入式⑭会有两个 $t$ 值。但是，当 $\theta$ 取极小值时，即 $\theta = \theta_{\min} = 75.58^{\circ}$ 时，只有一个 $i$ 。所以这两曲线交于 $\theta = 75.58^{\circ}$ 的同一个点。

另外，在 $0 \leqslant i \leqslant 55^{\circ}$ 区域，对应的 $\theta$ 为

$$
7 5. 5 8 ^ {\circ} \leqslant \theta \leqslant 9 0 ^ {\circ}
$$

在 $55^{\circ} \leqslant i \leqslant 90^{\circ}$ 区域，对应的 $\theta$ 为

$$
7 5. 5 8 ^ {\circ} \leqslant \theta \leqslant 9 0. 7 7 ^ {\circ}
$$

$\theta$ 大于 $90^{\circ}$ 的部分是地球另一侧经界面折射而达的位置。这一事实说明，地震波从另一侧传播的话，会进入我们讨论的这一侧区域。由此可知在

$$
8 9. 2 3 ^ {\circ} \leqslant \theta \leqslant 9 0 ^ {\circ}
$$

范围内还有一条曲线。图 9-例 4(e) 中未画出。

4) S 波比 P 波晚到的时间为 2 分 11 秒(即 131 秒), 这一定是 $0 \leqslant 2\theta \leqslant 113.98^{\circ}$ 区域内。由式①知

$$
t _ {\mathrm{P}} = \frac {2 R \sin \theta}{v _ {\mathrm{P}}}
$$

(P波)

$$
t _ {\mathrm{s}} = \frac {2 R \sin \theta}{v _ {\mathrm{s}}}
$$

(S波)

相隔时间为

$$
\Delta t _ {\cdot} = t _ {\mathrm{S}} - t _ {\mathrm{P}} = 2 R \sin \theta \left(\frac {1}{v _ {\mathrm{S}}} - \frac {1}{v _ {\mathrm{P}}}\right)\tag{⑮}
$$

因此，有

$$
\sin \theta = \frac {\Delta t}{2 R \left(\frac {1}{v _ {\mathrm{S}}} - \frac {1}{v _ {\mathrm{P}}}\right)}
$$

代入数据, 得

$$
\sin \theta = 0. 1 5 5 1, \quad \theta = 8. 9 2 ^ {\circ}, \quad 2 \theta = 1 7. 8 4 ^ {\circ}
$$

即地震点 E 与观测地震仪间角间隔为 $17.84^{\circ}$ ，此值小于 $113.98^{\circ}$ ，无穿过地心的地震波到达。

5）所观察到的结果最可能是由于地震波在地幔与地心界面上反射而引起。采用图9-例4(f)中的文字符号，时间延迟 $\Delta t^{\prime}$ 为

$$
\Delta t ^ {\prime} = (\overline {{{E D}}} + \overline {{{D X}}}) \left(\frac {1}{v _ {\mathrm{S}}} - \frac {1}{v _ {\mathrm{P}}}\right) = 2 \overline {{{E D}}} \left(\frac {1}{v _ {\mathrm{S}}} - \frac {1}{v _ {\mathrm{P}}}\right)
$$

其中

$$
\overline {{{{E D}}}} ^ {2} = R ^ {2} + R _ {\mathrm{C}} ^ {2} - 2 R R _ {\mathrm{C}} \cos \theta
$$

代入 $\Delta t^{\prime}$ 式中，并利用式⑮，得

$$
\Delta t ^ {\prime} = \Delta t \frac {\sqrt {R ^ {2} + R _ {\mathrm{C}} ^ {2} - 2 R R _ {\mathrm{C}} \cos \theta}}{R \sin \theta} = 3 9 6. 7 (\text {秒}) = 6 \text {分} 3 7 \text {秒}
$$

与题给数据一致。所以说，地震仪上记录到的另外两地震波认为是由界面反射引起的解释是成立的。

【例题9-5】两端开口的长为 $l$ 的风琴管可用来测量亚音速风洞中空气的马赫数 $v / c$ ，其中 $v$ 是空气的流动速度， $c$ 是在静止空气中的声速。观察到当风琴管固定在风洞中不动时，与周期为 $T$ 的基波发生共振。若 $v / c = 1 / 2$ ，求 $T / T_0, T_0$ 是风琴管置于静止空气中时与其发生共振的基波的周期。

分析与解一 波速都是以波在其中传播的介质为参照系而言的。风洞中的空气对静系以速度 v 运动。今以流动的空气为参照系，则对风洞（即对静系）静止的风琴管是以速率 v 向与空气对静系运动的相反方向运动。

在静系中,风琴管与基波发生共振时,对于两端开口的风琴管,管子长度等于半个波长。可是在空气参照系中,管子是逆着空气而运动的,表观长度 $l'$ 小于实际长度 l,其关系为

$$
l ^ {\prime} = l - v \frac {T}{2}\tag{①}
$$

其中 $T$ 是在流动空气中与风琴管共振的基波的周期， $T / 2$ 是此基波通过风琴管所需时间。

利用

$$
l ^ {\prime} = \frac {\lambda}{2}, l = \frac {\lambda_ {0}}{2}\tag{②}
$$

$(\lambda, \lambda_0$ 分别是风琴管在流动的空气中和在静止的空气中的基波波长)将式②代入式①, 得到

$$
\frac {\lambda}{2} = \frac {\lambda_ {0}}{2} - v \frac {T}{2} = \frac {\lambda_ {0}}{2} - \frac {v}{c} \frac {c T}{2} = \frac {\lambda_ {0}}{2} - \frac {v}{c} \frac {\lambda}{2}
$$

即

$$
\lambda = \frac {1}{1 + \frac {v}{c}} \lambda_ {0}
$$

这里已利用在两种参照系中，同样相对空气的波速表达式

$$
\frac {\lambda}{T} = \frac {\lambda_ {0}}{T _ {0}} = c\tag{③}
$$

由此得

$$
\frac {T}{T _ {0}} = \frac {\lambda}{\lambda_ {0}} = \frac {1}{1 + \frac {v}{c}}
$$

若 $v / c = 1 / 2$ ，有

$$
\frac {T}{T _ {0}} = \frac {2}{3}
$$

分析与解二 此题实际上是多普勒效应问题,可用多普勒公式来求解。

以相对风洞运动的空气为参照系,波源不动,发出 $v_{0}$ 频率的波。观察者对风洞是静止的,它在空气参照系中以速率 v 向着波源运动,听到的声波频率 $\nu$ 为

$$
\nu = \left(1 + \frac {v}{c}\right) \nu_ {0}
$$

其中 $c$ 为在静止空气中的声速，有

$$
c = \frac {\lambda}{T} = \frac {\lambda_ {0}}{T _ {0}} \quad \text {即} \quad c = \lambda \nu = \lambda_ {0} \nu_ {0}
$$

由此可得

$$
\frac {T}{T _ {0}} = \frac {\lambda}{\lambda_ {0}} = \frac {\nu_ {0}}{\nu} = \frac {c}{c + v} = \frac {1}{1 + \frac {v}{c}}
$$

## 习题9

9-1 一正弦横波沿一弦线自左向右传播,传播速度为80厘米/秒。观察弦上某点的运动,发现该点在作振幅为2.0厘米,频率为10赫兹的简谐振动。若取该点平衡位置为x坐标的原点,当t=0时,该点正好位于原点,且具有向y正方向(垂直于x轴)运动的速度。试求:

1) 此波的波长 $\lambda$ ;

2）弦上该点的振动方程；

3）此波的运动学方程；

4）弦上 x=4 厘米处质点振动的初位相 $\varphi$ 。

9-2 一波沿 x 轴传播, 观察到 x 轴上两点 $x_{1}$ 和 $x_{2}$ 处媒质的质点均作频率为 2.0 赫兹的简谐振动, $x_{1}$ 处振动位相比 $x_{2}$ 落后 $\pi/4$ 。已知 $x_{1}-x_{2}=3.0$ 厘米。

1) 试问此波是沿正 $x$ 方向传播, 还是沿负 $x$ 方向传播? (设 $\lambda > 6$ 厘米)

2) 试求波长 $\lambda$ 和波速 $V$ 。

9-3 一波源以 35 000 瓦的功率发射球面电磁波。在某处测得该波的平均能量密度为 $7.8 \times 10^{-15}$ 焦耳/米 $^{3}$ 。求该处离波源的距离。电磁波的传播速度为 $3.0 \times 10^{8}$ 米/秒。

9-4 1) 火车以 25 米/秒的速度行驶, 其汽笛声的频率为 500 赫兹。一个人站在铁轨旁, 当火车从他身边驶过时, 他听到汽笛声的频率变化是多大? 设声速为 340 米/秒。

2) 人若坐在一辆汽车里, 而汽车在铁轨旁的公路上以 18 米/秒的速度迎着火车行驶。试问此人听到汽笛声的频率为多大?

9-5 蝙蝠利用超声脉冲导航,可以在洞穴中飞来飞去。超声脉冲持续时间约 1ms,每秒重复发射数次。若蝙蝠发射的超声频率为 39kHz,在朝着表面平坦的墙壁飞扑期间,蝙蝠的运动速率为空气中声速的 1/40,试问蝙蝠听到的从墙壁反射回来的脉冲波的频率是多少?

9-6 装置于海底的超声波探测器, 发出一束频率为 30 000 赫兹的超声波, 被向着探测器驶来的潜艇反射回来, 反射波与原来的波合成后, 得到频率为 241 赫兹的拍。求潜艇的速率。设超声波在海水中的波速为 1 500 米/秒。

9-7 将一根长为 100 多厘米的均匀弦线, 沿水平的 $x$ 轴放置, 拉紧并使两端固定。现对离固定的右端 25 厘米处 [取该处为原点 $O$ , 如图 9-习 7(a) 所示] 的弦上一点施加一个沿垂直于弦线方向 (即 $y$ 轴方向) 的扰动, 其位移随时间的变化规律如图 9-习 7(b) 所示。该扰动将沿弦线传播而形成波 (孤立的脉冲波)。已知该波在弦线中的传播速度为 2.5 厘米/秒, 且波在传播和反射过程中无能量损失。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/bceffd0d66cd351de5760e020ee08c91ffdecc14494c24f223c37e29f63fb274.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/19987facefb4a20e483558d2cea97c94efcdb76f790f0206c1e44f197b126d6b.jpg)



图9-习7


1) 试在图 9-习 7(a) 中准确地画出自 O 点沿弦向右传播的波在 t=2.5 秒时的波形图；

2）该波向右传播到固定点时将发生反射，反射波向左传播。反射点是固定不动的。这可看成是向右传播的波和向左传播的波相叠加，使反射点的位移始终为零。由此观点出发，试在图9-习7(a)中准确地画出 $t = 12.5$ 秒时的波形图；

3) 在图 9-习 7(a) 中准确地画出 t=10.5 秒时的波形图。

9-8 一列沿长弦线向 $x$ 轴正方向传播的平面简谐波，位于 $x = x_{1} = 0$ 及 $x = x_{2} = 1\mathrm{m}$ 处两质元的简谐振动如下：

$$
y _ {1} = 0. 2 \sin 3 \pi t, \quad y _ {2} = 0. 2 \sin \left(3 \pi t + \frac {\pi}{8}\right)
$$

y 的单位为 m, t 的单位为 s, 求:

1) 频率、波速、波长；

2）这两质元的相对速率的最大值。

9-9 两根相同的钢琴弦在保持相同的张力时有相同的基频。设基频为 $600\mathrm{Hz}$ 。试问当这两根弦同时振动时，使其中一根弦增加多大百分比的张力，每秒发生6个拍？已知弦中波速 $v = \sqrt{\frac{T}{\eta}}$ 。其中 $T$ 为弦中张力， $\eta$ 为弦的质量线密度。

9-10 一根均匀的长弦线, 线密度为 $\eta = 0.02\mathrm{kg / m}$ , 被 $50\mathrm{N}$ 的力拉紧, 弦线的一端 $x = 0$ 在与其垂直的 $y$ 方向作简谐振动, 振幅为 $0.02\mathrm{m}$ , 周期为 $1\mathrm{s}$ 。 $t = 0$ 时, 位移 $y$ 为 $0.01\mathrm{m}$ , 振动速度 $\partial y / \partial t$ 为负值。写出向 $x$ 轴正方向传播的简谐波的运动学方程。(其中 $\partial y / \partial t$ 表示 $x$ 不变时 $y$ 对时间的导数)

提示: 弦线中波的传播速度为 $v = \sqrt{\frac{T_{0}}{\eta}}$ ，其中 $T_{0}$ 为弦线中张力， $\eta$ 为弦线的质量线密度。

9-11 $S_{1}, S_{2}$ 是两相干波源，相位相反，相距 $30\mathrm{m}$ ，频率 $\nu = 100\mathrm{Hz}$ ，波速 $v = 400\mathrm{m/s}$ ，在 $S_{1}, S_{2}$ 连线上两波振幅相同，不随距离变化。求 $S_{1}, S_{2}$ 连线上因干涉而静止的点的位置。

# 各章习题答案

## 习题1

1-1 $\approx2\times10^{10}$ 年

1-2 $6.7 \times 10^{-24}$ 秒

1-3 $1 \times 10^{-4}^{\circ} \mathrm{C}$ 

1-4 $8.3 \times 10^{16}$ 米；2.7秒差距

1-5 $1.7\times 10^{6}$ 米

## 习题2

2-1 $v = \sqrt{\frac{1}{2} (u_1^2 + u_2^2)}$ 

2-2 $t = 3\tau$ 

2-3 $t = \frac{S}{v} +\frac{v}{2a_1} +\frac{v}{2a_2}$ 

2-4 $a_1 = \frac{2}{l_1 t^2} (l_1 + l_2)^2, a_2 = \frac{2}{l_2 t^2} (l_1 + l_2)^2$ 

2-5 1) $h = 145.5$ 米；2） $t = 5.45$ 秒

2-6 $H = 19$ 米

2-7 $h = \frac{1}{8} g[(\Delta t_A)^2 - (\Delta t_B)^2]$ 

2-8 相碰条件是: $\omega \leqslant \sqrt{\frac{g}{2}} (L^2 - a^2)^{-4} \arccos \frac{a}{L}$ , 或 $\omega \geqslant \sqrt{\frac{g}{2}} (L^2 - a^2)^{-4} (2\pi + \arccos \frac{a}{L})$ 

2-9 $t_{\mathrm{max}}: t_{\mathrm{min}} = 7:5$ 

2-10 1) $t = \frac{R}{v\cos 18^{\circ}}\approx 1.05\frac{R}{v};$ 2) $\rho = 2R\frac{\cos 18^{\circ}}{\sin 36^{\circ}}\approx 3.24R$ 

2-11 $\omega = \frac{R + r}{r}\omega_0$ 

2-12 1) $\omega = \frac{R_1\omega_1 + R_2\omega_2}{R_1 + R_2}$ ; 2) $t_1 = \frac{2\pi(R_1 + R_2)}{R_1\omega_1 + R_2\omega_2}$ ; 3) $t_2 = \frac{2\pi(R_1 + R_2)}{R_2|\omega_2 - \omega_1|}$ 

2-13 1) $\omega = \frac{R_1\omega_1 - R_2\omega_2}{R_1 - R_2}$ ; 2) $t_1 = \frac{2\pi(R_1 - R_2)}{|R_1\omega_1 - R_2\omega_2|}$ ; 3) $t_2 = \frac{2\pi(R_1 - R_2)}{R_2|\omega_2 - \omega_1|}$ 

2-14 1) 2.09 弧度·秒 $^{-2}$ ; 2) 约71转; 3) 40秒

2-15 1) $v_{\perp} = \sqrt{2gh}$ ; 2) $t = \sqrt{\frac{2h}{g}}$ ; 3) $s = (u + \sqrt{v^2 - 2gh})\sqrt{\frac{2h}{g}}$ 

2-16 两个瞄准角分别对应两个高度:5.00米,8.71米。

2-18 $h = \frac{3}{4} H$ 

2-21 1) $v_{P} = v\sqrt{1 + \frac{1}{4}\tan^{2}30^{\circ}} = \sqrt{\frac{13}{12}} v, \pmb{v}_{P}$ 与 $BO$ 夹角 $\alpha = \arctan \frac{\sqrt{3}}{6}$ ;

2) $\frac{\sqrt{v^2 + 16gh} - v}{4g}$ 

2-22 当 $\theta = \frac{\pi}{2} - \alpha$ 时, $v_{0} > \sqrt{\frac{1}{2} gh}, \alpha = \arcsin \frac{1}{v_{0}} \sqrt{\frac{1}{2} gh}$ ; 或当 $\theta = \frac{\pi}{4}$ 时, $\sqrt{gh} \leqslant v_{0} < \sqrt{2gh}$ , $\sin \left(\frac{\pi}{4} + \alpha\right) > \frac{1}{2} \sqrt{2}$ 

2-23 $v_{M} = \omega H\sin \alpha$ 

2-24 1) $\frac{x^2}{\alpha^2l^2} +\frac{y^2}{(1 - \alpha)^2l^2} = 1;\quad 2)$ $v_{Px} = \alpha v_B\cot \theta ,v_{Py} = -(1 - \alpha)v_B$ 

2-25 $v_{AB} = \omega r\tan \alpha$ 

2-26 $\frac{v_C}{v_A} = \frac{1}{2}\sqrt{1 + 3\cos^2\theta}$ 

2-27 $v_{O} = \frac{v}{\cos\alpha} - v$ 

2-28 1) $v = \frac{v_0}{2\cos\alpha}$ ; 2) $\varphi = \pi - 2\alpha$ 

2-29 $t = \frac{v_2L}{v_2^2 - v_1^2}$ 

2-30 v=3.5 米/秒, 正东北

2-31 $\frac{R(v^2 - u^2)}{v\sqrt{v^2 - u^2\sin^2(\beta - \alpha)}}$ 

2-32 $v'=\sqrt{\frac{R^{2}g}{2h}+v_{0}^{2}}=28$ （米/秒）， $\theta=104.5^{\circ}$ 

2-33 $\frac{v_1}{v_2} = \frac{\tan\theta_0 + \tan\theta_1}{\tan\theta_0 + \tan\theta_2}$ 

2-34 当 $l \leqslant \frac{v_1\alpha}{\sqrt{v_2^2 - v_1^2}}$ 时，人自 $A$ 直接游向 $B$ ；当 $l > \frac{v_1d}{\sqrt{v_2^2 - v_1^2}}$ 时，人沿与湖岸成 $\theta_0 = \arccos \frac{v_1}{v_2}$ 角游至岸边，上岸后行走至 $B$ 

2-35 1) $v_{23} = 4\mathrm{m / s}$ ; 2) $v_{13} = 2\mathrm{m / s}$ 

2-36 $\pmb{v}_{A} = 2\Omega h\cos \alpha \pmb {j};\pmb {a}_{A} = -2\Omega^{2}h\cos \alpha \pmb {i} - \Omega^{2}h\csc \alpha \pmb{k}$ 

2-37 $b = 0, d = -6ec$ ，其中 $e = \frac{1}{3}\overline{AD}$ 

## 习题3

3-1 $v_{0} \geqslant \sqrt{gR}$ 时, $\theta = 0$ ; $v_{0} < \sqrt{gR}$ 时, $\theta = \arccos \left[\frac{1}{3}\left(\frac{v_{0}^{2}}{gR} + 2\right)\right]$ 

3-2 $l = \sqrt{2rvt}$ 

3-3 1) $R = \frac{\mu gr}{\sqrt{(\mu g)^2 - (\omega^2 r)^2}};$ 2) $\omega <   \sqrt{\frac{\mu g}{r}}$ 

3-4 1) $\mu \geqslant \frac{(m_2 - m_1)m}{2m_1(m_1 + m_2 + m)}$ ; 2) $\frac{2mm_1}{4m_1m_2 + mm_2 - mm_1} \leqslant \mu < \frac{m}{2m_1}$ 

3-5 $F = 392$ 牛顿

3-7 2.0 牛顿

3-8 $a \geqslant \frac{g}{h} \sqrt{(l + b)^2 - h^2}$ 

3-9 1) $F = (M + m)g\tan \theta$ ; 2) $\frac{\sin\theta - \mu\cos\theta}{\cos\theta + \mu\sin\theta}(M + m)g \leqslant F \leqslant \frac{\sin\theta + \mu\cos\theta}{\cos\theta - \mu\sin\theta}(M + m)g$ 

3-10 $A = \frac{2F_0}{k} (F_0 - mg\sin \theta -\mu mg\cos \theta)$ 

3-11 $v > \sqrt{\frac{1}{2}\mu gl\left(1 + \frac{m}{M}\right)}$ 

3-12 $N = \frac{M\sin\alpha - m}{M + m} Mg\cos \alpha$ 

3-13 当 $\mu_{1} < \tan \theta$ 时：

1) 若 $\mu_{2} < \frac{\sin\theta - \mu_{1}\cos\theta}{\cos\theta + \mu_{1}\sin\theta}$ , 三物体不可能相对静止;

2) 若 $\mu_{2} \geqslant \frac{\sin\theta + \mu_{1}\cos\theta}{\cos\theta - \mu_{1}\sin\theta}$ , 则

$$
\frac {\sin \theta - \mu_ {1} \cos \theta}{\cos \theta + \mu_ {1} \sin \theta} (M _ {1} + M _ {2} + M _ {3}) g \leqslant F \leqslant \frac {\sin \theta + \mu_ {1} \cos \theta}{\cos \theta - \mu_ {1} \sin \theta} (M _ {1} + M _ {2} + M _ {3}) g;
$$

3) 若 $\frac{\sin\theta - \mu_1\cos\theta}{\cos\theta + \mu_1\sin\theta} \leqslant \mu_2 \leqslant \frac{\sin\theta + \mu_1\cos\theta}{\cos\theta - \mu_1\sin\theta}$ , 则

$$
\frac {\cos \theta - \mu_ {1} \sin \theta}{\sin \theta + \mu_ {1} \cos \theta} (M _ {1} + M _ {2} + M _ {3}) g \leqslant F \leqslant (M _ {1} + M _ {2} + M _ {3}) \mu_ {2} g
$$

当 $\mu_{1} \geqslant \tan \theta$ 时：

1) 若 $\mu_{2} < \frac{\sin\theta + \mu_{1}\cos\theta}{\cos\theta - \mu_{1}\sin\theta}$ , 则 $F \leqslant (M_{1} + M_{2} + M_{3})\mu_{2}g$ ;

2) 若 $\mu_{2} \geqslant \frac{\sin\theta + \mu_{1}\cos\theta}{\cos\theta - \mu_{1}\sin\theta}$ , 则 $F \leqslant \frac{\sin\theta + \mu_{1}\cos\theta}{\cos\theta - \mu_{1}\sin\theta}(M_{1} + M_{2} + M_{3})g$ 

## 3-14 斜面体向右加速度

$$
a = \frac {\left(m _ {1} \cos \alpha_ {1} + m _ {2} \cos \alpha_ {2}\right) \left(m _ {1} \sin \alpha_ {1} - m _ {2} \sin \alpha_ {2}\right)}{\left(m _ {1} + m _ {2}\right) \left(m + m _ {1} + m _ {2}\right) - \left(m _ {1} \cos \alpha_ {1} + m _ {2} \cos \alpha_ {2}\right)} \cdot g
$$

$m_{1}$ 沿斜向下方向， $m_{1}$ 和 $m_{2}$ 的相对加速度

$$
a ^ {\prime} = \frac {(m _ {1} + m _ {2} + m) (m _ {1} \sin \alpha_ {1} - m _ {2} \sin \alpha_ {2})}{(m _ {1} + m _ {2}) (m _ {1} + m _ {2} + m) - (m _ {1} \cos \alpha_ {1} + m _ {2} \cos \alpha_ {2})} \cdot g
$$

斜面体静止条件为 $m_{1}\sin \alpha_{1} = m_{2}\sin \alpha_{2}$ 

3-15 $\mu \approx 0.11$ 

3-16 1) $\tan \theta > \mu \geqslant \frac{\sqrt{8\cos^2\theta + 1} - (2\cos^2\theta + 1)}{\sin 2\theta}$ ; 

2) $\arctan \frac{12 - \sqrt{69}}{5} \geqslant \theta > \arctan \frac{1}{5}$ 或 $\frac{\pi}{2} \geqslant \theta \geqslant \arctan \frac{12 + \sqrt{69}}{5}$ 

3-17 $F \geqslant 2\mu g\left(m + \frac{Ml}{L - l}\right)$ 

3-18 $a = \frac{v^2(2M + m)}{2mh}$ 

3-20 1) 4 秒; 2) 2 秒

3-21 $a_1 = \frac{3}{7} g$ ，向下； $a_2 = \frac{1}{7} g$ ，向上； $a_3 = \frac{1}{7} g$ ，向上。 $T_{1} = 2.23$ 牛顿； $T_{2} = 4.46$ 牛顿

3-22 2.7g 牛顿

3-23. $m_{B} \approx 5.8$ 千克

3-24 $a = \frac{(m_1 + m_2)(M - \rho V) + 4m_1m_2}{(m_1 + m_2)M + 4m_1m_2}\cdot g$ 

3-25 $y = \frac{\omega^2}{2g} x^2$ 

3-26 1) $v = \sqrt{rg\cot\alpha}$ ; 2) $\omega = \sqrt{\frac{g}{r}\cot\alpha}$ ; 3) $\sqrt{\frac{g}{r}\frac{\cot\alpha - \mu}{1 + \mu\cot\alpha}} \leqslant \omega \leqslant \sqrt{\frac{g}{r}\frac{\cot\alpha + \mu}{1 - \mu\cot\alpha}}$ 

3-27 $\frac{\Delta T_a}{\Delta T_b} = 1 + \frac{m_1b}{m_2(a + b)}$ 

3-28 $T = \frac{mM^2V^2}{b(M + 2m)^2}$ 

3-29 $v = \sqrt{gl\tan\theta\sin\theta}; F = mg\tan\theta$ 

3-30 $\omega_{1} = \sqrt{(2 - \sqrt{2})\frac{g}{L}}$ 时， $\frac{\alpha}{\alpha + \beta}\approx 0.414;\omega_{2} = \sqrt{(2 + \sqrt{2})\frac{g}{L}}$ 时， $\frac{\alpha}{\beta - \alpha}\approx 2.414$ 

3-31 $F = \frac{\cos\alpha}{\sin(\alpha + \beta)} mg + \frac{\cos(\alpha + \beta)}{\sin^4(\alpha + \beta)}\left[1 + \frac{\sin\beta\cos(\alpha + \beta)}{\sin\alpha}\right]\frac{mv^2}{a}$ 

3-32 $v_{2} = \frac{1}{2}\sqrt{5v_{1}^{2} + 9v_{0}^{2}}$ 

3-33 $s \approx 12.5$ 厘米

3-34 $r_{\mathrm{max}} = \frac{mg}{M\omega^2} +\frac{\mu g}{\omega^2} -\frac{d}{2}$ ，其中 $\omega \leqslant \sqrt{\frac{2(mg + \mu Mg)}{Md}};\quad r_{\mathrm{min}} = \max \left(0,\frac{mg}{M\omega^2} -\frac{\mu g}{\omega^2} -\frac{d}{2}\right)$ 

## 习题4

4-1 $I_{T} = -2mvj + \pi mv\cot \theta k$ 

4-2 $I_{F} = Mv_{2} + (2m + M)v_{1}$ 

4-3 $v = \frac{M + m}{m} (t + t^{\prime})a$ 

4-4 $v_{1} = \frac{m(v_{0} - v^{\prime})}{3(m_{1} + m_{2})}; v_{2} = \frac{m(2m_{1} + 3m_{2})(v_{0} - v^{\prime})}{3m_{2}(m_{1} + m_{2})}$ 

4-5 $M_{\mathrm{min}} = 2\mu R\sqrt{gl\sin\alpha};v = \sqrt{gl\sin\alpha}$ 

4-6 $f = 8.0$ 牛顿， $N = 103.8$ 牛顿

4-7 $v_{A} = \frac{m_{2}I\cos\alpha}{m_{2}(m_{1} + m_{2} + m_{3}) + m_{1}m_{3}\sin^{2}\alpha}$ 沿 $AB$ 方向

4-8 $N = \frac{3x}{l} Mg$ 

4-9 $F = \frac{x}{l} mg + \frac{m}{l} v^2$ 

4-10 $V = 2\pi^{2}R^{3}$ 

4-11 离 $O$ 点距离 $x = \frac{4R^3 - 6\pi r^2}{3\pi(R^2 - 2r^2)}$ 

4-12 四分之一个椭圆，椭圆方程为 $\frac{x^2}{l^2} + \frac{y^2}{4l^2} = 1$ 

4-13 甲虫和圆环中心的运动轨迹均为圆。两圆半径分别为 $\frac{M}{M + m} a$ 和 $\frac{m}{M + m} a$ 

4-14 1) 质量为 $m_{2}$ 的人先到木桩；2） $t = \frac{(m_{1} + m_{2} + M)l}{2(2m_{1} + M)u}$ 

4-15 1) $v = \frac{m(v_0 - u)}{M + m}$ ; 2) $s = \frac{m(v_0 t - L)}{M + m}$ 

4-16 $u = 9.9$ 米/秒

4-17 $\frac{H}{H_0} = \frac{2M^2}{(M + m)^2 + M^2}$ 

4-18 $F = \frac{\pi}{4}\rho D^2 V^2$ 

4-19 $\Delta s = \frac{muv_0\sin\alpha}{g(M + m)}$ 

4-21 1) 1.33 米/秒；2) 0.67 秒

4-22 1) $v_{1} = \frac{m_{2}}{m_{1} + m_{2} + m} u, v_{2} = \frac{m_{1} + m}{m_{1} + m_{2} + m} u; 2) m_{1}m_{2} = m(m_{1} + m)$ 

4-23 第 $i$ 块木块的最小速度为 $v_{i} = \frac{2n - i - 1}{4n} iv$ 

4-24 雨滴经时间 $t$ 下落距离为 $x = \frac{1}{2} g\left[\frac{1}{2} t^2 +\frac{m_0}{\lambda} t - \left(\frac{m_0}{\lambda}\right)^2\ln \left(1 + \frac{\lambda}{m_0} t\right)\right]$ 

4-25 雨滴速度与时间的关系为 $v = \frac{g}{4\lambda} \left[ (a + \lambda t) - \frac{a^4}{(a + \lambda t)^3} \right]$ ，其中 $\lambda$ 为单位时间内雨滴半径的增量，即 $\frac{\mathrm{d}r}{\mathrm{d}t} = \lambda$ 或 $\lambda = \frac{k}{\rho}$ ，其中 $k$ 满足 $\frac{\mathrm{d}m}{\mathrm{d}t} = k \cdot 4\pi a^2$ （由题中告知）， $\rho$ 为雨滴质量密度

## 习题5

5-1 $A = \frac{21}{32} a^4\rho_0g$ 

5-2 $W = 2$ 焦耳

5-3 $A = \frac{1}{2}\mu MgL\alpha$ 

5-4 $P = 45$ 瓦，皮带提供的能量中的一半转化为砂子的动能

5-5 1) $t = \frac{v_0}{g(\sin\alpha + \mu\cos\alpha)}$ ; 2) $A_f = \frac{\mu m v_0^2}{2(\mu + \tan\alpha)}$ 

5-6 $F_{2}$ 在 $F_{1}$ 和重力 $mg$ 决定的竖直平面内，且 $F_{2}$ 与 $F_{1}$ 的夹角 $\theta = \arctan \mu$ 

5-7 1) $v = \frac{Mv_0}{M - m}$ ; 2) $x = \frac{ML}{M - m}$ 

5-9 1: $(\sqrt{2} - 1)$ : $(\sqrt{3} - \sqrt{2})$ : ... 

5-10 Fl 

5-11 $W_{1} = 5.5 \times 10^{-7}$ 焦耳； $W_{2} = 3.3 \times 10^{-7}$ 焦耳

5-12 $h > \frac{g}{2m^2k} (M_1 + m)(M_1 + M_2)(2m + M_1 + M_2)$ 

5-13 $h = \frac{m + 2M}{2(m + M)} H$ 

5-14 $H^{\prime} = \left(\frac{M}{M + m}\right)^{2}H$ 

5-15 1) $H = 0.072$ 米；2） $t = 0.125$ 秒；3） $A = 2.56$ 焦耳

5-16 1) $h = \frac{4}{3} a; 2) 2\cos \alpha + \frac{4\cos \alpha \sin^2 \alpha}{1 + 2\cos^2 \alpha} [\cos \alpha + 2(\sin \alpha - 1)] = 1$ 

5-17 $v = \sqrt{\frac{g}{L}\left[(L - a)^2\sin\theta - a^2 + L^2\right]}$ 

5-18 1) $N = \frac{3M + 2m}{M} mg$ ；2） $A = \frac{m^2gR}{M + m}$ 

5-19 1) $v_{B} = \sqrt{\frac{1}{3} g R}$ ; 2) $H = h - \frac{1}{4} R$ 

5-20 当 $\cos \theta \geqslant \frac{2}{3}$ 时， $v_{1} = \sqrt{2gR(1 - \cos\theta)}$ 滑入；当 $\cos \theta < \frac{2}{3}$ 时， $v_{2} = \cos \frac{\theta}{2}\sqrt{\frac{gR}{\cos\theta}}$ 抛入

5-21 $\theta = 65.3^{\circ}$ 

5-22 1) $\theta = \arccos \frac{2}{3}$ ; 2) $\frac{M}{m} < \frac{2}{3}$ 

5-23 3.2 厘米

5-24 $\theta \approx 47^{\circ}$ 

5-25 $\cos \alpha = \frac{2}{3}\cos \alpha_0$ 

5-26 $v = 2\sin \theta \sqrt{gR\left(1 + \frac{KR}{Mg}\right)};$ $N = 2KR\cos^2\theta +Mg\cos 2\theta -4(Mg + KR)\sin^2\theta$ 

5-27 $d = \frac{mg}{k} -\frac{1}{5} R$ 

5-28 1) $h = a\left(1 + \cos \alpha + \frac{1}{2\cos \alpha}\right)$ ; 2) $45^{\circ}$ 

5-29 $d = (2\sqrt{3} - 3)l$ 

5-30 1) $\frac{m}{M} = \frac{1}{3}$ ; 2) $h = 2(3h_0 - R)$ 

5-31 1) $\sqrt{5gl\sin\alpha}$ ; 2) $\sqrt{gl\sin\alpha}, g\sin\alpha$ ; 3) $T_{C}=3mg\sin\alpha(1+\cos\theta)$ ; 4) $v_{0} \geqslant \sqrt{4gl\sin\alpha}$ 

5-32 $V = \frac{M + m}{m}\sqrt{5gl}$ 

5-33 1) $W_{1} = -mv_{0}\sqrt{2gl(1 - \cos\theta_{0})}$ ; 2) $W_{2} = mv_{0}\sqrt{2gl(1 - \cos\theta_{0})}$ 

5-34 1) $t_1 = \sqrt{\frac{(4M + 3m)l}{\sqrt{3}(M + m)g}};2)v' = \sqrt{\frac{\sqrt{3}(M + m)gl}{M}}$ 

$$
t _ {2} = 2 (2 \sqrt {4 M + 3 m} + \sqrt {M}) \sqrt {\frac {l}{\sqrt {3} (M + m) g}}
$$

5-35 1) $\mu = \frac{Mv_0^2}{2gl(M + m)}$ ; 2) $L = \frac{m}{M + m} l$ 

5-36 $L = \frac{ml(v_0 - v)^2}{M(v_0^2 - v^2) - m(v_0 - v)^2}$ 

5-37 $v_{0} = 2\sqrt{3\mu gl}$ 

5-38 1) $v_{M} = \frac{MV_{0}}{M + 2m}, v_{m} = \frac{V_{0}}{M + 2m} \sqrt{2M(M + m)}$ ; 2) $\frac{mV_{0}^{2}}{a}$ 

5-39 $m_{\mathrm{n}} = 1.16$ 原子质量单位

5-40 $1 < \gamma \leqslant (\sqrt{2} + 1)^{2}$ 

5-41 $m_{2} = \sqrt{m_{1}m_{3}}$ 

5-42 $\frac{30}{29} \cdot \frac{\sqrt{3}}{3} \leqslant \mu \leqslant \frac{14}{13} \cdot \frac{\sqrt{3}}{3}$ 

5-43 $l = l_0\sqrt{\frac{M}{M + nm}}$ 

5-44 1) $x_{1} = 0.50$ 米， $x_{2} = 0, x_{3} = 0.42$ 米， $x_{4} = 0, x_{5} = 0.37$ 米， $x_{6} = 0; \Delta t_{1} = 5\pi \times 10^{-2}$ 秒，

$$
\Delta t _ {2} = 0, \Delta t _ {3} = 6 \pi \times 1 0 ^ {- 2} \text {秒}, \Delta t _ {4} = 0, \Delta t _ {5} = 6. 7 \pi \times 1 0 ^ {- 2} \text {秒}, \Delta t _ {6} = 0; 2) n = 1 7
$$

5-45 1) $v_{0} > \sqrt{3\mu gL}$ ; 2) $v_{0} > \sqrt{6\mu gL}$ ; 3) $B$ 与 $A$ 在 $C$ 上不可能再发生碰撞;

4) $v_{0} > \sqrt{12\mu gL}$ ; 5) $v_{0} > \sqrt{16\mu gL}$ 

5-46 $v_{1} = 150$ 米/秒； $v_{2} = 260$ 米/秒； $\theta_{2} = 30^{\circ}$ 

5-48 1) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/2ed7f19e0c26d0cdf0fb7b72867749b7395050673324bdeedf8a2a3c1d1062d7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/d3ab93db1201dadb471433b3c50de7feb5fd6c87db412b4cbaeb1e7b36f16426.jpg)


5-49 $u = \frac{1}{27}\sqrt{876\sqrt{6}}\sqrt{gR}$ 

5-50 $W = \frac{3GM^2}{5R}$ 

5-51 $\omega_{\mathrm{min}} = \frac{7\pi}{3}\sqrt{\frac{\mu g}{\sqrt{3}R}}$ 

5-52 1) $V_{A} = 0, V_{B} = 1.54\mathrm{m / s}$ ; 2) $t = 0.63\mathrm{s}$ 

5-53 1) $R_{2} = \sqrt{2} R$ ; 2) $R_{3} = 2R$ 

## 习题6

6-1 $\lambda_R:\lambda_r = R:r$ 

6-2 $L = \left(\frac{GM}{4\pi^2} T^2\right)^{\frac{1}{3}}$ 

6-3 1.27 

6-4 1）组成月球的物质密度与地球相同；2） $T_{\min}=1.19\times10^{-3}$ 秒

6-5 $\frac{M}{m} \approx 3 \times 10^{5}$ 

6-6 示数不变。在忽略地球上各点到太阳距离之差时，太阳对物体的引力与物体绕太阳运动的惯性离心力相消

6-7 $T \approx 84$ 分

6-8 $r = 3.0 \times 10^{8}$ 千米

6-9 $M \approx 1.53 \times 10^{11} M_{\text{太阳}}$ 

6-10 $\frac{\Delta T}{T} \approx 1 \times 10^{-4}$ 

6-11 $h = R\cos \alpha$ 

6-12 $r <   5.3\times 10^{8}$ 米

6-13 1) $T_{\text{计算}} = \pi L \sqrt{\frac{2L}{GM}}$ ; 2) $\rho = \frac{3(N - 1) M}{2\pi L^3}$ 

6-14 月球以恒定速率远离地球, $\bar{v}=0.42$ 米/年

6-15 1) $T = \pi L\sqrt{\frac{2L}{GM}}$ ， $v = \sqrt{\frac{Gm}{2L}}$ ；2） $T^{\prime} = \left(\frac{4}{7}\right)^{\frac{3}{2}}T$ 

6-17 $r = 1.65a$ 

6-18 证明略

6-19 $128\rho^{4} - 128\rho^{3}l - 24\rho^{2}l^{2} + 27l^{4} = 0$ 

6-20 1) $k < 8$ ; 2) $k = 3$ 

6-21 1) $u = \sqrt{2ga}$ ; 2) $T = \frac{\pi}{2}\sqrt{\frac{10a}{g}}$ 

6-22 1) 水平无外力, 系统质心 $C$ 不动, 甲虫和环心均绕 $C$ 点作半径为 $\frac{r}{2}$ 的圆周运动 ( $r$ 为环半径), 且角速度大小、方向均相同, $\omega_{\text{甲虫}} = \omega_{\text{环心}} = \frac{2}{3} \omega_0$ , 同时圆环绕环心的转动角速度为 $\omega = -\frac{1}{3} \omega_0$ ; 2) $\varphi = -\frac{2}{3} \pi$ 

6-23 1) $\omega = \frac{1}{4}\omega_0$ ；2) 如果再放开，杆心 $C$ 以速度 $v_{C} = \frac{1}{4}\omega_{0}l$ 作匀速直线运动，同时杆以常角速度 $\omega$ 绕杆心 $C$ 转动

6-24 $\omega^{\prime} = \frac{1}{3} (1 + 2\cos \alpha)\omega$ 

6-25 $\Delta S = 6370\times \frac{\pi}{90} = 222\mathrm{km}$ 

6-26 $T = (3\pi +4)\sqrt{\frac{R^3}{GM}}$ 

6-27 1) $F = \frac{mv_0^2R_0}{r^2}$ ，其中 $r$ 为力场中受力物体到力心的距离；2） $r = \frac{R_0}{1 + \frac{v_r}{v_0}\cos\varphi}$ 

## 习题7

7-1 $\theta = \arcsin \frac{M_2R}{(M_1 + M_2)L}$ 

7-2 $F = \frac{1}{2} mg$ 

7-3 $\tan \beta = 3\tan \alpha$ 

7-4 $\frac{\sqrt{3}}{3} a, \frac{1}{2} \cdot \frac{\sqrt{3}}{3} a, \cdots, \frac{1}{n} \cdot \frac{\sqrt{3}}{3} a$ 

7-5 1) $T = \frac{Qr}{2\sqrt{R^2 + 2Rr}}$ ; 2) $R = P + \frac{1}{2} Q$ ; 3) $N = \frac{Q(R + r)}{2\sqrt{R^2 + 2Rr}}$ 

7-6 $b_{\mathrm{max}} = 2\sqrt{2} r$ 

7-7 当 $\tan \alpha > \mu$ 时, $\frac{Qr}{a(\sin \alpha + \mu \cos \alpha)} \leqslant P \leqslant \frac{Qr}{a(\sin \alpha - \mu \cos \alpha)}$ ;

$$
\tan \alpha \leqslant \mu
$$

$$
P \geqslant \frac {Q r}{a (\sin \alpha + \mu \cos \alpha)}
$$

7-8 $W = \frac{1}{2}\mu_{\mathrm{k}}mgl\left[\ln \frac{2}{1 + k} +\frac{k}{1 - k}\ln \frac{1}{k}\right]$ 

7-9 $T = \frac{1}{5} (6 + 8\sqrt{3})G$ 

7-10 顺时针转 $135^{\circ}$ 

7-11 $\tan \alpha_{1}:\tan \alpha_{2} = P_{1}:P_{2}$ 

7-12 $T_{A} = 11.5$ 牛顿， $T_{B} = 23.0$ 牛顿， $N_{A} = 20$ 牛顿， $N_{B} = 80$ 牛顿

7-13 $\varphi = \arctan \left(2 + \frac{1}{\mu}\right)$ 

7-14 $l\sin^3\frac{\varphi}{2} - r\cos \frac{\varphi}{2} = 0$ 

7-15 1) $\theta_{1} = \frac{\pi}{2} - 2\alpha, \overline{AO} = 2l\sin \alpha; 2)\alpha - 2\varphi \leqslant \theta_{2} \leqslant \alpha + 2\varphi$ 

7-16 上方顶角 $19.8^{\circ}$ , 下方顶角 $70.8^{\circ}$ , 侧方顶角 $189.3^{\circ}$ , 不会形成等腰三角形
7-17 $2\alpha = 76^{\circ}50'$ 

7-18 1) $F \leqslant 383$ 牛顿；2）当 $h \geqslant 0.66L$ 时， $F$ 不管多大，都不会使杆滑动

7-19 $\mu = \frac{2}{\cot\alpha + 3\tan\beta}$ 

7-20 $F_{GE} = 800$ 牛顿(压力), $F_{GC} = 500$ 牛顿(拉力), $F_{CE} = 900$ 牛顿(拉力)

7-21 $\mu \geqslant \frac{Pl + P_1h}{2l(P + P_1)}\cot \varphi$ 

7-22 $l = l_{0}\left(1 - \sqrt{1 - \frac{\rho}{\rho_{0}}}\right)$ 

7-23 1) $k = \frac{(\sqrt{2} + 1)Mg}{2\pi^2R}$ ; 2) 掉落在桌面, $2\pi a$ 

7-24 $\Delta h = 0.1$ 米

7-25 844千克/米³

7-26 $h < 2$ 米时吸盘脱落

7-27 1) $h = R\left(1 + \frac{\rho_1}{3\rho} -\frac{\rho_0}{3\rho}\right)$ 2) $h_1 = \sqrt[3]{\frac{\rho_0}{\rho_1}} R$ 

7-28 $\theta = \arccos \left(\frac{s}{l}\right)^{\frac{1}{3}}$ 

7-29 $T = \frac{\sqrt{10}}{3} mg$ 

7-30 $\alpha_{\mathrm{max}} = \arcsin \sqrt{\frac{\mu r}{a(\mu^2 + 1)}}$ 

7-31 $h = \sqrt{\frac{2\gamma}{\rho g}} = \sqrt{\frac{2\times 0.073}{1000\times 10}} = 0.0038(\mathbf{m})$ 

7-32 $F_{1} = \left\{ \begin{array}{ll}\frac{2c + 1}{4} F & \left(0\leqslant c\leqslant \frac{1}{2}\right)\\ cF & \left(\frac{1}{2}\leqslant c\leqslant 1\right) \end{array} \right.$ 

## 习题8

8-1 1) $\sqrt{\frac{m_2}{m_1}} n$ 次；2) $\sqrt{\frac{m_1 + m_2}{m_1}} n$ 次

8-2 $t = \frac{L}{v} +\pi \sqrt{\frac{m}{2k}}$ 

8-3 简谐运动, $T=2\pi\sqrt{\frac{m}{k+\pi r^{2}\rho g}}$ 

8-4 $T = 2\pi \sqrt{\frac{4m_1 + m_2}{4k}}$ 

8-5 $T = 2\pi \sqrt{\frac{M(m_1 + m_2) + 4m_1m_2}{k(m_1 + m_2)}}$ 

8-6 $t = \sqrt{\frac{d}{g}}\left(\frac{\sqrt{c^2 - d^2}}{d} +\frac{\pi}{2} +\arcsin \frac{d}{c}\right)$ 

8-7 $T = 2\pi \sqrt{\frac{m(k_1a^2 + k_2b^2)}{k_1k_2b^2}}$ 

8-8 $v_{M} = 0.24$ 米/秒

8-9 1) $T_{1} = 2\pi \sqrt{\frac{\sqrt{3}a}{2g}}$ ；2） $T_{2} = 2\pi \sqrt{\frac{\sqrt{3}a}{2g\cos\varphi}}$ 

8-10 1) $t = \frac{\pi}{2}\sqrt{\frac{m}{k}}$ ; 2) $v_{C} = \sqrt{\frac{k}{m}} l$ 

8-11 $T = 2\pi \sqrt{\frac{Ml}{(M + m)g}}$ 

8-12 $t = n\circ 2\pi \sqrt{\frac{m}{k}}$ 

8-13 $v_{0} = \sqrt{8\mu g(l + \frac{\mu mg}{k})}$ 

8-14 $\mu = \frac{kx_0}{2nmg}$ 

8-15 $H = \sqrt[3]{\frac{\rho_0}{\rho_0 - \rho}} h, T = 2\pi \sqrt{\frac{\rho h}{3(\rho_0 - \rho) g}}$ 

8-16 1) $k = 0.19$ 牛顿/米；2） $v = 8.0$ 米/秒

8-17 取槽盒中点为坐标原点, 向右为 x 正向, 则

$$
x ^ {\prime} = - \frac {m F}{2 k (M + m)} + \frac {m F}{2 k (M + m)} \cos \sqrt {\frac {2 k (M + m)}{M m}} t
$$

8-18 简谐运动, $T=2\pi\sqrt{\frac{l}{\mu g}}$ 

8-19 1) $T = 2\pi \sqrt{\frac{l^2 + x^2}{(l + x)g}}$ ; 2) $x = (\sqrt{2} - 1) l$ 

8-20 1) $N = \begin{cases} \operatorname{Int}\left(\frac{x_0 + a}{2a}\right), & \frac{x_0 - a}{2a}\text{不为整数} \\ \frac{x_0 + a}{2a}, & \frac{x_0 + a}{2a}\text{为整数} \end{cases}$ ; 

$$
t = N \cdot \pi \sqrt {\frac {m}{2 k}}; 3) x _ {N} = (- 1) ^ {N} (x _ {0} - 2 N a); 4) W = 4 k N a (x _ {0} - N a)
$$

8-21 $t = 0.261$ 秒

8-22 $T = \sqrt{\frac{\pi m}{8\alpha}}$ 

8-23 1) $L_{0} \approx 2.01$ 厘米；2） $A_{1} \approx 1.08$ 厘米；3） $A_{2} = 2$ 厘米

8-24 1) $t = 2.1\mathrm{s}$ ; 2) $x = 0.1\mathrm{m}$ ; 3) $W = 12\mathrm{J}$ 

8-25 当 $a \geqslant g$ 时, $L = \frac{2mg}{k}$ ; 当 $a \leqslant g$ 时, $L = \frac{mg}{k} \left[1 + \sqrt{\frac{a}{g} \left(2 - \frac{a}{g}\right)}\right]$ 

函数 $L - a$ 图像如下：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/32f8ca39c8b294acac328ae2f77f21c385d7f73ac777553162dff7f6da235e76.jpg)


8-26 $x(t) = \left\{ \begin{array}{ll}\frac{L}{2}\cos \Omega t & 0\leqslant t\leqslant t_{1}\\ \frac{L}{2}\cos \Omega t_{1} - \omega r(t - t_{1}) & t_{1}\leqslant t\leqslant t_{2}\\ -\frac{\omega r}{\Omega}\sin [\Omega (t - t_{2})] & t\geqslant t_{2} \end{array} \right.$ 

其中 $t_{1}=\frac{1}{\Omega}\arcsin\frac{2\omega r}{\Omega L}=1.05(s)$ ; $t_{2}=t_{1}+\frac{L}{2\omega r}\cos\Omega t_{1}=4.45(s)$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/178498335de8853cf6db0af472d31d3cd52cfcd4262ceaa7be84056939bbc19c.jpg)


8-27 1) 在 $Oxy$ 坐标中摆锤 $M$ 的方程为

$$
\left\{ \begin{array}{l} x ^ {\prime} = a (\varphi + \sin \varphi) \\ y ^ {\prime} = a (3 + \cos \varphi) \end{array} \right.
$$

令 $\varphi'' = \varphi - \pi, x'' = x' - a\pi, y'' = y' - 2a$ ，则方程变为旋轮线方程

$$
\left\{ \begin{array}{l} x ^ {\prime \prime} = a (\varphi^ {\prime \prime} - \sin \varphi^ {\prime \prime}) \\ y ^ {\prime \prime} = a (1 - \cos \varphi^ {\prime \prime}) \end{array} \right.
$$

2) $T = 2\pi \sqrt{\frac{4a}{g}}$ 

## 习题9

9-1 1) $\lambda = 8$ 厘米；2) $y = 2.0\cos 2\pi \left(10t - \frac{1}{4}\right)$ ;

3) $y = 2.0\cos 2\pi \left(10t - \frac{x}{8} - \frac{1}{4}\right)$ ; 4) $\varphi = -\frac{3}{2}\pi$ 

9-2 1) + x 方向传播；2) $\lambda = 24$ 厘米，V = 0.48 米/秒

9-3 34.5千米

9-4 1) 74 赫兹；2) 568 赫兹

9-5 41 千赫兹

9-6 6 米/秒

9-7 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-30/28dba204-214a-4af9-a9e1-c3703eda9409/3abd694119b1debcce6bf7c4c380af7fe7df9eacb32385fd8e3b54a5fdfe8c39.jpg)


$$
9 - 8 \quad 1) \omega = 3 \pi \mathrm{s} ^ {- 1}, \nu = \frac {\omega}{2 \pi} = 1. 5 \mathrm{s} ^ {- 1}; v = \frac {2 4}{1 6 n - 1} \mathrm{m/s} (n = 1, 2, 3, \dots); \lambda = \frac {v}{\nu} = \frac {1 6}{1 6 n - 1} \mathrm{m}
$$

2) $|\dot{y}_2 - \dot{y}_1|_{\max} = 1.2\pi \sin \frac{\pi}{16} = 0.735\mathrm{m / s}$ 

9-9 其中一根弦增加 2% 的张力, 每秒可听到 6 个拍

9-10 沿 $x$ 轴正向传播的简谐波运动学方程为

$$
y = 0. 0 2 \cos \left[ 2 \pi \left(t - \frac {x}{5 0}\right) + \frac {\pi}{3} \right]
$$

9-11 以 $S_{1}$ 点为坐标原点， $S_{2}$ 点的坐标 $x = 30\mathrm{m}$ 。在 $0 \leqslant x \leqslant 30\mathrm{m}$ 之间，静止点的坐标 $x$ 满足 $\frac{1}{2}\pi x = \frac{(2n + 1)\pi}{2}$ 即 $x = 2n + 1(\mathrm{m})$ 即 $x = 1,3,5,\dots,29(\mathrm{m})$ 

# 附录 1 全国中学生物理竞赛内容提要

(2011年11月修订,2013年开始实行)

编者按:按照中国物理学会全国中学生物理竞赛委员会第9次全体会议(1990年)的建议,由中国物理学会全国中学生物理竞赛委员会常务委员会根据《全国中学生物理竞赛章程》中关于命题原则的规定,结合我国中学生的实际情况,制定了《全国中学生物理竞赛内容提要》,作为今后物理竞赛预赛、复赛和决赛命题的依据。它包括理论基础、实验、其它方面等部分。1991年2月20日经全国中学生物理竞赛委员会常务委员会扩大会议讨论通过并开始试行。1991年9月11日在南宁经全国中学生物理竞赛委员会第10次全体会议通过,开始实施。

经2000年全国中学生物理竞赛委员会第19次全体会议原则同意，对《全国中学生物理竞赛内容提要》做适当的调整和补充。考虑到适当控制预赛试题难度的精神，《全国中学生物理竞赛内容提要》中新补充的内容用“※”号标出，作为复赛题和决赛题增补的内容，预赛试题仍沿用原规定的《全国中学生物理竞赛内容提要》，不增加修改补充后的内容。

2005年，中国物理学会常务理事会对《全国中学生物理竞赛章程》进行了修订。依据修订后的《全国中学生物理竞赛章程》，决定由全国中学生物理竞赛委员会常务委员会组织编写《全国中学生物理竞赛实验指导书》，作为复赛实验考试题目的命题范围。

2011年对《全国中学生物理竞赛内容提要》进行了修订，经全国中学生物理竞赛委员会第30次全体会议通过，2013年开始实行。修订后的《全国中学生物理竞赛内容提要》中，凡用“※”号标出的内容，仅限复赛和决赛。

## 一、理论基础

## 力学

1. 运动学：

参考系；

坐标系,直角坐标系,※平面极坐标;

质点运动的位移和路程、速度、加速度；

矢量和标量，矢量的合成和分解，※矢量的标积和矢积；

匀速及匀变速直线运动及其图像；

运动的合成，抛体运动，圆周运动，圆周运动中的切向加速度和法向加速度，※任意曲

线运动中的切向加速度和法向加速度,曲率半径;

相对速度,伽利略速度变换;

刚体的平动和绕定轴的转动，角速度和角加速度。

2. 牛顿运动定律,力学中常见的几种力:
牛顿第一、二、三运动定律,惯性参考系;
摩擦力;
弹性力,胡克定律;
万有引力定律,均匀球壳对壳内和壳外质点的引力公式(不要求导出);
※非惯性参考系,※平动加速参考系中的惯性力,※匀速转动参考系中的惯性离心力,
视重。

3. 物体的平衡：
共点力作用下物体的平衡；
力矩,刚体的平衡条件,重心;
物体平衡的种类。

4. 动量：
冲量,动量,质点与质点组的动量定理,动量守恒定律;
※质心,※质心运动定理;
反冲运动及火箭。

5. ※角动量：
※冲量矩，※角动量，※质点和质点组的角动量定理(不引入转动惯量)，※角动量守恒定律。

6. 机械能：
功和功率；
动能和动能定理；
重力势能，引力势能，质点及均匀球壳壳内和壳外的引力势能公式(不要求导出)；
弹簧的弹性势能；
功能原理，机械能守恒定律；
碰撞，恢复系数。

7. 天体运动：
在万有引力作用下物体的运动，开普勒定律，行星和人造天体的圆轨道和椭圆轨道运动。

8. 流体静力学：
静止流体中的压强；
浮力。

简谐振动 $x = A \cos(\omega t + \varphi)$ ，振幅，频率和周期，相位；

振动的图像；

参考圆，简谐振动的速度 $v = -\omega A\sin (\omega t + \varphi)$ 

(线性)恢复力,由动力学方程确定简谐振动的频率;

简谐振动的能量；

同方向同频率简谐振动的合成；

阻尼振动,受迫振动和共振(定性)。

10. 波和声：

横波和纵波；

波长,频率和波速的关系;

波的图像；

※平面简谐波的表示式 $y = A \cos \omega \left( t - \frac{x}{v} \right)$ ;

波的干涉，※驻波，波的衍射（定性）；

声波,声音的响度、音调和音品,声音的共鸣,乐音和噪声;

※多普勒效应。

## 热学

1. 分子动理论：

原子和分子大小的数量级；

分子的热运动和碰撞,布朗运动,气体分子热运动速率分布律(定性);

温度的微观意义；

分子热运动的动能，※气体分子的平均移动动能，玻尔兹曼常量；

分子力, 分子间的势能;

物体的内能。

2. 气体的性质：

※温标，热力学温标，气体实验定律；

理想气体状态方程,普适气体恒量;

理想气体状态方程的微观解释(定性)。

3. 热力学第一定律：

热力学第一定律；

理想气体的内能；

热力学第一定律在理想气体等容、等压、等温和绝热过程中的应用，※定容摩尔热容量和定压摩尔热容量，※等温过程中的功(不要求导出)，※绝热过程方程(不要求导出)；

※热机及其效率，※制冷机和制冷系数。

4. ※热力学第二定律：

※热力学第二定律的开尔文表述和克劳修斯表述；

※可逆过程与不可逆过程，※宏观过程的不可逆性；

※理想气体的自由膨胀，※热力学第二定律的统计意义。

5. 液体的性质：

液体分子运动的特点；

表面张力系数；

※球形液面两边的压强差；

浸润现象和毛细现象(定性)。

6. 固体的性质：

晶体和非晶体，空间点阵；

固体分子运动的特点。

7. 物态变化：

熔化和凝固，熔点，熔化热；

蒸发和凝结，饱和气压，沸腾和沸点，汽化热，临界温度；

固体的升华；

空气的湿度和湿度计，露点。

8. 热传递的方式：

传导，※导热系数；

对流；

辐射，※黑体辐射的概念，※斯特藩定律。

9. 热膨胀：

热膨胀和膨胀系数。

## 电 学

1. 静电场：

电荷守恒定律；

库仑定律,静电力常量和真空介电常数;

电场强度,电场线;

点电荷的场强；

场强叠加原理；

匀强电场，※无限大均匀带电面的场强(不要求导出)；

均匀带电球壳壳内的场强和壳外的场强公式(不要求导出);

电势和电势差,等势面;

点电荷电场的电势公式(不要求导出);

电势叠加原理；

均匀带电球壳壳内和壳外的电势公式(不要求导出);

电场中的导体,静电屏蔽;

电容,平行板电容器的电容公式,※球形电容器的电容公式;

电容器的连接；

电容器充电后的电能；

电介质的极化，介电常量。

2. 稳恒电流：

欧姆定律,电阻率和温度的关系;

电功和电功率；

电阻的串、并联；

电动势,闭合电路的欧姆定律;

一段含源电路的欧姆定律，※基尔霍夫定律；

电流表,电压表,欧姆表;

惠斯通电桥；

补偿电路。

3. 物质的导电性：

金属中的电流，欧姆定律的微观解释；

※液体中的电流，※法拉第电解定律；

※气体中的电流，※被激放电和自激放电(定性)；

真空中的电流,示波器;

半导体的导电特性，p型半导体和n型半导体，※P-N结；

晶体二极管的单向导电性※及其微观解释(定性)，三极管的放大作用(不要求机理)；超导现象。

4. 磁场：

电流的磁场,磁感应强度,磁感线;

匀强磁场；

长直导线、圆线圈、螺线管中的电流的磁场分布(定性);

※无限长直导线中电流的磁场的表示式，※圆线圈中电流的磁场在轴线上表示式，※无限长螺线管中的电流的磁场的表示式(均不要求导出)，※真空磁导率；

安培力, 洛伦兹力, 电子荷质比的测定, 质谱仪, 回旋加速器, 霍尔效应。

5. 电磁感应：

法拉第电磁感应定律；

楞次定律；

※感应电场(涡旋电场)，※电子感应加速器；

自感和互感，自感系数，※通电自感磁能(不要求推导)。

6. 交流电：

交流发电机原理,交流电的最大值和有效值;
纯电阻、纯电感、纯电容电路,感抗和容抗,※电流和电压的相位差;
整流,滤波和稳压;
理想变压器;

三相交流电及其连接法，感应电动机原理。

7. 电磁振荡和电磁波：

电磁振荡，振荡电路及振荡频率，电磁波谱；

电磁场和电磁波，电磁波的波速，赫兹实验；

电磁波的发射和调制，电磁波的接收、调谐、检波。

## 光学

1. 几何光学：
光的直进、反射、折射，全反射；
光的色散，折射率与光速的关系；
平面镜成像，球面镜成像公式及作图法；
※球面折射成像公式，※焦距与折射率、球面半径的关系；
薄透镜成像公式及作图法；

眼睛，放大镜，显微镜，望远镜。

2. 波动光学
光程；
光的干涉现象, 双缝干涉;
光的衍射现象, 单缝衍射(定性), ※分辨本领(不要求导出);
光谱和光谱分析。

## 近代物理

1. 光的本性：
光电效应, 爱因斯坦方程;
光的波粒二象性, 光子的能量与动量。

2. 原子结构：
卢瑟福实验, 原子的核式结构;
玻尔模型, 用玻尔模型解释氢光谱, 玻尔模型的局限性;
原子的受激辐射, 激光的产生(定性)和特性。

3. 原子核：
原子核的量级；
天然放射现象,原子核的衰变,半衰期,放射线的探测;
质子的发现,中子的发现,原子核的组成;
核反应方程;
质能方程,裂变和聚变。

4. 粒子：
“基本粒子”，轻子与夸克(简单知识);
四种基本相互作用；
实物粒子具有波粒二象性，※物质波，德布罗意关系 $p=\frac{h}{\lambda}$ ;
※不确定关系 $\Delta p \Delta x \geqslant \frac{h}{4\pi}$ 。

5. ※狭义相对论：
爱因斯坦假设；
时间和长度的相对论效应；
相对论动量 $p = mv = \frac{m_{0} v}{\sqrt{1 - (v/c)^{2}}}$ ，相对论能量 $E = mc^{2} = \frac{m_{0} c^{2}}{\sqrt{1 - (v/c)^{2}}}$ 相对论动量和能量关系 $E^{2}=p^{2}c^{2}+m_{0}^{2}c^{4}$ 。

6. ※太阳系,银河系,宇宙和黑洞的初步知识。

## 数学基础

1. 中学阶段全部初等数学(包括解析几何)。

2. 矢量的合成和分解,极限、无限大和无限小的初步概念。

3. ※导数及其应用(限于高中教学大纲所涉及的内容)。

## 二、实验

全国中学生物理竞赛常委会组织编写的《全国中学生物理竞赛实验指导书》中的34个实验是全国中学生物理竞赛复赛实验考试内容的范围。这34个实验的名称是：

实验一 实验误差；

实验二 气轨上研究瞬时速度；

实验三 杨氏模量；

实验四 用单摆测重力加速度；

实验五 气轨上研究碰撞过程中动量和能量变化；

实验六 测量声速；

实验七 弦线上的驻波实验；

实验八 冰的熔化热；

实验九 线膨胀率；

实验十 液体比热容；

实验十一 数字万用电表的使用；

实验十二 制流和分压电路；

实验十三 测定直流电源的参数并研究其输出特性；

实验十四 磁电式直流电表的改装；

实验十五 用量程为 200mV 的数字电压表组成多量程的电压表和电流表；

实验十六 测量非线性元件的伏安特性；

实验十七 平衡电桥测电阻；

实验十八 示波器的使用；

实验十九 观测电容特性；

实验二十 检测黑盒子中的电学元件(电阻,电容,电池,二极管);

实验二十一 测量温度传感器的温度特性；

实验二十二 测量热敏电阻的温度特性；

实验二十三 用霍尔效应测量磁场；

实验二十四 测量光敏电阻的光电特性(有、无光照时的伏安特性;光电特性);

实验二十五 研究光电池的光电特性；

实验二十六 测量发光二极管的光电特性(用 $eU_{阈}=hc/\lambda$ 估算发光波长);

实验二十七 研究亥姆霍兹线圈轴线磁场的分布；

实验二十八 测定玻璃的折射率；

实验二十九 测量薄透镜的焦距；

实验三十 望远镜和显微镜；

实验三十一 光的干涉现象；

实验三十二 光的夫琅禾费衍射；

实验三十三 分光计的使用与极限法测折射率；

实验三十四 光谱的观测。

各省(自治区、直辖市)竞赛委员会根据本省的实际情况从《全国中学生物理竞赛实验指导书》的34个实验中确定并公布不少于20个实验作为本省(自治区、直辖市)物理竞赛复赛实验考试的内容范围,复赛实验的试题从公布的实验中选定,具体做法见《关于全国中学生物理竞赛实验考试、命题的若干规定》。

全国中学生物理竞赛决赛实验以本《内容提要》中的“理论基础”和《全国中学生物理竞赛实验指导书》作为命题的基础。

## 三、其它方面

物理竞赛的内容有一部分有较大的开阔性,主要包括以下三方面:

1. 物理知识在各方面的应用；对自然界、生产和日常生活中一些物理现象的解释。

2. 近代物理的一些重大成果和现代的一些重大信息。

3. 一些有重要贡献的物理学家的姓名和他们的主要贡献。

## 附：关于全国中学生物理竞赛实验考试、命题的若干规定 (2005 年)

为了使更多的地区、更多的优秀学生的物理实验水平和素养有较大的提高，为了让更多的优秀学生有机会参加实验培训，为了使复赛实验考试更加公正、公平，增加透明度，特制定以下规定。各省(自治区、直辖市)竞赛委员会必须严格按照本规定组织本省有关复赛实验的活动。

一、全国中学生物理竞赛委员会常务委员会(以下简称常委会)组织编写的《全国中学生物理竞赛实验指导书》(以下简称《实验指导书》)中的34个实验是全国中学生物理竞赛复赛实验考试的内容范围。各省(自治区、直辖市)竞赛委员会要会同本省有关专家和高等学校结合本省实际情况,从这34个实验中确定全部或一部分实验,作为本省(自治区、直辖市)复赛实验考试的范围。确定的实验数不得少于20个,其中必须包括实验一“实验误差”、实验十一“数字万用表的使用”、实验十二“制流和分压电路”、实验十八“示波器的使用”这四个基本实验。有的实验中含有“设计实验”,这部分实验要求属于决赛的实验考试要求,复赛实验考试不涉及这部分实验。本省确定的复赛实验考试内容范围必须向本省准备参加物理竞赛的全体考生公布,公布的时间不得晚于复赛考试前6个月。各省的复赛实验试题必须从本省公布的实验中选定。

二、各省(自治区、直辖市)的竞赛委员会要在省(自治区、直辖市)物理学会的领导下与本省(自治区、直辖市)有关高校协商设立物理竞赛实验培训点和组织本省(自治区、直辖市)的实验培训工作。培训点可设在省(自治区、直辖市)、市两级的高等学校。培训点要根据《实验指导书》的要求对学生进行培训，着眼于提高学生的实验水平和实验素养。

三、各省(自治区、直辖市)要建立本省(自治区、直辖市)物理竞赛复赛实验命题小组。命题小组由2～4位物理实验业务水平较高、教学经验比较丰富、作风正派的高等学校教师组成。

命题小组的成员在当年不得参加复赛前的任何物理竞赛实验的辅导和培训工作，并且他们的身份是保密的。省(自治区、直辖市)竞赛委员会要与命题小组一起研究确定本省(自治区、直辖市)复赛实验考场所在的高校。确定为实验考场的高校，应具有能解决本省(自治区、直辖市)公布的所有实验所需的器材和实验室条件。为了有利于考试的公平性，被指定为实验考场的高校在复赛实验考试前最好不安排与物理竞赛有关的实验培训任务。如果省(自治区、直辖市)竞赛委员会因这种或那种原因难以做到上述要求，而对考场所在的高校，在复赛实验考试前也安排了物理竞赛实验培训任务，则应做出相应的细致规定，防止因考场和培训设在同一所高校而可能带来的某些不良影响，以确保实验考试的公正与公平。请各省(自治区、直辖市)竞赛委员会结合本省(自治区、直辖市)的实际情况自己决定。各省(自治区、直辖市)公布的复赛实验考试内容的范围、确定为复赛实验考场的高校，都要报全国中学生物理竞赛办公室备案。

四、复赛实验命题小组的主要任务：

1. 从本省(自治区、直辖市)公布的“复赛实验考试内容范围”中选定两个实验作为本省(自治区、直辖市)复赛实验考题的内容。各省(自治区、直辖市)都必须公布的四个基本实验不单独作为实验考试题目，这四个基本实验内容的考查将体现在其它有关实验之中。

2. 根据选定作为试题内容的两个实验和《实验指导书》对这两个实验的要求,编制本省(自治区、直辖市)复赛实验考试的试卷,试卷一般应包括以下内容:

（1）实验名称。作为考题的实验名称可以与《实验指导书》中的该实验名称相同，亦可在行文上做些修改，使之符合试题的语气。

(2) 实验要求和实验内容。

(3) 实验所用的器材名称和必要的仪器描述。

复赛实验考试的要求,实验原理、实验内容,所用的器材都不得超出《实验指导书》中关于该实验的规定。

## 3. 制定复赛实验考试评分标准。

复赛实验根据考生的书面答卷进行评分,要求考生写在卷面的内容应在“实验要求”和“考试内容”中向考生交代清楚。

4. 准备实验器材、保证器材的完好性能。

5. 组织阅卷、评分、查分工作。

全国中学生物理竞赛委员会常务委员会

2005年12月22日

## 附录 2 基本物理量和数据


基本物理常量(国际科技数据委员会(CODATA)2010年推荐值)


<table><tr><td>物理量</td><td>符号</td><td>数值</td></tr><tr><td>真空中光速</td><td><eq>c</eq></td><td>299 792 458 m·s-1</td></tr><tr><td>真空磁导率</td><td><eq>\mu_0</eq></td><td><eq>4\pi \times 10^{-7} \text{ N} \cdot \text{A}^{-2}</eq></td></tr><tr><td>真空电容率</td><td><eq>\varepsilon_0</eq></td><td><eq>(4\pi \times 8.987 551 \times 10^9)^{-1} \text{ C}^2 \cdot \text{N}^{-1} \cdot \text{m}^{-2}</eq></td></tr><tr><td>万有引力常量</td><td><eq>G</eq></td><td>6.673 84×10-11m3·kg-1·s-2</td></tr><tr><td>普朗克常量</td><td><eq>h</eq></td><td>6.626 069 57×10-34J·s</td></tr><tr><td>元电荷</td><td><eq>e</eq></td><td>1.602 176 565×10-19C</td></tr><tr><td>玻尔半径</td><td><eq>a_0</eq></td><td>0.529 177 210 92×10-10m</td></tr><tr><td>电子质量</td><td><eq>m_e</eq></td><td>9.109 382 91×10-31kg</td></tr><tr><td>质子质量</td><td><eq>m_p</eq></td><td>1.672 621 777×10-27kg</td></tr><tr><td>中子质量</td><td><eq>m_n</eq></td><td>1.674 927 351×10-27kg</td></tr><tr><td>阿佛伽德罗常量</td><td><eq>N_A</eq></td><td>6.022 141 29×1023mol-1</td></tr><tr><td>摩尔气体常量</td><td><eq>R</eq></td><td>8.314 462 1 J·mol-1·K-1</td></tr><tr><td>玻耳兹曼常量</td><td><eq>k</eq></td><td>1.380 648 8×10-23J·K-1</td></tr><tr><td>斯特藩常量</td><td><eq>\sigma</eq></td><td>5.670 373×10-8W·m-2·K-4</td></tr><tr><td>法拉第常量</td><td><eq>F</eq></td><td>9.648 533 65×104C·mol-1</td></tr></table>

## 几个常用物理量的单位及其标准值

<table><tr><td>名称</td><td>符号</td><td>数值</td></tr><tr><td>电子伏特</td><td>eV</td><td><eq>1.602\ 176\ 565 \times 10^{-19}\ \text{J}</eq></td></tr><tr><td>原子质量单位</td><td>u</td><td><eq>1.660\ 538\ 921 \times 10^{-27}\ \text{kg}</eq></td></tr><tr><td>标准大气压</td><td>atm</td><td><eq>1.013\ 25 \times 10^{5}\ \text{Pa}</eq></td></tr><tr><td>重力加速度</td><td>g</td><td><eq>9.806\ 65\ \text{m} \cdot \text{s}^{-2}</eq></td></tr><tr><td>卡(热量)</td><td>cal</td><td>4.18 J</td></tr><tr><td>巴(气压)</td><td>bar</td><td>100 kPa</td></tr><tr><td>埃(长度)</td><td>Å</td><td><eq>10^{-10}\ \text{m}</eq></td></tr></table>


SI词头


<table><tr><td>系数</td><td><eq>10^9</eq></td><td><eq>10^6</eq></td><td><eq>10^3</eq></td><td><eq>10^{-1}</eq></td><td><eq>10^{-2}</eq></td><td><eq>10^{-3}</eq></td><td><eq>10^{-6}</eq></td><td><eq>10^{-9}</eq></td><td><eq>10^{-12}</eq></td></tr><tr><td>符号</td><td>G(京)</td><td>M(兆)</td><td>k(千)</td><td>d(分)</td><td>c(厘)</td><td>m(毫)</td><td>μ(微)</td><td>n(纳)</td><td>p(皮)</td></tr></table>


太阳系的基本数据(一)


<table><tr><td rowspan="2">星体</td><td rowspan="2">平均半径(m)</td><td colspan="2">质量</td><td rowspan="2">自转周期(s)</td></tr><tr><td>kg</td><td><eq>M_{\text{E}}</eq>(地球质量)</td></tr><tr><td>太阳</td><td><eq>6.96 \times 10^{8}</eq></td><td><eq>1.99 \times 10^{30}</eq></td><td><eq>3.33 \times 10^{5}</eq></td><td><eq>(2.2 \sim 3.2) \times 10^{6}</eq></td></tr><tr><td>水星</td><td><eq>2.44 \times 10^{6}</eq></td><td><eq>3.30 \times 10^{23}</eq></td><td>0.055</td><td><eq>5.10 \times 10^{6}</eq></td></tr><tr><td>金星</td><td><eq>6.05 \times 10^{6}</eq></td><td><eq>4.87 \times 10^{24}</eq></td><td>0.814</td><td><eq>2.1 \times 10^{7}</eq></td></tr><tr><td>地球</td><td><eq>6.37 \times 10^{6}</eq></td><td><eq>5.98 \times 10^{24}</eq></td><td>1</td><td><eq>8.62 \times 10^{4}</eq></td></tr><tr><td>火星</td><td><eq>3.39 \times 10^{6}</eq></td><td><eq>6.42 \times 10^{23}</eq></td><td>0.107</td><td><eq>8.86 \times 10^{4}</eq></td></tr><tr><td>木星</td><td><eq>6.98 \times 10^{7}</eq></td><td><eq>1.90 \times 10^{27}</eq></td><td><eq>3.18 \times 10^{2}</eq></td><td><eq>3.54 \times 10^{4}</eq></td></tr><tr><td>土星</td><td><eq>5.82 \times 10^{7}</eq></td><td><eq>5.68 \times 10^{26}</eq></td><td>95.0</td><td><eq>3.68 \times 10^{4}</eq></td></tr><tr><td>天王星</td><td><eq>2.37 \times 10^{7}</eq></td><td><eq>8.70 \times 10^{25}</eq></td><td>14.5</td><td><eq>3.85 \times 10^{4}</eq></td></tr><tr><td>海王星</td><td><eq>2.24 \times 10^{7}</eq></td><td><eq>1.03 \times 10^{26}</eq></td><td>17.2</td><td><eq>5.69 \times 10^{4}</eq></td></tr><tr><td>冥王星</td><td><eq>2.5 \times 10^{6}</eq></td><td><eq>6.63 \times 10^{23}</eq></td><td>0.111</td><td><eq>5.51 \times 10^{5}</eq></td></tr></table>


太阳系的基本数据(二)


<table><tr><td rowspan="2">星体</td><td colspan="2">轨道平均半径</td><td rowspan="2">轨道运动周期(s)</td><td rowspan="2">轨道偏心率</td></tr><tr><td>m</td><td>A.U.</td></tr><tr><td>水星</td><td><eq>5.79 \times 10^{10}</eq></td><td>0.386</td><td><eq>7.59 \times 10^{6}</eq></td><td>0.206</td></tr><tr><td>金星</td><td><eq>1.08 \times 10^{11}</eq></td><td>0.72</td><td><eq>1.94 \times 10^{7}</eq></td><td>0.0068</td></tr><tr><td>地球</td><td><eq>1.496 \times 10^{11}</eq></td><td>1</td><td><eq>3.156 \times 10^{7}</eq></td><td>0.0167</td></tr><tr><td>火星</td><td><eq>2.28 \times 10^{11}</eq></td><td>1.52</td><td><eq>5.95 \times 10^{7}</eq></td><td>0.0934</td></tr><tr><td>木星</td><td><eq>7.78 \times 10^{11}</eq></td><td>5.19</td><td><eq>3.75 \times 10^{8}</eq></td><td>0.0485</td></tr><tr><td>土星</td><td><eq>1.43 \times 10^{12}</eq></td><td>9.5</td><td><eq>9.34 \times 10^{8}</eq></td><td>0.0556</td></tr><tr><td>天王星</td><td><eq>2.87 \times 10^{12}</eq></td><td>19.13</td><td><eq>2.65 \times 10^{9}</eq></td><td>0.0472</td></tr><tr><td>海王星</td><td><eq>4.50 \times 10^{12}</eq></td><td>30</td><td><eq>5.21 \times 10^{9}</eq></td><td>0.0086</td></tr><tr><td>冥王星</td><td><eq>5.90 \times 10^{12}</eq></td><td>39.3</td><td><eq>7.81 \times 10^{9}</eq></td><td>0.252</td></tr></table>


注：月球轨道半径 $= 60R_{\mathrm{E}}$ ，月球质量 $= 7.34\times 10^{22}\mathrm{kg}$ 


## 主要参考文献



[1] 全国中学生物理竞赛参考资料. 1985~2013.





[2] 国际奥林匹克竞赛试题. 第1~42届.





[3] 程稼夫. 力学[M]. 北京: 科学出版社; 合肥: 中国科学技术大学出版社, 2000.





[4] 费曼, 等. 费曼物理学讲义(第 1~2 卷)[M]. 上海: 上海科学技术出版社, 1981.





[5] 上海物理学会. 物理奥林匹克竞赛辅导讲座 [M]. 上海: 上海科学技术出版社, 1995.





[6] 程稼夫. 中学奥林匹克竞赛物理讲座 [M]. 合肥: 中国科学技术大学出版社, 2000.





[7] 郑永令. 国际物理奥赛的培训与选拔[M]. 上海: 复旦大学出版社, 2006.





[8] 舒幼生. 物理竞赛集训精编 [M]. 上海: 上海辞书出版社, 2001.





[9] 舒幼生. 奥林匹克物理(第1~3册)[M]. 长沙: 湖南教育出版社, 1993, 1994, 1996.





[10] 张永德. 物理学大题典[M]. 北京: 科学出版社; 合肥: 中国科学技术大学出版社, 2005.





[11] 尹鸿钧. 高等物理精编[M]. 合肥: 中国科学技术大学出版社, 1990.

