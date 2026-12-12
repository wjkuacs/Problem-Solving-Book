# 高显《经典力学》题图复查记录

逐幅对照原书检查全部 60 个 TikZ 题图文件；本轮修订 47 幅，保留 13 幅。当前修订版本：`v06`。

本轮重点修复了圆周/曲线与质点位置、接触与相切、角度基准、平衡位置、三维投影、正交标架及标签重叠。图片均为题意示意图，不按统一数值比例绘制。

已执行题图集编译、静态安全检查、视觉排版检查，以及整书双遍 XeLaTeX 编译。具体逐图状态如下。

| 序号 | 图源文件 | 原书图号 | PDF 页码 | 结论 | 修订或保留说明 |
| ---: | --- | --- | ---: | --- | --- |
| 1 | [figures/chapter1/fig_1_10.tex](../figures/chapter1/fig_1_10.tex) | 1.10 | 30 | 修订 | 区分旋转曲面的前后遮挡边界。 |
| 2 | [figures/chapter1/fig_1_7.tex](../figures/chapter1/fig_1_7.tex) | 1.7 | 27 | 修订 | 小球坐标直接取自同一条曲线；恢复题干曲线标签，避免凭近似坐标放置小球。 |
| 3 | [figures/chapter1/fig_1_9.tex](../figures/chapter1/fig_1_9.tex) | 1.9 | 30 | 修订 | 径矢端点放在隧道曲线上，极角与该径矢一致。 |
| 4 | [figures/chapter2/fig_2_10.tex](../figures/chapter2/fig_2_10.tex) | 2.10 | 40 | 修订 | 由统一三维投影构造圆环、径矢及两角，补齐方位角phi。 |
| 5 | [figures/chapter2/fig_2_11.tex](../figures/chapter2/fig_2_11.tex) | 2.11 | 42 | 修订 | 恢复固定地面坐标与轮面内自转角；半径终点为接地点，删除错误的悬空半径。 |
| 6 | [figures/chapter2/fig_2_12.tex](../figures/chapter2/fig_2_12.tex) | 2.12 | 44 | 修订 | 恢复同心转弯圆及前后轮的切向方向，theta/phi按原图定义，去掉误画的垂直车架。 |
| 7 | [figures/chapter2/fig_2_14.tex](../figures/chapter2/fig_2_14.tex) | 2.14 | 46 | 修订 | 桌面遮挡处用虚线表示穿孔垂绳，防止绳子被误读成桌面上的线段。 |
| 8 | [figures/chapter2/fig_2_15.tex](../figures/chapter2/fig_2_15.tex) | 2.15 | 47 | 修订 | 绳与斜面接触关系一致，补绳长l，并修正楔角的起点与开口方向。 |
| 9 | [figures/chapter2/fig_2_16.tex](../figures/chapter2/fig_2_16.tex) | 2.16 | 47 | 修订 | 采用同一条Bezier曲线放置轨道与小球，恢复任意曲线示意而非擅改成抛物线。 |
| 10 | [figures/chapter2/fig_2_17.tex](../figures/chapter2/fig_2_17.tex) | 2.17 | 47 | 修订 | 三条弹簧采用一致的线圈符号，端点严格连接质点。 |
| 11 | [figures/chapter2/fig_2_18.tex](../figures/chapter2/fig_2_18.tex) | 2.18 | 47 | 修订 | 冰刀方向与速度严格平行，恢复原图方位角phi并区分刀身与速度箭头。 |
| 12 | [figures/chapter2/fig_2_19.tex](../figures/chapter2/fig_2_19.tex) | 2.19 | 48 | 修订 | 恢复阿克曼同心圆与共同瞬心；前轮分别垂直OA、OB，后轮垂直后轴延长线。 |
| 13 | [figures/chapter2/fig_2_2.tex](../figures/chapter2/fig_2_2.tex) | 2.2 | 33 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 14 | [figures/chapter2/fig_2_3.tex](../figures/chapter2/fig_2_3.tex) | 2.3 | 33 | 修订 | 补齐各摆长及坐标轴，球面摆用统一三维投影使方位角和摆球同属正确水平圆。 |
| 15 | [figures/chapter2/fig_2_4.tex](../figures/chapter2/fig_2_4.tex) | 2.4 | 34 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 16 | [figures/chapter2/fig_2_5.tex](../figures/chapter2/fig_2_5.tex) | 2.5 | 34 | 修订 | 拆分两段摆杆路径并独立定位长度、质量和角度标签，消除标签重叠。 |
| 17 | [figures/chapter2/fig_2_9.tex](../figures/chapter2/fig_2_9.tex) | 2.9 | 40 | 修订 | 转动箭头明确为绕支点的角运动，r标记从支点到粒子的径向距离。 |
| 18 | [figures/chapter3/fig_3_3.tex](../figures/chapter3/fig_3_3.tex) | 3.3 | 61 | 修订 | 用环面参数方程生成统一正交投影与遮挡表面；大半径、截面半径及两个角均由同一三维坐标生成，纠正拼接椭圆造成的错误几何。 |
| 19 | [figures/chapter4/fig_double_pendulum.tex](../figures/chapter4/fig_double_pendulum.tex) | 2.5 | 34 | 修订 | 双摆质量、长度、角度标注分离。 |
| 20 | [figures/chapter4/fig_pendulum.tex](../figures/chapter4/fig_pendulum.tex) | 2.3 | 33 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 21 | [figures/chapter4/fig_ring_spring.tex](../figures/chapter4/fig_ring_spring.tex) | 4.5 | 82 | 修订 | 用极坐标确保两质量和半径终点严格落在圆周上。 |
| 22 | [figures/chapter4/fig_rod_wall.tex](../figures/chapter4/fig_rod_wall.tex) | 4.4 | 82 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 23 | [figures/chapter4/fig_rotating_ring.tex](../figures/chapter4/fig_rotating_ring.tex) | 4.6 | 83 | 修订 | 半径和粒子严格落在环周，补出实际贯穿圆环的转动轴及支架。 |
| 24 | [figures/chapter4/fig_rotating_track.tex](../figures/chapter4/fig_rotating_track.tex) | 2.16 | 47 | 修订 | 轨道与小球使用同一曲线定义，保留任意轨道形状。 |
| 25 | [figures/chapter4/fig_sliding_pendulum.tex](../figures/chapter4/fig_sliding_pendulum.tex) | 2.3 | 33 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 26 | [figures/chapter4/fig_table_string.tex](../figures/chapter4/fig_table_string.tex) | 2.14 | 46 | 修订 | 穿过桌面孔的隐藏绳段改为虚线，桌下实绳与桌上绳段正确相接。 |
| 27 | [figures/chapter4/fig_wedge.tex](../figures/chapter4/fig_wedge.tex) | 2.15 | 47 | 修订 | 纠正顶点绳段与斜面接触，补充总绳长及楔角标注。 |
| 28 | [figures/chapter5/fig_hoop.tex](../figures/chapter5/fig_hoop.tex) | 2.10 | 40 | 修订 | 圆环、球位置、半径及转动轴采用统一三维投影，补方位角。 |
| 29 | [figures/chapter5/fig_paraboloid.tex](../figures/chapter5/fig_paraboloid.tex) | 5.4 | 100 | 修订 | 补回原图最关键的沿等高线切向对称变换，与径向梯度区分；保留原函数极值示意。 |
| 30 | [figures/chapter5/fig_rotating_rod.tex](../figures/chapter5/fig_rotating_rod.tex) | 2.9 | 40 | 修订 | 与旋转杆原题统一角度、径向距离及转动箭头。 |
| 31 | [figures/chapter5/fig_sphere_pair.tex](../figures/chapter5/fig_sphere_pair.tex) | 5.8 | 113 | 修订 | 将球面上的两个粒子表现为空间投影点而非二维轮廓圆周点，恢复球心径矢与张角。 |
| 32 | [figures/chapter6/fig_falling_ball.tex](../figures/chapter6/fig_falling_ball.tex) | 6.3 | 127 | 修订 | 补回顶部初始位置与沿球面运动方向；径向反力与半径保持共线。 |
| 33 | [figures/chapter6/fig_pendulum.tex](../figures/chapter6/fig_pendulum.tex) | 2.3 | 33 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 34 | [figures/chapter6/fig_rolling_disk.tex](../figures/chapter6/fig_rolling_disk.tex) | 6.2 | 120 | 修订 | 保留水平x与竖直y坐标；滚盘和斜面严格相切，phi按盘心竖直线定义。 |
| 35 | [figures/chapter6/fig_wheel.tex](../figures/chapter6/fig_wheel.tex) | 2.11 | 42 | 修订 | 统一轮面、接地点、半径及两角的三维几何，去掉错误的悬空半径。 |
| 36 | [figures/chapter7/fig_ex_7_1.tex](../figures/chapter7/fig_ex_7_1.tex) | 7.1 | 131 | 修订 | 菱形顶点与外力标签分离，恢复中心O，避免F标签覆盖顶点。 |
| 37 | [figures/chapter7/fig_ex_7_2.tex](../figures/chapter7/fig_ex_7_2.tex) | 7.2 | 134 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 38 | [figures/chapter7/fig_hw_7_1.tex](../figures/chapter7/fig_hw_7_1.tex) | 7.3 | 135 | 修订 | 筷子按碗内接触点与碗口定义同一直线，a标示碗内段、l为全长。 |
| 39 | [figures/chapter7/fig_hw_7_2.tex](../figures/chapter7/fig_hw_7_2.tex) | 2.5 | 34 | 修订 | 双摆题图恢复清楚的独立角度、长度与坐标。 |
| 40 | [figures/chapter9/fig_ex_9_5.tex](../figures/chapter9/fig_ex_9_5.tex) | 9.4 | 162 | 修订 | 粒子严格在圆周；转动箭头和omega分离，theta从竖直向下测量。 |
| 41 | [figures/chapter9/fig_hw_9_4.tex](../figures/chapter9/fig_hw_9_4.tex) | 9.10 | 169 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 42 | [figures/chapter9/fig_hw_9_5.tex](../figures/chapter9/fig_hw_9_5.tex) | 9.11 | 169 | 修订 | 修复带电双摆的l2与质量/电荷标签重叠；重力、电场箭头与摆杆分离。 |
| 43 | [figures/chapter9/fig_hw_9_7.tex](../figures/chapter9/fig_hw_9_7.tex) | 9.12 | 169 | 修订 | 弹簧只标劲度系数k，避免将自由长度l误读为当前弹簧长度。 |
| 44 | [figures/chapter9/fig_hw_9_8.tex](../figures/chapter9/fig_hw_9_8.tex) | 9.13 | 170 | 修订 | 两根摆线按同一长度l计算；去掉把水平投影误标成粒子实际间距r的尺寸线。 |
| 45 | [figures/chapter9/fig_hw_9_9.tex](../figures/chapter9/fig_hw_9_9.tex) | 9.14 | 170 | 修订 | 弹簧只标劲度系数k，避免将自由长度l误读为当前弹簧长度。 |
| 46 | [figures/chapter10/fig_ex_10_1.tex](../figures/chapter10/fig_ex_10_1.tex) | 10.1 | 176 | 修订 | 补回theta1、theta2和竖直基准，两杆长度严格相等，弹簧直接连接摆球。 |
| 47 | [figures/chapter10/fig_ex_10_4.tex](../figures/chapter10/fig_ex_10_4.tex) | 10.4 | 182 | 修订 | 恢复三个平衡位置及位移x1,x2,x3，l只标平衡间距，不与当前弹簧长度混淆。 |
| 48 | [figures/chapter10/fig_hw_10_11.tex](../figures/chapter10/fig_hw_10_11.tex) | 10.11 | 194 | 修订 | 摆线、脱离点、切线及绳长由解析式共同确定；补回切线角phi、竖直基准与重力方向。 |
| 49 | [figures/chapter10/fig_hw_10_7.tex](../figures/chapter10/fig_hw_10_7.tex) | 10.8 | 193 | 修订 | 铰点A与小球严格落在环周，以铰支符号区分真实固定点。 |
| 50 | [figures/chapter10/fig_hw_10_8.tex](../figures/chapter10/fig_hw_10_8.tex) | 10.9 | 194 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 51 | [figures/chapter10/fig_hw_10_9.tex](../figures/chapter10/fig_hw_10_9.tex) | 10.10 | 194 | 修订 | 补回三质量横向小振动图的平衡位置基准线。 |
| 52 | [figures/chapter11/fig_roll.tex](../figures/chapter11/fig_roll.tex) | 11.10 | 215 | 修订 | 按题干基矢公式构造真实正交三标架；轮面切向于地面轨迹圆、接地点在圆上、e3沿法线、CA=R e1。 |
| 53 | [figures/chapter12/fig_cube.tex](../figures/chapter12/fig_cube.tex) | 12.7 | 226 | 修订 | 明确三条被遮挡棱，恢复O在后下顶点、A在相对前上顶点的几何，删除非题干辅助体对角线。 |
| 54 | [figures/chapter12/fig_disk.tex](../figures/chapter12/fig_disk.tex) | 12.6 | 224 | 修订 | 圆盘半径终点按投影圆参数严格放到轮廓上。 |
| 55 | [figures/chapter12/fig_door.tex](../figures/chapter12/fig_door.tex) | 12.14 | 237 | 修订 | 恢复门宽l、固定xyz坐标，门板底边e1与门面法向e2由同一三维旋转生成。 |
| 56 | [figures/chapter12/fig_rod.tex](../figures/chapter12/fig_rod.tex) | 12.5 | 224 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 57 | [figures/chapter14/fig_14_3.tex](../figures/chapter14/fig_14_3.tex) | 14.3 | 267 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 58 | [figures/chapter16/fig_16_8.tex](../figures/chapter16/fig_16_8.tex) | 16.8 | 336 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 59 | [figures/chapter17/fig_17_14.tex](../figures/chapter17/fig_17_14.tex) | 17.14 | 357 | 保留 | 已核对原图构型、题干条件及关键标注，保留当前清晰示意。 |
| 60 | [figures/chapter17/fig_17_6.tex](../figures/chapter17/fig_17_6.tex) | 17.6 | 345 | 修订 | 调节无量纲绘图比例并用延续箭头表达发散，使曲线在可视范围接近渐近线，避免突兀截断。 |

本轮没有提交或推送 Git。完整文件指纹及逐图结果见 `figure_review.json`。
