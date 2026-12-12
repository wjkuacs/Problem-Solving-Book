# Chapter 92: Solitons and monopoles

## Problem 92-1

Derrick's theorem says that, in a theory with scalar fields only, there are no solitons localized in more than one dimension. To prove this, consider a theory in $D$ space dimensions with a set of real scalar fields $\phi_i$; any complex scalar fields are written as a pair of real ones. The lagrangian is $\mathcal L=-\frac12\partial^\mu\phi_i\partial_\mu\phi_i-V(\phi_i)$, with $V(\phi_i)\geq0$. Suppose we have a soliton solution $\phi_i(\vec x)$; its energy is $E=T+U$, where $T=\frac12\int d^Dx\,(\nabla\phi_i)^2$ and $U=\int d^Dx\,V(\phi_i)$.
\begin{enumerate}[label=\alph*)]
\item Now consider $\phi_i(\vec x/\alpha)$, where $\alpha$ is a positive real number. Show that, for this field configuration, the energy is $E(\alpha)=\alpha^{D-2}T+\alpha^DU$.
\item Argue that we must have $E'(1)=0$.
\item Use this to prove the theorem.
\end{enumerate}

## Problem 92-2

The winding number $n$ for a map from $S^1\to S^1$ is given by eq. (92.11), where $U^\dagger U=1$. We will prove that $n$ is invariant under an infinitesimal deformation of $U$. Since any smooth deformation can be made by compounding infinitesimal ones, this will prove that $n$ is invariant under any smooth deformation.
\begin{enumerate}[label=\alph*)]
\item Consider an infinitesimal deformation of $U$, $U\to U+\delta U$. Show that $\delta U^\dagger=-U^{\dagger2}\delta U$.
\item Use this result to show that $\delta(U\partial_\varphi U^\dagger)=-\partial_\varphi(U^\dagger\delta U)$.
\item Use this to show that $\delta n=0$.
\end{enumerate}

## Problem 92-3

Show that if $U_n(\varphi)$ and $U_k(\varphi)$ are maps from $S^1\to S^1$ with winding numbers $n$ and $k$, then $U_n(\varphi)U_k(\varphi)$ is a map with winding number $n+k$. Hint: consider smoothly deforming $U_n(\varphi)$ to equal one for $0\leq\varphi\leq\pi$. How should $U_k(\varphi)$ be deformed?

## Problem 92-4

Verify the statements made about the solutions to eqs. (92.30) and (92.31) in the limit of large and small $\rho$.

## Problem 92-5

Use eq. (92.35) to compute the winding number for the map specified by
\[
\hat\phi=(\sin\theta\cos n\varphi,\sin\theta\sin n\varphi,\cos\theta).
\]

## Problem 92-6

The winding number $n$ for a map from $S^2\to S^2$ is given by eq. (92.35), where $\hat\phi^a\hat\phi^a=1$. We will prove that $n$ is invariant under an infinitesimal deformation of $\hat\phi$. Since any smooth deformation can be made by compounding infinitesimal ones, this will prove that $n$ is invariant under any smooth deformation.
\begin{enumerate}[label=\alph*)]
\item Consider an infinitesimal deformation of $\hat\phi$, $\hat\phi\to\hat\phi+\delta\hat\phi$. Show that $\hat\phi\cdot\delta\hat\phi=0$ and that $\hat\phi\cdot\partial_i\hat\phi=0$.
\item Use these results to show that $\varepsilon^{abc}\delta\hat\phi^a\partial_i\hat\phi^b\partial_j\hat\phi^c=0$.
\item Use this to show that $\delta n=0$.
\end{enumerate}
