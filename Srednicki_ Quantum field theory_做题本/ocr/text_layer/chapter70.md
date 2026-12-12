# Chapter 70: Group representations

## Problem 70-1

Verify eq. (70.10).

## Problem 70-2

\begin{enumerate}[label=\alph*)]
\item Use eqs. (70.12) and (70.26) to compute $T(\mathrm{A})$ for $\mathrm{SU}(N)$.
\item For $\mathrm{SU}(2)$, the adjoint representation is specified by $(T_{\mathrm{A}}^a)^{bc}=-i\varepsilon^{abc}$. Use this to compute $T(\mathrm{A})$ explicitly for $\mathrm{SU}(2)$. Does your result agree with part (a)?
\item Consider the $\mathrm{SU}(2)$ \emph{subgroup} of $\mathrm{SU}(N)$ that acts on the first two components of the fundamental representation of $\mathrm{SU}(N)$. Under this $\mathrm{SU}(2)$ subgroup, the $\mathrm{N}$ of $\mathrm{SU}(N)$ transforms as $\mathrm{2}\oplus(N-2)\mathrm{1}$s. Using eq. (70.26), figure out how the adjoint representation of $\mathrm{SU}(N)$ transforms under this $\mathrm{SU}(2)$ subgroup.
\item Use your results from parts (b) and (c) to compute $T(\mathrm{A})$ for $\mathrm{SU}(N)$. Does your result agree with part (a)?
\end{enumerate}

## Problem 70-3

\begin{enumerate}[label=\alph*)]
\item Consider the $\mathrm{SO}(3)$ subgroup of $\mathrm{SO}(N)$ that acts on the first three components of the fundamental representation of $\mathrm{SO}(N)$. Under this $\mathrm{SO}(3)$ subgroup, the $\mathrm{N}$ of $\mathrm{SO}(N)$ transforms as $\mathrm{3}\oplus(N-3)\mathrm{1}$s. Using eq. (70.29), work out how the adjoint representation of $\mathrm{SO}(N)$ transforms under this $\mathrm{SO}(3)$ subgroup.
\item Use your results from part (a) and from problem 70.2 to compute $T(\mathrm{A})$ for $\mathrm{SO}(N)$.
\end{enumerate}

## Problem 70-4

\begin{enumerate}[label=\alph*)]
\item For $\mathrm{SU}(N)$, we have
\[
\mathrm{N}\otimes\mathrm{N}=\mathcal{A}_{\mathrm{A}}\oplus\mathcal{S}_{\mathrm{S}},\qquad\text{(70.37)}
\]
where $\mathcal{A}$ corresponds to a field with two antisymmetric fundamental $\mathrm{SU}(N)$ indices, $\varphi_{ij}=-\varphi_{ji}$, and $\mathcal{S}$ corresponds to a field with two symmetric fundamental $\mathrm{SU}(N)$ indices, $\varphi_{ij}=+\varphi_{ji}$. Compute $D(\mathcal{A})$ and $D(\mathcal{S})$.
\item By considering an $\mathrm{SU}(2)$ subgroup of $\mathrm{SU}(N)$, compute $T(\mathcal{A})$ and $T(\mathcal{S})$.
\item For $\mathrm{SU}(3)$, show that $\mathcal{A}=\overline{\mathrm{3}}$.
\item By considering an $\mathrm{SU}(3)$ subgroup of $\mathrm{SU}(N)$, compute $A(\mathcal{A})$ and $A(\mathcal{S})$.
\end{enumerate}

## Problem 70-5

Consider a field $\varphi_i$ in the representation $\mathrm{R}_1$ and a field $\chi_I$ in the representation $\mathrm{R}_2$. Their product $\varphi_i\chi_I$ is then in the direct product representation $\mathrm{R}_1\otimes\mathrm{R}_2$, with generator matrices given by eq. (70.13).
\begin{enumerate}[label=\alph*)]
\item Prove the distribution rule for the covariant derivative,
\[
[D_\mu(\varphi\chi)]_{iI}=(D_\mu\varphi)_i\chi_I+\varphi_i(D_\mu\chi)_I.\qquad\text{(70.38)}
\]
\item Consider a field $\varphi_i$ in the complex representation $\mathrm{R}$. Show that
\[
\partial_\mu(\varphi^{\dagger i}\varphi_i)=(D_\mu\varphi^\dagger)^i\varphi_i+\varphi^{\dagger i}(D_\mu\varphi)_i.\qquad\text{(70.39)}
\]
Explain why this is a special case of eq. (70.38).
\end{enumerate}

## Problem 70-6

The field strength in Yang-Mills theory is in the adjoint representation, and so its covariant derivative is
\[
(D_\rho F_{\mu\nu})^a=\partial_\rho F^a_{\mu\nu}-igA_\rho^c(T_{\mathrm{A}}^c)^{ab}F^b_{\mu\nu}.\qquad\text{(70.40)}
\]
Prove the Bianchi identity,
\[
(D_\mu F_{\nu\rho})^a+(D_\nu F_{\rho\mu})^a+(D_\rho F_{\mu\nu})^a=0.\qquad\text{(70.41)}
\]
