# Chapter 3: Canonical quantization of scalar fields

## Problem 3-1

Derive eq. (3.29) from eqs. (3.21), (3.24).

## Problem 3-2

Use the commutation relations, eq. (3.29), to show explicitly that a state of the form
\[
|\vec{k}_1\ldots\vec{k}_n\rangle\equiv a^\dagger(\vec{k}_1)\ldots a^\dagger(\vec{k}_n)|0\rangle\qquad\text{(3.33)}
\]
is an eigenstate of the hamiltonian, eq. (3.30), with eigenvalue $\omega_1+\ldots+\omega_n$. The vacuum $|0\rangle$ is annihilated by $a(\vec{k})$, $a(\vec{k})|0\rangle=0$, and we take $\Omega_0=E_0$ in eq. (3.30).

## Problem 3-3

Use $U(\Lambda)^{-1}\varphi(x)U(\Lambda)=\varphi(\Lambda^{-1}x)$ to show that
\[
\begin{aligned}
U(\Lambda)^{-1}a(\vec{k})U(\Lambda)&=a(\Lambda^{-1}\vec{k}),\\
U(\Lambda)^{-1}a^\dagger(\vec{k})U(\Lambda)&=a^\dagger(\Lambda^{-1}\vec{k}),
\end{aligned}\qquad\text{(3.34)}
\]
and hence that
\[
U(\Lambda)|\vec{k}_1\ldots\vec{k}_n\rangle=|\Lambda\vec{k}_1\ldots\Lambda\vec{k}_n\rangle,\qquad\text{(3.35)}
\]
where $|\vec{k}_1\ldots\vec{k}_n\rangle=a^\dagger(\vec{k}_1)\ldots a^\dagger(\vec{k}_n)|0\rangle$ is a state of $n$ particles with momenta $\vec{k}_1,\ldots,\vec{k}_n$.

## Problem 3-4

Recall that $T(a)^{-1}\varphi(x)T(a)=\varphi(x-a)$, where $T(a)\equiv\exp(-iP^\mu a_\mu)$ is the spacetime translation operator, and $P^0$ is identified as the hamiltonian $H$.
\par a) Let $a^\mu$ be infinitesimal, and derive an expression for $[P^\mu,\varphi(x)]$.
\par b) Show that the time component of your result is equivalent to the Heisenberg equation of motion $\dot\varphi=i[H,\varphi]$.
\par c) For a free field, use the Heisenberg equation to derive the Klein--Gordon equation.
\par d) Define a spatial momentum operator
\[
\vec{P}\equiv-\int d^3x\,\Pi(x)\vec{\nabla}\varphi(x).\qquad\text{(3.36)}
\]
Use the canonical commutation relations to show that $\vec{P}$ obeys the relation you derived in part (a).
\par e) Express $\vec{P}$ in terms of $a(\vec{k})$ and $a^\dagger(\vec{k})$.

## Problem 3-5

Consider a complex (that is, nonhermitian) scalar field $\varphi$ with lagrangian density
\[
\mathcal{L}=-\partial^\mu\varphi^\dagger\partial_\mu\varphi-m^2\varphi^\dagger\varphi+\Omega_0.\qquad\text{(3.37)}
\]
a) Show that $\varphi$ obeys the Klein--Gordon equation.
\par b) Treat $\varphi$ and $\varphi^\dagger$ as independent fields, and find the conjugate momentum for each. Compute the hamiltonian density in terms of these conjugate momenta and the fields themselves (but not their time derivatives).
\par c) Write the mode expansion of $\varphi$ as
\[
\varphi(x)=\int\widetilde{d k}\,[a(\vec{k})e^{ikx}+b^\dagger(\vec{k})e^{-ikx}].\qquad\text{(3.38)}
\]
Express $a(\vec{k})$ and $b(\vec{k})$ in terms of $\varphi$ and $\varphi^\dagger$ and their time derivatives.
\par d) Assuming canonical commutation relations for the fields and their conjugate momenta, find the commutation relations obeyed by $a(\vec{k})$ and $b(\vec{k})$ and their hermitian conjugates.
\par e) Express the hamiltonian in terms of $a(\vec{k})$ and $b(\vec{k})$ and their hermitian conjugates. What value must $\Omega_0$ have in order for the ground state to have zero energy?
