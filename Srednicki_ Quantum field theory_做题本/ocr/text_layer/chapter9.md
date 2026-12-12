# Chapter 9: The path integral for interacting field theory

## Problem 9-1

Compute the symmetry factor for each diagram in fig. 9.13. (You can then check your answers by consulting the earlier figures.)
\begin{center}\input{figures/chapter9/fig_9_13.tex}\par\small Figure 9.13. All connected diagrams without tadpoles with $E\le4$ and $V\le4$.\end{center}

## Problem 9-2

Consider a real scalar field with $\mathcal{L}=\mathcal{L}_0+\mathcal{L}_1$, where
\[
\begin{aligned}
\mathcal{L}_0&=-\frac12\partial^\mu\varphi\partial_\mu\varphi-\frac12m^2\varphi^2,\\
\mathcal{L}_1&=-\frac1{24}Z_\lambda\lambda\varphi^4+\mathcal{L}_{\mathrm{ct}},\\
\mathcal{L}_{\mathrm{ct}}&=-\frac12(Z_\varphi-1)\partial^\mu\varphi\partial_\mu\varphi-\frac12(Z_m-1)m^2\varphi^2.
\end{aligned}
\]
a) What kind of vertex appears in the diagrams for this theory (that is, how many line segments does it join?), and what is the associated vertex factor?
\par b) Ignoring the counterterms, draw all the connected diagrams with $1\le E\le4$ and $0\le V\le2$, and find their symmetry factors.
\par c) Explain why we did not have to include a counterterm linear in $\varphi$ to cancel tadpoles.

## Problem 9-3

Consider a complex scalar field (see problems 3.5, 5.1, and 8.7) with $\mathcal{L}=\mathcal{L}_0+\mathcal{L}_1$, where
\[
\begin{aligned}
\mathcal{L}_0&=-\partial^\mu\varphi^\dagger\partial_\mu\varphi-m^2\varphi^\dagger\varphi,\\
\mathcal{L}_1&=-\frac14Z_\lambda\lambda(\varphi^\dagger\varphi)^2+\mathcal{L}_{\mathrm{ct}},\\
\mathcal{L}_{\mathrm{ct}}&=-(Z_\varphi-1)\partial^\mu\varphi^\dagger\partial_\mu\varphi-(Z_m-1)m^2\varphi^\dagger\varphi.
\end{aligned}
\]
This theory has two kinds of sources, $J$ and $J^\dagger$, and so we need a way to tell which is which when we draw the diagrams. Rather than labeling the source blobs with a $J$ or $J^\dagger$, we will indicate which is which by putting an arrow on the attached propagator that points towards the source if it is a $J^\dagger$, and away from the source if it is a $J$.
\par a) What kind of vertex appears in the diagrams for this theory, and what is the associated vertex factor? Hint: your answer should involve those arrows!
\par b) Ignoring the counterterms, draw all the connected diagrams with $1\le E\le4$ and $0\le V\le2$, and find their symmetry factors. Hint: the arrows are important!

## Problem 9-4

\begingroup\small
\setlength{\parskip}{1pt}
\setlength{\abovedisplayskip}{2pt}
\setlength{\belowdisplayskip}{2pt}
\setlength{\abovedisplayshortskip}{2pt}
\setlength{\belowdisplayshortskip}{2pt}
Consider the integral
\[
\exp W(g,J)\equiv\frac1{\sqrt{2\pi}}\int_{-\infty}^{+\infty}dx\,\exp\left[-\frac12x^2+\frac16gx^3+Jx\right].\qquad\text{(9.27)}
\]
This integral does not converge, but it can be used to generate a joint power series in $g$ and $J$,
\[
W(g,J)=\sum_{V=0}^\infty\sum_{E=0}^\infty C_{V,E}\,g^VJ^E.\qquad\text{(9.28)}
\]
a) Show that
\[C_{V,E}=\sum_I\frac1{S_I},\qquad\text{(9.29)}\]
where the sum is over all connected Feynman diagrams with $E$ sources and $V$ three-point vertices, and $S_I$ is the symmetry factor for each diagram.
\par b) Use eqs. (9.27) and (9.28) to compute $C_{V,E}$ for $V\le4$ and $E\le5$. (This is most easily done with a symbolic manipulation program like Mathematica.) Verify that the symmetry factors given in figs. 9.1--9.11 satisfy the sum rule of eq. (9.29).
\par c) Now consider $W(g,J+Y)$, with $Y$ fixed by the ``no tadpole'' condition
\[
\left.\frac{\partial}{\partial J}W(g,J+Y)\right|_{J=0}=0.\qquad\text{(9.30)}
\]
Then write
\[
W(g,J+Y)=\sum_{V=0}^\infty\sum_{E=0}^\infty\widetilde C_{V,E}\,g^VJ^E.\qquad\text{(9.31)}
\]
Show that
\[\widetilde C_{V,E}=\sum_I\frac1{S_I},\qquad\text{(9.32)}\]
where the sum is over all connected Feynman diagrams with $E$ sources and $V$ three-point vertices and no tadpoles, and $S_I$ is the symmetry factor for each diagram.
\par d) Let $Y=a_1g+a_3g^3+\ldots$, and use eq. (9.30) to determine $a_1$ and $a_3$. Compute $\widetilde C_{V,E}$ for $V\le4$ and $E\le4$. Verify that the symmetry factors for the diagrams in fig. (9.13) satisfy the sum rule of eq. (9.32).
\par\smallskip\noindent
\begin{minipage}[t]{.64\linewidth}\vspace{0pt}\centering
\resizebox{\linewidth}{!}{\input{figures/chapter9/fig_9_1_11.tex}}
\end{minipage}\hfill
\begin{minipage}[t]{.34\linewidth}\vspace{0pt}\centering
\resizebox{\linewidth}{!}{\input{figures/chapter9/fig_9_13.tex}}
\par\footnotesize Figure 9.13.
\end{minipage}
\par\endgroup

## Problem 9-5

\begingroup\fontsize{9.2}{10.5}\selectfont
\setlength{\parskip}{1pt}
\setlength{\abovedisplayskip}{2pt}
\setlength{\belowdisplayskip}{2pt}
\setlength{\abovedisplayshortskip}{2pt}
\setlength{\belowdisplayshortskip}{2pt}
\textit{The interaction picture.} In this problem, we will derive a formula for $\langle0|T\varphi(x_n)\ldots\varphi(x_1)|0\rangle$ without using path integrals. Suppose we have a hamiltonian density $\mathcal{H}=\mathcal{H}_0+\mathcal{H}_1$, where $\mathcal{H}_0=\tfrac12\Pi^2+\tfrac12(\vec{\nabla}\varphi)^2+\tfrac12m^2\varphi^2$, and $\mathcal{H}_1$ is a function of $\Pi(\vec{x},0)$ and $\varphi(\vec{x},0)$ and their spatial derivatives. (It should be chosen to preserve Lorentz invariance, but we will not be concerned with this issue.) We add a constant to $H$ so that $H|0\rangle=0$. Let $|\emptyset\rangle$ be the ground state of $H_0$, with a constant added to $H_0$ so that $H_0|\emptyset\rangle=0$. ($H_1$ is then defined as $H-H_0$.) The Heisenberg-picture field is
\[\varphi(\vec{x},t)\equiv e^{iHt}\varphi(\vec{x},0)e^{-iHt}.\qquad\text{(9.33)}\]
We now define the interaction-picture field
\[\varphi_I(\vec{x},t)\equiv e^{iH_0t}\varphi(\vec{x},0)e^{-iH_0t}.\qquad\text{(9.34)}\]
a) Show that $\varphi_I(x)$ obeys the Klein--Gordon equation, and hence is a free field.
\par b) Show that $\varphi(x)=U^\dagger(t)\varphi_I(x)U(t)$, where $U(t)\equiv e^{iH_0t}e^{-iHt}$ is unitary.
\par c) Show that $U(t)$ obeys the differential equation $i\frac{d}{dt}U(t)=H_I(t)U(t)$, where $H_I(t)=e^{iH_0t}H_1e^{-iH_0t}$ is the interaction hamiltonian in the interaction picture, and the boundary condition $U(0)=1$.
\par d) If $H_1$ is specified by a particular function of the Schr\"odinger-picture fields $\Pi(\vec{x},0)$ and $\varphi(\vec{x},0)$, show that $H_I(t)$ is given by the same function of the interaction-picture fields $\Pi_I(\vec{x},t)$ and $\varphi_I(\vec{x},t)$.
\par e) Show that, for $t>0$,
\[U(t)=T\exp\left[-i\int_0^t dt'\,H_I(t')\right]\qquad\text{(9.35)}\]
obeys the differential equation and boundary condition of part (c). What is the comparable expression for $t<0$? Hint: you may need to define a new ordering symbol.
\par f) Define $U(t_2,t_1)\equiv U(t_2)U^\dagger(t_1)$. Show that, for $t_2>t_1$,
\[U(t_2,t_1)=T\exp\left[-i\int_{t_1}^{t_2}dt'\,H_I(t')\right].\qquad\text{(9.36)}\]
What is the comparable expression for $t_1>t_2$?
\par g) For any time ordering, show that $U(t_3,t_1)=U(t_3,t_2)U(t_2,t_1)$ and that $U^\dagger(t_1,t_2)=U(t_2,t_1)$.
\par h) Show that
\[
\begin{aligned}
\varphi(x_n)\ldots\varphi(x_1)={}&U^\dagger(t_n,0)\varphi_I(x_n)U(t_n,t_{n-1})\varphi_I(x_{n-1})\\
&\ldots U(t_2,t_1)\varphi_I(x_1)U(t_1,0).
\end{aligned}\qquad\text{(9.37)}
\]
i) Show that $U^\dagger(t_n,0)=U^\dagger(\infty,0)U(\infty,t_n)$ and also that $U(t_1,0)=U(t_1,-\infty)U(-\infty,0)$.
\par j) Replace $H_0$ with $(1-i\epsilon)H_0$, and show that $\langle0|U^\dagger(\infty,0)=\langle0|\emptyset\rangle\langle\emptyset|$ and that $U(-\infty,0)|0\rangle=|\emptyset\rangle\langle\emptyset|0\rangle$.
\par k) Show that
\[
\begin{aligned}
\langle0|\varphi(x_n)\ldots\varphi(x_1)|0\rangle={}&\langle\emptyset|U(\infty,t_n)\varphi_I(x_n)U(t_n,t_{n-1})\varphi_I(x_{n-1})\ldots\\
&U(t_2,t_1)\varphi_I(x_1)U(t_1,-\infty)|\emptyset\rangle\times|\langle\emptyset|0\rangle|^2.
\end{aligned}\quad\text{(9.38)}
\]
l) Show that
\[
\begin{aligned}
\langle0|T\varphi(x_n)\ldots\varphi(x_1)|0\rangle={}&\langle\emptyset|T\varphi_I(x_n)\ldots\varphi_I(x_1)e^{-i\int d^4x\,\mathcal{H}_I(x)}|\emptyset\rangle\\
&\times|\langle\emptyset|0\rangle|^2.
\end{aligned}\quad\text{(9.39)}
\]
m) Show that
\[|\langle\emptyset|0\rangle|^2=1/\langle\emptyset|Te^{-i\int d^4x\,\mathcal{H}_I(x)}|\emptyset\rangle.\qquad\text{(9.40)}\]
Thus we have
\[
\langle0|T\varphi(x_n)\ldots\varphi(x_1)|0\rangle=\frac{\langle\emptyset|T\varphi_I(x_n)\ldots\varphi_I(x_1)e^{-i\int d^4x\,\mathcal{H}_I(x)}|\emptyset\rangle}{\langle\emptyset|Te^{-i\int d^4x\,\mathcal{H}_I(x)}|\emptyset\rangle}.\quad\text{(9.41)}
\]
We can now Taylor expand the exponentials on the right-hand side of eq. (9.41), and use free-field theory to compute the resulting correlation functions.
\endgroup
