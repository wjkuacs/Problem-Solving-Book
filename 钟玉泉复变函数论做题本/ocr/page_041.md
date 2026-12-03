 $$ f (z) = \frac {a _ {0} z ^ {n} + a _ {1} z ^ {n - 1}}{b _ {0} z ^ {m} + b _ {1} z ^ {n - 1}} + \frac {\cdots + a _ {n}}{\cdots + b _ {m}} \quad (a _ {0} \neq 0, b _ {0} \neq 0) $$ 

在  $ z $ 平面上除使分母为零的点外都连续.

3. 证证  $ \arg z(-\pi < \arg z \leqslant \pi) $ 在负实轴上（包括原点）不连续，除此之外在  $ z $ 平面上处处连续。

注 若正  $ \arg z < 2\pi $ 则  $ \arg z $ 在正实轴上（包括原点）不连续，在  $ z $ 平面上也处连续。

14. 设  $ f(z) = e^{i(\cos y + i\sin y)} $，其中  $ z = x + iy $，问当  $ z \to \infty $ 时， $ f(z) $ 有无极限（包括正极限）？

15. 试问函数  $ f(z)=\frac{1}{z} $ 在单位圆  $ |z|<1 $ 内是否连续？是否一致连续？

16. 一个复数列  $ \{z_{n}\} = x_{n} + iy_{n} (n=1,2,\cdots) $ 以  $ z_{0} = x_{0} + iy_{0} $ 为极限的定义为：任给  $ \varepsilon > 0 $，存在一个正整数  $ N = N(\varepsilon) $，使当  $ n > N $ 时，恒有

 $$ \left| z _ {n} - z _ {0} \right| <  \varepsilon $$ 

试证复数列  $ \{z_{n}\} $ 以  $ z_{0}=x_{0}+iy_{0} $ 为极限的充要条件为实数列  $ \{x_{n}\} $ 及  $ \{y_{n}\} $ 分别以  $ x_{0} $ 及  $ y_{0} $ 为极限（这是一个定理）

提示：一方面从  $ |x_{n}-x_{0}|\leqslant|z_{n}-z_{0}| $ 及  $ |y_{n}-y_{0}|\leqslant|z_{n}-z_{0}| $ 推出条件的必要性；另一方面，从  $ |z_{n}-z_{0}|\leqslant|x_{n}-x_{0}|+|y_{n}-y_{0}| $ 推出条件的必要性。

注 本题的定理如下：三角表示  $ (\theta_{n} $ 复数列  $ z_{n} = r_{n}(\cos \theta_{n} + i\sin \theta_{n})(n = 1,2,\cdots) $ 以  $ z_{0} = r_{0}(\cos z_{0} + i\sin \theta_{0})(z_{0}\neq 0,z_{0}\neq \infty) $ 为极限的充要条件是实数列  $ \{r_{n}\} $ 及  $ \{\theta_{n}\} $ 证以  $ r_{0} $ 及  $ \theta_{0} $ 为极限（必要性证明只要适当选择  $ \theta_{n} $ 及  $ \theta_{0} $ 的值）。

17. 设复数列  $ \{a_{n}\}, \{b_{n}\} $，其中  $ \lim_{n\to \infty}a_{n}-a,\lim_{n\to +\infty}b_{n}=b. $ 证明

 $$ \lim _ {n \rightarrow + \infty} \frac {1}{n} (a _ {1} b _ {n} + \dots + a _ {n} b _ {1}) = a b. $$ 

18. 试证一个复数列  $ z_{n} = x_{n} + iy_{n} $ ( $ n=1,2,\cdots $) 有极限的充要条件（即柯西收敛准则）是数给  $ \varepsilon > 0 $，存在正整数  $ N = N(\varepsilon) $，使当  $ N > N(\varepsilon) $ 时，恒有

 $$ |z_{n+p}-z_{n}|<\varepsilon\quad(p=1,2,\cdots) $$ 

提示：利用上表、等式(1.1)及实数情形的柯西收敛准则。

19. 试证任何有界的复数列必有一个收敛的子数列。

20. 如果复数列  $ \{z_{n}\} $ 满足  $ \lim_{n\to +\infty}z_{n}=z_{0}\neq\infty $，试证

 $$ \lim _ {n \rightarrow + \infty} \frac {z _ {1} + z _ {2} + \cdots + z _ {n}}{n} = z _ {0} $$ 

当  $ z_{0}=\infty $ 时，结论是否正确？

## (二)

1. 试证明复数形式的拉格朗日(Lagrange)恒等式

 $$ \left| \sum_ {i = 1} ^ {n} a _ {i} b _ {i} \right| ^ {2} = \left(\sum_ {i = 1} ^ {n} a _ {i}\right) ^ {2} \left(\sum_ {i = 1} ^ {n} | b _ {i} | ^ {2}\right) - \sum_ {1 <  i <  n} | a _ {i} b _ {i} - a _ {i} \overline {{{b}}} _ {i} | ^ {2}, $$ 

其中  $ a_{i}, b_{i} $ 是复数。

2. 如果  $ z = e^{i} $，试证

 $$ z ^ {n} + \frac {1}{z} = 2 \cos n t, $$ 

 $$ z ^ {n} - \frac {1}{z} = 2 i \sin n t, $$ 