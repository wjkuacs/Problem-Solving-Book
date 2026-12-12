# Chapter 93: Instantons and theta vacua

## Problem 93-1

Show that any $2\times2$ special unitary matrix $U$ can be written in the form $U=a_4+i\vec a\cdot\vec\sigma$, where $a_4$ and the three-vector $\vec a$ are real, and $\vec a^{\,2}+a_4^2=1$.

## Problem 93-2

Verify that a state of the form of eq. (93.7) is an eigenstate of any hamiltonian with matrix elements of the form $\langle n'|H|n\rangle=f(n'-n)$.

## Problem 93-3

The winding number $n$ for a map from $S^3\to S^3$ is given by eq. (93.3), where $U^\dagger U=1$. We will prove that $n$ is invariant under an infinitesimal deformation of $U$. Since any smooth deformation can be made by compounding infinitesimal ones, this will prove that $n$ is invariant under any smooth deformation.
\begin{enumerate}[label=\alph*)]
\item Consider an infinitesimal deformation of $U$, $U\to U+\delta U$. Show that $\delta U^\dagger=-U^\dagger\delta UU^\dagger$, and hence that $\delta(U\partial_kU^\dagger)=-U\partial_k(U^\dagger\delta U)U^\dagger$.
\item Show that
\[
\delta n=-\frac3{24\pi^2}\int d^3x\,\varepsilon^{ijk}\operatorname{Tr}[(U\partial_iU^\dagger)(U\partial_jU^\dagger)\delta(U\partial_kU^\dagger)].
\qquad\text{(93.45)}
\]
Plug in your result from part (a), and integrate $\partial_k$ by parts. Show that the resulting integrand vanishes. Hint: make repeated use of $U\partial_iU^\dagger=-\partial_iUU^\dagger$, and the antisymmetry of $\varepsilon^{ijk}$.
\end{enumerate}

## Problem 93-4

Show that if $U_n(\vec x)$ and $U_k(\vec x)$ are maps from $S^3\to S^3$ with winding numbers $n$ and $k$, then $U_n(\vec x)U_k(\vec x)$ is a map with winding number $n+k$. Hint: consider smoothly deforming $U_n(\vec x)$ to equal one for $x_3<0$. How should $U_k(\vec x)$ be deformed?

## Problem 93-5

Use eq. (93.16) to compute the winding number for the map given in eq. (93.29), and for a generalization where $\varphi$ is replaced by $n\varphi$.

## Problem 93-6

Use eq. (93.16) to compute the winding number for $U^n$, where $U$ is the map given in eq. (93.29). Hint: first show that $U$ can be written in the form $U=\exp[i\vec\chi\cdot\vec\sigma]$, where $\vec\chi$ is a three-vector that you should specify. Is your result in accord with the theorem of problem 93.4?
