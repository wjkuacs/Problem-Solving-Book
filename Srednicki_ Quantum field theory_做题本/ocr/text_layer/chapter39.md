# Chapter 39: Canonical quantization of spinor fields II

## Problem 39-1

Verify eq. (39.24).

## Problem 39-2

Use $[\Psi(x),M^{\mu\nu}]=-i(x^\mu\partial^\nu-x^\nu\partial^\mu)\Psi(x)+S^{\mu\nu}\Psi(x)$, plus whatever spinor identities you need, to show that
\[
\begin{aligned}
J_z b_s^\dagger(p\hat{\vec z})|0\rangle&=\frac12s\,b_s^\dagger(p\hat{\vec z})|0\rangle,\\
J_z d_s^\dagger(p\hat{\vec z})|0\rangle&=\frac12s\,d_s^\dagger(p\hat{\vec z})|0\rangle,\qquad\text{(39.38)}
\end{aligned}
\]
where $\vec p=p\hat{\vec z}$ is the three-momentum, and $\hat{\vec z}$ is a unit vector in the $z$ direction.

## Problem 39-3

Show that
\[
\begin{aligned}
U(\Lambda)^{-1}b_s^\dagger(\vec p)U(\Lambda)&=b_s^\dagger(\Lambda^{-1}\vec p),\\
U(\Lambda)^{-1}d_s^\dagger(\vec p)U(\Lambda)&=d_s^\dagger(\Lambda^{-1}\vec p),\qquad\text{(39.39)}
\end{aligned}
\]
and hence that
\[U(\Lambda)|p,s,q\rangle=|\Lambda p,s,q\rangle,\qquad\text{(39.40)}\]
where
\[|p,s,+\rangle\equiv b_s^\dagger(\vec p)|0\rangle,\qquad
|p,s,-\rangle\equiv d_s^\dagger(\vec p)|0\rangle,\qquad\text{(39.41)}\]
are single-particle states.

## Problem 39-4

\emph{The spin-statistics theorem for spin-one-half particles.} We will follow the proof for spin-zero particles in section 4. We start with $b_s(\vec p)$ and $b_s^\dagger(\vec p)$ as the fundamental objects; we take them to have either commutation ($-$) or anticommutation ($+$) relations of the form
\[
\begin{aligned}
[b_s(\vec p),b_{s'}(\vec p\,')]_\mp&=0,\\
[b_s^\dagger(\vec p),b_{s'}^\dagger(\vec p\,')]_\mp&=0,\\
[b_s(\vec p),b_{s'}^\dagger(\vec p\,')]_\mp&=(2\pi)^3 2\omega\delta^3(\vec p-\vec p\,')\delta_{ss'}.\qquad\text{(39.42)}
\end{aligned}
\]
Define
\[
\begin{aligned}
\Psi^+(x)&\equiv\sum_{s=\pm}\int\widetilde{dp}\,b_s(\vec p)u_s(\vec p)e^{ipx},\\
\Psi^-(x)&\equiv\sum_{s=\pm}\int\widetilde{dp}\,b_s^\dagger(\vec p)v_s(\vec p)e^{-ipx}.\qquad\text{(39.43)}
\end{aligned}
\]
a) Show that $U(\Lambda)^{-1}\Psi^\pm(x)U(\Lambda)=D(\Lambda)\Psi^\pm(\Lambda^{-1}x)$.
\par b) Show that $[\Psi^+(x)]^\dagger=[\Psi^-(x)]^{\mathrm T}C\beta$. Thus a hermitian interaction term in the lagrangian must involve both $\Psi^+(x)$ and $\Psi^-(x)$.
\par c) Show that $[\Psi^+_\alpha(x),\overline\Psi^-_\beta(y)]_\mp\ne0$ for $(x-y)^2>0$.
\par d) Show that $[\Psi^+_\alpha(x),\overline\Psi^-_\beta(y)]_\mp=-[\Psi^+_\beta(y),\overline\Psi^-_\alpha(x)]_\mp$ for $(x-y)^2>0$.
\par e) Consider $\Psi(x)\equiv\Psi^+(x)+\lambda\Psi^-(x)$, where $\lambda$ is an arbitrary complex number, and evaluate both $[\Psi_\alpha(x),\Psi_\beta(y)]_\mp$ and $[\Psi_\alpha(x),\overline\Psi_\beta(y)]_\mp$ for $(x-y)^2>0$. Show these can both vanish if and only if $|\lambda|=1$ and we use anticommutators.
