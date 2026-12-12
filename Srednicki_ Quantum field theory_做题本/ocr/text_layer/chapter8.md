# Chapter 8: The path integral for free-field theory

## Problem 8-1

Starting with eq. (8.11), verify eq. (8.12).

## Problem 8-2

Starting with eq. (8.11), verify eq. (8.13).

## Problem 8-3

Starting with eq. (8.13), verify eq. (8.12). Note that the time derivatives in the Klein--Gordon wave operator can act on either the field (which obeys the Klein--Gordon equation) or the time-ordering step functions.

## Problem 8-4

Use eqs. (3.19), (3.29), and (5.3) (and its hermitian conjugate) to verify the last line of eq. (8.15).

## Problem 8-5

The retarded and advanced Green's functions for the Klein--Gordon wave operator satisfy $\Delta_{\mathrm{ret}}(x-y)=0$ for $x^0\ge y^0$ and $\Delta_{\mathrm{adv}}(x-y)=0$ for $x^0\le y^0$. Find the pole prescriptions on the right-hand side of eq. (8.11) that yield these Green's functions.

## Problem 8-6

Let $Z_0(J)=\exp iW_0(J)$, and evaluate the real and imaginary parts of $W_0(J)$.

## Problem 8-7

Repeat the analysis of this section for the complex scalar field that was introduced in problem 3.5, and further studied in problem 5.1. Write your source term in the form $J^\dagger\varphi+J\varphi^\dagger$, and find an explicit formula, analogous to eq. (8.10), for $Z_0(J^\dagger,J)$. Write down the appropriate generalization of eq. (8.14), and use it to compute $\langle0|T\varphi(x_1)\varphi(x_2)|0\rangle$, $\langle0|T\varphi^\dagger(x_1)\varphi(x_2)|0\rangle$, and $\langle0|T\varphi^\dagger(x_1)\varphi^\dagger(x_2)|0\rangle$. Then verify your results by using the method of problem 8.4. Finally, give the appropriate generalization of eq. (8.17).

## Problem 8-8

A harmonic oscillator (in units with $m=\hbar=1$) has a ground-state wave function $\langle q|0\rangle\propto e^{-\omega q^2/2}$. Now consider a real scalar field $\varphi(x)$, and define a field eigenstate $|A\rangle$ that obeys
\[
\varphi(\vec{x},0)|A\rangle=A(\vec{x})|A\rangle,\qquad\text{(8.18)}
\]
where the function $A(\vec{x})$ is everywhere real. For a free-field theory specified by the hamiltonian of eq. (8.1), Show that the ground-state wave functional is
\[
\langle A|0\rangle\propto\exp\left[-\frac12\int\frac{d^3k}{(2\pi)^3}\,\omega(\vec{k})\widetilde A(\vec{k})\widetilde A(-\vec{k})\right],\qquad\text{(8.19)}
\]
where $\widetilde A(\vec{k})\equiv\int d^3x\,e^{-i\vec{k}\cdot\vec{x}}A(\vec{x})$ and $\omega(\vec{k})\equiv(\vec{k}^{\,2}+m^2)^{1/2}$.
