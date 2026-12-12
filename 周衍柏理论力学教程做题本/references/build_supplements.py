"""Rebuild in-place reference supplements from the checked book manifest."""
from pathlib import Path
import json
import re

BOOK = Path(__file__).resolve().parent.parent
OUT = BOOK / 'references'
PROBLEMS = {e['key']: e for e in json.loads((BOOK/'ocr/problem_manifest.json').read_text(encoding='utf-8'))}
FIGURES = json.loads((BOOK/'ocr/figure_manifest.json').read_text(encoding='utf-8'))

QUESTION_REFS = {
    'thought_1_14':['thought_1_13'],
    'hw_1_12':['hw_1_11'], 'hw_1_23':['hw_1_22'],
    'hw_1_30':['hw_1_29'], 'hw_1_42':['hw_1_41'],
    'hw_3_27':['hw_3_26'], 'hw_4_9':['hw_4_8'],
    'hw_5_1':['hw_3_1'], 'hw_5_2':['hw_3_4'],
    'hw_5_6':['hw_4_10'], 'hw_5_7':['supp_5_3'],
    'hw_5_10':['hw_2_4'], 'hw_5_11':['hw_3_20'],
    'hw_5_18':['hw_5_17'], 'hw_5_23':['hw_4_10'],
    'hw_5_29':['hw_4_10'], 'hw_5_31':['hw_5_9'],
    'ex_1_5_2':['ex_1_5_1'], 'ex_1_7_2':['ex_1_7_1'],
    'ex_3_7_1':['ex_1_2_1'],
}

MATERIALS = {}
def material(key, title, pages, equations, body):
    MATERIALS[key] = dict(title=title, source_pdf_pages=pages,
                          equation_numbers=equations, tex=body.strip())

material('parallel_axis', '原书式（3.5.12）', [141], ['3.5.12'], r'''
\[I=I_C+md^2.\qquad(3.5.12)\]
$I$ 是刚体对某轴线的转动惯量，$I_C$ 是对通过质心且与该轴线平行的轴线的转动惯量；$d$ 是两条平行轴线间的垂直距离，$m$ 为刚体质量。
''')

material('plane_motion', '原书式（3.7.1）、（3.7.4）', [155], ['3.7.1','3.7.4'], r'''
\[
\begin{aligned}
\vec v&=\vec v_A+\vec\omega\times\vec r^{\prime}
       =\vec v_A+\vec\omega\times(\vec r-\vec r_0), &&(3.7.1)\\
\vec a&=\vec a_A+\frac{\mathrm d\vec\omega}{\mathrm dt}\times\vec r^{\prime}
       -\omega^2\vec r^{\prime}. &&(3.7.4)
\end{aligned}
\]
$A$ 为基点，$P$ 为所研究的刚体质点；$\vec r$、$\vec r_0$ 分别为 $P$、$A$ 对固定点 $O$ 的位矢，$\vec r^{\prime}=\vec r-\vec r_0$。$\vec v_A$、$\vec a_A$ 为基点的速度、加速度，$\vec\omega$ 垂直于平面运动所在平面。
''')

material('rotating_basis', '原书式（4.1.2）、（4.2.3）', [193,196], ['4.1.2','4.2.3'], r'''
平面参考系以角速度 $\vec\omega=\omega\vec k$ 转动时：
\[
\frac{\mathrm d\vec i}{\mathrm dt}=\omega\vec j,\qquad
\frac{\mathrm d\vec j}{\mathrm dt}=-\omega\vec i.
\qquad(4.1.2)
\]
空间参考系以角速度 $\vec\omega$ 转动时：
\[
\begin{aligned}
\frac{\mathrm d\vec i}{\mathrm dt}&=\vec\omega\times\vec i,\\
\frac{\mathrm d\vec j}{\mathrm dt}&=\vec\omega\times\vec j,\\
\frac{\mathrm d\vec k}{\mathrm dt}&=\vec\omega\times\vec k.
\end{aligned}\qquad(4.2.3)
\]
$\vec i$、$\vec j$、$\vec k$ 固定在转动参考系上；这里的时间导数均相对于静止参考系取值。
''')

material('lagrange', '原书式（5.3.13）、（5.3.14）', [226], ['5.3.13','5.3.14'], r'''
\[
\sum_{\alpha=1}^{s}\left[-\frac{\mathrm d}{\mathrm dt}
 \left(\frac{\partial T}{\partial\dot q_\alpha}\right)
 +\frac{\partial T}{\partial q_\alpha}+Q_\alpha\right]\delta q_\alpha=0.
\qquad(5.3.13)
\]
\[
\frac{\mathrm d}{\mathrm dt}\left(\frac{\partial T}{\partial\dot q_\alpha}\right)
 -\frac{\partial T}{\partial q_\alpha}=Q_\alpha,
\qquad \alpha=1,2,\ldots,s.\qquad(5.3.14)
\]
$T$ 为动能，$q_\alpha$ 为广义坐标，$\dot q_\alpha$ 为广义速度，$Q_\alpha$ 为相应广义力，$\delta q_\alpha$ 为虚位移，$s$ 为自由度数。
''')

material('action_angle', '原书式（5.5.15）、（5.10.10）、（5.10.11）', [247,272,273],
         ['5.5.15','5.10.10','5.10.11'], r'''
\[
\dot q_\alpha=\frac{\partial H}{\partial p_\alpha},\qquad
\dot p_\alpha=-\frac{\partial H}{\partial q_\alpha},
\quad \alpha=1,\ldots,s.\qquad(5.5.15)
\]
原书取相积分 $J_i=\oint p_i\,\mathrm dq_i$，角变数 $w_i=\frac{\partial W}{\partial J_i}$，并把体系总能量写成 $E=E(J_1,\ldots,J_s)$，其中 $W$ 为特征函数。相应方程为
\[
\begin{aligned}
\dot w_i&=\frac{\partial E}{\partial J_i},\quad i=1,\ldots,s, &&(5.10.10)\\
\dot J_i&=-\frac{\partial E}{\partial w_i}=0,\quad i=1,\ldots,s. &&(5.10.11)
\end{aligned}
\]
此处沿用原书未除以 $2\pi$ 的相积分定义。
''')

material('elliptic_hj', '原书式（5.9.29）—（5.9.32）', [269,270],
         ['5.9.29','5.9.30','5.9.31','5.9.32'], r'''
从柱坐标 $(r,\theta,z)$ 变换到椭圆坐标 $(\xi,\eta,\theta)$：
\[
r=\sigma\sqrt{(\xi^2-1)(1-\eta^2)},\qquad z=\sigma\xi\eta.
\qquad(5.9.29)
\]
$\sigma$ 为变换常量，$1\leqslant\xi<\infty$，$-1\leqslant\eta\leqslant1$。势能取
\[
E_{\mathrm p}=\frac{a(\xi)+b(\eta)}{\xi^2-\eta^2}.
\qquad(5.9.30)
\]
相应哈密顿函数为
\[
\begin{aligned}
H={}&\frac{1}{2m\sigma^2(\xi^2-\eta^2)}
 \bigg[(\xi^2-1)p_\xi^2+(1-\eta^2)p_\eta^2\\
 &\hspace{2em}+\left(\frac1{\xi^2-1}+\frac1{1-\eta^2}\right)p_\theta^2\bigg]
 +\frac{a(\xi)+b(\eta)}{\xi^2-\eta^2}.
\end{aligned}\qquad(5.9.31)
\]
主函数为
\[
\begin{aligned}
S={}&-Et+p_\theta\theta\\
&+\int\sqrt{2m\sigma^2E+
 \frac{\alpha_2-2m\sigma^2a(\xi)}{\xi^2-1}
 -\frac{p_\theta^2}{(\xi^2-1)^2}}\,\mathrm d\xi\\
&+\int\sqrt{2m\sigma^2E-
 \frac{\alpha_2+2m\sigma^2b(\eta)}{1-\eta^2}
 -\frac{p_\theta^2}{(1-\eta^2)^2}}\,\mathrm d\eta.
\end{aligned}\qquad(5.9.32)
\]
式中 $m$ 为质点质量，$p_\xi,p_\eta,p_\theta$ 为共轭动量，$E,p_\theta,\alpha_2$ 为积分常量。
''')

material('rocket', '原书 §2.7（2）火箭中的公式', [113,114,115],
         [f'2.7.{n}' for n in range(5,16)], r'''
$m$ 为火箭瞬时质量，$\vec v$ 为火箭速度，$\vec u$ 为喷出物质的绝对速度，$\vec v_r=\vec u-\vec v$ 为相对速度，$v_r$ 表示其量值，$\vec F$ 为外力。原书给出
\[
\begin{aligned}
m\frac{\mathrm d\vec v}{\mathrm dt}&=\vec F+
 \frac{\mathrm dm}{\mathrm dt}(\vec u-\vec v), &&(2.7.5)\\
\frac{\mathrm dm}{\mathrm dt}(\vec u-\vec v)&=
 \frac{\mathrm dm}{\mathrm dt}\vec v_r=\vec F_r, &&(2.7.6)\\
m\frac{\mathrm d\vec v}{\mathrm dt}&=\vec F+
 \frac{\mathrm dm}{\mathrm dt}\vec v_r=\vec F+\vec F_r, &&(2.7.7)\\
\vec u-\vec v&=-\vec i\,v_r, &&(2.7.8)\\
m\frac{\mathrm d\vec v}{\mathrm dt}&=\vec F-
 \frac{\mathrm dm}{\mathrm dt}v_r\vec i. &&(2.7.9)
\end{aligned}
\]
不受外力、反向喷射且 $v_r$ 为常量时，令 $m=m_0f(t)$、$f(0)=1$：
\[
\begin{aligned}
m\frac{\mathrm dv}{\mathrm dt}&=-v_r\frac{\mathrm dm}{\mathrm dt},
 \quad \frac{\mathrm dv}{v_r}=-\frac{\mathrm dm}{m}, &&(2.7.10)\\
v&=v_0-v_r\ln f=v_0+v_r\ln\frac{m_0}{m}, &&(2.7.11)\\
v\big|_{v_0=0}&=v_r\ln\frac{m_s+m^{\prime}}{m_s}
 =2.3v_r\lg\left(1+\frac{m^{\prime}}{m_s}\right), &&(2.7.12)\\
s&=s_0+v_0t-v_r\int_0^t\ln f\,\mathrm dt, &&(2.7.13)\\
s\big|_{f=1-\alpha t}&=s_0+v_0t+
 \frac{v_r}{\alpha}\big[(1-\alpha t)\ln(1-\alpha t)+\alpha t\big], &&(2.7.14)\\
s\big|_{f=\mathrm e^{-\alpha t}}&=s_0+v_0t+\frac12\alpha v_rt^2. &&(2.7.15)
\end{aligned}
\]
$\vec i$ 沿轨道切线方向；$m_0$ 为初始总质量，$m_s$ 为空火箭质量，$m^{\prime}$ 为燃料质量，$\alpha$ 为质量变化规律中的常量。考虑恒定重力时，原书在速度、位移中分别加入 $-gt$、$-\frac12gt^2$ 项。
''')

material('kepler', '原书行星运动关系及待验证的位力定理', [58,61,62,63,65,66,67,116,117],
         ['1.9.4','1.9.13','1.9.18','1.9.19','1.9.20','1.9.21','1.9.22','1.9.25','1.9.27','1.9.29','2.8.6'], r'''
太阳固定，质量为 $m_s$，行星质量为 $m$；令 $k^2=Gm_s$，$a,b,e,p$ 分别为椭圆半长轴、半短轴、偏心率和半正焦弦，$\tau$ 为周期。原书同节关系为
\[
\begin{aligned}
r^2\dot\theta&=h, &&(1.9.4)\\
F&=-\frac{Gm_sm}{r^2}=-\frac{k^2m}{r^2}, &&(1.9.13)\\
r&=\frac p{1+e\cos\theta}, &&(1.9.18)\\
p&=\frac{h^2}{k^2}=a(1-e^2), &&(1.9.19),(1.9.20)\\
E_{\mathrm p}(r)&=-\frac{k^2m}{r}, &&(1.9.21)\\
\frac12m(\dot r^2+r^2\dot\theta^2)-\frac{k^2m}{r}&=E, &&(1.9.22)\\
2\dot A&=r^2\dot\theta, &&(1.9.25)\\
\tau&=\frac{2\pi a^{3/2}}k, &&(1.9.27)\\
E&=-\frac{k^2m}{2a}. &&(1.9.29)
\end{aligned}
\]
其中 $A$ 为径矢扫过的面积；另有 $b=a\sqrt{1-e^2}$、$\tau=\frac{2\pi ab}{h}$。平均值按一个轨道周期取，即 $\overline f=\frac1\tau\int_0^\tau f(t)\,\mathrm dt$。待验证的位力定理为
\[\overline{E_k}=-\frac12\sum_{i=1}^n\overline{\vec F_i\cdot\vec r_i}.
\qquad(2.8.6)\]
本题中只有一个行星质点，$\vec r$ 是对太阳的位矢，$\vec F$ 是太阳对行星的引力。
''')

material('symmetric_top', '原书 §3.9：对称陀螺的条件及三个第一积分', [171,172,283],
         ['3.9.19','3.9.21','3.9.22'], r'''
刚体质量为 $m$，固定点为 $O$，重心为 $G$，$OG=l$；$I_1=I_2$，$I_3$ 为对称轴上的主转动惯量。欧拉角为 $\theta,\varphi,\psi$，其中 $\theta$ 是对称轴与竖直向上方向的夹角。原书动能、势能写成
\[
T=\frac{I_1}{2}(\dot\theta^2+\dot\varphi^2\sin^2\theta)
 +\frac{I_3}{2}(\dot\psi+\dot\varphi\cos\theta)^2,
\qquad V=mgl\cos\theta.
\]
所指的三个第一积分为
\[
\begin{aligned}
\omega_z=\dot\varphi\cos\theta+\dot\psi&=s, &&(3.9.19)\\
I_1(\dot\theta^2+\dot\varphi^2\sin^2\theta)+I_3s^2
 &=2(E-mgl\cos\theta), &&(3.9.21)\\
I_1\dot\varphi\sin^2\theta+I_3s\cos\theta&=\alpha. &&(3.9.22)
\end{aligned}
\]
$s$、$E$、$\alpha$ 为常量；这里 $s$ 表示对称轴上的角速度分量。
''')

material('parabolic_coordinates', '原书式（5.9.21）：抛物线坐标定义', [268], ['5.9.21'], r'''
原书由柱坐标 $(r,\theta,z)$ 变换到抛物线坐标 $(\xi,\eta,\theta)$，采用
\[z=\frac{\xi-\eta}{2},\qquad r=\sqrt{\xi\eta}.
\qquad(5.9.21)\]
其中 $0\leqslant\xi,\eta<\infty$，$\theta$ 为方位角，$R=\sqrt{r^2+z^2}$。
''')

FORMULA_REFS = {
    'thought_2_10':['rocket'], 'hw_2_19':['kepler'],
    'thought_3_6':['parallel_axis'], 'thought_3_7':['plane_motion'],
    'thought_4_2':['rotating_basis'],
    'thought_5_4':['lagrange'], 'thought_5_5':['lagrange'],
    'thought_5_16':['action_angle'], 'hw_5_40':['elliptic_hj'],
    'supp_5_1':['symmetric_top'], 'hw_5_22':['symmetric_top'],
    'hw_5_41':['parabolic_coordinates'],
}

def latex_statement(s):
    s = re.sub(r'\$\$(.*?)\$\$', lambda m:'\\[\n'+m[1].strip()+'\n\\]',s,flags=re.S)
    s = re.sub(r'\\text\s*\{([^{}]*[\u4e00-\u9fff][^{}]*)\}',r'\\mbox{\1}',s)
    return re.sub(r'(?<!\\)%',r'\\%',s)

def label(e):
    if e['kind']=='body': return f'原书 §{e["section"]} 例 {e["number"]}'
    kind={'hw':'习题','thought':'思考题','supp':'补充例题'}[e['kind']]
    return f'原书{kind} {e["chapter"]}.{e["number"]}'

def box(title, body):
    return r'''\par\medskip
\begingroup\small\setlength{\parindent}{0pt}
\begin{tcolorbox}[enhanced,breakable,colback=gray!3,colframe=gray!45,
boxrule=.35pt,arc=1pt,left=6pt,right=6pt,top=5pt,bottom=5pt,
fonttitle=\bfseries\small,coltitle=black,colbacktitle=gray!10,
title={'''+title+'}]\n'+body+r'''
\end{tcolorbox}
\endgroup
'''

def main():
    targets=sorted(set(QUESTION_REFS)|set(FORMULA_REFS))
    records={}
    for key in targets:
        parts=[]; shown=set(FIGURES.get(key,[]))
        for ref in QUESTION_REFS.get(key,[]):
            e=PROBLEMS[ref]
            body=latex_statement(e['statement'])
            for fig in FIGURES.get(ref,[]):
                if fig not in shown:
                    body+='\n\\begin{center}\\scalebox{0.78}{\\input{'+fig+'}}\\end{center}\n'
                    shown.add(fig)
            parts.append(box('引用题干：'+label(e),body))
        for ref in FORMULA_REFS.get(key,[]):
            m=MATERIALS[ref]
            parts.append(box('引用公式与条件：'+m['title'],m['tex']))
        path=OUT/f'ref_{key}.tex'
        path.write_text('\n'.join(parts),encoding='utf-8')
        records[key]=dict(question_refs=QUESTION_REFS.get(key,[]),
                          material_refs=FORMULA_REFS.get(key,[]),
                          quoted_problem_source_pages={r:PROBLEMS[r]['source_pages'] for r in QUESTION_REFS.get(key,[])},
                          latex_file=path.relative_to(BOOK).as_posix())
    for path in (BOOK/'chapters').glob('chapter*.tex'):
        text=path.read_text(encoding='utf-8')
        text=re.sub(r'\n+% BEGIN REFERENCE SUPPLEMENT\n.*?% END REFERENCE SUPPLEMENT\n','\n',text,flags=re.S)
        def add(m):
            content=m[0]
            id_match=re.search(r'^% (\w+);',content,re.M)
            if not id_match or id_match[1] not in records: return content
            file=records[id_match[1]]['latex_file']
            addition='\n% BEGIN REFERENCE SUPPLEMENT\n\\input{'+file+'}\n% END REFERENCE SUPPLEMENT\n'
            return content.replace(r'\end{problem}',addition+r'\end{problem}')
        text=re.sub(r'\\begin\{problem\}.*?\\end\{problem\}',add,text,flags=re.S)
        path.write_text(text,encoding='utf-8')
    output=dict(question_reference_targets=len(QUESTION_REFS),
                formula_reference_targets=len(FORMULA_REFS),
                affected_problems=len(records),materials=MATERIALS,problems=records,
                source_pdf_sha256=json.loads((BOOK/'ocr/run_record.json').read_text(encoding='utf-8'))['source_sha256'])
    (OUT/'reference_supplements.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:output[k]for k in ['question_reference_targets','formula_reference_targets','affected_problems']},ensure_ascii=True))

if __name__=='__main__':main()
