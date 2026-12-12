# Chapter 36: Lagrangians for spinor fields

## Problem 36-1

Using the results of problem 2.9, show that, for a rotation by an angle $\theta$ about the $z$ axis, we have
\[D(\Lambda)=\exp(-i\theta S^{12}),\qquad\text{(36.56)}\]
and that, for a boost by rapidity $\eta$ in the $z$ direction, we have
\[D(\Lambda)=\exp(+i\eta S^{30}).\qquad\text{(36.57)}\]

## Problem 36-2

Verify that eq. (36.46) is consistent with eq. (36.43).

## Problem 36-3

a) Prove the \emph{Fierz identities}
\[
\begin{aligned}
(\chi_1^\dagger\bar\sigma^\mu\chi_2)(\chi_3^\dagger\bar\sigma_\mu\chi_4)
&=-2(\chi_1^\dagger\chi_3^\dagger)(\chi_2\chi_4),\qquad\text{(36.58)}\\
(\chi_1^\dagger\bar\sigma^\mu\chi_2)(\chi_3^\dagger\bar\sigma_\mu\chi_4)
&=(\chi_1^\dagger\bar\sigma^\mu\chi_4)(\chi_3^\dagger\bar\sigma_\mu\chi_2).\qquad\text{(36.59)}
\end{aligned}
\]
b) Define the Dirac fields
\[\Psi_i\equiv\begin{pmatrix}\chi_i\\\xi_i^\dagger\end{pmatrix},
\qquad \Psi_i^{\mathrm C}\equiv\begin{pmatrix}\xi_i\\\chi_i^\dagger\end{pmatrix}.
\qquad\text{(36.60)}\]
Use eqs. (36.58) and (36.59) to prove the Dirac form of the Fierz identities,
\[
\begin{aligned}
(\overline\Psi_1\gamma^\mu P_L\Psi_2)(\overline\Psi_3\gamma_\mu P_L\Psi_4)
&=-2(\overline\Psi_1 P_R\Psi_3^{\mathrm C})(\overline\Psi_4^{\mathrm C} P_L\Psi_2),\quad\text{(36.61)}\\
(\overline\Psi_1\gamma^\mu P_L\Psi_2)(\overline\Psi_3\gamma_\mu P_L\Psi_4)
&=(\overline\Psi_1\gamma^\mu P_L\Psi_4)(\overline\Psi_3\gamma_\mu P_L\Psi_2).\quad\text{(36.62)}
\end{aligned}
\]
c) By writing both sides out in terms of Weyl fields, show that
\[
\begin{aligned}
\overline\Psi_1\gamma^\mu P_R\Psi_2&=-\overline\Psi_2^{\mathrm C}\gamma^\mu P_L\Psi_1^{\mathrm C},\qquad\text{(36.63)}\\
\overline\Psi_1 P_L\Psi_2&=+\overline\Psi_2^{\mathrm C} P_L\Psi_1^{\mathrm C},\qquad\text{(36.64)}\\
\overline\Psi_1 P_R\Psi_2&=+\overline\Psi_2^{\mathrm C} P_R\Psi_1^{\mathrm C}.\qquad\text{(36.65)}
\end{aligned}
\]
Combining eqs. (36.63)–(36.65) with eqs. (36.61) and (36.62) yields more useful forms of the Fierz identities.

## Problem 36-4

Consider a field $\varphi_A(x)$ in an unspecified representation of the Lorentz group, indexed by $A$, that obeys
\[U(\Lambda)^{-1}\varphi_A(x)U(\Lambda)=L_A{}^B(\Lambda)\varphi_B(\Lambda^{-1}x).\qquad\text{(36.66)}\]
For an infinitesimal transformation,
\[L_A{}^B(1+\delta\omega)=\delta_A{}^B+\frac{i}{2}\delta\omega_{\mu\nu}(S^{\mu\nu})_A{}^B.\qquad\text{(36.67)}\]
a) Following the procedure of section 22, show that the energy-momentum tensor is
\[T^{\mu\nu}=g^{\mu\nu}\mathcal L-\frac{\partial\mathcal L}{\partial(\partial_\mu\varphi_A)}\partial^\nu\varphi_A.\qquad\text{(36.68)}\]
b) Show that the Noether current corresponding to a Lorentz transformation is
\[\mathcal M^{\mu\nu\rho}=x^\nu T^{\mu\rho}-x^\rho T^{\mu\nu}+B^{\mu\nu\rho},\qquad\text{(36.69)}\]
where
\[B^{\mu\nu\rho}\equiv-i\frac{\partial\mathcal L}{\partial(\partial_\mu\varphi_A)}(S^{\nu\rho})_A{}^B\varphi_B.\qquad\text{(36.70)}\]
c) Use the conservation laws $\partial_\mu T^{\mu\nu}=0$ and $\partial_\mu\mathcal M^{\mu\nu\rho}=0$ to show that
\[T^{\nu\rho}-T^{\rho\nu}+\partial_\mu B^{\mu\nu\rho}=0.\qquad\text{(36.71)}\]
e) Define the \emph{improved energy-momentum tensor} or \emph{Belinfante tensor}
\[\Theta^{\mu\nu}\equiv T^{\mu\nu}+\frac12\partial_\rho(B^{\rho\mu\nu}-B^{\mu\rho\nu}-B^{\nu\rho\mu}).\qquad\text{(36.72)}\]
Show that $\Theta^{\mu\nu}$ is symmetric: $\Theta^{\mu\nu}=\Theta^{\nu\mu}$. Also show that $\Theta^{\mu\nu}$ is conserved, $\partial_\mu\Theta^{\mu\nu}=0$, and that $\int d^3x\,\Theta^{0\nu}=\int d^3x\,T^{0\nu}=P^\nu$, where $P^\nu$ is the energy-momentum four-vector. (In general relativity, it is the Belinfante tensor that couples to gravity.)
\par f) Show that the improved tensor
\[\Xi^{\mu\nu\rho}\equiv x^\nu\Theta^{\mu\rho}-x^\rho\Theta^{\mu\nu}\qquad\text{(36.73)}\]
obeys $\partial_\mu\Xi^{\mu\nu\rho}=0$, and that $\int d^3x\,\Xi^{0\nu\rho}=\int d^3x\,\mathcal M^{0\nu\rho}=M^{\nu\rho}$, where $M^{\nu\rho}$ are the Lorentz generators.
\par g) Compute $\Theta^{\mu\nu}$ for a left-handed Weyl field with $\mathcal L$ given by eq. (36.2), and for a Dirac field with $\mathcal L$ given by eq. (36.28).

## Problem 36-5

\emph{Symmetries of fermion fields.} (Prerequisite: 24.) Consider a theory with $N$ massless Weyl fields $\psi_j$,
\[\mathcal L=i\psi_j^\dagger\sigma^\mu\partial_\mu\psi_j,\qquad\text{(36.74)}\]
where the repeated index $j$ is summed. This lagrangian is clearly invariant under the $\mathrm U(N)$ transformation,
\[\psi_j\to U_{jk}\psi_k,\qquad\text{(36.75)}\]
where $U$ is a unitary matrix. State the invariance group for the following cases:
\par a) $N$ Weyl fields with a common mass $m$,
\[\mathcal L=i\psi_j^\dagger\sigma^\mu\partial_\mu\psi_j-\frac12m(\psi_j\psi_j+\psi_j^\dagger\psi_j^\dagger).\qquad\text{(36.76)}\]
b) $N$ massless Majorana fields,
\[\mathcal L=\frac{i}{2}\Psi_j^{\mathrm T}C\gamma^\mu\partial_\mu\Psi_j.\qquad\text{(36.77)}\]
c) $N$ Majorana fields with a common mass $m$,
\[\mathcal L=\frac{i}{2}\Psi_j^{\mathrm T}C\gamma^\mu\partial_\mu\Psi_j-\frac12m\Psi_j^{\mathrm T}C\Psi_j.\qquad\text{(36.78)}\]
d) $N$ massless Dirac fields,
\[\mathcal L=i\overline\Psi_j\gamma^\mu\partial_\mu\Psi_j.\qquad\text{(36.79)}\]
e) $N$ Dirac fields with a common mass $m$,
\[\mathcal L=i\overline\Psi_j\gamma^\mu\partial_\mu\Psi_j-m\overline\Psi_j\Psi_j.\qquad\text{(36.80)}\]
