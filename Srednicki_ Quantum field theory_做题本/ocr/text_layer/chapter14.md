# Chapter 14: Loop corrections to the propagator

## Problem 14-1

Derive a generalization of Feynman's formula,
\[
\frac{1}{A_1^{\alpha_1}\cdots A_n^{\alpha_n}}
=\frac{\Gamma\!\left(\sum_i\alpha_i\right)}{\prod_i\Gamma(\alpha_i)}
\frac{1}{(n-1)!}\int dF_n\,
\frac{\prod_i x_i^{\alpha_i-1}}{\left(\sum_i x_iA_i\right)^{\sum_i\alpha_i}}.
\qquad\text{(14.49)}
\]
Hint: start with
\[
\frac{\Gamma(\alpha)}{A^\alpha}=\int_0^\infty dt\,t^{\alpha-1}e^{-At},
\qquad\text{(14.50)}
\]
which defines the gamma function. Put an index on $A$, $\alpha$, and $t$, and take the product. Then multiply on the right-hand side by
\[
1=\int_0^\infty ds\,\delta\!\left(s-\sum_i t_i\right).
\qquad\text{(14.51)}
\]
Make the change of variable $t_i=sx_i$, and carry out the integral over $s$.

## Problem 14-2

Verify eq.\ (14.23).

## Problem 14-3

a) Show that
\[
\int d^dq\,q^\mu f(q^2)=0,
\qquad\text{(14.52)}
\]
\[
\int d^dq\,q^\mu q^\nu f(q^2)=C_2\,g^{\mu\nu}\int d^dq\,q^2 f(q^2),
\qquad\text{(14.53)}
\]
and evaluate the constant $C_2$ in terms of $d$. Hint: use Lorentz symmetry to argue for the general structure, and evaluate $C_2$ by contracting with $g_{\mu\nu}$.

b) Similarly evaluate $\int d^dq\,q^\mu q^\nu q^\rho q^\sigma f(q^2)$.

## Problem 14-4

Compute the values of $\kappa_A$ and $\kappa_B$.

## Problem 14-5

Compute the $O(\lambda)$ correction to the propagator in $\phi^4$ theory (see problem 9.2), and compute the $O(\lambda)$ terms in $A$ and $B$.

## Problem 14-6

Repeat problem 14.5 for the theory of problem 9.3.

## Problem 14-7

\textit{Renormalization of the anharmonic oscillator.} Consider an anharmonic oscillator, specified by the lagrangian
\[
L=\frac12 Z\dot q^2-\frac12 Z_\omega\omega^2q^2-Z_\lambda\lambda\omega^3q^4.
\qquad\text{(14.54)}
\]
We set $\hbar=1$ and $m=1$; $\lambda$ is then dimensionless.

a) Find the hamiltonian $H$ corresponding to $L$. Write it as $H=H_0+H_1$, where $H_0=\frac12 P^2+\frac12\omega^2Q^2$, and $[Q,P]=i$.

b) Let $|0\rangle$ and $|1\rangle$ be the ground and first excited states of $H_0$, and let $|\Omega\rangle$ and $|I\rangle$ be the ground and first excited states of $H$. (We take all these eigenstates to have unit norm.) We define $\omega$ to be the excitation energy of $H$, $\omega\equiv E_I-E_\Omega$. We normalize the position operator $Q$ by setting $\langle I|Q|\Omega\rangle=\langle1|Q|0\rangle=(2\omega)^{-1/2}$. Finally, to make things mathematically simpler, we set $Z_\lambda$ equal to one, rather than using a more physically motivated definition. Write $Z=1+A$ and $Z_\omega=1+B$, where $A=\kappa_A\lambda+O(\lambda^2)$ and $B=\kappa_B\lambda+O(\lambda^2)$. Use Rayleigh--Schr\"odinger perturbation theory to compute the $O(\lambda)$ corrections to the unperturbed energy eigenvalues and eigenstates.

c) Find the numerical values of $\kappa_A$ and $\kappa_B$ that yield $\omega=E_I-E_\Omega$ and $\langle I|Q|\Omega\rangle=(2\omega)^{-1/2}$.

d) Now think of the lagrangian of eq.\ (14.54) as specifying a quantum field theory in $d=1$ dimensions. Compute the $O(\lambda)$ correction to the propagator. Fix $\kappa_A$ and $\kappa_B$ by requiring the propagator to have a pole at $k^2=-\omega^2$ with residue one. Do your results agree with those of part (c)? Should they?
