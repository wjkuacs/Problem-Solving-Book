"""Hand-authored, semantic TikZ figures. No image tracing or raster outlines.

Geometry, labels and circuits below are reconstructed from the original diagrams
and the statements. Coordinates describe physical objects, not scanned pixels.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
D={}

D['1_03_1']=r'''
\draw (0,0)--(6,0);\draw[very thick] (0,0)--(5,2.8);
\draw[->] (.8,0) arc (0:29:.8) node[midway,right] {$\alpha$};
\node[below left] at (0,0) {$P$};\node[below] at (2.7,0) {$O$};
\begin{scope}[shift={(2.7,.1)},rotate=28]\draw[fill=gray!15] (-.22,0) rectangle (.3,.12);\draw (-.1,0) circle (.1);\end{scope}
\draw[dim] (0,-.65)--node[fill=white] {$l$}(2.7,-.65);\draw[thin] (0,-.1)--(0,-.8) (2.7,-.1)--(2.7,-.8);
'''
D['1_06_1']=r'''
\Ground{0}{6}{0}
\node at (.6,2.6) {飞机};\draw[->] (1,2.6)--node[above] {$v_0$}(2.5,2.6);
\draw[dim] (.6,.05)--node[left] {$h$}(.6,2.3);
\draw[fill=white] (4.2,.12) circle (.1);\node[above] at (4.2,.3) {炮};
\draw[fill=gray!20] (5.5,0) rectangle (5.7,.3);\node[above] at (5.6,.3) {目标};
\draw[dim] (.6,-.55)--node[fill=white] {$L$}(5.6,-.55);
\draw[dim] (4.2,-.25)--node[fill=white] {$d$}(5.6,-.25);
'''
D['1_07_1']=r'''
\draw (0,0) circle (1.6);\fill (0,0) circle (1pt) node[below] {$O$};
\draw (-2,1)--(2,1) node[right] {$N$};\node[left] at (-2,1) {$M$};
\coordinate (P) at (1.249,1);\fill (P) circle (1pt) node[above right] {$P$};
\draw[dashed] (0,0)--node[below right] {$R$}(P);
\draw (0.88,1) arc (180:219:.37) node[midway,left] {$\theta$};
\draw[->] (1.6,0)--(2.5,0) node[right] {$v_1$};\draw[->] (0,1)--(0,2.1) node[above] {$v_2$};
'''
D['1_08_1']=r'''
\Ground{-2}{3.3}{0}\draw (1.5,0) arc (0:180:1.5);
\coordinate (P) at (.9,1.2);\draw[rod] (-.5,2.25)--(2.5,0);
\node[above] at (-.5,2.25) {$B$};\node[above right] at (2.5,0) {$A$};\node[above right] at (P) {$P$};
\draw (0,0)--(P);\draw[dim] (0,0)--node[left] {$R$}(0,1.5);
\draw (0,.55) arc (90:53:.55) node[midway,above] {$\theta$};\draw (2,0) arc (180:143:.5) node[midway,left] {$\theta$};
\draw[->] (2.5,-.35)--(3.3,-.35) node[right] {$v$};
'''
D['1_09_1']=r'''
\draw[->] (-.3,0)--(6.6,0) node[right] {$x$};\draw[->] (0,-1.4)--(0,1.7) node[above] {$y$};
\fill[pattern=north east lines] (-.15,-1) rectangle (0,1);
\foreach \i in {0,1,2}{\pgfmathsetmacro{\a}{2*\i}\pgfmathsetmacro{\b}{2*\i+1}\pgfmathtruncatemacro{\j}{\i+1}
\draw[rod] (\a,0)--(\b,1.2)--(\a+2,0)--(\b,-1.2)--cycle;
\node[pivot,label=above:{$A_{\j}$}] at (\b,1.2) {};\node[pivot,label=below:{$B_{\j}$}] at (\b,-1.2) {};}
\foreach \i in {0,...,3}\node[pivot,label=below right:{$O_{\i}$}] at (2*\i,0) {};
\draw[->] (6,0)--(6.7,0) node[above] {$v$};\draw (.55,0) arc(0:50:.55) node[midway,right] {$\theta$};
'''
D['1_10_1']=r'''
\draw (0,0) circle (1.6) (2.4,.9) circle (.96);
\draw (0,0)--node[above] {$R$}(1.5,.563)--node[above] {$r$}(2.4,.9);
\node[below left] at (0,0) {$O_1$};\node[above] at (2.4,.9) {$O_2$};
\node at (-.7,.5) {$A$};\node at (2.7,.5) {$B$};
\draw[->] (.3,0) arc(0:-280:.3);\draw[->] (2.7,.9) arc(0:-280:.3);
'''
D['1_11_1']=r'''
\draw (0,0) circle (1.8) (0,-1.2) circle (.6);
\draw[dashed] (-1.8,0)--node[above] {$R$}(0,0)--(0,-1.8);
\fill (-1.8,0) circle (1pt) node[below left] {$P$};\node[above right] at (0,0) {$O$};
\node[above] at (0,-.6) {$B$};\node[below] at (0,-1.8) {$A$};
\draw (0,-1.2)--node[above] {$R/3$}(.56,-1.42);
\draw[->] (-1.8,.45) arc(90:250:.45) node[midway,left] {$\omega$};
'''
D['1_12_1']=r'''
\draw (0,0) circle (1) (0,0) circle (2) (0,-1.5) circle (.5);
\fill (0,0) circle (1pt);\draw (0,0)--node[above] {$R$}(.866,.5);
\draw (0,0)--node[above] {$2R$}(1.732,-1);
\node at (-.6,.3) {$A$};\node at (-1.6,.3) {$B$};\node[below] at (0,-2) {$C$};
\draw[->] (-.7,-.9) arc(230:310:1.1) node[midway,below] {$\omega_1$};
\draw[->] (.7,-2.15) arc(-70:-110:2.3) node[midway,below] {$\omega_2$};
'''
D['1_13_1']=r'''
\draw (0,0) circle (1) (0,0) circle (1.9);
\draw (0,0)--node[above] {$a$}(.819,.574) node[right] {$A$};
\draw (0,0)--node[below] {$b$}(1.9,0) node[right] {$B$};
\draw (.5,0) arc(0:35:.5) node[midway,right] {$\theta$};
'''
D['1_14_1']=r'''
\draw (0,-.2)--(0,3.2);\draw[rod] (0,0)--(2.1,2.8);
\node[below] at (0,0) {$A$};\node[above] at (2.1,2.8) {$B$};
\node[particle,label=left:{$m$}] at (.9,1.2) {};
\draw[dim] (.25,-.12)--node[right] {$l$}(2.35,2.68);
\draw (0,.7) arc(90:53:.7) node[midway,above] {$\alpha$};
\draw[->] (.3,2.9) arc(0:300:.3 and .12) node[right] {$\omega$};
'''
D['1_15_1']=r'''
\draw[->] (-1.9,0)--(2,0) node[right] {$x$};\draw[->] (0,-.2)--(0,3) node[above] {$y$};
\draw[thick,domain=-1.6:1.6,samples=60] plot(\x,{\x*\x});
\fill (1,1) circle(2pt);\draw[dashed] (1,1)--(1,0) node[below] {$2a$};
\fill (.5,0) circle(1pt) node[below] {$a$};\node[below left] at (0,0) {$O$};
'''
D['1_16_1']=r'''
\draw (0,0) ellipse (2.5 and 1.1);\draw (0,-.07) ellipse (2.5 and 1.1);
\draw[->] (0,0)--(0,2.4);\draw[->] (.3,2.1) arc(0:300:.3 and .13) node[right] {$\Omega$};
\draw (1.4,0) ellipse (.5 and .22);\draw[->] (1.4,0)--(1.85,.1) node[above] {$r$};
\draw[dashed] (0,0)--(1.4,0);\draw[dim] (0,.65)--node[above] {$d$}(1.4,.65);
\draw (0,0)--node[below] {$R$}(-2,-.66);
'''
D['1_17_1']=r'''
\Ground{-2.5}{2.5}{2.954}\coordinate (O) at (0,2.954);
\draw (-1.1924,.7) circle(.85) (1.1924,.7) circle(.85) (0,1.15) circle(.425);
\draw (O)--(-.7949,1.4513) (O)--(.7949,1.4513);\draw[dashed] (O)--(0,1.15);
\draw (0,1.15)--node[right] {$r$}(0,1.575);
\draw (-1.1924,.7)--node[above] {$R$}(-2.0424,.7);\draw (1.1924,.7)--node[above] {$R$}(2.0424,.7);
\node at (-1.1924,.4) {$M$};\node at (1.1924,.4) {$M$};\node at (0,1.05) {$m$};
\node[above] at (O) {$O$};\node[below] at (-1.1924,-.15) {$A$};\node[below] at (1.1924,-.15) {$B$};\node[right] at (.425,1.15) {$C$};
\node[left] at (-.5,2.1) {$l$};\draw (0,2.304) arc(-90:-118:.65) node[midway,below] {$\theta$};
'''
D['1_18_1']=r'''
\draw (0,0) circle(1.6);\fill (1.6,0) circle(3pt) node[right] {$m$};
\node[pivot,label=above right:{钉子 $O$}] at (.8,1.386) {};
\node at (-.7,-.6) {$M$};
'''
D['1_19_1']=r'''
\coordinate (A) at (0,0);\coordinate (B) at (4,1.8);\coordinate (C) at (5,3.1);\coordinate (D) at (1,1.3);
\draw (A)--(B)--(C)--(D)--cycle (B)--(5,0)--(A);
\draw[dashed] (2,.3)--(3,2.6);\draw[rod] (1.3,1.1)--(3.8,2);
\node[particle,label=above:1] at (1.3,1.1) {};\node[particle,label=above:2] at (3.8,2) {};
\node at (2.8,1.45) {$\alpha$};\draw (1,0) arc(0:24:1) node[midway,right] {$\theta$};
'''
D['1_20_1']=r'''
\Ground{-1.3}{1.3}{.3}\foreach \i in {0,1,2}{\pgfmathsetmacro{\y}{-1.8*\i}
\draw[rod] (0,\y)--(-.9,\y-.9)--(0,\y-1.8)--(.9,\y-.9)--cycle;
\pgfmathtruncatemacro{\j}{\i+1}\node[left] at (-.9,\y-.9) {$A_\j$};\node[right] at (.9,\y-.9) {$B_\j$};}
\foreach \i in {0,1,2,3}{\pgfmathtruncatemacro{\j}{\i+1}\node[pivot,label=right:{$O_\j$}] at (0,-1.8*\i) {};}
\draw[dashed] (0,-3.6)--(0,-5.4);
'''
D['1_21_1']=r'''
\Ground{0}{4.2}{0}\draw (0,0)--(3.8,1.5);\draw[rod] (0,0)--(0,3.2);
\draw (1.1,1.6) circle(1.1);\draw (1.1,1.6)--node[right] {$R$}(1.5,.58);
\node[pivot] at (0,0) {};\draw[dim] (-.5,0)--node[left] {$l$}(-.5,3.2);
\draw[->] (-1.1,3.2)--(0,3.2) node[midway,above] {$F$};
\draw (.8,0) arc(0:22:.8) node[midway,right] {$\theta$};
'''
D['1_22_1']=r'''
\coordinate (O) at (0,2.4);\coordinate (A) at (-2,0);\coordinate (B) at (1.7,-.4);\coordinate (C) at (2,.9);
\draw[rod] (A)--(O)--(B) (O)--(C);\draw[dashed] (A)--(B)--(C)--cycle;
\foreach \p in {A,B,C,O}\node[above right] at (\p) {$\p$};
'''
D['1_23_1']=r'''
\draw (0,1.5) ellipse (.85 and 1.5);\coordinate (P) at (0,0);\coordinate (O) at (0,1.5);\coordinate (A) at (2.5,-.3);\coordinate (B) at (.8,1.2);
\draw (P)--(A);\draw[rod] (A)--(-.1,1.9);\draw[dashed] (O)--(P);\draw (O)--(B);
\draw[dim] (-.45,.1)--node[left] {$R$}(-.45,1.5);\node at (.26,.95) {$\theta$};
\foreach \p in {P,O,A,B}\node[below right] at (\p) {$\p$};
'''
D['1_24_1']=r'''
\Ground{-1.5}{1.5}{0}\draw[very thick,->] (0,0)--node[right] {$v_0$}(0,1.4);
\draw[thick] (-.7,2)--(-.45,3.2)--(.45,3.2)--(.7,2);
\foreach \x in {-.35,-.15,.15,.35}\draw[->] (0,.5)..controls(\x,3.8) and (2*\x,2.8)..(2*\x,1.9);
\draw[dim] (1.3,0)--node[right] {$h$}(1.3,3.2);\node[below] at (0,0) {$S_0$};
'''
D['1_26_1']=r'''
\draw (0,0)--(4,2)--(5.5,2)--(5.5,0)--cycle;
\begin{scope}[shift={(1.8,.9)},rotate=26.565]\node[block] (M) at (0,.23) {$m$};\draw[decorate,decoration={snake,amplitude=1.5pt,segment length=4pt}] (.4,.23)--(2.5,.23);\end{scope}
\draw[decorate,decoration={snake,amplitude=2pt,segment length=4pt}] (4,2.1)--(5,2.1);
\draw (.8,0) arc(0:26.565:.8) node[midway,right] {$\theta$};
'''
D['1_27_1']=r'''
\Ground{-1.2}{1.2}{0}\node[particle,label=right:{$m$}] (M) at (0,.15) {};
\draw[spring] (M)--node[right=5pt] {$k$}(0,2.5);\draw[->] (0,2.5)--(0,3.3) node[right] {$v$};
'''
D['1_28_1']=r'''
\Ground{-1.2}{2}{0}\draw[rod] (0,.2)--node[right] {$l$}(0,2.5);
\node[particle,label=left:{$B$}] at (0,.2) {};\node[particle,label=left:{$A$}] at (0,2.5) {};
\draw[->] (.2,.2)--(1.8,.2) node[above] {$F$};
'''
D['1_29_1']=r'''
\draw[double distance=3pt] (-1,1.5)--(3.6,1.5);\node[particle,label=above:{$A$}] at (0,1.5) {};
\draw (0,1.5)--node[above] {$l$}(3,-.2);\node[particle,label=right:{$B$}] at (3,-.2) {};
\draw (.65,1.5) arc(0:-30:.65) node[midway,right] {$\theta$};
'''
D['1_30_1']=r'''
\Ground{-2.2}{2.2}{-2}\draw[double distance=2pt] (0,0) circle(1.6);
\draw[fill=gray!15] (-.9,-2) rectangle (.9,-1.68);\node[below] at (1.1,-1.7) {$M$};
\node[particle,label=right:{$m$}] at (1.13,1.13) {};\draw[dashed] (0,0)--(0,1.6);\draw (0,0)--(1.13,1.13);
\draw (0,.6) arc(90:45:.6) node[midway,above] {$\theta$};\node[below left] at (0,0) {$O$};
'''
D['1_31_1']=r'''
\draw (0,2.4) circle(.12) (4.8,2.4) circle(.12);\draw (0,2.4)--(4.8,2.4);
\draw (0,2.4)--(0,0) (4.8,2.4)--(4.8,0);\node[block] at (0,-.3) {$m$};\node[block] at (4.8,-.3) {$m$};
\draw (2.4,2.4)--(2.4,2);\node[block,label=right:{$C$}] at (2.4,1.7) {$M$};
\draw[dashed] (0,2.4)--(2.4,.2)--(4.8,2.4);\draw[dashed] (2.4,1.25)--(2.4,-.3);
\node[below left] at (0,-.6) {$A$};\node[below right] at (4.8,-.6) {$B$};\node at (2.1,.65) {$\alpha$};\node at (2.7,.65) {$\alpha$};
'''
D['1_32_1']=r'''
\Ground{-.8}{5.6}{0}\node[block,label=above:{$A$}] (A) at (0,.3) {$M$};\node[block,label=above:{$B$}] (B) at (4.8,.3) {$m$};
\draw[spring] (A.east)--node[above=5pt] {$k$}(B.west);
'''
D['1_35_1']=r'''
\coordinate (A) at (-1.6,0);\coordinate (B) at (1.6,0);\coordinate (C) at (0,2.8);\coordinate (P) at (.2,1);
\draw (A)--(B)--(C)--cycle;\fill (P) circle(2pt) node[right] {$P$};
\draw[dashed] (P)--(-.8,1.4) node[above] {$T_1$} (P)--(.2,0) node[midway,right] {$T_2$} (P)--(.9,1.5) node[right] {$T_3$};
\draw[dim] (2.2,0)--node[right] {$Q$}(2.2,2.8);
'''
D['1_36_1']=r'''
\draw (-2,0) arc(180:360:2 and .6);\draw[dashed] (2,0) arc(0:180:2 and .6);
\draw (-2,0)--(0,2)--(2,0);\draw[->] (0,2)--(0,-.9);
\draw[rod] (0,2)--node[above right] {$r_0$}(1.35,.65);\node[particle,label=right:{$m$}] at (1.35,.65) {};
\draw (0,1.25) arc(-90:-45:.75) node[midway,below] {$\theta$};\node[above] at (0,2) {$O$};
'''
D['1_37_1']=r'''
\node[particle,label=above:{$A,\ m$}] at (0,2.6) {};\draw[spring] (0,2.4)--node[right=5pt] {$k$}(0,.2);
\node[particle,label=right:{$B,\ m$}] at (0,0) {};\node[particle,label=below:{$m$}] at (-1.5,0) {};
\draw[->] (-1.3,0)--node[above] {$v_0$}(-.2,0);
'''
D['1_39_1']=r'''
\draw (0,0) circle(.45) (0,0) circle(1.7);\draw[dashed] (0,-1.1) ellipse(2.2 and 2.8);
\node[particle] at (0,1.7) {};\draw (0,0)--node[above] {$R_{\rm m}$}(.45,0);\draw[dashed] (0,0)--node[right] {$\delta$}(0,1.7);
'''
D['1_44_1']=r'''
\draw[double distance=2pt] (0,-.4)--(0,3.4);\draw[rod] (0,3)--(-1.7,1.5)--(0,0)--(1.7,1.5)--cycle;
\foreach \x in {-1.7,1.7}\node[particle,label=above:{$m$}] at (\x,1.5) {};
\node[draw,fill=white] at (0,0) {$M$};\node[pivot] at (0,3) {};
\node at (-1,2.6) {$l$};\node at (1,2.6) {$l$};\node at (-1,.5) {$l$};\node at (1,.5) {$l$};
\draw[->] (.35,-.25) arc(0:300:.35 and .13) node[right] {$\omega_0$};
'''
D['1_45_1']=r'''
\Ground{-.8}{1.3}{0}\fill[pattern=north east lines] (-.12,0) rectangle (0,3);
\draw[very thick] (0,0)--(0,1.7) (0,1.95)--(0,3);\draw[spring] (.12,.1)--(.12,1.75);
\draw (.12,1.75)--(.6,1.85);\node[particle] at (.75,1.85) {};\node[left] at (0,1.85) {$O$};
'''
D['1_45_2']=r'''
\draw (-.4,-1.2) rectangle (3.8,2.3);\draw[->] (0,0)--(3.5,0) node[below] {$x$};\draw[->] (0,0)--(0,2) node[left] {$y$};
\draw[thick] (0,0)--node[above] {$a$}(2,0);\node[particle] at (2,0) {};
\draw[->] (2,0)--(2.7,1.1) node[above] {$v_0$};\draw (2.5,0) arc(0:57:.5) node[midway,right] {$\theta$};\node[below left] at (0,0) {$O$};
'''
D['1_46_1']=r'''
\Ground{-1}{1}{3.4}\draw[spring] (0,3.3)--(0,2);
\draw[very thick] (-.7,0)--(-.7,1.9)--(.7,1.9)--(.7,0);\draw[fill=gray!15] (-.55,1.65) rectangle (.55,1.8);\node[right] at (.7,1.85) {$m$};\node[right] at (.7,2.3) {$M$};
\draw[dim] (-1,0)--node[left] {$l$}(-1,1.9);
'''
D['1_47_1']=r'''
\draw (-2,-.8)--(1.6,-.8)--(2.4,1.5)--(-1.2,1.5)--cycle;
\draw[dashed] (0,.3) ellipse(1.35 and .6);\draw (0,.3)--(1.35,.3);
\node[particle,label=right:{$m$}] at (1.35,.3) {};\node[particle,label=above:{$O$}] at (0,.3) {};
\draw (0,.3)--(0,-1.8);\node[block] at (0,-2) {$M$};
'''
D['1_48_1']=r'''
\draw[->] (-2.8,0)--(2.8,0) node[right] {$x$};\draw[->] (0,-.3)--(0,2.7) node[above] {$y$};
\draw (0,1) circle(1);\draw (-2.6,2)--(2.6,2);\node[above right] at (0,2) {$2R$};
\draw[thick,domain=-180:180,samples=80] plot ({\x/180*pi+sin(\x)},{1-cos(\x)});
\fill (-2.1,.75) circle(2pt);\node[below left] at (0,0) {$O$};
'''
D['1_51_1']=r'''
\Ground{-1}{6.2}{0}\foreach \x/\n/\m/\i in {0/A/m/1,2.6/B/M/2,5.2/C/m/3}{\node[block,label=above:{$\n$}] (\n) at (\x,.3) {$\m$};\draw[->] (\x,-.35)--++(.9,0) node[right] {$x_{\i}$};}
\draw[spring] (A.east)--node[above=5pt] {$k$}(B.west);\draw[spring] (B.east)--node[above=5pt] {$k$}(C.west);\draw[->] (-.3,1.1)--(.8,1.1) node[right] {$v_0$};
'''
D['1_52_1']=r'''
\Ground{-.5}{4.5}{3}\draw[spring] (0,2.9)--node[left=5pt] {$k_1$}(0,.3);\draw[spring] (4,2.9)--node[right=5pt] {$k_2$}(4,.3);
\draw[rod] (0,.3)--(4,.3);\draw[dim] (0,-.3)--node[below] {$l$}(4,-.3);\node[above] at (-.4,3) {$C$};
'''
D['1_54_1']=r'''
\draw (0,0) circle(1.6);\draw[->] (-2,0)--(2,0) node[right] {$x$};\draw[->] (0,-1.9)--(0,2.1) node[above] {$y$};
\draw (0,0)--node[above] {$h$}(1.226,1.028);\draw (.55,0) arc(0:40:.55) node[midway,right] {$\theta$};
\draw[->] (.3,1.9) arc(0:300:.3 and .12) node[right] {$\omega$};
'''
D['1_57_1']=r'''
\Ground{-3}{3}{0}\draw (1.7,0) arc(0:180:1.7);\draw (0,0)--node[left] {$R$}(-1.2,1.2);
\foreach \h in {0.1,.45,.8}\draw[->] (-3,.6+\h)..controls(-1.7,.9+\h) and (-1.3,2+\h)..(0,2+\h)..controls(1.4,2+\h) and (1.8,1+\h)..(3,.7+\h);
\draw (0,0)--node[right] {$r$}(1.2,1.55);\node[right] at (1.2,1.55) {$B$};\node[left] at (-1.6,0) {$A$};\node[below] at (0,0) {$O$};\draw (.6,0) arc(0:52:.6) node[midway,right] {$\theta$};
'''
D['1_58_1']=r'''
\Ground{-2.5}{2.5}{0}\draw[rod] (-1.8,0)--(0,3)--(1.8,0);\node[pivot] at (0,3) {};
\draw (-.35,2.42) arc(239:301:.68) node[midway,below] {$\alpha$};
'''
D['1_59_1']=r'''
\fill[pattern=north east lines] (-2,-.15) rectangle (0,0);\fill[pattern=north east lines] (-.15,-1.7) rectangle (0,0);
\draw (-2,0)--(0,0)--(0,-1.7);\draw[rod] (-1.8,.1)--(3.2,.1);\draw[dashed] (-1.6,.9)--(3.1,-1.1);
\draw (.85,.1) arc(0:-24:.85) node[midway,right] {$\theta$};
'''
D['1_60_1']=r'''
\Ground{0}{4}{0}\draw (0,0)--(4,1.5)--(4,0);\draw (3.154,1.93) circle(.7);\draw (3.154,1.93)--node[above] {$R$}(3.7,1.49);
\draw[dim] (-.4,0)--node[left] {$h$}(-.4,1.5);\draw[dashed] (-.3,1.5)--(2.6,1.5);\draw (.8,0) arc(0:20.56:.8) node[midway,right] {$\theta$};
'''
D['1_61_1']=r'''
\draw (0,-.3)--(0,2.7);\draw[rod] (0,0)--node[below] {$b$}(2,0)--node[right] {$2a$}(3.5,2.3);
\node[pivot,label=left:{$O$}] at (0,0) {};\node[pivot,label=below:{$A$}] at (2,0) {};\node[above] at (3.5,2.3) {$B$};
\draw[dashed] (2,-.4)--(2,2.3);\draw (2,.7) arc(90:57:.7) node[midway,above] {$\theta$};\draw[->] (.3,2.5) arc(0:300:.3 and .12) node[right] {$\omega$};
'''
D['1_62_1']=r'''
\Ground{-1}{4}{0}\draw (0,.6) circle(.6) (0,2.8) circle(.6);
\draw[dashed] (0,.6)--(0,2.2);\draw[dim] (-.9,.6)--node[left] {$h$}(-.9,2.2);
\draw (0,2.8)--node[above] {$R$}(.45,2.4);\draw[->] (.8,3.2) arc(25:-55:.85) node[right] {$\omega_0$};
\draw[dashed,domain=0:3.5,samples=50] plot(\x,{.6+.9*\x-.26*\x*\x});\draw[dashed] (0,.6)--(3.6,.6);\draw (0,.6)--(.45,1.0) node[above] {$\theta$};
'''
D['1_63_1']=r'''
\Ground{-1.7}{1.7}{-1.7}\draw[rod] (-.5,1.6)--(.8,-1.7);\draw[rotate=25] (0,.7) ellipse(1.5 and .65);
\draw (-.45,.5)--node[above] {$R$}(-1.4,.7);\node at (1.3,1.2) {$m$};\draw[dashed] (.8,-1.7)--(.8,1);
\draw[->] (-.2,1.9) arc(0:300:.3 and .15) node[above] {$\omega$};\node at (.55,-.8) {$\theta$};
'''
D['1_65_1']=r'''
\draw[fill=cyan!8] (0,-1) rectangle (1.7,1.2);\foreach \x/\y in {.3/-.6,.9/.7,1.3/-.2}\draw (\x,\y)--++(.16,.2);
\draw[dashed] (-1.3,0)--(3,0);\fill (-1.3,0) circle(1pt) node[above] {$A$};\fill (3,0) circle(1pt) node[above] {$B$};
\draw[->] (1.8,-.4)--(2.6,-.4) node[below] {$v$};\draw[dim] (-1.3,-1.5)--node[below] {$L$}(3,-1.5);
'''
D['1_66_1']=r'''
\draw[->] (-.5,-.4)--(.5,-.4) node[right] {$x$};\draw[->] (-.5,-.4)--(-.5,.5) node[above] {$y$};
\draw[dashed] (.5,0)--(.5,3) (3,0)--(3,3) (.5,1.5)--(3,1.5);
\node[draw,ellipse,minimum height=.5cm,minimum width=.2cm] at (.5,2.8) {};\node[left] at (.5,2.8) {$A$};
\node[draw,ellipse,minimum height=.5cm,minimum width=.2cm] at (3,.2) {};\node[right] at (3,.2) {$B$};
\draw[->] (.1,2.7)--(.1,1.8) node[left] {$c/2$};\draw[->] (3.4,.3)--(3.4,1.2) node[right] {$c/2$};
\draw[dim] (.5,3.5)--node[above] {$d$}(3,3.5);
'''
D['1_67_1']=r'''
\draw[->] (-.5,0)--(5,0) node[right] {$x$};\draw[->] (-.5,1.2)--(5,1.2) node[right] {$x'$};
\draw (0,.05) rectangle (3.5,.22) (.1,1.25) rectangle (3.6,1.42);
\node[below] at (0,0) {$A$};\node[below] at (3.5,0) {$B$};\node[above] at (.1,1.42) {$A'$};\node[above] at (3.6,1.42) {$B'$};
\node[left] at (-.5,0) {$S$};\node[left] at (-.5,1.2) {$S'$};\draw[->] (1.5,1.9)--(2.7,1.9) node[right] {$v$};
'''
D['1_68_1']=r'''
\draw[fill=gray!15] (-.15,-1.8) rectangle (0,1.8);\node[left,align=center] at (-.15,0) {银河\ 参考系};
\draw[dashed] (0,-1.5)--(3,-1.5) (0,1)--(3,1);\draw[->,thick] (0,-1.5)--(2.5,1)--(3.7,1) node[right] {$v$};
\draw (.6,-1.5) arc(0:45:.6) node[midway,right] {$\phi$};
'''

D['2_04_1']=r'''
\draw[thick] (0,0)--(0,2.6)--(4,2.6)--(4,1.5)--(5.3,1.5) (0,0)--(4,0)--(4,1.3)--(5.3,1.3);
\fill[pattern=dots,pattern color=gray] (.05,.05) rectangle (3.95,.55);\draw (0,.55)--(4,.55);
\foreach \x/\y in {.4/1.1,.8/2,1.3/1.5,1.8/2.2,2.2/1.1,2.8/1.8,3.4/2.2,3.6/.9}\fill (\x,\y) circle(.9pt);
\draw[->] (4.3,1.4)--(5.4,1.4);\node at (2,.25) {液体};\node at (2,2.9) {饱和蒸气};
'''
D['2_09_1']=r'''
\draw[->] (-2,0)--(2.5,0) node[right] {$x$};\draw[very thick] (0,-.6)--(0,.6);\node[below] at (0,-.6) {$A$};\draw[->] (-.1,.35)--(-1.1,.35) node[above] {$\mathbf V$};
'''
D['2_14_1']=r'''
\draw[->] (-1.7,0)--(2.2,0) node[right] {$x$};\draw[->] (0,-1)--(0,2) node[above] {$y$};\node[below left] at (0,0) {$O$};\fill (1,1.2) circle(1.8pt) node[right] {$P$};
'''
D['2_18_1']=r'''
\draw[->] (0,0)--(4.8,0) node[right] {$V$};\draw[->] (0,0)--(0,3) node[above] {$p$};
\coordinate (C) at (.8,.8);\coordinate (A) at (2.1,2.2);\coordinate (B) at (4,.8);\draw (A)--(B)--(C)--cycle;
\draw[dashed] (0,2.2)--(A)--(2.1,0) (0,.8)--(C)--(.8,0) (B)--(4,0);
\foreach \p in {A,B,C}\fill (\p) circle(1.5pt) node[above right] {$\p$};
\node[left] at (0,2.2) {$p_2$};\node[left] at (0,.8) {$p_1$};\node[below] at (.8,0) {$V_3$};\node[below] at (2.1,0) {$V_1$};\node[below] at (4,0) {$V_2$};\node[below left] at (0,0) {$O$};
'''
D['2_19_1']=r'''
\draw (-1.5,0)--(-1.5,-1.1)--(1.5,-1.1)--(1.5,0);\fill[pattern=dots] (-1.45,-1.05) rectangle (1.45,-.2);\draw (-1.5,-.2)--(1.5,-.2);
\draw (-.1,-.8)--(-.1,.9) arc(-95:-445:1 and 1);\draw (.1,.9)--(.1,-.8);\node at (0,1.9) {$p_0$};
'''
D['2_21_1']=r'''
\draw (-2,1)--(-2,-.8)--(2,-.8)--(2,1);\fill[pattern=dots] (-1.95,-.75) rectangle (1.95,.65);\draw (-2,.65)--(2,.65);
\draw[double distance=2.5pt] (-.2,-.3)--(-.2,1.7)--(2.8,1.7)--(2.8,.9);
\draw[dim] (-1,.65)--node[left] {$h_1$}(-1,1.7);\draw[dim] (3.2,.65)--node[right] {$h_2$}(3.2,.9);
'''
D['2_22_1']=r'''
\draw (-1.7,.2)--(-1.7,-1)--(1.7,-1)--(1.7,.2);\fill[pattern=dots] (-1.65,-.95) rectangle (1.65,0);\draw (-1.7,0)--(1.7,0);
\draw[double distance=2pt] (-.15,-.65)--(-.15,2.3) (.15,-.65)--(.15,2.3);\draw (-.15,1.7)--(.15,1.7);
\draw[dim] (.7,0)--node[right] {$h$}(.7,1.7);\draw[thin] (.15,1.7)--(1.1,1.7);
'''
D['2_25_1']=r'''
\foreach \a/\b in {0/1,1/2,3/4,4/5,5/6,6/7,8/9,9/10}{\draw[->] (\a*.5,{\a<3?1.2:(\a<8?.55:0)})--(\b*.5,{\a<3?1.2:(\a<8?.55:0)});}
\draw (1,1.2)--(.5,.55)--(3.5,.55)--(3,0)--(5,0);
\foreach \x/\y in {0/1.2,.5/1.2,1/1.2,.5/.55,1/.55,1.5/.55,2/.55,2.5/.55,3/.55,3.5/.55,3/0,3.5/0,4/0,4.5/0,5/0}\node[pivot] at (\x,\y) {};
'''
D['3_02_1']=r'''
\coordinate (A) at (0,0);\coordinate (B) at (2.2,2.8);\draw[dashed] (A)--node[right] {$r$}(B);
\draw[->] (A)--(0,1) node[left] {$\mathbf p_1$};\draw[->] (B)--(2.95,3.3) node[right] {$\mathbf p_2$};
\draw[dashed] (B)--(2.2,3.7);\draw (0,.6) arc(90:52:.6) node[midway,above] {$\theta$};\node at (2.35,3.25) {$\varphi$};\node[below] at (A) {$A$};\node[left] at (B) {$B$};
'''
D['3_02_2']=r'''
\draw[dashed] (0,-1.3)--(0,1.4);\foreach \y/\q in {1/{+q},0/{-q},-1/{+q}}\fill (0,\y) circle(1.7pt) node[left] {$\q$};
\draw (0,0)--node[below] {$r$}(2.7,2.6) node[above right] {$P(r,\theta)$};\draw (0,.6) arc(90:44:.6) node[midway,above] {$\theta$};
\draw[dim] (-.6,0)--node[left] {$l$}(-.6,1);\draw[dim] (-.6,-1)--node[left] {$l$}(-.6,0);
'''
D['3_04_1']=r'''
\draw[->] (0,0)--(0,2.7) node[above] {$z$};\draw (0,0) ellipse(1.6 and .65) (0,0) ellipse(.9 and .35);
\draw (0,0)--node[above] {$a$}(.9,0);\draw (0,0)--node[below] {$b$}(1.3,-.38);\draw (0,0)--(1.6,2.1) node[above] {$P$};
\draw (0,.6) arc(90:53:.6) node[midway,above] {$\theta$};\node at (-1.3,.55) {$-q$};\node at (-.65,.3) {$+q$};\node[below left] at (0,0) {$O$};
'''
D['3_09_1']=r'''
\draw (-.7,3)--(-.7,2.4)--(.7,2.4)--(.7,3);\node[above] at (0,3) {贮水器};
\draw (0,2.4)--(0,2)--(-1.3,2)--(-1.3,1.4) (0,2)--(1.3,2)--(1.3,1.4);\node[right] at (0,2.2) {阀门};
\foreach \x/\n in {-1.3/1,1.3/2}{\draw (\x,1.1) ellipse(.3 and .1);\draw (\x-.3,1.1)--(\x-.3,.6) (\x+.3,1.1)--(\x+.3,.6);\draw (\x,.6) ellipse(.3 and .1);\node[left] at (\x-.3,.9) {$A_\n$};
\draw (\x-.5,-.3)--(\x-.5,-.8)--(\x+.5,-.8)--(\x+.5,-.3);\node at (\x,-.55) {$B_\n$};\foreach \y in {.3,0,-.25}\fill (\x,\y) circle(1pt);}
\draw (-1.6,.8)--(-1.85,.8)--(-1.85,.25)--(1.8,-.1)--(1.8,-.55);
\draw (1.6,.8)--(1.9,.8)--(1.9,.25)--(-1.8,-.1)--(-1.8,-.55);
\fill[pattern=north east lines] (-2.1,-1) rectangle (2.1,-.85);\node[below] at (0,-1) {绝缘板};
'''
D['3_10_1']=r'''
\draw[fill=gray!15] (0,-1.2) rectangle (.12,1.2);\draw[fill=gray!15] (1,-1.2) rectangle (1.12,1.2);
\draw (-1,0)--(0,0) (1.12,0)--(2.1,0);\node[above] at (.56,1.4) {电容式};\node[below] at (0,-1.2) {定片};\node[below] at (1.1,-1.2) {动片};
'''
D['3_10_2']=r'''
\draw[fill=gray!40] (0,-1.2) rectangle (.2,1.2);\draw (1,-1.2) rectangle (1.12,1.2);\draw (-1,0)--(0,0) (1.12,0)--(2.1,0);
\node[above] at (.56,1.4) {驻极式};\node[below] at (0,-1.2) {定片};\node[below] at (1.1,-1.2) {动片};
'''
D['3_11_1']=r'''
\draw[very thick] (0,2.3)--(0,0)--(3,0);\draw[dashed] (0,2.3)--(0,2.8) (3,0)--(3.5,0);
\fill (1.8,1.8) circle(2pt) node[above right] {$q$};\draw[dim] (0,1.8)--node[above] {$d$}(1.8,1.8);\draw[dim] (1.8,0)--node[right] {$d$}(1.8,1.8);
'''
D['3_13_1']=r'''
\foreach \x/\n in {0/N,.4/{N-1},1.8/k,2.2/{k-1},3.6/2,4/1}{\draw[very thick] (\x,0)--(\x,2.5);\node[above] at (\x,2.5) {$\n$};}
\node at (1.1,1.4) {$\cdots$};\node at (2.9,1.4) {$\cdots$};
\draw (4,0)--(4,-.8) to[battery1,l_=$U$] (2.8,-.8)--(2.4,-.8);\draw[->] (2.4,-.8)..controls(.1,-.8) and (0,-.5)..(0,0);
\draw[->,dashed] (2.4,-.8)..controls(.6,-.8) and (.4,-.5)..(.4,0);\draw (4,0) node[ground] {};
'''
D['3_15_1']=r'''
\draw (0,0) circle(.65) (0,0) circle(1.3) (5,0) circle(.4);\draw (.65,0)--(4.6,0);
\draw[->] (0,0)--node[above] {$a$}(.46,.46);\draw[->] (0,0)--node[left] {$b$}(-.7,-1.09);\draw (0,-1.3) node[ground] {};
\draw[->] (5,0)--node[above] {$c$}(5.28,.28);\draw[dim] (0,-1.8)--node[fill=white] {$r$}(5,-1.8);
'''
D['3_16_1']=r'''
\Ground{-2.3}{2.3}{0}\draw (1.5,0) arc(0:180:1.5);\draw (0,0)--node[above] {$R$}(1.06,1.06);
\draw[->] (-2,1.6)--(-2,2.6) node[above] {$E_0$};
'''
D['3_17_1']=r'''
\Ground{-2}{2}{0}\draw (0,2) circle(.8);\draw[->] (0,2)--node[above] {$r$}(.57,2.57);
\draw[dim] (-1.3,0)--node[left] {$d$}(-1.3,2);\draw[dashed] (-1.5,2)--(0,2);
'''
D['3_19_1']=r'''
\draw (0,0) circle(1.6) (0,0) circle(.25);\node[above] at (.25,0) {$r_0$};\node[below] at (0,-.25) {$V_0$};\node[above right] at (1.1,1.1) {$R$};\draw (0,-1.6) node[ground] {};
'''
D['3_27_1']=r'''
\draw[fill=gray!8] (-2,0)..controls(-2.8,-2.1) and (-1,-1.5)..(-.4,-1.8)..controls(1,-2) and (2.3,-.7)..(2,0)--cycle;
\draw (-.8,0)--(-.8,.65)..controls(-1,.9)..(-1.7,1);\draw[->] (-1.7,1)--(-1.1,.75) node[above] {$I$};
\draw (.3,0)--(.3,.65)..controls(.6,.9)..(1.4,1.3);\draw[->] (.8,1)--(1.4,1.3) node[above] {$I$};
\draw[dim] (-.8,.35)--node[above] {$d$}(.3,.35);\draw[<->] (-.5,.7)--(-.5,1.5)--(.1,1.5)--(.1,.7);\node[above] at (-.2,1.5) {$U$};
'''
D['3_28_1']=r'''
\foreach \i in {0,...,7}{\pgfmathsetmacro{\s}{2*pow(.7071,\i)}\begin{scope}[rotate={45*\i}]\draw (-\s,-\s) rectangle (\s,\s);\end{scope}}
\node[above right] at (2,2) {$L$};
'''
D['3_29_1']=r'''
\coordinate (A) at (0,0);\coordinate (B) at (0,2.3);\coordinate (C) at (2,2.8);\coordinate (D) at (3,1.9);\coordinate (E) at (3,-.4);\coordinate (F) at (2,.5);
\draw (A)--(B)--(C)--(D)--(E)--(F)--cycle (B)--(D) (A)--(E) (C)--(F);
\fill (B) circle(2pt);\fill (E) circle(2pt);\node[left] at (B) {$A$};\node[right] at (E) {$B$};\node[below] at (1.5,-.7) {各棱电阻均为 $1\,\Omega$};
'''
D['3_30_1']=r'''
\draw (0,0) to[R,l=$R_1$] (2.4,0) to[R,l=$R_2$] (4.8,0)--(4.8,-2);
\draw (0,0)--(0,-2) to[R,l_=$R'_1$] (2.4,-2) to[R,l_=$R'_2$] (4.8,-2);
\draw (2.4,0) to[rmeter,t=G] (2.4,-2);\draw (0,-1)--(-.5,-1)--(-.5,-3) to[battery,l_=$U$] (5.3,-3)--(5.3,-1)--(4.8,-1);
'''
D['3_31_1']=r'''
\draw (0,0)--(0,2) to[R,l=$2R$] (1.6,2) to[R,l=$R$] (3.2,2)--(4,2);
\draw (4.7,2) to[R,l=$R$] (6.3,2)--(7,2) node[right] {$A$};\draw (0,0)--(7,0) node[right] {$B$};
\foreach \x/\n in {1.6/n,3.2/{n-1},4.7/2,6.3/1}{\draw (\x,2) to[R,l_=$2R$] (\x,1) to[battery1,l_=$V_{\n}$] (\x,0);\node[above] at (\x,2.5) {$A_{\n}$};}
\node at (4.1,2) {$\cdots$};\node[fill=white] at (4.1,0) {$\cdots$};\draw (6.3,0) node[ground] {};
'''
D['3_33_1']=r'''
\draw (-2.2,-1.2)--(2.8,-1.2) (-2.2,1.2)--(2.8,1.2);\draw (0,0) circle(.35);
\foreach \y in {-.7,0,.7}\draw[->] (-1.8,\y)--(-1.1,\y);\node at (-1.5,1.55) {$\mathbf j_0$};
\draw[->] (0,0)--(3.1,0) node[right] {$x$};\draw (0,0)--node[above] {$r$}(2.1,1) node[above] {$P(r,\theta)$};
\draw (.7,0) arc(0:25.5:.7) node[midway,right] {$\theta$};\draw[dim] (-2.7,-1.2)--node[left] {$2b$}(-2.7,1.2);\node[above left] at (0,.35) {$a$};
'''
D['3_41_1']=r'''
\draw (0,0) ellipse(.25 and .7);\draw (4,0) ellipse(.25 and .7);\draw (0,.7)--(4,.7) (0,-.7)--(4,-.7);
\draw[->] (4,0)--(5.3,0) node[right] {$z$};\draw[->] (4.65,.2) arc(90:370:.16 and .45) node[right] {$\omega$};
\draw[dim] (0,-1.1)--node[below] {$l$}(4,-1.1);\draw[dim] (-.6,0)--node[left] {$a$}(-.6,.7);\node at (2,1) {$\sigma$};
'''
D['3_42_1']=r'''
\draw (0,0) circle(1);\draw[->] (0,0)--(3.5,0) node[right] {$x$};\draw (0,0)--node[above] {$r$}(2.8,2.1) node[above] {$P(r,\theta)$};
\draw[->] (0,0)--node[above] {$R$}(.8,.6);\draw (.5,0) arc(0:37:.5) node[midway,right] {$\theta$};
\foreach \y in {-1,0,1}\draw[->] (-2.2,\y)--(-1.4,\y);\node[above] at (-1.8,1) {$B_0$};\node[below left] at (0,0) {$O$};
'''
D['3_45_1']=r'''
\draw[->] (0,0)--(5.5,0) node[right] {$z$};\draw[->] (0,0)--(0,2.2) node[above] {$y$};
\foreach \h in {-1.6,-.8,.8,1.6}\draw[->] (0,\h)..controls(2,.6*\h) and (3,.4*\h)..(5.4,.3*\h);
\draw[domain=0:720,samples=150] plot ({\x/144},{(1-\x/1050)*sin(\x)});
\draw[->] (0,0)--(.7,1.6) node[above] {$v_0$};\node at (.42,.6) {$\varphi_0$};\node[below] at (1,-1.7) {$B_1$};\node[below] at (5,-.6) {$B_2$};
'''
D['3_46_1']=r'''
\draw (0,-.2) rectangle (2.5,.2);\node[above] at (1.2,.3) {$m$};\node[left] at (0,0) {$b$};\draw[->] (2.5,0)--(3.4,0) node[above] {$v_0$};
\draw[->] (3.5,-.8)--(5.6,-.8) node[right] {$x$};\draw[dashed] (3.5,-1)--(3.5,1.6);\node[below left] at (3.5,-.8) {$O$};
\foreach \x in {3.9,4.5,5.1}\foreach \y in {-.4,.2,.8,1.4}\node at (\x,\y) {$\times$};\node[above] at (4.5,1.5) {$B$};
'''
D['3_48_1']=r'''
\draw[->] (0,-.4)--(0,3.2) node[above] {$z$};\draw (0,2.4) ellipse(.65 and .25);\draw (0,2.4)--node[above] {$a$}(.6,2.5);
\draw[fill=gray!20] (-.09,-.2) rectangle (.09,.25);\node[left] at (-.1,.2) {$N$};\node[left] at (-.1,-.2) {$S$};\node[right] at (.1,0) {$O$};
\draw[dim] (-1,0)--node[left] {$z_0$}(-1,2.4);
'''
D['3_49_1']=r'''
\draw (-.5,0)--(-.5,3) arc(180:0:.5 and .18)--(.5,0) arc(0:-180:.5 and .18);\draw (0,3) ellipse(.5 and .18);
\draw[fill=gray!15] (-.2,3.1)--(-.2,3.7) arc(180:0:.2 and .08)--(.2,3.1) arc(0:-180:.2 and .08);
\foreach \y in {.5,1,1.5,2}\draw[dashed] (-.35,\y)--(.35,\y);\node[right] at (.6,2.6) {金属管};\node[right] at (.3,3.5) {磁棒};\draw[->] (1.6,1.4)--(.3,1.5);\node[right] at (1.6,1.4) {观察孔};
'''
D['3_51_1']=r'''
\coordinate (A) at (0,0);\coordinate (B) at (4,0);\coordinate (C) at (2,3);\coordinate (O) at (2,1);
\draw (A) to[R,l_=$R$] (B) to[L,l=$L$] (C) to[C,l=$C$] (A);
\draw (O) to[R,l=$R$] (C);\draw (A) to[L,l=$L$] (O) to[C,l=$C$] (B);
\draw (A)--(0,-1.2) to[sV,l_=$V_0\cos\omega t$] (4,-1.2)--(B);
'''
D['3_52_1']=r'''
\draw (0,0)--(7,0);\node[left] at (0,0) {$B$};\node[left] at (0,2) {$A$};
\foreach \x in {0,2,4}{\draw (\x,2) to[C,l=$C$] (\x+2,2);\draw (\x+2,2) to[L,l=$L$] (\x+2,0);}
\draw (6,2)--(6.5,2);\node at (7,2) {$\cdots$};\node[fill=white] at (7,0) {$\cdots$};
'''
D['3_54_1']=r'''
\draw (0,0) to[sV,l=$V(t)$] (0,2.8) to[R,l=$R_1$] (3,2.8)--(5,2.8) to[R,l=$R_2$] (5,0)--(0,0);
\draw (3,2.8) to[C,l=$C$] (3,0);
'''
D['3_55_1']=r'''
\draw (0,0) to[C,l=$C_1$] (0,2.5) to[nos,l=$K$] (1.5,2.5) to[R,l=$R$] (3.2,2.5) to[L,l=$L$] (5,2.5) to[C,l=$C_2$] (5,0)--(0,0);
\draw (2.5,0) node[ground] {};\node[left] at (0,1.6) {$+Q_0$};\node[left] at (0,.9) {$-Q_0$};
'''
D['3_56_1']=r'''
\draw (0,2) to[L,l=$L$] (3,2)--(5,2);\draw (3,2) to[C,l=$C$] (3,0);\draw (0,0)--(5,0);
\draw[dim] (0,0)--node[left] {$U_{\rm in}$}(0,2);\draw[dim] (5,0)--node[right] {$U_{\rm out}$}(5,2);
'''
D['3_56_2']=r'''
\draw (0,0)--(7,0);\foreach \x in {0,2,4}{\draw (\x,2) to[L,l=$L$] (\x+2,2);\draw (\x+2,2) to[C,l=$C$] (\x+2,0);}\node at (7,2) {$\cdots$};\node[fill=white] at (7,0) {$\cdots$};
'''
D['3_57_1']=r'''
\draw (0,2.5) to[R,l=$R$] (2.5,2.5) to[R,l=$R$] (5,2.5);\draw (2.5,2.5) to[C,l=$C'$] (2.5,1.25) node[ground] {};
\draw (0,-.5) to[C,l_=$C$] (2.5,-.5) to[C,l_=$C$] (5,-.5);\draw (2.5,-.5) to[R,l=$R/2$] (2.5,-2) node[ground] {};
\draw (0,-.5)--(0,2.5) (5,-.5)--(5,2.5);\node[left] at (0,1) {$U_{\rm in}$};\node[right] at (5,1) {$U_{\rm out}$};
'''

D['4_01_1']=r'''
\coordinate (A) at (0,2.8);\coordinate (B) at (-1.7,0);\coordinate (C) at (1.7,0);\draw (A)--(B)--(C)--cycle;
\coordinate (P) at (-.85,1.4);\coordinate (Q) at (.8,1.48);\draw[->] (-2,1)--(P);\draw[->] (P)--(Q);\draw[->] (Q)--(2.2,1);
\draw[dashed] (-1.55,1.82)--(-.1,.98) (.05,1.02)--(1.5,1.9);\draw[dashed] (P)--(2.15,1.56);
\node at (0,2.25) {$A$};\node at (-1.25,1.2) {$i$};\node at (1.35,1.55) {$\delta$};
'''
D['4_02_1']=r'''
\coordinate (A) at (0,0);\coordinate (B) at (1.5,1.5);\coordinate (C) at (4.5,1.5);\coordinate (E) at (6,0);\coordinate (D) at (3,0);
\draw (A)--(B)--(C)--(E)--cycle (B)--(D)--(C);\draw[->] (-.5,.7)--(6.5,.7);
\node at (1.2,.3) {$n_1$};\node at (4.8,.3) {$n_1$};\node at (3,1.1) {$n_2$};\node at (3,.4) {$\alpha$};
\draw (1.3586,1.3586)--(1.5,1.2172)--(1.6414,1.3586);\draw (4.3586,1.3586)--(4.5,1.2172)--(4.6414,1.3586);
'''
D['4_07_1']=r'''
\draw (-2,0)--(2,0);\draw (-2,0)..controls(-1.1,1.25) and (1.1,1.25)..(2,0);
\node at (-1.15,.45) {$n$};\node at (.8,.4) {$\rho$};\node[above] at (-1.5,.65) {$R$};
\draw[dim] (-2,-.4)--node[fill=white] {$2a$}(2,-.4);\foreach \x in {-1.6,-.8,0,.8,1.6}\draw[->] (\x,-1.5)--(\x,-.7);
'''
D['4_08_1']=r'''
\draw (0,-1.8)..controls(-.8,-.7) and (-.8,.7)..(0,1.8)..controls(.8,.7) and (.8,-.7)..cycle;
\node at (0,0) {$n$};\node at (-1.3,0) {$n_1$};\node at (1.3,0) {$n_2$};\node[left] at (-.45,1) {$R_1$};\node[right] at (.45,1) {$R_2$};
'''
D['4_09_1']=r'''
\draw (-1,0)--(8,0);\fill (-.5,0) circle(1.5pt) node[above] {$S$};
\draw (1,-1.1)..controls(.6,-.4) and (.6,.4)..(1,1.1)..controls(1.4,.4) and (1.4,-.4)..cycle;
\draw (2.65,-1.1)--(2.65,-.35) (2.65,.35)--(2.65,1.1);\draw[dim] (2.65,-.35)--node[right] {$d$}(2.65,.35);
\draw (4,-1.1)..controls(4.3,-.4) and (4.3,.4)..(4,1.1)--(4.6,1.1)..controls(4.3,.4) and (4.3,-.4)..(4.6,-1.1)--cycle;
\draw[very thick] (7.6,-1.2)--(7.6,1.2);\foreach \x/\n in {1/L_1,2.65/P,4.3/L_2,7.6/Q}\node[above] at (\x,1.2) {$\n$};
\draw[dim] (-.5,-1.6)--node[below] {$u$}(1,-1.6);\draw[dim] (1,-2.1)--node[below] {$f$}(4.3,-2.1);\draw[dim] (4.3,-2.1)--node[below] {$f$}(7.6,-2.1);
'''
D['4_10_1']=r'''
\draw (-3,0)--(3,0);\draw[->] (-2.5,0)--(-2.5,.65) node[above] {$O$};\fill (-1.5,0) circle(1.5pt) node[above] {$F$};
\draw (0,-1.3)..controls(-.5,-.3) and (-.5,.3)..(0,1.3)..controls(.5,.3) and (.5,-.3)..cycle;\node[above] at (0,1.3) {$L$};
\draw[thick] (2.7,-1.3)..controls(3.1,-.5) and (3.1,.5)..(2.7,1.3);\node[above] at (2.7,1.3) {$M$};\draw (1,0)--node[above] {$R$}(2.8,1);
\draw[dim] (-2.5,-1.7)--node[below] {$u$}(0,-1.7);
'''
D['4_11_1']=r'''
\draw (0,0) circle(1.7);\draw (-2.3,0)--(2.3,0);\fill (-.95,0) circle(1.5pt) node[above] {$P$};\fill (0,0) circle(1.5pt) node[below] {$C$};
\draw[->] (-.95,0)--(1.05,1.34);\draw[->] (0,0)--node[above] {$R$}(1.7,0);\draw[dim] (-.95,-.6)--node[below] {$R/n$}(0,-.6);
'''
D['4_12_1']=r'''
\draw (-3,0)--(4,0);\fill (-2.6,0) circle(1.6pt) node[above] {$S$};\draw (0,-1.4)--(-.42,0)--(0,1.4)--cycle;\draw (3.5,-1.6)--(3.5,1.6);
\draw[dim] (-2.6,-1.85)--node[below] {$a$}(0,-1.85);\draw[dim] (0,-1.85)--node[below] {$b$}(3.5,-1.85);\node[left] at (-.1,.9) {$\alpha$};
'''
D['4_13_1']=r'''
\draw (-1.3,0)--(5,0);\fill (-.8,0) circle(1.5pt) node[above] {$S$};
\draw (1,0)--(1,1.4)..controls(1.5,.85) and (1.5,.35)..cycle;\draw (2.8,0)--(2.8,-1.4)..controls(3.3,-.85) and (3.3,-.35)..cycle;
\node[above] at (1,1.4) {$L_1$};\node[below] at (2.8,-1.4) {$L_2$};\draw[dim] (-.8,-.5)--node[below] {$f$}(1,-.5);\draw[dim] (1,-.5)--node[below] {$f$}(2.8,-.5);
'''
D['4_15_1']=r'''
\draw (-.8,0)--(.2,0);\fill (-.8,0) circle(1.5pt) node[left] {$S$};\draw (.2,-1)..controls(-.1,-.4) and (-.1,.4)..(.2,1)..controls(.5,.4) and (.5,-.4)..cycle;
\draw (4.8,-1)..controls(4.5,-.4) and (4.5,.4)..(4.8,1)..controls(5.1,.4) and (5.1,-.4)..cycle;\node[above] at (.2,1) {$L_1$};\node[above] at (4.8,1) {$L_2$};
\draw (1,.2)--(4.1,.2)--(4.1,1.1) (1,1.1)--(1,.45)--(3.8,.45)--(3.8,1.1);
\draw (1,-.2)--(4.1,-.2)--(4.1,-1.1) (1,-1.1)--(1,-.45)--(3.8,-.45)--(3.8,-1.1);
\draw[->] (1.4,.325)--node[above] {$u$}(3.4,.325);\draw[->] (1.4,-.325)--node[below] {$u$}(3.4,-.325);
\draw[dashed] (-.8,0)--(.2,.325)--(4.8,.325)--(5.8,0) (-.8,0)--(.2,-.325)--(4.8,-.325)--(5.8,0);\node[right] at (5.8,0) {$S'$};\draw[dim] (1,-1.4)--node[below] {$L$}(4.1,-1.4);
'''
D['4_20_1']=r'''
\foreach \x/\w/\n/\d in {0/.6/1/d,1/1.2/2/{2d},2.6/2.4/3/{4d}}{\draw (\x,0) rectangle (\x+\w,1.5);\node at (\x+\w/2,.75) {$C_\n$};\draw[dim] (\x,1.85)--node[above] {$\d$}(\x+\w,1.85);}
\foreach \x/\n in {-.15/1,.85/2,2.45/3,5.15/4}{\draw[very thick] (\x,-.1)--(\x,1.6);\node[below] at (\x,-.1) {$P_\n$};}
\draw[->] (-1.2,.75)--(-.3,.75);\draw[->] (5.3,.75)--(6.3,.75);\node[above] at (-.8,.8) {光线};\node[above] at (5.8,.8) {光线};
'''
D['4_20_2']=r'''
\draw[->] (0,0)--(0,2.6) node[above] {晶体光轴};\draw[->] (0,0)--(2,2) node[right,align=left] {偏振膜\ 透光轴};\draw (0,.8) arc(90:45:.8) node[midway,above] {$45^\circ$};
'''
D['5_17_1']=r'''
\draw (0,3)--(2.7,3) (1.3,1.8)--(4.1,1.8) (2.6,.8)--(5.3,.8) (2.6,0)--(5.3,0);
\node[right] at (2.7,3) {${}^{17}\mathrm N$};\node[right] at (4.1,1.8) {${}^{17}\mathrm O^*$};\node[right] at (5.3,.8) {${}^{16}\mathrm O^*$};\node[right] at (5.3,0) {${}^{16}\mathrm O$};
\draw[->] (1.2,3)--node[right] {$\beta^-$}(2,1.8);\draw[->] (2.1,1.8)--node[left] {$n$}(3.5,0);\draw[->] (3.3,1.8)--node[right] {$n'$}(4.1,.8);
'''
D['5_19_1']=r'''
\draw[dashed] (-2,0)--(5,0);\draw[->] (-1.7,0)--(-.7,0);\node[particle] at (-2,0) {};\node[below] at (-2,0) {${}^{4}\mathrm{He}$};\node[particle] at (0,0) {};\node[below left] at (0,0) {${}^{1}\mathrm H$};
\draw[->] (0,0)--(2,1.5);\draw[->] (0,0)--(4,-1.4);\draw[dashed] (2,1.5)--(4,-1.4);
\node[particle] at (2,1.5) {};\node[particle] at (4,-1.4) {};\fill (2.65,.56) circle(1pt) node[below right] {$C$};
\draw (.7,0) arc(0:36.87:.7) node[midway,right] {$\theta_L$};\draw (1.1,0) arc(0:-19.3:1.1) node[midway,right] {$\varphi_L$};\node[right] at (3.05,.9) {$\theta_C$};\node[right] at (3.3,-.15) {$\varphi_C$};
'''
D['6_22_1']=r'''
\draw (-1.5,0)--(-1.5,2)--(1.5,2)--(1.5,0)--cycle;\fill[cyan!7] (-1.45,.05) rectangle (1.45,1.4);\draw (-1.5,1.4)--(1.5,1.4);
\draw (-.3,.4)--(-.3,1.4)--(-.15,1.55)--(-.15,2.2)--(.15,2.2)--(.15,1.55)--(.3,1.4)--(.3,.4)--cycle;\draw (0,2.2)--(0,2.8);\node[above] at (0,3.1) {比重瓶细颈};
\draw[thick] (.8,.4)--(.8,2.7);\draw (.8,.3) circle(.12);\draw[<-] (.8,2.6)--(1.5,2.85) node[right] {温度计};\draw (-1,.3)--(-1,2.65);\node[left] at (-1,2.65) {搅拌器};
\draw (-1.6,-.15)--(1.6,-.15) (-1.1,-.15)--(-1.4,-.8) (1.1,-.15)--(1.4,-.8);\node[right] at (.4,.8) {比重瓶};
'''
D['7_18_1']=r'''
\draw (0,0)--(4,0);\foreach \x/\n in {0/1,2/2,4/3}{\draw (\x,0) to[R,l=$Z_\n$] (\x,-2.5);\node[pivot,label=below:{$\n$}] at (\x,-2.5) {};}
'''
D['7_20_1']=r'''
\coordinate (A) at (0,0);\coordinate (B) at (4,0);\coordinate (C) at (2,3);
\draw (A) to[R,l_=$Z_1$] (B) to[R,l_=$Z_2$] (C) to[R,l_=$Z_3$] (A);
\node[below left] at (A) {1};\node[below right] at (B) {2};\node[above] at (C) {3};
'''
D['7_23_1']=r'''
\draw[->] (-2.4,0)--(2.5,0) node[right] {$H$};\draw[->] (0,-2)--(0,2.2) node[above] {$B$};
\foreach \a in {1.8,1.25,.75,.35}{\draw[smooth] plot coordinates {(-\a,-\a) (-.45*\a,-.7*\a) (.5*\a,.1*\a) (\a,\a) (.45*\a,.7*\a) (-.5*\a,-.1*\a) (-\a,-\a)};}
\node[below right] at (0,0) {$O$};\draw[->] (1.8,1.8)--(1.4,1.6);\draw[->] (-1.8,-1.8)--(-1.4,-1.6);
'''
D['8_25_1']=r'''
\draw (-2.4,0)--(2.4,0);\fill[gray!8] (-2.4,-1.9) rectangle (2.4,0);\draw[dashed] (0,-2.1)--(0,2);
\draw[->] (-2,1.3)--(0,0);\draw[->] (0,0)--(2,1.3);\draw[->] (0,0)--(.8,-1.8);
\node[above] at (-1.5,1.1) {$I_i$};\node[above] at (1.5,1.1) {$I_r$};\node[right] at (.7,-1.4) {$I_t$};
\draw (0,.65) arc(90:147:.65) node[midway,above] {$\theta_i$};\draw (0,.95) arc(90:33:.95) node[midway,above] {$\theta_r$};\draw (0,-.65) arc(-90:-66:.65) node[midway,below] {$\theta_t$};
\node[left] at (-.7,-1.6) {样品折射率 $n$};
'''

D['31_2_1']=r'''
\draw (-2,-.7)--(2,-1) ( -2,.7)--(2,1);\draw (-2,0) ellipse(.25 and .7);\draw[pattern=north east lines] (2,0) ellipse(.35 and 1);
\draw (-1.6,-.3) rectangle (-.8,.3);\node at (-1.2,0) {枪};\node[right] at (2.4,.7) {荧屏};\draw[->] (-1,-1.5)--(2,-1.5) node[right] {$B$};
'''
D['31_2_2']=r'''
\draw (-1,-.65) rectangle (0,.65);\node[below] at (-.5,-.65) {电子枪};\draw (3.6,0) ellipse(.25 and .5);
\foreach \a in {-5,-2.5,0,2.5,5}\draw[->] (0,0)--(3.6,{3.6*tan(\a)});
\draw[dashed] (0,0)--(3.9,0);\node at (2.5,.5) {$5^\circ$};\node at (2.5,-.5) {$5^\circ$};\draw[dim] (0,-1.3)--node[below] {$D$}(3.6,-1.3);
'''
D['31_2_3']=r'''
\draw[very thick] (-2,-1.3)--(-2,1.3) (3,-1.3)--(3,1.3);\node[above] at (-2,1.3) {底片};\node[above] at (3,1.3) {底片};
\draw[very thick] (-1.1,.15)--(1.1,.15) (-1.1,-.15)--(1.1,-.15);\node[above] at (0,.2) {铜圆盘};
\draw[dim] (-1.5,-.15)--node[left] {$t$}(-1.5,.15);\draw[dim] (0,-.7)--node[below] {$\rho$}(1.1,-.7);\draw[dim] (1.1,-.7)--node[below] {$s$}(3,-.7);\draw[->] (-.8,-1.8)--(2,-1.8) node[right] {$B$};
'''
D['31_2_4']=r'''
\draw (0,0) circle(1.8);\draw (0,0) circle(.75);\draw[dashed] (0,0)--(1.8,0);\draw (0,0)--(1.45,1.06) (0,0)--(1.45,-1.06);
\node at (.95,.35) {$\varphi$};\node at (.95,-.35) {$\varphi$};\node at (0,.25) {圆盘};\node[above] at (1.2,1.4) {底片};
\draw[dim] (.75,-.1)--node[below] {$s$}(1.8,-.1);\draw[->] (-1.5,-2.3)--(1.5,-2.3) node[right] {$B$};
\draw[->] (2.6,0)--(2.6,1.1) node[above] {区域 A};\draw[->] (2.6,0)--(2.6,-1.1) node[below] {区域 B};\node[below] at (0,-1.8) {俯视图};
'''
D['31_2_5']=r'''
\draw (0,-.8) rectangle (6,.8);\draw (0,0)--(6,0);\draw[domain=0:180,samples=60] plot({\x/30},{.42*sin(\x)});\draw[domain=0:180,samples=60] plot({\x/30},{-.42*sin(\x)});
\foreach \x/\t in {0/0,3/90,6/180}{\draw (\x,.8)--(\x,1.1);\node[above] at (\x,1.1) {$\varphi=\t^\circ$};}
\draw[dim] (1.2,0)--node[right] {$y$}(1.2,.25);\draw[dim] (0,-1.1)--node[below] {$\varphi$}(1.2,-1.1);
'''
D['31_3_1']=r'''
\fill[gray!20] (-.1,-.4) rectangle (.1,.4);\draw[rod] (.1,0)--(2,0);\draw[rod] (2,-.1)--(2,-2.2);\fill[gray!20] (1.6,-2.4) rectangle (2.4,-2.2);
\draw (2.6,0)--(4,0);\node[draw,minimum width=1.2cm,minimum height=.5cm] at (4.6,0) {激光器};
\draw[thick] (1.8,-.2)--(2.2,.2);\draw[thick] (2.5,-.2)--(2.9,.2);\draw (2.7,0)--(2.7,-.85);\node[draw] at (2.7,-1.1) {光电管};
\draw[->] (.5,.4)--node[above] {$x$}(1.3,.4);\node[below] at (.9,0) {金属棒};\node[left] at (2,-1.5) {金属棒};\node[below] at (2,-2.5) {调节螺丝};\node[above] at (2.35,.4) {半镀银镜面};
'''
D['31_4_1']=r'''
\draw (0,0) rectangle (5,3);\node[above] at (2.5,3) {桌面};\draw[very thick] (4.3,.8)..controls(4.6,1.5) and (4.6,2.1)..(4.3,2.7);\node[right] at (4.5,2.7) {CDROM 光栅};
\draw (-1,2.4) circle(.42);\node[above] at (-1,2.9) {灯泡 A};\draw[->] (-.6,2.4)--(4.5,1.9);
\foreach \y in {.3,.55,.8}\draw[->] (4.5,1.9)--(1.3,\y);
\draw[fill=white,rotate around={-20:(1.3,.55)}] (1,.4) rectangle (1.6,.7);\node[below] at (1.3,.2) {光敏电阻};
\draw[dim] (.5,2.65)--node[above] {$10\,\mathrm{cm}$}(4.3,2.65);\draw[dashed] (1.3,.55)--(1.3,-.4);\node[below] at (1.3,-.4) {接欧姆表};\node at (3.5,1.3) {$\theta$};
'''
D['31_4_2']=r'''
\draw (0,2) rectangle (4,2.7);\draw[pattern=north east lines] (1.4,2.15) rectangle (2.6,2.55);\node[above] at (2,2.7) {CDROM 条};\node[right] at (4,2.35) {塑料条};
\draw (0,0) rectangle (1.3,1.5);\draw (.2,.25) rectangle (1.1,1.2);\node at (.65,.75) {$\mathrm{k}\Omega$};
\draw (2.5,.3) rectangle (3.7,1.5);\draw[fill=black] (2.5,0) rectangle (3.7,.3);\draw[fill=gray!15] (2.85,1.4) rectangle (3.35,1.7);\node[right] at (3.8,1.55) {光敏电阻};\node[right] at (3.8,.15) {磁性座};
\draw (.6,0)--(.6,-.25)--(3.1,-.25)--(3.1,.2);
'''
D['31_4_3']=r'''
\begin{scope}[x=.0018cm,y=.035cm]
\draw[->] (0,0)--(3650,0) node[right] {$T/\mathrm K$};\draw[->] (0,0)--(0,125) node[above] {$\rho/(\mu\Omega\cdot\mathrm{cm})$};
\foreach \x in {0,500,...,3500}{\draw (\x,0)--(\x,-2);\node[below,font=\scriptsize] at (\x,-2) {$\x$};}
\foreach \y in {20,40,...,120}{\draw (0,\y)--(-35,\y);\node[left,font=\scriptsize] at (-35,\y) {$\y$};}
% Axis-calibrated readings of the supplied curve, not invented measurements.
\draw[thick,smooth] plot coordinates {(300,5.6)(500,10.3)(750,17.1)(1000,24.2)(1250,32.1)(1500,40.2)(1750,48)(2000,56.1)(2250,64.8)(2500,73.4)(2750,82.3)(3000,91)(3250,99.4)(3500,107.1)};
\fill (300,5.6) circle(1pt);\draw[->] (650,22)--(300,5.6);\node[above] at (650,22) {$(300,5.6)$};
\end{scope}
'''
D['31_4_4']=r'''
\draw (0,0)--(0,4.4);\foreach \y/\n in {0/0,.7/2,1.4/4,2.1/6,2.8/8,3.5/10,4.2/12}{\draw (-.08,\y)--(.08,\y);\node[left] at (0,\y) {$\n\,\mathrm V$};}\node[above] at (0,4.4) {交流电源};
\draw (0,0)--(4.8,0) (0,2.1)--(4.8,2.1) to[vR] (4.8,.8) to[lamp,l_={灯泡 C}] (2.8,.8)--(2.8,0);
\draw (0,.7)--(1.6,.7) to[lamp,l={灯泡 B}] (1.6,0);\draw[dashed] (1.6,.35)--(2.8,.8);\node[below] at (3.5,-.3) {交叠观察灯丝};
'''

def planck_chart(temperatures,ymax):
    import math
    # Planck law; a single common arbitrary intensity unit reproduces the
    # source's relative scale. Lambda is measured in micrometres here.
    anchor=1/(.8**5*math.expm1(14388/(.8*2500)))
    s=r'\begin{scope}[x=7cm,y='+str(3.6/ymax)+r'cm]'+'\n'
    s+=r'\draw[->] (0,0)--(.88,0) node[right] {$\lambda/\mu\mathrm m$};\draw[->] (0,0)--(0,'+str(ymax*1.08)+r') node[above] {相对辐射强度};'+'\n'
    for x in [0,.2,.4,.6,.8]:s+=f'\\draw ({x},0)--({x},{-ymax*.015});\\node[below,font=\\scriptsize] at ({x},{-ymax*.015}) {{$ {x:g} $}};\n'
    for y in range(0,ymax+1,ymax//5):s+=f'\\draw (0,{y})--(-.01,{y});\\node[left,font=\\scriptsize] at (-.01,{y}) {{$ {y} $}};\n'
    for temp,style in zip(temperatures,['solid','dashed','densely dotted']):
        pts=[]
        for k in range(8,161):
            lam=k*.005;y=950/(lam**5*math.expm1(14388/(lam*temp)))/anchor
            pts.append(f'({lam:.3f},{y:.4f})')
        s+='\\draw['+style+'] plot coordinates {'+' '.join(pts)+'};\n'
        y=950/(.8**5*math.expm1(14388/(.8*temp)))/anchor
        s+=f'\\node[above left,font=\\scriptsize] at (.8,{y}) {{$ {temp}\\,\\mathrm K $}};\n'
    return s+r'\end{scope}'
D['31_4_5']=planck_chart([2000,2250,2500],1000)
D['31_4_6']=planck_chart([2750,3000,3250],5000)

D['32_1_1']=r'''
\draw[->] (-1.2,0)--(5,0);\node[above] at (-.9,0) {$v_0$};
\foreach \x in {0,.7,3.4,4.1}{\draw[very thick] (\x,-.2)--(\x,-.8) (\x,.2)--(\x,.8);}
\draw (0,-.8)--(0,-1.8) to[sV] (.7,-1.8)--(.7,-.8);\draw (3.4,-.8)--(3.4,-1.8) to[sV] (4.1,-1.8)--(4.1,-.8);
\draw[->,dashed] (1.1,-1.8)--(3,-1.8);\node[fill=white] at (2.05,-1.8) {相移器};\node[above] at (.35,.8) {输入腔};\node[above] at (3.75,.8) {输出腔};
\draw[dim] (0,1.2)--node[above] {$a$}(.7,1.2);\draw[dim] (.7,1.2)--node[above] {$b$}(3.4,1.2);\draw[dim] (3.4,1.2)--node[above] {$a$}(4.1,1.2);
'''
D['32_1_2']=r'''
\draw (0,0) to[battery1,l=$V_i$] (0,1.2) to[nos] (0,2.5) to[vR,l=$R$] (2.5,2.5)--(5,2.5)--(5,0)--(0,0);
\draw (3.5,2.5) to[C,l=$C$] (3.5,0);\draw (2.2,2.5)--(2.2,1.5) (2.2,1)--(2.2,0);\draw[fill=white] (2.2,1.5) circle(.04) (2.2,1) circle(.04);\node[right] at (2.2,1.25) {SG};\draw[dim] (5.5,0)--node[right] {$V_0$}(5.5,2.5);
'''
D['32_1_3']=r'''
\draw[->] (0,0)--(5.3,0) node[right] {$t$};\draw[->] (0,0)--(0,2.4) node[above] {$V'_0$};\draw[dashed] (0,1.7)--(5,1.7);\node[left] at (0,1.7) {$V_i$};
\draw[thick] (0,1.7)--(1.4,0)--(1.4,1.7)--(2.8,0)--(2.8,1.7)--(4.2,0)--(4.2,1.7);
'''
D['32_2_1']=r'''
\coordinate (T) at (0,-2);\node at (T) {\Large $\boldsymbol\top$};\node[below] at (0,-2.3) {望远镜};
\foreach \x/\r in {-1.5/.11,-.55/.055,.55/.055,1.5/.11}{\draw (\x,1.4) circle(\r);\draw[dashed] (T)--(\x,1.4);}
\draw[dashed] (-1.5,1.4)--(1.5,1.4);\node[above] at (-1.5,1.55) {I};\node[above] at (-.55,1.55) {II};\node[above] at (.55,1.55) {I};\node[above] at (1.5,1.55) {II};
\draw (-.37,-1.1) arc(112:68:.97);\node at (0,-.85) {$\Delta\theta$};\node[right] at (2,1) {$\circ$ 寻常星};\node[right] at (2,.4) {$\cdot$ 中子星};\node at (0,.7) {$\Delta\varphi'$};
'''
D['32_2_2']=r'''
\draw[dashed] (0,0) ellipse(1.7 and 2.2);\fill (0,-.8) circle(1.3pt) node[right] {$M$};\node[particle,label=above:{$m_0$}] at (0,2.2) {};\draw[->] (0,2.2)--(0,1.3) node[right] {$v_0$};
\draw[->,dashed] (0,2.2)..controls(-1.2,1.6) and (-1.6,.8)..(-1.7,0) node[left] {$dm$};\draw (0,-.8)--node[right] {$r_1$}(-.8,-2.2);
\draw[dim] (1,2.2)--node[right] {$r_0$}(1,-.8);\draw[dashed] (0,2.2)--(1,2.2) (0,-.8)--(1,-.8);
'''
D['32_3_1']=r'''
\draw (0,0)--(4,0)--(4,1.5)--(0,1.5)--cycle (0,1.5)--(.7,2.1)--(4.7,2.1)--(4,1.5) (4.7,2.1)--(4.7,.6)--(4,0);
\fill[gray!20] (1.5,0) rectangle (2.5,1.5);\draw[->] (.3,.7)--(1.3,.7) node[midway,above] {$v$};
\foreach \x in {1.5,2,2.5}\draw[->] (\x,-.8)--(\x,2.7);\node[below] at (2,-.8) {$B$};
\draw[dim] (1.5,-.4)--node[below] {$L$}(2.5,-.4);\draw[dim] (5.1,.6)--node[right] {$h$}(5.1,2.1);\draw[dim] (0,1.9)--node[above] {$w$}(.7,2.5);
'''
D['32_4_1']=r'''
\draw[->] (-2.6,0)--(2.8,0) node[right] {$x$};\draw[->] (0,0)--(0,3.7) node[above] {$y$};\draw (-2.1,0)--(-2.1,2.9) (2.1,0)--(2.1,2.9);
\draw[thick,domain=-2.1:2.1,samples=60] plot(\x,{.8+.3*\x*\x});\draw[dashed] (-2.1,1.45)--(2.1,1.45);\node[left] at (-2.1,1.45) {$h_0$};
\fill (0,.8) circle(1pt) node[below left] {$V(0,y_0)$};\fill (0,1.633) circle(1pt) node[above left] {$F(0,y_0+C)$};
\coordinate (P) at (1.4,1.388);\fill (P) circle(1pt) node[right] {$P(x,y)$};\draw (.7,.8)--(2.1,1.976);\node[right] at (1.9,1.85) {$\theta$};
\draw[dim] (0,-.4)--node[below] {$R$}(2.1,-.4);\draw[->] (.3,3.2) arc(0:300:.3 and .12) node[right] {$\omega$};
'''
D['32_4_2']=r'''
\draw (-1.5,0)--(-1.5,1.4) (1.5,0)--(1.5,1.4);\draw (0,0) ellipse(1.5 and .35) (0,1.4) ellipse(1.5 and .35);\draw[fill=cyan!8] (0,.8) ellipse(1.5 and .35);\draw[dashed] (0,-.7)--(0,3.4);
\draw[fill=gray!10] (-2,2.3)--(1.9,2.3)--(2.3,2.7)--(-1.6,2.7)--cycle;\node[right] at (2.3,2.7) {2：透明屏};
\node[draw] at (0,3.1) {1：激光笔};\draw[->] (0,2.9)--(.7,.9);\draw[->] (.7,.9)--(1.4,2.4);
\draw[fill=gray!20] (-.7,-.55) rectangle (.7,-.4);\draw[->] (.4,-.8) arc(0:300:.4 and .12);\node[right] at (.7,-.55) {6：转台};
\node[left] at (-1.6,.5) {3：甘油杯};\draw[dim] (2.5,.8)--node[right] {$H$}(2.5,2.4);\draw[dim] (0,-.15)--node[below] {$R$}(1.5,-.15);\node[left] at (-1.5,1.1) {$h_0$};
'''
D['32_4_3']=r'''
\draw (0,0) circle(1.6);\draw[fill=gray!12] (-.07,-1.3) rectangle (.07,1.3);\node[right] at (.15,.2) {2：光栅};
\draw[->] (2.6,0)--(.1,0);\draw[rounded corners] (2.6,-.12) rectangle (3.7,.12);\node[above] at (3.1,.25) {3：激光笔};
\draw[dashed] (-1.6,0)--(1.6,0) (0,-1.6)--(0,1.6);\draw[->] (0,0)--(-1.35,.86);\draw[->] (0,0)--(-1.35,-.86);\node at (-.6,.25) {$\alpha_m$};\node[above] at (-.9,1.5) {1：容器边缘};\node[below] at (.8,-1.4) {$R$};\node[right] at (1.3,1.3) {4：液体 $n$};
'''
D['33_1_1']=r'''
\draw[->] (-2.5,0)--(2.7,0) node[right] {$x$};\draw[->] (0,0)--(0,-3.2) node[below] {$t$};\node[above] at (0,.15) {天线（探测器）位置};
\draw[thick,domain=-2.2:2.2,samples=70] plot(\x,{-sqrt(1+\x*\x)});\draw[dashed] (-2.4,-1)--(0,-1);\node[left] at (-2.4,-1) {$t_{\min}=100\,\mathrm{ns}$};
'''
D['33_2_1']=r'''
\draw (-2,0)..controls(-.7,1.1) and (1.5,.9)..(2,0)..controls(.7,-.9) and (-1.5,-.7)..cycle;\node[above right] at (1,1) {捕食者};
\draw (-.5,0)--(-.5,.55) to[R,l=$R_d$] (1,.55)--(1,0);\draw[dashed] (-.5,0)--(1,0);\node[pivot] at (-.5,0) {};\node[pivot] at (1,0) {};\draw[dim] (-.5,-.35)--node[below] {$l_d$}(1,-.35);
'''
D['33_2_2']=r'''
\draw (-2,0)..controls(-.7,1) and (1.5,.8)..(2,0)..controls(.7,-.8) and (-1.5,-.6)..cycle;\node[above right] at (1,.8) {猎物};
\draw[dashed] (-2.5,0)--(2.5,0);\node[pivot,label=above:{$-$}] at (-1,0) {};\node[pivot,label=above:{$+$}] at (1,0) {};\draw[dim] (-1,-.45)--node[below] {$l_s$}(1,-.45);
'''
D['33_2_3']=r'''
\draw (0,0) to[battery1,l=$V$] (0,2.5) to[R,l=$R_w$] (3.6,2.5) to[R,l=$R_d$] (3.6,0)--(0,0);\draw[dim] (4.2,0)--node[right] {$V_d$}(4.2,2.5);
'''
D['33_3_1']=r'''
\draw (0,0)--(5,0)--(0,3.1);\begin{scope}[shift={(1.1845,2.7775)},rotate=-31.8]
\draw (-.25,.5) rectangle (3.25,.7);\draw (0,0)--(0,.5) (3,0)--(3,.5);\draw (0,0) circle(.35) (3,0) circle(.35);\node[above] at (1.5,.7) {$m_1$};\node[below] at (0,-.35) {后轮 $m_2$};\node[below] at (3,-.35) {前轮 $m_3$};\draw[dim] (3.8,0)--node[right] {$h$}(3.8,.5);
\draw[dim] (-.25,1.35)--node[above] {$L$}(3.25,1.35);\draw[dim] (0,-.8)--node[below] {$2l$}(3,-.8);\draw[dim] (-.6,.5)--node[left] {$t$}(-.6,.7);
\end{scope}\draw (4.1,0) arc(180:148:.9) node[midway,left] {$\theta$};
'''
D['33_3_2']=r'''
\draw (0,0) circle(1.6) (0,0) circle(1.25);\foreach \a in {0,45,...,315}\draw (0,0)--(\a:1.25);
\draw[->] (0,0)--node[right] {$R_i$}(70:1.25);\draw[->] (0,0)--node[below] {$R_o$}(20:1.6);
'''

D['34_1_1']=r'''
\coordinate (O) at (0,0);\coordinate (A) at (0,1.3);\coordinate (Q) at (-.836,.996);\coordinate (P) at (-2.1,-.06);
\draw (O) circle(1.3);\draw[->] (0,-1.6)--(0,2.2) node[above] {$x$};\draw[dashed] (0,0)--(1.3,0);\node[right] at (.5,0) {$R$};
\draw (-3,1.3)--(A);\node[particle,label=below:{$m$}] at (-3,1.3) {};\draw[dim] (-3,1.75)--node[above] {$L$}(0,1.75);
\draw[dashed] (O)--(Q);\draw[thick] (Q)--node[below right] {$s$}(P);\node[particle,label=below:{$P$}] at (P) {};\node[above left] at (Q) {$Q$};\node[above right] at (A) {$A$};\node[below right] at (O) {$O$};
\draw[->] (Q)--(-1.35,.56) node[above left] {$\hat{\mathbf t}$};\draw[->] (Q)--(-1.25,1.48) node[left] {$\hat{\mathbf r}$};\draw (0,.55) arc(90:130:.55) node[midway,above] {$\theta$};\draw[->] (-3,.4)--(-3,-.4) node[below] {$g$};
'''
D['34_1_2']=r'''
\draw (0,0) circle(1.2);\draw[dashed] (0,0)--(0,1.2) (0,0)--(1.2,0);\draw (-3.6,1.2)--(0,1.2);\node[particle,label=below:{$m$}] at (-3.6,1.2) {};
\draw (1.2,0)--(1.2,-1.7);\node[block] at (1.2,-1.95) {$M$};\node[above] at (0,1.2) {$A$};\node[below left] at (0,0) {$O$};\draw (0,0)--node[above] {$R$}(-.85,.85);\node at (-.2,.65) {$\theta$};
\draw[dim] (-3.6,1.8)--node[above] {$L$}(0,1.8);
'''
D['34_2_1']=r'''
\draw (0,0)--(4,0)--(4,1)--(0,1)--cycle (0,1)--(.7,1.6)--(4.7,1.6)--(4,1) (4.7,1.6)--(4.7,.6)--(4,0);
\draw[dashed] (0,0)--(.7,.6)--(4.7,.6) (.7,.6)--(.7,1.6);\draw[->] (0,.5)--(-1,.5) node[left] {$F$};\draw[->] (4.35,.8)--(5.4,.8) node[right] {$F$};
\draw[->] (-.7,-.4)--(5,-.4) node[right] {$x$};\draw[->] (0,0)--(0,2.3) node[above] {$z$};\draw[->] (0,0)--(1.2,1.05) node[above] {$y$};
\draw[dim] (0,-.8)--node[below] {$l$}(4,-.8);\draw[dim] (4,-1.2)--node[below] {$\Delta l$}(4.7,-1.2);\draw[->] (3.4,2)--(4.3,1) node[midway,right] {$A$};
'''
D['34_2_2']=r'''
\draw[fill=gray!30] (0,-.45) rectangle (1.7,.45);\draw (1.7,-.45)--(5.1,-.45) (1.7,.45)--(5.1,.45);\draw[->] (-.8,0)--(0,0) node[midway,above] {$p$};
\draw[->] (1.7,.9)--(2.7,.9) node[right] {$u$};\node[below] at (.85,-.45) {压缩};\node[below] at (3.5,-.45) {无应力};\draw[->] (0,-1)--(5.2,-1) node[right] {$x$};\node[below] at (0,-1) {$0$};\node[right] at (5.2,-1) {$\infty$};
'''
D['34_2_3']=r'''
\draw (0,1.3) rectangle (4,2.1);\draw[thick] (2.1,1.3)--(2.1,2.1);\draw[dim] (0,2.4)--node[above] {$x$}(2.1,2.4);\node[right] at (4.1,1.7) {无应力};
\draw (0,-.9) rectangle (4,-.1);\draw[dashed] (2.1,-1.2)--(2.1,2.4);\draw[thick] (3,-.9)--(3,-.1);\draw[dim] (2.1,-1.25)--node[below] {$\xi$}(3,-1.25);
\draw[->] (1,-.5)--(2.5,-.5) node[above] {$p$};\draw[->] (3,-.5)--(3.7,-.5) node[above] {$v$};\node[right] at (4.1,-.5) {波动};
'''
D['34_2_4']=r'''
\draw (0,0)--(3.6,0)--(3.6,.7)--(0,.7)--cycle (0,.7)--(.8,1.3)--(4.4,1.3)--(3.6,.7) (4.4,1.3)--(4.4,.6)--(3.6,0);
\draw (1.8,1)--(1.8,2)--(5.4,2) to[nos,l=$K$] (6.4,2) to[sV,l=$V(t)$] (6.4,-.7)--(1.8,-.7)--(1.8,0);
\draw[dim] (0,-.5)--node[below] {$b$}(3.6,-.5);\draw[dim] (-.5,0)--node[left] {$h$}(-.5,.7);\node[right] at (4.3,.9) {$w$};
\draw[->] (-.5,-.3)--(4.6,-.3) node[right] {$x$};\draw[->] (0,0)--(0,2.2) node[above] {$z$};\draw[->] (0,0)--(1.4,1.4) node[above] {$y$};
'''
D['34_2_5']=r'''
\draw[fill=gray!15] (-2,-.35) rectangle (2,.35);\draw[very thick] (-1.7,.4)--(1.7,.4) (-1.7,-.4)--(1.7,-.4);
\draw (0,.4)--(0,1.2)--(2.7,1.2) (0,-.4)--(0,-1)--(2.7,-1);\node at (2.5,0) {电极引线};\node[above left] at (-1.2,.4) {石英};
\draw[dim] (-2,1.7)--node[above] {$b/2$}(0,1.7);\draw[dim] (0,1.7)--node[above] {$b/2$}(2,1.7);\draw[dim] (-2.5,-.35)--node[left] {$h$}(-2.5,.35);
\draw[->] (-2.4,-1.5)--(-1.4,-1.5) node[right] {$x$};\draw[->] (-2.4,-1.5)--(-2.4,-.6) node[above] {$z$};
'''
D['34_3_1']=r'''
\draw (-1.8,0)--(1.8,0);\draw (1.8,0) arc(0:180:1.8);\draw[->] (0,-1.7)--(0,2.3) node[above] {$z$};\draw[dashed] (0,0)--node[above] {$R$}(1.35,1.19);\node at (-.8,.65) {$n$};\node[above right] at (.75,1.75) {玻璃半球};
\foreach \x in {-.45,0,.45}\draw[->] (\x,-1.8)--(\x,-.05);\draw[dashed] (-.45,-1.8)--(-.45,0) (.45,-1.8)--(.45,0);\draw[dim] (-.45,-2)--node[below] {$2\delta$}(.45,-2);
\draw[->] (-2.3,-.5)--(-2.3,-1.3) node[below] {$g$};\node[right] at (.65,-1) {激光束};
'''
D['34_4_1']=r'''
\draw[rounded corners] (0,0) rectangle (3.4,4.6);\draw (.4,3.5) rectangle (3,4.2);\node at (1.7,3.85) {数字显示屏};\node at (1.7,3.1) {DC / AC};
\draw (1.7,2.1) circle(.65);\draw[->,thick] (1.7,2.1)--(2.1,2.6);\node[below] at (1.7,1.4) {功能与量程};
\foreach \x/\t in {.6/{mA},1.7/{COM},2.8/{V$\Omega$}}{\draw (\x,.55) circle(.12);\node[below] at (\x,.35) {\t};}
'''
D['34_4_2']=r'''
\draw[rounded corners] (0,0) rectangle (7,3.2);\draw (.4,2) rectangle (2.8,2.8);\node at (1.6,2.4) {频率显示};\node at (4.8,2.7) {频率范围};
\foreach \x in {3.5,4.1,...,6.5}\draw (\x,2) rectangle +(0.4,.3);
\foreach \x/\t in {1/{粗调频率},2.9/{细调频率},4.8/{输出振幅}}{\draw (\x,1.3) circle(.28);\draw (\x,1.3)--+(60:.25);\node[below,font=\scriptsize] at (\x,.9) {\t};}
\draw (6.3,1.3) circle(.12);\node[below,font=\scriptsize] at (6.3,.9) {输出};\draw (.4,.15) rectangle (.8,.4);\node[right,font=\scriptsize] at (.8,.27) {电源开关};\node[font=\scriptsize] at (4.8,.27) {波形选择（方波）};
'''
D['34_4_3']=r'''
\draw (0,0) rectangle (6,.25);\foreach \x/\t in {1/{LD},5/{PD}}{\draw (\x-.45,.25) rectangle (\x+.45,.7);\draw (\x-.1,.7) rectangle (\x+.1,1.1);\node[draw,minimum width=1cm,minimum height=.6cm] at (\x,1.4) {\t};}
\draw[->,dashed] (1.55,1.4)--(4.45,1.4);\node[below] at (3,0) {光具座};
'''
D['34_4_4']=r'''
\draw (0,0) to[battery1,l=$3\,\mathrm V$] (0,2.3) to[vR,l=$100\,\Omega$] (2,2.3) to[ammeter] (3.6,2.3) to[led] (3.6,0)--(0,0);
\draw (6,2.3) to[photodiode] (6,0)--(8,0) to[voltmeter] (8,2.3)--(6,2.3);\draw[->,dashed] (4.35,1.3)--(5.35,1.3);\node[below] at (3.6,.55) {LD};\node[below] at (6,.55) {PD};\draw[->] (1.7,1.8)--(2.5,1.8) node[midway,below] {$I$};
'''
D['34_4_5']=r'''
\draw (0,0) rectangle (6,.25);\foreach \x/\t in {.8/{LD},3/{P},5.2/{PD}}{\draw (\x-.4,.25) rectangle (\x+.4,.7);\draw (\x-.08,.7) rectangle (\x+.08,1.1);\node[draw,minimum width=.85cm,minimum height=.6cm] at (\x,1.4) {\t};}
\draw[->,dashed] (1.3,1.4)--(2.5,1.4);\draw[->,dashed] (3.5,1.4)--(4.7,1.4);
'''
D['34_4_6']=r'''
\fill[blue!5] (0,0) rectangle (.6,2.7);\fill[blue!5] (2.3,0) rectangle (2.9,2.7);\fill[gray!30] (.6,0) rectangle (.7,2.7);\fill[gray!30] (2.2,0) rectangle (2.3,2.7);
\fill[pattern=north east lines] (.7,0) rectangle (.85,2.7);\fill[pattern=north east lines] (2.05,0) rectangle (2.2,2.7);\draw (0,0) rectangle (2.9,2.7);
\foreach \x in {.6,.7,.85,2.05,2.2,2.3}\draw (\x,0)--(\x,2.7);
\foreach \x in {1,1.25,1.5,1.75,1.95}\foreach \y in {.3,.8,1.3,1.8,2.3}\draw (\x,\y)--++(0,.23);
\draw[<-] (.25,1)--(-.7,.8) node[left] {玻璃层};\draw[<-] (2.65,1.5)--(3.5,1.5) node[right] {玻璃层};
\draw[<-] (.65,.3)--(.4,-.55) node[below] {ITO 电极};\draw[<-] (2.25,.3)--(2.8,-.55) node[below] {ITO 电极};
\draw[<-] (.78,2.2)--(.4,3.2) node[above] {PI 导向膜};\draw[<-] (2.12,2.2)--(2.6,3.2) node[above] {PI 导向膜};\node[below] at (1.45,-.05) {液晶层};
'''
D['34_4_7']=r'''
\draw[->] (-.8,0)--(6.3,0) node[right] {传播方向};
\foreach \x/\name in {0/{起偏镜},5.1/{检偏镜}}{\draw (\x,-1)--(\x+.35,-.75)--(\x+.35,1.25)--(\x,1)--cycle;\node[below] at (\x,-1.2) {\name};}
\draw[<->,thick] (.15,-.7)--(.15,.7);\draw[<->,thick] (4.8,-.3)--(5.8,.3);
\draw (1,-1)--(4.3,-1)--(4.65,-.7)--(4.65,1.3)--(1.35,1.3)--(1,1)--cycle;\draw (1,-1)--(1,1)--(4.3,1)--(4.3,-1) (4.3,1)--(4.65,1.3);
\foreach \i in {0,...,10}{\pgfmathsetmacro{\x}{1.3+.26*\i}\pgfmathsetmacro{\a}{90-9*\i}\draw[thick] ({\x-.25*cos(\a)},{-.65*sin(\a)})--({\x+.25*cos(\a)},{.65*sin(\a)});}
\node[above] at (2.8,1.55) {$90^\circ$ 扭转液晶分子};\node[below] at (2.8,-1.4) {两端 PI 导向膜互相垂直};
'''
D['34_4_8']=r'''
\draw (0,-1)--(3.2,-1)--(3.2,1)--(0,1)--cycle (0,1)--(.6,1.4)--(3.8,1.4)--(3.2,1) (3.8,1.4)--(3.8,-.6)--(3.2,-1);
\draw[<->,thick] (-.7,-.8)--(-.7,.8);\node[below] at (-.7,-1.1) {起偏镜};\draw[<->,thick] (4.4,-.8)--(4.4,.8);\node[below] at (4.4,-1.1) {检偏镜};
\draw[->] (-1.5,0)--(0,0);\draw[->] (0,0)--(3.8,0);\draw[<->] (.4,-.7)--(.4,.7);\draw[<->] (2.8,-.3)--(3.6,.3);\node at (1.8,.5) {$\mathbf E$};\node[above] at (1.8,1.65) {$90^\circ$ TN-LC};\node[below] at (1.8,-1.4) {NB：起偏镜与检偏镜透光轴平行};
'''
D['34_4_9']=r'''
\foreach \x in {0,4.5}{\draw[fill=blue!4] (\x,-1)--(\x+.3,-.8)--(\x+.3,1.2)--(\x,1)--cycle;}
\draw[->] (.4,0)--(4.4,0);
\foreach \x in {.8,1.3,...,4}\draw[thick] (\x,-.45)--(\x,.45);\node[above] at (2.5,1.2) {两侧 PI 导向方向平行};\node[below] at (2.5,-1.1) {液晶分子平行排列};
'''
D['34_4_10']=r'''
\draw[->] (-.5,-.4)--(5.2,2.1);\draw (0,0) ellipse(.55 and .3);\draw[<->] (0,-.8)--(0,.9);\node[below] at (0,-.9) {起偏镜};
\begin{scope}[shift={(2.5,1)},rotate=-30]\draw[fill=blue!4] (-.7,-.8) rectangle (.7,.8);\draw[<->] (0,-.65)--(0,.65);\draw[dashed] (0,-1.3)--(0,1.3);\node[right] at (.7,0) {$d$};\end{scope}
\draw[dashed] (2.5,.3)--(2.5,2.6);\draw (2.5,2) arc(90:60:1) node[midway,above] {$\theta$};\node[above left] at (1.8,2.4) {平行取向液晶盒};\node[below] at (2.5,-.3) {$V_{\rm AC}$};
\draw (4.5,1.9) ellipse(.55 and .3);\draw[<->] (4.5,1.2)--(4.5,2.8) node[above] {$T_{\parallel}$};\draw[<->] (3.8,1.6)--(5.2,2.2) node[right] {$T_{\perp}$};\node[below] at (4.5,1.25) {检偏镜};
'''

def write():
    report=json.loads((ROOT/'extract_report.json').read_text(encoding='utf-8'))
    expected={Path(f).stem[4:]:f for q in report['questions'] for f in q['figures']}
    for key,body in D.items():
        assert key in expected,key
        path=ROOT/expected[key]
        path.write_text('% Semantic TikZ reconstruction: '+key+'\n'+
          '\\begin{tikzpicture}[>=Latex,line width=.65pt,font=\\small]\n'+body+
          '\n\\end{tikzpicture}\n',encoding='utf-8')
    missing=sorted(set(expected)-D.keys())
    if missing:raise ValueError('Missing semantic diagrams: '+', '.join(missing))
    print(f'Redrawn {len(D)}/{len(expected)} semantic TikZ diagrams.')

if __name__=='__main__':write()
