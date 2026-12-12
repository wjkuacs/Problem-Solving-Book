# Chapter 84: Spontaneous breaking of gauge symmetries

## Problem 84-1

Conside a theory with gauge group $\mathrm{SU}(N)$, with a real scalar field $\Phi$ in the adjoint representation, and potential
\[
V(\Phi)=\frac12m^2\operatorname{Tr}\Phi^2+\frac14\lambda_1\operatorname{Tr}\Phi^4+\frac14\lambda_2(\operatorname{Tr}\Phi^2)^2.
\qquad\text{(84.17)}
\]
This is the most general potential consistent with $\mathrm{SU}(N)$ symmetry and a $\mathbb Z_2$ symmetry $\Phi\leftrightarrow-\Phi$, which we impose to keep things simple. We assume $m^2<0$. We can work in a basis in which $\Phi=v\operatorname{diag}(\alpha_1,\ldots,\alpha_N)$, with the constraints $\sum_i\alpha_i=0$ and $\sum_i\alpha_i^2=1$.
\begin{enumerate}[label=\alph*)]
\item Extremize $V(\Phi)$ with respect to $v$. Solve for $v$, and plug your result back into $V(\Phi)$. You should find
\[
V(\Phi)=\frac{-\frac14(m^2)^2}{\lambda_1A(\alpha)+\lambda_2B(\alpha)},
\qquad\text{(84.18)}
\]
where $A(\alpha)$ and $B(\alpha)$ are functions of $\alpha_i$.
\item Show that $\lambda_1A(\alpha)+\lambda_2B(\alpha)$ must be everywhere positive in order for the potential to be bounded below.
\item Show that the absolute mimimum of the potential (assuming that it is bounded below) occurs at the absolute minimum of $\lambda_1A(\alpha)+\lambda_2B(\alpha)$.
\item Show that, at any extremum of the potential, the $\alpha_i$ take on at most three different values. Hint: impose the constraints with Lagrange multipliers.
\item Show that, for $\lambda_1>0$ and $\lambda_2>0$, at the absolute minimum of $V(\Phi)$ the unbroken symmetry group is $\mathrm{SU}(N_+)\times\mathrm{SU}(N_-)\times\mathrm{U}(1)$, where $N_+=N_-=\frac12N$ if $N$ is even, and $N_\pm=\frac12(N\pm1)$ if $N$ is odd.
\end{enumerate}
