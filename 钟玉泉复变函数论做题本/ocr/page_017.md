我们有如下的欧拉公式：

$$
\mathrm{e} ^ {\mathrm{i} \theta} = \cos \theta + \mathrm{i} \sin \theta , \tag{1.7}
$$

容易验证

$$
\mathrm{e} ^ {\mathrm{i} \theta_ {1}} \mathrm{e} ^ {\mathrm{i} \theta_ {2}} = \mathrm{e} ^ {\mathrm{i} (\theta_ {1} + \theta_ {2})},
$$

$$
\left. \frac {\mathrm{e} ^ {\mathrm{i} \theta_ {1}}}{\mathrm{e} ^ {\mathrm{i} \theta_ {2}}} = \mathrm{e} ^ {\mathrm{i} (\theta_ {1} - \theta_ {2})}. \right. \tag{1.8}
$$

利用公式(1.7)，就可以把(1.6)改写成

$$
z = r \mathrm{e} ^ {\mathrm{i} \theta}. \tag{1.9}
$$

也就是说，任一非零复数 \(z\) 总可以表示成

$$
z = | z | \mathrm{e} ^ {\mathrm{i} \arg z}, \tag{(1.9)'}
$$

这里的 arg z 不必取主值.

我们分别称(1.6)式及(1.9)(或(1.9)')式为非零复数 \(z\) 的三角形式和指数形式，并称 \(z = x + iy\) 为复数 \(z\) 的代数形式。复数的这三种表示法可以互相转换，以适应讨论不同问题时的需要，且使用起来各有其便。

## 例1.5

$$
1 + \mathrm{i} = \sqrt {2} \left(\cos \frac {\pi}{4} + \mathrm{i} \sin \frac {\pi}{4}\right) = \sqrt {2} \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}};
$$

$$
\mathrm{i} = 1 \cdot \left(\cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2}\right) = \mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}};
$$

$$
\begin{array}{r l} & 1 = 1 \cdot (\cos 0 + i \sin 0) = e ^ {0 \cdot i}; \\ & - 2 = 2 (\cos \pi + i \sin \pi) = 2 e ^ {\pi i}; \end{array}
$$

$$
- 3 \mathrm{i} = 3 \left[ \cos \left(- \frac {\pi}{2}\right) + \mathrm{i} \sin \left(- \frac {\pi}{2}\right) \right] = 3 \mathrm{e} ^ {- \frac {\pi}{2} \mathrm{i}}.
$$

还有 \(\mathrm{e}^{-\frac{\pi}{2}\mathrm{i}} = -\mathrm{i}, \mathrm{e}^{\pi \mathrm{i}} = -1, \mathrm{e}^{2k\pi \mathrm{i}} = 1 (k\) 为整数).

## 例1.6 将复数

$$
1 - \cos \varphi + \mathrm{i} \sin \varphi (0 <  \varphi \leqslant \pi)
$$

化为指数形式.

$$
\begin{array}{l} \text {解} \quad \text {原式} = 2 \sin^ {2} \frac {\varphi}{2} + 2 \mathrm{i} \sin \frac {\varphi}{2} \cos \frac {\varphi}{2} = 2 \sin \frac {\varphi}{2} \left(\sin \frac {\varphi}{2} + \mathrm{i} \cos \frac {\varphi}{2}\right) \\ = 2 \sin \frac {\varphi}{2} \left[ \cos \left(\frac {\pi}{2} - \frac {\varphi}{2}\right) + \mathrm{i} \sin \left(\frac {\pi}{2} - \frac {\varphi}{2}\right) \right] = 2 \sin \frac {\varphi}{2} \mathrm{e} ^ {\left(\frac {\pi}{2} - \frac {\varphi}{2}\right) \mathrm{i}}. \end{array}
$$

当 \(z = x + iy \neq 0\) 时，记 \(\arg z = \theta\)（主值），则

$$
\tan \frac {\theta}{2} = \frac {\sin \theta}{1 + \cos \theta} = \frac {r \sin \theta}{r + r \cos \theta} = \frac {y}{x + \sqrt {x ^ {2} + y ^ {2}}},
$$

所以

$$
\arg z = \theta (\text {主值}) = 2 \arctan \frac {y}{x + \sqrt {x ^ {2} + y ^ {2}}}.
$$

对于 \(z_{1}=r_{1}\mathrm{e}^{\mathrm{i}\theta_{1}}\)，\(z_{2}=r_{2}\mathrm{e}^{\mathrm{i}\theta_{2}}\)，则

$$
z _ {1} = z _ {2} \Leftrightarrow r _ {1} = r _ {2}, \theta_ {1} = \theta_ {2} (\text {或} \theta_ {1} = \theta_ {2} + 2 k \pi , k \text {为整数}).
$$

利用复数的指数形式作乘除法较简单.因由(1.8)可立得