# Original-book equations supplied alongside the problems

Original English and mathematical notation; equation numbers match the supplied textbook.

## Problem 1-2

% Original-book equations directly referenced by Problem 1-2.
\[
\begin{aligned}H={}&\int d^3x\,a^\dagger(\vec{x})\left[-\frac{\hbar^2}{2m}\nabla^2+U(\vec{x})\right]a(\vec{x})\\&+\frac12\int d^3x\,d^3y\,V(\vec{x}-\vec{y})a^\dagger(\vec{x})a^\dagger(\vec{y})a(\vec{y})a(\vec{x}).\end{aligned}\qquad\text{(1.32)}
\]
\[
|\psi,t\rangle=\int d^3x_1\ldots d^3x_n\,\psi(\vec{x}_1,\ldots,\vec{x}_n;t)a^\dagger(\vec{x}_1)\ldots a^\dagger(\vec{x}_n)|0\rangle,\qquad\text{(1.33)}
\]
\[
i\hbar\frac{\partial}{\partial t}|\psi,t\rangle=H|\psi,t\rangle,\qquad\text{(1.1)}
\]
\[
i\hbar\frac{\partial\psi}{\partial t}=\left\{\sum_{j=1}^{n}\left[-\frac{\hbar^2}{2m}\nabla_j^2+U(\vec{x}_j)\right]+\sum_{j=1}^{n}\sum_{k=1}^{j-1}V(\vec{x}_j-\vec{x}_k)\right\}\psi,\qquad\text{(1.30)}
\]
Here $\psi=\psi(\vec{x}_1,\ldots,\vec{x}_n;t)$.
\[
\begin{aligned}{}[a(\vec{x}),a(\vec{x}^{\prime})]&=0,\\{}[a^\dagger(\vec{x}),a^\dagger(\vec{x}^{\prime})]&=0,\\{}[a(\vec{x}),a^\dagger(\vec{x}^{\prime})]&=\delta^3(\vec{x}-\vec{x}^{\prime}),\end{aligned}\qquad\text{(1.31)}
\]
\[
\begin{aligned}\{a(\vec{x}),a(\vec{x}^{\prime})\}&=0,\\\{a^\dagger(\vec{x}),a^\dagger(\vec{x}^{\prime})\}&=0,\\\{a(\vec{x}),a^\dagger(\vec{x}^{\prime})\}&=\delta^3(\vec{x}-\vec{x}^{\prime}).\end{aligned}\qquad\text{(1.38)}
\]


## Problem 1-3

% Original-book equations directly referenced by Problem 1-3.
\[
\begin{aligned}H={}&\int d^3x\,a^\dagger(\vec{x})\left[-\frac{\hbar^2}{2m}\nabla^2+U(\vec{x})\right]a(\vec{x})\\&+\frac12\int d^3x\,d^3y\,V(\vec{x}-\vec{y})a^\dagger(\vec{x})a^\dagger(\vec{y})a(\vec{y})a(\vec{x}).\end{aligned}\qquad\text{(1.32)}
\]
\[
N=\int d^3x\,a^\dagger(\vec{x})a(\vec{x}),\qquad\text{(1.35)}
\]


## Problem 10-1

% Original-book equations directly referenced by Problem 10-1.
\[
\langle0|T\varphi(x_n)\ldots\varphi(x_1)|0\rangle=\frac{\langle\emptyset|T\varphi_I(x_n)\ldots\varphi_I(x_1)e^{-i\int d^4x\,\mathcal{H}_I(x)}|\emptyset\rangle}{\langle\emptyset|Te^{-i\int d^4x\,\mathcal{H}_I(x)}|\emptyset\rangle}.\qquad\text{(9.41)}
\]
Here $|\emptyset\rangle$ is the ground state of $H_0$, and $\mathcal{H}_I(x)$ is the interaction-picture interaction hamiltonian density.
\[
\begin{aligned}&\langle0|T\varphi(x_1)\varphi(x_2)\varphi(x_1^{\prime})\varphi(x_2^{\prime})|0\rangle_C\\&\quad=(ig)^2\left(\frac1i\right)^5\int d^4y\,d^4z\,\Delta(y-z)\\&\qquad\times\bigl[\Delta(x_1-y)\Delta(x_2-y)\Delta(x_1^{\prime}-z)\Delta(x_2^{\prime}-z)\\&\qquad\quad+\Delta(x_1-y)\Delta(x_1^{\prime}-y)\Delta(x_2-z)\Delta(x_2^{\prime}-z)\\&\qquad\quad+\Delta(x_1-y)\Delta(x_2^{\prime}-y)\Delta(x_2-z)\Delta(x_1^{\prime}-z)\bigr]+O(g^4).\end{aligned}\qquad\text{(10.9)}
\]


## Problem 13-1

% Source: PDF p. 117, printed p. 95.
\[
\widetilde{\boldsymbol{\Delta}}(k^2)
=\frac{1}{k^2+m^2-i\epsilon}
+\int_{4m^2}^{\infty}ds\,\rho(s)\frac{1}{k^2+s-i\epsilon}.
\qquad\text{(13.17)}
\]


## Problem 14-2

% Source: PDF p. 123, printed p. 101.
\[
\Omega_d=\frac{2\pi^{d/2}}{\Gamma(\tfrac12 d)}.
\qquad\text{(14.23)}
\]
Here $\Omega_d$ is the area of the unit sphere in $d$ dimensions, and $\Gamma$ is the Euler gamma function.


## Problem 15-1

% Source: PDF p. 125, printed p. 103. Definitions: PDF pp. 121, 124.
\[
\begin{aligned}
\Pi(k^2)={}&\frac12\alpha\,\Gamma\!\left(-1+\frac{\varepsilon}{2}\right)
\int_0^1dx\,D\left(\frac{4\pi\tilde\mu^2}{D}\right)^{\varepsilon/2}\\
&-Ak^2-Bm^2+O(\alpha^2).
\end{aligned}
\qquad\text{(14.32)}
\]
Here $D=x(1-x)k^2+m^2$, $\varepsilon=6-d$, $\alpha=g^2/(4\pi)^3$, and $\tilde\mu$ has dimensions of mass. The $i\epsilon$s suppressed in this expression are restored by $m^2\to m^2-i\epsilon$. The first line of (14.32) is $\Pi_{\mathrm{loop}}(k^2)$.


## Problem 15-2

% Source: PDF p. 131, printed p. 109.
\[
\Pi_{\mathrm{loop}}(w+i\epsilon)-\Pi_{\mathrm{loop}}(w-i\epsilon)
=-2i\operatorname{Im}\Pi_{\mathrm{loop}}(w-i\epsilon).
\qquad\text{(15.17)}
\]


## Problem 17-1

% Source: PDF p. 138, printed p. 116.
\[
\begin{aligned}
D_{1234}={}&x_1x_4k_1^2+x_2x_4k_2^2+x_2x_3k_3^2+x_1x_3k_4^2\\
&+x_1x_2(k_1+k_2)^2+x_3x_4(k_2+k_3)^2+m^2.
\end{aligned}
\qquad\text{(17.3)}
\]
Here $q=\ell-x_1k_1+x_2k_2+x_3(k_2+k_3)$, $x_1+x_2+x_3+x_4=1$, and $k_1+k_2+k_3+k_4=0$.


## Problem 2-1

% Original-book equations directly referenced by Problem 2-1.
\[
\delta\omega_{\rho\sigma}=-\delta\omega_{\sigma\rho}.\qquad\text{(2.8)}
\]
\[
g_{\mu\nu}\Lambda^\mu{}_{\rho}\Lambda^\nu{}_{\sigma}=g_{\rho\sigma},\qquad\text{(2.3)}
\]


## Problem 2-2

% Original-book equations directly referenced by Problem 2-2.
\[
U(\Lambda)^{-1}M^{\mu\nu}U(\Lambda)=\Lambda^\mu{}_{\rho}\Lambda^\nu{}_{\sigma}M^{\rho\sigma}.\qquad\text{(2.14)}
\]


## Problem 2-3

% Original-book equations directly referenced by Problem 2-3.
\[
[M^{\mu\nu},M^{\rho\sigma}]=i\hbar\bigl[g^{\mu\rho}M^{\nu\sigma}-(\mu\leftrightarrow\nu)\bigr]-(\rho\leftrightarrow\sigma).\qquad\text{(2.16)}
\]
\[
U(\Lambda)^{-1}M^{\mu\nu}U(\Lambda)=\Lambda^\mu{}_{\rho}\Lambda^\nu{}_{\sigma}M^{\rho\sigma}.\qquad\text{(2.14)}
\]


## Problem 2-4

% Original-book equations directly referenced by Problem 2-4.
\[
\begin{aligned}{}[J_i,J_j]&=i\hbar\epsilon_{ijk}J_k,\\{}[J_i,K_j]&=i\hbar\epsilon_{ijk}K_k,\\{}[K_i,K_j]&=-i\hbar\epsilon_{ijk}J_k.\end{aligned}\qquad\text{(2.17)}
\]
Here $J_i\equiv\tfrac12\epsilon_{ijk}M^{jk}$ and $K_i\equiv M^{i0}$.
\[
[M^{\mu\nu},M^{\rho\sigma}]=i\hbar\bigl[g^{\mu\rho}M^{\nu\sigma}-(\mu\leftrightarrow\nu)\bigr]-(\rho\leftrightarrow\sigma).\qquad\text{(2.16)}
\]


## Problem 2-5

% Original-book equations directly referenced by Problem 2-5.
\[
[P^\mu,M^{\rho\sigma}]=i\hbar\bigl[g^{\mu\sigma}P^\rho-(\rho\leftrightarrow\sigma)\bigr],\qquad\text{(2.18)}
\]
\[
U(\Lambda)^{-1}P^\mu U(\Lambda)=\Lambda^\mu{}_{\nu}P^\nu.\qquad\text{(2.15)}
\]


## Problem 2-6

% Original-book equations directly referenced by Problem 2-6.
\[
\begin{aligned}{}[J_i,H]&=0,\\{}[J_i,P_j]&=i\hbar\epsilon_{ijk}P_k,\\{}[K_i,H]&=i\hbar P_i,\\{}[K_i,P_j]&=i\hbar\delta_{ij}H.\end{aligned}\qquad\text{(2.19)}
\]
\[
[P^\mu,M^{\rho\sigma}]=i\hbar\bigl[g^{\mu\sigma}P^\rho-(\rho\leftrightarrow\sigma)\bigr],\qquad\text{(2.18)}
\]


## Problem 2-7

% Original-book equations directly referenced by Problem 2-7.
\[
\begin{aligned}{}[P_i,P_j]&=0,\\{}[P_i,H]&=0.\end{aligned}\qquad\text{(2.20)}
\]


## Problem 2-8

% Original-book equations directly referenced by Problem 2-8.
\[
U(\Lambda)^{-1}\varphi(x)U(\Lambda)=\varphi(\Lambda^{-1}x).\qquad\text{(2.26)}
\]
\[
[M^{\mu\nu},M^{\rho\sigma}]=i\hbar\bigl[g^{\mu\rho}M^{\nu\sigma}-(\mu\leftrightarrow\nu)\bigr]-(\rho\leftrightarrow\sigma).\qquad\text{(2.16)}
\]


## Problem 2-9

% Original-book equations directly referenced by Problem 2-9.
\[
U(\Lambda)^{-1}\partial^\mu\varphi(x)U(\Lambda)=\Lambda^\mu{}_{\rho}\overline\partial{}^\rho\varphi(\Lambda^{-1}x),\qquad\text{(2.27)}
\]
The bar on a derivative means differentiation with respect to $\overline x=\Lambda^{-1}x$.


## Problem 20-1

% Source: PDF p. 148, printed p. 126. Definitions: PDF pp. 146--147.
\[
\begin{aligned}
\int\frac{dF_4}{D_4(s,t)}
&=-\frac{3}{s+t}\left(\pi^2+[\ln(s/t)]^2\right)\\
&=+\frac{3}{u}\left(\pi^2+[\ln(s/t)]^2\right).
\end{aligned}
\qquad\text{(20.17)}
\]
This expression uses the zero-mass limit, in which $D_4(s,t)=-x_1x_2s-x_3x_4t$ and $s+t+u=0$. The Feynman-parameter measure is
\[
\int dF_4\,f(x)=6\int_0^1 dx_1\,dx_2\,dx_3\,dx_4\,
\delta(x_1+x_2+x_3+x_4-1)f(x).
\]


## Problem 21-2

% Source: PDF p. 152, printed p. 130.
\[
\Gamma(\phi)=W(J_\phi)-\int d^dx\,J_\phi\phi.
\qquad\text{(21.20)}
\]
Here $J_\phi(x)$ is the solution of $\delta W(J)/\delta J(x)=\phi(x)$ for a specified $\phi(x)$.


## Problem 21-3

% Source: PDF p. 149, printed p. 127.
\[
Z(J)=\exp[iW(J)].
\qquad\text{(21.3)}
\]
\[
\begin{aligned}
\Gamma(\phi)\equiv{}&\frac12\int\frac{d^dk}{(2\pi)^d x}\,
\tilde\phi(-k)\left(k^2+m^2-\Pi(k^2)\right)\tilde\phi(k)\\
&+\sum_{n=3}^{\infty}\frac{1}{n!}\int
\frac{d^dk_1}{(2\pi)^d}\cdots\frac{d^dk_n}{(2\pi)^d}
(2\pi)^d\delta^d(k_1+\cdots+k_n)\\
&\hspace{2em}\times\mathbf{V}_n(k_1,\ldots,k_n)\,
\tilde\phi(k_1)\cdots\tilde\phi(k_n).
\end{aligned}
\qquad\text{(21.1)}
\]
Here $\tilde\phi(k)=\int d^dx\,e^{-ikx}\phi(x)$, and $\mathbf{V}_n$ denotes the exact 1PI $n$-point vertex function.
% The extra x in the first denominator is present in the supplied original PDF.



## Problem 22-1

% Source: PDF p. 155, printed p. 133.
\[
j^\mu(x)\equiv\frac{\partial\mathcal L(x)}{\partial(\partial_\mu\phi_a(x))}
\,\delta\phi_a(x).
\qquad\text{(22.6)}
\]
The Noether charge is $Q=\int d^3x\,j^0(x)$.


## Problem 22-2

% Source: PDF p. 160, printed p. 138.
\[
[\phi_a(x),P^\mu]=\frac1i\partial^\mu\phi_a(x).
\qquad\text{(22.38)}
\]
Here $P^\mu=\int d^3x\,T^{0\mu}(x)$, $T^{\mu\nu}=\partial^\mu\phi_a\partial^\nu\phi_a+g^{\mu\nu}\mathcal L$, and $\mathcal L=-\frac12\partial^\mu\phi_a\partial_\mu\phi_a-V(\phi)$; $V(\phi)$ is a polynomial in the real scalar fields.


## Problem 22-3

% Source: PDF p. 160, printed p. 138; PDF p. 40, printed p. 18.
\[
T^{\mu\nu}=\partial^\mu\phi_a\partial^\nu\phi_a+g^{\mu\nu}\mathcal L.
\qquad\text{(22.31)}
\]
Here $\mathcal L=-\frac12\partial^\mu\phi_a\partial_\mu\phi_a-V(\phi)$, where $V(\phi)$ is a polynomial in the real scalar fields.
\[
\begin{aligned}
{}[J_i,J_j]&=i\hbar\varepsilon_{ijk}J_k,\\
{}[J_i,K_j]&=i\hbar\varepsilon_{ijk}K_k,\\
{}[K_i,K_j]&=-i\hbar\varepsilon_{ijk}J_k.
\end{aligned}
\qquad\text{(2.17)}
\]
\[
\begin{aligned}
{}[J_i,H]&=0,&[J_i,P_j]&=i\hbar\varepsilon_{ijk}P_k,\\
{}[K_i,H]&=i\hbar P_i,&[K_i,P_j]&=i\hbar\delta_{ij}H.
\end{aligned}
\qquad\text{(2.19)}
\]
\[
[P_i,P_j]=0,\qquad [P_i,H]=0.
\qquad\text{(2.20)}
\]
The generators are $J_i=\frac12\varepsilon_{ijk}M^{jk}$ and $K_i=M^{i0}$; $P^0=H$.


## Problem 24-1

% Source: PDF p. 168, printed p. 146.
\[
R_{ij}=\delta_{ij}+\theta_{ij}+O(\theta^2).
\qquad\text{(24.4)}
\]


## Problem 24-2

% Source: PDF p. 169, printed p. 147.
\[
[T^a,T^b]=if^{abc}T^c.
\qquad\text{(24.7)}
\]
Here $T^a$ are the hermitian generator matrices of SO($N$), and $f^{abc}$ are the structure coefficients.


## Problem 24-3

% Source: PDF p. 169, printed p. 147.
\[
\theta_{jk}=-i\theta^a(T^a)_{jk}.
\qquad\text{(24.6)}
\]
\[
[T^a,T^b]=if^{abc}T^c.
\qquad\text{(24.7)}
\]
Here $\theta^a$ are real infinitesimal parameters; the fields transform as $\phi_i\to R_{ij}\phi_j$, with $R_{ij}=\delta_{ij}+\theta_{ij}+O(\theta^2)$.


## Problem 29-1

% Source: PDF p. 208, printed p. 186. Formula copied as numbered in supplied edition.
\[
\mathcal L=\frac12Z(\Lambda_0)\partial^\mu\phi\partial_\mu\phi
+\frac1{24}Z^{3/2}(\Lambda_0)g(\Lambda_0)\phi^3.
\qquad\text{(29.40)}
\]
Here $\Lambda_0$ is the ultraviolet cutoff.


## Problem 3-1

% Original-book equations directly referenced by Problem 3-1.
\[
\begin{aligned}{}[a(\vec{k}),a(\vec{k}^{\prime})]&=0,\\{}[a^\dagger(\vec{k}),a^\dagger(\vec{k}^{\prime})]&=0,\\{}[a(\vec{k}),a^\dagger(\vec{k}^{\prime})]&=(2\pi)^3\,2\omega\,\delta^3(\vec{k}-\vec{k}^{\prime}).\end{aligned}\qquad\text{(3.29)}
\]
\[
\begin{aligned}a(\vec{k})&=\int d^3x\,e^{-ikx}[i\partial_0\varphi(x)+\omega\varphi(x)]\\&=i\int d^3x\,e^{-ikx}\overleftrightarrow{\partial_0}\varphi(x),\end{aligned}\qquad\text{(3.21)}
\]
Here $f\overleftrightarrow{\partial_\mu}g\equiv f(\partial_\mu g)-(\partial_\mu f)g$ and $\partial_0\varphi=\partial\varphi/\partial t=\dot\varphi$.
\[
\Pi(x)=\dot\varphi(x),\qquad\text{(3.24)}
\]


## Problem 3-2

% Original-book equations directly referenced by Problem 3-2.
\[
\begin{aligned}{}[a(\vec{k}),a(\vec{k}^{\prime})]&=0,\\{}[a^\dagger(\vec{k}),a^\dagger(\vec{k}^{\prime})]&=0,\\{}[a(\vec{k}),a^\dagger(\vec{k}^{\prime})]&=(2\pi)^3\,2\omega\,\delta^3(\vec{k}-\vec{k}^{\prime}).\end{aligned}\qquad\text{(3.29)}
\]
\[
H=\int\widetilde{d k}\,\omega\,a^\dagger(\vec{k})a(\vec{k})+(E_0-\Omega_0)V,\qquad\text{(3.30)}
\]


## Problem 32-1

% Source: PDF p. 220, printed p. 198.
\[
\mathcal L=-\partial^\mu\phi^\dagger\partial_\mu\phi-m^2\phi^\dagger\phi
-\frac14\lambda(\phi^\dagger\phi)^2.
\qquad\text{(32.1)}
\]
\[
\langle\theta|\phi(x)|\theta\rangle=\frac1{\sqrt2}v e^{-i\theta}.
\qquad\text{(32.5)}
\]
Here $m^2<0$, $v=(4|m^2|/\lambda)^{1/2}$, and $|\theta\rangle$ labels the family of ground states.


## Problem 33-2

% Original-book equations directly referenced in Problem 33-2.
$N_i\equiv\tfrac12(J_i-iK_i)$ and $N_i^\dagger\equiv\tfrac12(J_i+iK_i)$.
% Source: PDF p. 228.
\[
[J_i,J_j]=+i\varepsilon_{ijk}J_k,\qquad\text{(33.11)}
\]
% Source: PDF p. 228.
\[
[J_i,K_j]=+i\varepsilon_{ijk}K_k,\qquad\text{(33.12)}
\]
% Source: PDF p. 228.
\[
[K_i,K_j]=-i\varepsilon_{ijk}J_k.\qquad\text{(33.13)}
\]
% Source: PDF p. 229.
\[
[N_i,N_j]=i\varepsilon_{ijk}N_k,\qquad\text{(33.18)}
\]
% Source: PDF p. 229.
\[
[N_i^\dagger,N_j^\dagger]=i\varepsilon_{ijk}N_k^\dagger,\qquad\text{(33.19)}
\]
% Source: PDF p. 229.
\[
[N_i,N_j^\dagger]=0.\qquad\text{(33.20)}
\]


## Problem 34-1

% Original-book equations directly referenced in Problem 34-1.
$\mathcal L^{\mu\nu}=\frac1i(x^\mu\partial^\nu-x^\nu\partial^\mu)$.
% Source: PDF p. 231.
\[
U(\Lambda)^{-1}\psi_a(x)U(\Lambda)=L_a{}^b(\Lambda)\psi_b(\Lambda^{-1}x),\qquad\text{(34.1)}
\]
% Source: PDF p. 231.
\[
[\psi_a(x),M^{\mu\nu}]=\mathcal L^{\mu\nu}\psi_a(x)+(S_L^{\mu\nu})_a{}^b\psi_b(x),\qquad\text{(34.6)}
\]


## Problem 34-2

% Original-book equations directly referenced in Problem 34-2.
% Source: PDF p. 231.
\[
[S_L^{\mu\nu},S_L^{\rho\sigma}]=i\big[g^{\mu\rho}S_L^{\nu\sigma}-(\mu\leftrightarrow\nu)\big]-(\rho\leftrightarrow\sigma).\qquad\text{(34.4)}
\]
% Source: PDF p. 232.
\[
(S_L^{ij})_a{}^b=\tfrac12\varepsilon^{ijk}\sigma_k.\qquad\text{(34.9)}
\]
% Source: PDF p. 232.
\[
(S_L^{k0})_a{}^b=\tfrac12 i\sigma_k.\qquad\text{(34.10)}
\]


## Problem 35-1

% Original-book equations directly referenced in Problem 35-1.
% Source: PDF p. 238.
\[
\sigma^\mu_{a\dot a}=(I,\vec\sigma),\qquad\text{(35.2)}
\]
% Source: PDF p. 240.
\[
\bar\sigma^{\mu\dot a a}\equiv\varepsilon^{ab}\varepsilon^{\dot a\dot b}\sigma^\mu_{b\dot b}.\qquad\text{(35.19)}
\]
% Source: PDF p. 240.
\[
\bar\sigma^{\mu\dot a a}=(I,-\vec\sigma).\qquad\text{(35.20)}
\]


## Problem 35-2

% Original-book equations directly referenced in Problem 35-2.
% Source: PDF p. 232.
\[
(S_L^{ij})_a{}^b=\tfrac12\varepsilon^{ijk}\sigma_k.\qquad\text{(34.9)}
\]
% Source: PDF p. 232.
\[
(S_L^{k0})_a{}^b=\tfrac12 i\sigma_k.\qquad\text{(34.10)}
\]
% Source: PDF p. 240.
\[
(S_L^{\mu\nu})_a{}^b=+\tfrac{i}{4}(\sigma^\mu\bar\sigma^\nu-\sigma^\nu\bar\sigma^\mu)_a{}^b,\qquad\text{(35.21)}
\]


## Problem 35-3

% Original-book equations directly referenced in Problem 35-3.
% Source: PDF p. 233.
\[
(S_R^{\mu\nu})_{\dot a}{}^{\dot b}=-\big[(S_L^{\mu\nu})_a{}^b\big]^*.\qquad\text{(34.17)}
\]
% Source: PDF p. 240.
\[
(S_R^{\mu\nu})^{\dot a}{}_{\dot b}=-\tfrac{i}{4}(\bar\sigma^\mu\sigma^\nu-\bar\sigma^\nu\sigma^\mu)^{\dot a}{}_{\dot b}.\qquad\text{(35.22)}
\]


## Problem 35-4

% Original-book equations directly referenced in Problem 35-4.
% Source: PDF p. 239.
\[
\varepsilon^{ab}\varepsilon^{\dot a\dot b}\sigma^\mu_{a\dot a}\sigma^\nu_{b\dot b}=-2g^{\mu\nu}.\qquad\text{(35.5)}
\]


## Problem 36-2

% Original-book equations directly referenced in Problem 36-2.
$\varepsilon_{0123}=-1$.
% Source: PDF p. 249.
\[
\gamma_5\equiv\begin{pmatrix}-\delta_a{}^c&0\\0&+\delta^{\dot a}{}_{\dot c}\end{pmatrix},\qquad\text{(36.43)}
\]
% Source: PDF p. 250.
\[
\begin{aligned}\gamma_5&=i\gamma^0\gamma^1\gamma^2\gamma^3\\&=-\frac{i}{24}\varepsilon_{\mu\nu\rho\sigma}\gamma^\mu\gamma^\nu\gamma^\rho\gamma^\sigma,\end{aligned}\qquad\text{(36.46)}
\]


## Problem 36-4

% Original-book equations directly referenced in Problem 36-4.
% Source: PDF p. 244.
\[
\mathcal L=i\psi^\dagger\bar\sigma^\mu\partial_\mu\psi-\tfrac12 m\psi\psi-\tfrac12 m^*\psi^\dagger\psi^\dagger,\qquad\text{(36.2)}
\]
% Source: PDF p. 247.
\[
\mathcal L=i\overline\Psi\gamma^\mu\partial_\mu\Psi-m\overline\Psi\Psi.\qquad\text{(36.28)}
\]


## Problem 37-1

% Original-book equations directly referenced in Problem 37-1.
$\pi^a(x)\equiv\frac{\partial\mathcal L}{\partial(\partial_0\psi_a(x))}=i\psi^\dagger_{\dot a}(x)\bar\sigma^{0\dot a a}$.
% Source: PDF p. 254.
\[
\{\psi_a(\vec x,t),\psi_c(\vec y,t)\}=0,\qquad\text{(37.4)}
\]
% Source: PDF p. 254.
\[
\{\psi_a(\vec x,t),\pi^c(\vec y,t)\}=i\delta_a{}^c\delta^3(\vec x-\vec y).\qquad\text{(37.5)}
\]
% Source: PDF p. 255.
\[
\{\Psi_\alpha(\vec x,t),\Psi_\beta(\vec y,t)\}=0,\qquad\text{(37.13)}
\]
% Source: PDF p. 255.
\[
\{\Psi_\alpha(\vec x,t),\overline\Psi_\beta(\vec y,t)\}=(\gamma^0)_{\alpha\beta}\delta^3(\vec x-\vec y),\qquad\text{(37.14)}
\]


## Problem 38-1

% Original-book equations directly referenced in Problem 38-1.
$\hat{\vec p}$ is a unit vector in the $\vec p$ direction, $K^j=\frac{i}{4}[\gamma^j,\gamma^0]=\frac{i}{2}\gamma^j\gamma^0$, and $\eta\equiv\sinh^{-1}(|\vec p|/m)$ is the rapidity.
% Source: PDF p. 261.
\[
\begin{aligned}u_s(\vec p)&=\exp(i\eta\hat{\vec p}\cdot\vec K)u_s(\vec0),\\v_s(\vec p)&=\exp(i\eta\hat{\vec p}\cdot\vec K)v_s(\vec0).\end{aligned}\qquad\text{(38.12)}
\]


## Problem 38-2

% Original-book equations directly referenced in Problem 38-2.
For any general combination of gamma matrices, $\overline A\equiv\beta A^\dagger\beta$.
% Source: PDF p. 261.
\[
\begin{aligned}\overline{\gamma^\mu}&=\gamma^\mu,&\overline{S^{\mu\nu}}&=S^{\mu\nu},\\\overline{i\gamma_5}&=i\gamma_5,&\overline{\gamma^\mu\gamma_5}&=\gamma^\mu\gamma_5,\\\overline{i\gamma_5S^{\mu\nu}}&=i\gamma_5S^{\mu\nu}.\end{aligned}\qquad\text{(38.15)}
\]


## Problem 38-3

% Original-book equations directly referenced in Problem 38-3.
% Source: PDF p. 262.
\[
\begin{aligned}\bar u_{s'}(\vec p)\gamma^0v_s(-\vec p)&=0,\\\bar v_{s'}(\vec p)\gamma^0u_s(-\vec p)&=0.\end{aligned}\qquad\text{(38.22)}
\]


## Problem 39-1

% Original-book equations directly referenced in Problem 39-1.
$\widetilde{dp}\equiv d^3p/[(2\pi)^3 2\omega]$.
% Source: PDF p. 270.
\[
\begin{aligned}Q&=\int d^3x\,\overline\Psi\gamma^0\Psi\\&=\sum_{s=\pm}\int\widetilde{dp}\,\big[b_s^\dagger(\vec p)b_s(\vec p)+d_s(\vec p)d_s^\dagger(\vec p)\big]\\&=\sum_{s=\pm}\int\widetilde{dp}\,\big[b_s^\dagger(\vec p)b_s(\vec p)-d_s^\dagger(\vec p)d_s(\vec p)\big]+\text{constant}.\end{aligned}\qquad\text{(39.24)}
\]


## Problem 4-1

% Original-book equations directly referenced by Problem 4-1.
\[
\begin{aligned}{}[\varphi^+(x),\varphi^-(x^{\prime})]_{\mp}&=\int\widetilde{d k}\,\widetilde{d k^{\prime}}\,e^{i(kx-k^{\prime} x^{\prime})}[a(\vec{k}),a^\dagger(\vec{k}^{\prime})]_{\mp}\\&=\int\widetilde{d k}\,e^{ik(x-x^{\prime})}\\&=\frac{m}{4\pi^2r}K_1(mr)\\&\equiv C(r).\end{aligned}\qquad\text{(4.12)}
\]
Here $(x-x^{\prime})^2=r^2>0$, and $K_1$ is a modified Bessel function.


## Problem 41-1

% Original-book equations directly referenced in Problem 41-1.
% Source: PDF p. 272.
\[
U(\Lambda)|p,s,q\rangle=|\Lambda p,s,q\rangle,\qquad\text{(39.40)}
\]
% Source: PDF p. 287.
\[
\langle p,s,+|\Psi(x)|0\rangle=0,\qquad\text{(41.23)}
\]
% Source: PDF p. 287.
\[
\langle p,s,-|\overline\Psi(x)|0\rangle=0,\qquad\text{(41.26)}
\]


## Problem 42-1

% Original-book equations directly referenced in Problem 42-1.
% Source: PDF p. 292.
\[
[S(x-y)C^{-1}]_{\alpha\beta}=-[S(y-x)C^{-1}]_{\beta\alpha}.\qquad\text{(42.24)}
\]


## Problem 45-1

% Original-book equations directly referenced in Problem 45-1.
% Source: PDF p. 304.
\[
\mathcal L_1=g\varphi\overline\Psi\Psi,\qquad\text{(45.1)}
\]


## Problem 47-1

% Original-book equations directly referenced in Problem 47-1.
% Source: PDF p. 318.
\[
\operatorname{Tr}[\gamma_5\gamma^\mu\gamma^\nu]=0.\qquad\text{(47.16)}
\]


## Problem 47-2

% Original-book equations directly referenced in Problem 47-2.
% Source: PDF p. 318.
\[
\gamma^\mu\slashed a\slashed b\gamma_\mu=4(ab)-(d-4)\slashed a\slashed b,\qquad\text{(47.20)}
\]
% Source: PDF p. 319.
\[
\gamma^\mu\slashed a\slashed b\slashed c\gamma_\mu=2\slashed c\slashed b\slashed a+(d-4)\slashed a\slashed b\slashed c;\qquad\text{(47.21)}
\]


## Problem 48-1

% Original-book equations directly referenced in Problem 48-1.
% Source: PDF p. 323.
\[
\langle\Phi_{ss}\rangle=-su+m^2(9s+u)+7m^4-8m^2M^2+M^4,\qquad\text{(48.26)}
\]
% Source: PDF p. 323.
\[
\langle\Phi_{uu}\rangle=-su+m^2(9u+s)+7m^4-8m^2M^2+M^4,\qquad\text{(48.27)}
\]
% Source: PDF p. 323.
\[
\langle\Phi_{su}\rangle=+su+3m^2(s+u)+9m^4-8m^2M^2-M^4,\qquad\text{(48.28)}
\]
% Source: PDF p. 323.
\[
\langle\Phi_{us}\rangle=+su+3m^2(s+u)+9m^4-8m^2M^2-M^4.\qquad\text{(48.29)}
\]


## Problem 50-1

% Original-book equations directly referenced in Problem 50-1.
% Source: PDF p. 333.
\[
\begin{aligned}\bar u_+(\vec p\,')(-\slashed k)u_+(\vec p)&=\varphi^{\prime a}\kappa_a\kappa_{\dot a}^*\varphi^{*\dot a}\\&=[p'\,k]\,\langle k\,p\rangle.\end{aligned}\qquad\text{(50.28)}
\]
% Source: PDF p. 333.
\[
\begin{aligned}\bar u_-(\vec p\,')(-\slashed k)u_-(\vec p)&=\varphi_{\dot a}^{\prime *}\kappa^{*\dot a}\kappa^a\varphi_a\\&=\langle p'\,k\rangle[k\,p],\end{aligned}\qquad\text{(50.29)}
\]
% Source: PDF p. 333.
\[
\bar u_-(\vec p\,')(-\slashed k)u_+(\vec p)=\bar u_+(\vec p\,')(-\slashed k)u_-(\vec p)=0.\qquad\text{(50.30)}
\]


## Problem 50-2

% Original-book equations directly referenced in Problem 50-2.
$\theta$ and $\varphi$ are the polar and azimuthal angles that specify the direction of the three-momentum $\vec p$, and $\omega=|\vec p|$.
% Source: PDF p. 261.
\[
\begin{aligned}u_s(\vec p)&=\exp(i\eta\hat{\vec p}\cdot\vec K)u_s(\vec0),\\v_s(\vec p)&=\exp(i\eta\hat{\vec p}\cdot\vec K)v_s(\vec0).\end{aligned}\qquad\text{(38.12)}
\]
% Source: PDF p. 331.
\[
u_-(\vec p)=\begin{pmatrix}\varphi_a\\0\end{pmatrix}.\qquad\text{(50.8)}
\]
% Source: PDF p. 331.
\[
\varphi_a=\sqrt{2\omega}\begin{pmatrix}-\sin(\tfrac12\theta)e^{-i\varphi}\\+\cos(\tfrac12\theta)\end{pmatrix},\qquad\text{(50.9)}
\]
% Source: PDF p. 331.
\[
p_{a\dot a}=-\varphi_a\varphi_{\dot a}^*.\qquad\text{(50.12)}
\]
% Source: PDF p. 331.
\[
u_+(\vec p)=\begin{pmatrix}0\\\varphi^{*\dot a}\end{pmatrix},\qquad\text{(50.13)}
\]
% Source: PDF p. 332.
\[
p_{a\dot a}=\begin{pmatrix}-p^0+p^3&p^1-ip^2\\p^1+ip^2&-p^0-p^3\end{pmatrix}.\qquad\text{(50.15)}
\]


## Problem 51-1

% Original-book equations directly referenced by Problem 51-1.

% Source: PDF p. 304, printed p. 282.

\[
\begin{aligned}
Z(\overline\eta,\eta,J)\propto\exp\!\left[ig\int d^4x
\left(\frac1i\frac{\delta}{\delta J(x)}\right)
\left(i\frac{\delta}{\delta\eta_\alpha(x)}\right)
\left(\frac1i\frac{\delta}{\delta\overline\eta_\alpha(x)}\right)\right]
Z_0(\overline\eta,\eta,J).
\end{aligned}\qquad\text{(45.2)}
\]


## Problem 52-3

% Original-book equations directly referenced by Problem 52-3.

% Source: PDF p. 347, printed p. 325.

\[
\beta_g(g,\lambda)=\frac{5g^3}{16\pi^2}+\cdots.\qquad\text{(52.15)}
\]

% Source: PDF p. 347, printed p. 325.

\[
\beta_\lambda(g,\lambda)=\frac{1}{16\pi^2}\left(3\lambda^2+8\lambda g^2-48g^4\right)+\cdots.\qquad\text{(52.16)}
\]


## Problem 55-1

% Original-book equations directly referenced by Problem 55-1.

% Source: PDF p. 363, printed p. 341.

\[
\vec k\cdot\vec\varepsilon_\lambda(\vec k)=0.\qquad\text{(55.13)}
\]

% Source: PDF p. 363, printed p. 341.

\[
\vec\varepsilon_{\lambda'}(\vec k)\cdot\vec\varepsilon_\lambda^*(\vec k)=\delta_{\lambda'\lambda}.
\qquad\text{(55.14)}
\]

% Source: PDF p. 363, printed p. 341.

\[
\sum_{\lambda=\pm}\varepsilon_{i\lambda}^*(\vec k)\varepsilon_{j\lambda}(\vec k)
=\delta_{ij}-\frac{k_i k_j}{\vec k^{\,2}}.\qquad\text{(55.15)}
\]

% Source: PDF p. 363, printed p. 341.

\[
a_\lambda(\vec k)=+i\,\vec\varepsilon_\lambda(\vec k)\cdot
\int d^3x\,e^{-ikx}\overleftrightarrow{\partial_0}\vec A(x).
\qquad\text{(55.16)}
\]

% Source: PDF p. 363, printed p. 341.

\[
a_\lambda^\dagger(\vec k)=-i\,\vec\varepsilon_\lambda^*(\vec k)\cdot
\int d^3x\,e^{+ikx}\overleftrightarrow{\partial_0}\vec A(x).
\qquad\text{(55.17)}
\]
Here $f\overleftrightarrow{\partial_\mu}g=f(\partial_\mu g)-(\partial_\mu f)g$.

% Source: PDF p. 364, printed p. 342.

\[
\Pi_i=\frac{\partial\mathcal L}{\partial\dot A_i}=\dot A_i.\qquad\text{(55.18)}
\]

% Source: PDF p. 364, printed p. 342.

\[
\begin{aligned}
\mathcal H&=\Pi_i\dot A_i-\mathcal L\\
&=\tfrac12\Pi_i\Pi_i+\tfrac12\nabla_j A_i\nabla_j A_i-J_iA_i+\mathcal H_{\mathrm{coul}}.
\end{aligned}\qquad\text{(55.19)}
\]
Here $\mathcal H_{\mathrm{coul}}=-\mathcal L_{\mathrm{coul}}$.

% Source: PDF p. 364, printed p. 342.

\[
\begin{aligned}
[A_i(\vec x,t),\Pi_j(\vec y,t)]
&=i\left(\delta_{ij}-\frac{\nabla_i\nabla_j}{\nabla^2}\right)\delta^3(\vec x-\vec y)\\
&=i\int\frac{d^3k}{(2\pi)^3}\,e^{i\vec k\cdot(\vec x-\vec y)}
\left(\delta_{ij}-\frac{k_i k_j}{\vec k^{\,2}}\right).
\end{aligned}\qquad\text{(55.20)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda(\vec k),a_{\lambda'}(\vec k')]=0.\qquad\text{(55.21)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda^\dagger(\vec k),a_{\lambda'}^\dagger(\vec k')]=0.\qquad\text{(55.22)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda(\vec k),a_{\lambda'}^\dagger(\vec k')]
=(2\pi)^3\,2\omega\,\delta^3(\vec k'-\vec k)\delta_{\lambda\lambda'}.
\qquad\text{(55.23)}
\]


## Problem 55-2

% Original-book equations directly referenced by Problem 55-2.

% Source: PDF p. 363, printed p. 341.

\[
\vec A(x)=\sum_{\lambda=\pm}\int\widetilde{dk}\,
\left[\vec\varepsilon_\lambda^*(\vec k)a_\lambda(\vec k)e^{ikx}
+\vec\varepsilon_\lambda(\vec k)a_\lambda^\dagger(\vec k)e^{-ikx}\right].
\qquad\text{(55.11)}
\]
Here $k^0=\omega=|\vec k|$ and $\widetilde{dk}=d^3k/[(2\pi)^3\,2\omega]$; $\vec\varepsilon_\pm(\vec k)$ are polarization vectors.

% Source: PDF p. 363, printed p. 341.

\[
\vec\varepsilon_{\lambda'}(\vec k)\cdot\vec\varepsilon_\lambda^*(\vec k)=\delta_{\lambda'\lambda}.
\qquad\text{(55.14)}
\]

% Source: PDF p. 364, printed p. 342.

\[
\begin{aligned}
\mathcal H&=\Pi_i\dot A_i-\mathcal L\\
&=\tfrac12\Pi_i\Pi_i+\tfrac12\nabla_j A_i\nabla_j A_i-J_iA_i+\mathcal H_{\mathrm{coul}}.
\end{aligned}\qquad\text{(55.19)}
\]
Here $\mathcal H_{\mathrm{coul}}=-\mathcal L_{\mathrm{coul}}$.

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda(\vec k),a_{\lambda'}(\vec k')]=0.\qquad\text{(55.21)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda^\dagger(\vec k),a_{\lambda'}^\dagger(\vec k')]=0.\qquad\text{(55.22)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda(\vec k),a_{\lambda'}^\dagger(\vec k')]
=(2\pi)^3\,2\omega\,\delta^3(\vec k'-\vec k)\delta_{\lambda\lambda'}.
\qquad\text{(55.23)}
\]

% Source: PDF p. 364, printed p. 342.

\[
\begin{aligned}
H={}&\sum_{\lambda=\pm}\int\widetilde{dk}\,\omega\,
a_\lambda^\dagger(\vec k)a_\lambda(\vec k)+2\mathcal E_0V\\
&{}-\int d^3x\,\vec J(x)\cdot\vec A(x)+H_{\mathrm{coul}}.
\end{aligned}\qquad\text{(55.24)}
\]
Here $\mathcal E_0=\frac12(2\pi)^{-3}\int d^3k\,\omega$ is the zero-point energy per unit volume, $V$ is the volume of space, and $H_{\mathrm{coul}}$ is the Coulomb hamiltonian.


## Problem 56-1

% Original-book equations directly referenced by Problem 56-1.

% Source: PDF p. 363, printed p. 341.

\[
\vec A(x)=\sum_{\lambda=\pm}\int\widetilde{dk}\,
\left[\vec\varepsilon_\lambda^*(\vec k)a_\lambda(\vec k)e^{ikx}
+\vec\varepsilon_\lambda(\vec k)a_\lambda^\dagger(\vec k)e^{-ikx}\right].
\qquad\text{(55.11)}
\]
Here $k^0=\omega=|\vec k|$ and $\widetilde{dk}=d^3k/[(2\pi)^3\,2\omega]$; $\vec\varepsilon_\pm(\vec k)$ are polarization vectors.

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda(\vec k),a_{\lambda'}(\vec k')]=0.\qquad\text{(55.21)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda^\dagger(\vec k),a_{\lambda'}^\dagger(\vec k')]=0.\qquad\text{(55.22)}
\]

% Source: PDF p. 364, printed p. 342.

\[
[a_\lambda(\vec k),a_{\lambda'}^\dagger(\vec k')]
=(2\pi)^3\,2\omega\,\delta^3(\vec k'-\vec k)\delta_{\lambda\lambda'}.
\qquad\text{(55.23)}
\]

% Source: PDF p. 367, printed p. 345.

\[
\langle0|T A^i(x)A^j(y)|0\rangle=\frac1i\Delta^{ij}(x-y).
\qquad\text{(56.9)}
\]

% Source: PDF p. 367, printed p. 345.

\[
\Delta^{ij}(x-y)=\int\frac{d^4k}{(2\pi)^4}
\frac{e^{ik(x-y)}}{k^2-i\epsilon}\sum_{\lambda=\pm}
\varepsilon^{i*}_\lambda(\vec k)\varepsilon^j_\lambda(\vec k).
\qquad\text{(56.10)}
\]


## Problem 6-1

% Original-book equations directly referenced by Problem 6-1.
\[
\langle q^{\prime\prime},t^{\prime\prime}|q^{\prime},t^{\prime}\rangle=\int\mathcal{D}q\,\exp\left[i\int_{t^{\prime}}^{t^{\prime\prime}}dt\,L(\dot q(t),q(t))\right],\qquad\text{(6.9)}
\]


## Problem 60-2

% Original-book equations directly referenced by Problem 60-2.

% Source: PDF p. 385, printed p. 363.

\[
-\slashed p=|p\rangle[p|+|p]\langle p|.\qquad\text{(60.6)}
\]
Here $p$ is a massless four-momentum.


## Problem 60-3

% Original-book equations directly referenced by Problem 60-3.

% Source: PDF p. 390, printed p. 368.

\[
\mathcal T_{+-+-}=2e^2\frac{\langle2\,4\rangle^2}{\langle1\,3\rangle\langle2\,3\rangle}.
\qquad\text{(60.31)}
\]


## Problem 60-4

% Original-book equations directly referenced by Problem 60-4.

% Source: PDF p. 390, printed p. 368.

\[
\begin{aligned}
\mathcal T_{+-+-}
&=-e^2\langle2|\slashed\varepsilon_-(k_4;q_4)
(\slashed p_1+\slashed k_3)\slashed\varepsilon_+(k_3;p_2)|1]/s_{13}\\
&=-e^2\frac{\sqrt2}{[q_4\,4]}\langle2\,4\rangle
[q_4|(\slashed p_1+\slashed k_3)|2\rangle[3\,1]
\frac{\sqrt2}{\langle2\,3\rangle}\frac1{s_{13}}.
\end{aligned}\qquad\text{(60.29)}
\]

% Source: PDF p. 390, printed p. 368.

\[
\mathcal T_{+-+-}=2e^2\frac{\langle2\,4\rangle^2}{\langle1\,3\rangle\langle2\,3\rangle}.
\qquad\text{(60.31)}
\]


## Problem 62-1

% Original-book equations directly referenced by Problem 62-1.

% Source: PDF p. 399, printed p. 377.

\[
\widetilde\Delta_{\mu\nu}(k)=\frac1{k^2-i\epsilon}
\left(P_{\mu\nu}(k)+\xi\frac{k_\mu k_\nu}{k^2}\right).
\qquad\text{(62.9)}
\]
Here $P^{\mu\nu}(k)=g^{\mu\nu}-k^\mu k^\nu/k^2$ is the projection matrix.


## Problem 65-2

% Original-book equations directly referenced by Problem 65-2.

% Source: PDF p. 416, printed p. 394.

\[
\mathcal L=\mathcal L_0+\mathcal L_1.\qquad\text{(65.1)}
\]

% Source: PDF p. 416, printed p. 394.

\[
\mathcal L_0=-\partial^\mu\varphi^\dagger\partial_\mu\varphi
-m^2\varphi^\dagger\varphi-\tfrac14F^{\mu\nu}F_{\mu\nu}.
\qquad\text{(65.2)}
\]

% Source: PDF p. 416, printed p. 394.

\[
\begin{aligned}
\mathcal L_1={}&iZ_1e[\varphi^\dagger\partial^\mu\varphi
-(\partial^\mu\varphi^\dagger)\varphi]A_\mu
-Z_4e^2\varphi^\dagger\varphi A^\mu A_\mu\\
&{}-\tfrac14 Z_\lambda\lambda(\varphi^\dagger\varphi)^2+\mathcal L_{\mathrm{ct}}.
\end{aligned}\qquad\text{(65.3)}
\]

% Source: PDF p. 416, printed p. 394.

\[
\begin{aligned}
\mathcal L_{\mathrm{ct}}={}&-(Z_2-1)\partial^\mu\varphi^\dagger\partial_\mu\varphi
-(Z_m-1)m^2\varphi^\dagger\varphi\\
&{}-\tfrac14(Z_3-1)F^{\mu\nu}F_{\mu\nu}.
\end{aligned}\qquad\text{(65.4)}
\]


## Problem 66-4

% Original-book equations directly referenced by Problem 66-4.

% Source: PDF p. 426, printed p. 404.

\[
\beta(e)=\frac{\sum_{i=1}^{N}Q_i^2}{12\pi^2}e^3+O(e^5).
\qquad\text{(66.12)}
\]
Here the $N$ Dirac fields have electric charges $Q_i e$.


## Problem 68-2

% Original-book equations directly referenced by Problem 68-2.

% Source: PDF p. 436, printed p. 414.

\[
(p'-p)_\mu\mathbf V^\mu(p',p)=Z_2^{-1}Z_1e
\left[\widetilde{\mathbf S}(p')^{-1}-\widetilde{\mathbf S}(p)^{-1}\right].
\qquad\text{(68.12)}
\]
Here $\mathbf V^\mu(p',p)$ is the exact photon-fermion-fermion vertex function, and $\widetilde{\mathbf S}(p)$ is the exact fermion propagator.


## Problem 69-1

% Original-book equations directly referenced by Problem 69-1.

% Source: PDF p. 439, printed p. 417.

\[
A_\mu(x)\longrightarrow U(x)A_\mu(x)U^\dagger(x)
+\frac{i}{g}U(x)\partial_\mu U^\dagger(x).
\qquad\text{(69.9)}
\]
Here $A_\mu(x)=A_\mu^a(x)T^a$ is a traceless hermitian matrix of fields, and $U(x)$ is a special unitary matrix.


## Problem 7-1

% Original-book equations directly referenced by Problem 7-1.
\[
G(t-t^{\prime})=\int_{-\infty}^{+\infty}\frac{dE}{2\pi}\frac{e^{-iE(t-t^{\prime})}}{-E^2+\omega^2-i\epsilon}.\qquad\text{(7.12)}
\]
\[
G(t-t^{\prime})=\frac{i}{2\omega}\exp[-i\omega|t-t^{\prime}|].\qquad\text{(7.14)}
\]


## Problem 7-2

% Original-book equations directly referenced by Problem 7-2.
\[
G(t-t^{\prime})=\frac{i}{2\omega}\exp[-i\omega|t-t^{\prime}|].\qquad\text{(7.14)}
\]
\[
\left(\frac{\partial^2}{\partial t^2}+\omega^2\right)G(t-t^{\prime})=\delta(t-t^{\prime}).\qquad\text{(7.13)}
\]


## Problem 7-3

% Original-book equations directly referenced by Problem 7-3.
\[
\begin{aligned}\langle0|TQ(t_1)Q(t_2)|0\rangle&=\left.\frac1i\frac{\delta}{\delta f(t_1)}\frac1i\frac{\delta}{\delta f(t_2)}\langle0|0\rangle_f\right|_{f=0}\\&=\left.\frac1i\frac{\delta}{\delta f(t_1)}\left[\int_{-\infty}^{+\infty}dt^{\prime}\,G(t_2-t^{\prime})f(t^{\prime})\right]\langle0|0\rangle_f\right|_{f=0}\\&=\left.\left[\frac1iG(t_2-t_1)+(\text{term with }f\text{s})\right]\langle0|0\rangle_f\right|_{f=0}\\&=\frac1iG(t_2-t_1).\end{aligned}\qquad\text{(7.16)}
\]
\[
\begin{aligned}\langle0|TQ(t_1)Q(t_2)Q(t_3)Q(t_4)|0\rangle=\frac1{i^2}\bigl[&G(t_1-t_2)G(t_3-t_4)\\&+G(t_1-t_3)G(t_2-t_4)\\&+G(t_1-t_4)G(t_2-t_3)\bigr].\end{aligned}\qquad\text{(7.17)}
\]


## Problem 70-1

% Original-book equations directly referenced by Problem 70-1.

% Source: PDF p. 445, printed p. 423.

\[
T(\mathrm R)D(\mathrm A)=C(\mathrm R)D(\mathrm R).
\qquad\text{(70.10)}
\]
Here $D(\mathrm R)$ is the dimension, $T(\mathrm R)$ is the index defined by $\operatorname{Tr}(T^a_{\mathrm R}T^b_{\mathrm R})=T(\mathrm R)\delta^{ab}$, and the quadratic Casimir obeys $T^a_{\mathrm R}T^a_{\mathrm R}=C(\mathrm R)\mathbf1$; $\mathrm A$ denotes the adjoint representation.


## Problem 70-2

% Original-book equations directly referenced by Problem 70-2.

% Source: PDF p. 445, printed p. 423.

\[
T(\mathrm R_1\oplus\mathrm R_2)=T(\mathrm R_1)+T(\mathrm R_2).
\qquad\text{(70.12)}
\]

% Source: PDF p. 447, printed p. 425.

\[
\mathrm N\otimes\overline{\mathrm N}=\mathrm1\oplus\mathrm A.
\qquad\text{(70.26)}
\]
Here $\mathrm N$ is the fundamental representation of $\mathrm{SU}(N)$, and $\overline{\mathrm N}$ is its complex conjugate.


## Problem 70-3

% Original-book equations directly referenced by Problem 70-3.

% Source: PDF p. 448, printed p. 426.

\[
\mathrm N\otimes\mathrm N=\mathrm1_{\mathrm S}\oplus\mathrm A_{\mathrm A}\oplus\mathrm S_{\mathrm S}.
\qquad\text{(70.29)}
\]
Here $\mathrm N$ is the fundamental representation of $\mathrm{SO}(N)$; the subscripts indicate the symmetric or antisymmetric part of the product. The representation $\mathrm S$ corresponds to a symmetric traceless pair of fundamental indices.


## Problem 70-5

% Original-book equations directly referenced by Problem 70-5.

% Source: PDF p. 445, printed p. 423.

\[
(T^a_{\mathrm R_1\otimes\mathrm R_2})_{iI,jJ}
=(T^a_{\mathrm R_1})_{ij}\delta_{IJ}+\delta_{ij}(T^a_{\mathrm R_2})_{IJ}.
\qquad\text{(70.13)}
\]
Here $i,I$ together constitute the row index, and $j,J$ together constitute the column index.


## Problem 76-1

% Original-book equations directly referenced in Problem 76-1.
Here $j_{\mathrm A}^\mu(x)\equiv\overline\Psi(x)\gamma^\mu\gamma_5\Psi(x)$. The state $\langle\vec p,\vec q|$ is a state of two outgoing photons with four-momenta $p$ and $q$, and polarization vectors $\varepsilon_\mu$ and $\varepsilon_\nu^\prime$, respectively.
% Source: PDF p. 493, printed p. 471.
\[
\langle\vec p,\vec q|\partial_\rho j_{\mathrm A}^\rho(z)|0\rangle=-\frac{g^2}{2\pi^2}\varepsilon^{\mu\nu\alpha\beta}p_\alpha q_\beta\varepsilon_\mu\varepsilon^\prime_\nu e^{-i(p+q)z}+O(g^4).\qquad\text{(76.29)}
\]
% Source: PDF p. 491, printed p. 469.
\[
\partial_\mu j_{\mathrm A}^\mu=-\frac{g^2}{16\pi^2}\varepsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}.\qquad\text{(76.14)}
\]


## Problem 77-1

% Original-book equations directly referenced in Problem 77-1.
We define the chiral gauge current $j^{a\mu}\equiv\overline\Psi T_{\mathrm R}^a\gamma^\mu P_{\mathrm L}\Psi$.
% Source: PDF p. 499, printed p. 477.
\[
D_\mu^{ab}j^{b\mu}=\frac{g^2}{24\pi^2}\varepsilon^{\mu\nu\rho\sigma}\partial_\mu\operatorname{Tr}\!\left[T_{\mathrm R}^a\left(A_\nu\partial_\rho A_\sigma-\frac12igA_\nu A_\rho A_\sigma\right)\right].\qquad\text{(77.35)}
\]


## Problem 77-2

% Original-book equations directly referenced in Problem 77-2.
Here $A_\mu\equiv T_{\mathrm R}^a A^a_\mu$ and $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu-ig[A_\mu,A_\nu]$.
% Source: PDF p. 499, printed p. 477.
\[
\partial_\mu j_{\mathrm A}^\mu=-\frac{g^2}{4\pi^2}\varepsilon^{\mu\nu\rho\sigma}\partial_\mu\operatorname{Tr}\!\left[A_\nu\partial_\rho A_\sigma-\frac23igA_\nu A_\rho A_\sigma\right].\qquad\text{(77.36)}
\]
% Source: PDF p. 495, printed p. 473.
\[
\partial_\mu j_{\mathrm A}^\mu=-\frac{g^2}{16\pi^2}\varepsilon^{\mu\nu\rho\sigma}\operatorname{Tr}F_{\mu\nu}F_{\rho\sigma}.\qquad\text{(77.7)}
\]


## Problem 8-1

% Original-book equations directly referenced by Problem 8-1.
\[
\Delta(x-x^{\prime})=\int\frac{d^4k}{(2\pi)^4}\frac{e^{ik(x-x^{\prime})}}{k^2+m^2-i\epsilon}.\qquad\text{(8.11)}
\]
\[
(-\partial_x^2+m^2)\Delta(x-x^{\prime})=\delta^4(x-x^{\prime}).\qquad\text{(8.12)}
\]


## Problem 8-2

% Original-book equations directly referenced by Problem 8-2.
\[
\Delta(x-x^{\prime})=\int\frac{d^4k}{(2\pi)^4}\frac{e^{ik(x-x^{\prime})}}{k^2+m^2-i\epsilon}.\qquad\text{(8.11)}
\]
\[
\begin{aligned}\Delta(x-x^{\prime})&=i\int\widetilde{d k}\,e^{i\vec{k}\cdot(\vec{x}-\vec{x}^{\prime})-i\omega|t-t^{\prime}|}\\&=i\theta(t-t^{\prime})\int\widetilde{d k}\,e^{ik(x-x^{\prime})}+i\theta(t^{\prime}-t)\int\widetilde{d k}\,e^{-ik(x-x^{\prime})},\end{aligned}\qquad\text{(8.13)}
\]
Here $\theta(t)$ is the unit step function and $\widetilde{d k}=d^3k/[(2\pi)^3\,2\omega]$.


## Problem 8-3

% Original-book equations directly referenced by Problem 8-3.
\[
\begin{aligned}\Delta(x-x^{\prime})&=i\int\widetilde{d k}\,e^{i\vec{k}\cdot(\vec{x}-\vec{x}^{\prime})-i\omega|t-t^{\prime}|}\\&=i\theta(t-t^{\prime})\int\widetilde{d k}\,e^{ik(x-x^{\prime})}+i\theta(t^{\prime}-t)\int\widetilde{d k}\,e^{-ik(x-x^{\prime})},\end{aligned}\qquad\text{(8.13)}
\]
Here $\theta(t)$ is the unit step function and $\widetilde{d k}=d^3k/[(2\pi)^3\,2\omega]$.
\[
(-\partial_x^2+m^2)\Delta(x-x^{\prime})=\delta^4(x-x^{\prime}).\qquad\text{(8.12)}
\]


## Problem 8-4

% Original-book equations directly referenced by Problem 8-4.
\[
\varphi(x)=\int\widetilde{d k}\,\bigl[a(\vec{k})e^{ikx}+a^*(\vec{k})e^{-ikx}\bigr].\qquad\text{(3.19)}
\]
Here $\widetilde{d k}\equiv d^3k/[(2\pi)^3\,2\omega]$, $\omega=(\vec{k}^{\,2}+m^2)^{1/2}$; after quantization $a^*$ denotes $a^\dagger$.
\[
\begin{aligned}{}[a(\vec{k}),a(\vec{k}^{\prime})]&=0,\\{}[a^\dagger(\vec{k}),a^\dagger(\vec{k}^{\prime})]&=0,\\{}[a(\vec{k}),a^\dagger(\vec{k}^{\prime})]&=(2\pi)^3\,2\omega\,\delta^3(\vec{k}-\vec{k}^{\prime}).\end{aligned}\qquad\text{(3.29)}
\]
\[
a(\vec{k})|0\rangle=0,\qquad\text{(5.3)}
\]
\[
\begin{aligned}\langle0|T\varphi(x_1)\varphi(x_2)|0\rangle&=\left.\frac1i\frac{\delta}{\delta J(x_1)}\frac1i\frac{\delta}{\delta J(x_2)}Z_0(J)\right|_{J=0}\\&=\left.\frac1i\frac{\delta}{\delta J(x_1)}\left[\int d^4x^{\prime}\,\Delta(x_2-x^{\prime})J(x^{\prime})\right]Z_0(J)\right|_{J=0}\\&=\left.\left[\frac1i\Delta(x_2-x_1)+(\text{term with }J\text{s})\right]Z_0(J)\right|_{J=0}\\&=\frac1i\Delta(x_2-x_1).\end{aligned}\qquad\text{(8.15)}
\]


## Problem 8-5

% Original-book equations directly referenced by Problem 8-5.
\[
\Delta(x-x^{\prime})=\int\frac{d^4k}{(2\pi)^4}\frac{e^{ik(x-x^{\prime})}}{k^2+m^2-i\epsilon}.\qquad\text{(8.11)}
\]


## Problem 8-7

% Original-book equations directly referenced by Problem 8-7.
\[
\begin{aligned}Z_0(J)&=\exp\left[\frac{i}{2}\int\frac{d^4k}{(2\pi)^4}\frac{\widetilde J(k)\widetilde J(-k)}{k^2+m^2-i\epsilon}\right]\\&=\exp\left[\frac{i}{2}\int d^4x\,d^4x^{\prime}\,J(x)\Delta(x-x^{\prime})J(x^{\prime})\right].\end{aligned}\qquad\text{(8.10)}
\]
\[
\langle0|T\varphi(x_1)\ldots|0\rangle=\left.\frac1i\frac{\delta}{\delta J(x_1)}\ldots Z_0(J)\right|_{J=0}.\qquad\text{(8.14)}
\]
\[
\langle0|T\varphi(x_1)\ldots\varphi(x_{2n})|0\rangle=\frac1{i^n}\sum_{\text{pairings}}\Delta(x_{i_1}-x_{i_2})\ldots\Delta(x_{i_{2n-1}}-x_{i_{2n}}).\qquad\text{(8.17)}
\]


## Problem 8-8

% Original-book equations directly referenced by Problem 8-8.
\[
\mathcal{H}_0=\frac12\Pi^2+\frac12(\vec{\nabla}\varphi)^2+\frac12m^2\varphi^2.\qquad\text{(8.1)}
\]


## Problem 80-1

% Original-book equations directly referenced in Problem 80-1.
% Source: PDF p. 512, printed p. 490.
\[
\begin{aligned}
\mathcal L={}&-\frac12\partial^\mu B^a\partial_\mu B^a+\frac13g\operatorname{Tr}(T^aT^bT^c)B^aB^bB^c\\
&-\frac14\lambda\operatorname{Tr}(T^aT^bT^cT^d)B^aB^bB^cB^d.
\end{aligned}\qquad\text{(80.6)}
\]
The propagator for the coefficient field $B^a$ is $\widetilde\Delta^{ab}(k^2)=\delta^{ab}/(k^2-i\epsilon)$. There is a three-point vertex with vertex factor $2ig\operatorname{Tr}(T^aT^bT^c)$, and a four-point vertex with vertex factor $-6i\lambda\operatorname{Tr}(T^aT^bT^cT^d)$. If the diagram is drawn in planar fashion (that is, with no crossed lines), then the ordering of the $a_i$ indices in the trace is determined by the cyclic ordering of the labels on the external lines (which we take to be couterclockwise). Then, each internal line contributes a factor of $-i/k^2$, each 3-point vertex a factor of $ig$, and each four-point vertex a factor of $-i\lambda$.


## Problem 80-2

% Original-book equations directly referenced in Problem 80-2.
% Source: PDF p. 514, printed p. 492.
\[
[\operatorname{Tr}(T^{a_1}\ldots T^{a_n})]^*=\operatorname{Tr}(T^{a_n}\ldots T^{a_1}).\qquad\text{(80.12)}
\]
The result is that the absolute square of any particular trace yields a factor of $N^4$, and the product of any trace times the complex conjugate of any other different trace yields a factor of $N^2$.


## Problem 81-1

% Original-book equations directly referenced in Problem 81-1.
% Source: PDF p. 523, printed p. 501.
\[
A(1^-,2^+,3^-,4^+)=\frac{\langle1\,3\rangle^4}{\langle1\,2\rangle\langle2\,3\rangle\langle3\,4\rangle\langle4\,1\rangle}.\qquad\text{(81.37)}
\]


## Problem 81-2

% Original-book equations directly referenced in Problem 81-2.
% Source: PDF p. 525, printed p. 503.
\[
\begin{aligned}
ig^2A(1^-_{\bar q},2^+_q,3,4)={}&(ig/\sqrt2)^2(1/i)[2|\slashed\varepsilon_3(-\slashed p_5/p_5^2)\slashed\varepsilon_4|1\rangle\\
&+(ig/\sqrt2)[2|\slashed\varepsilon_5|1\rangle\left.i\mathbf{V}_{345}\right|_{\varepsilon_5^\mu\varepsilon_5^\nu\,\to\,ig^{\mu\nu}/s_{12}}.
\end{aligned}\qquad\text{(81.47)}
\]
% Source: PDF p. 526, printed p. 504.
\[
A(1^-_{\bar q},2^+_q,3^+,4^-)=\frac{\langle1\,4\rangle^3\langle2\,4\rangle}{\langle1\,2\rangle\langle2\,3\rangle\langle3\,4\rangle\langle4\,1\rangle}.\qquad\text{(81.55)}
\]


## Problem 81-3

% Original-book equations directly referenced in Problem 81-3.
% Source: PDF p. 526, printed p. 504.
\[
A(1^-_{\bar q},2^+_q,3^-,4^+)=\frac{\langle1\,3\rangle^3\langle2\,3\rangle}{\langle1\,2\rangle\langle2\,3\rangle\langle3\,4\rangle\langle4\,1\rangle}.\qquad\text{(81.56)}
\]


## Problem 81-4

% Original-book equations directly referenced in Problem 81-4.
% Source: PDF p. 527, printed p. 505.
\[
\operatorname{Tr}(T^aT^bT^bT^a)=+(N^2-1)^2/N,\qquad\text{(81.58)}
\]
% Source: PDF p. 527, printed p. 505.
\[
\operatorname{Tr}(T^aT^bT^aT^b)=-(N^2-1)/N.\qquad\text{(81.59)}
\]
The normalization is that the index of the fundamental representation is one: $T(\mathbf N)=1$.


## Problem 81-5

% Original-book equations directly referenced in Problem 81-5.
% Source: PDF p. 527, printed p. 505.
\[
\begin{aligned}
\sum_{\mathrm{colors}}|\mathcal T|^2=g^4\Big[&\operatorname{Tr}(T^aT^bT^bT^a)(|A_3|^2+|A_4|^2)\\
&+\operatorname{Tr}(T^aT^bT^aT^b)(A_3^*A_4+A_4^*A_3)\Big],
\end{aligned}\qquad\text{(81.57)}
\]
Here $A_3\equiv A(1_{\bar q},2_q,3,4)$ and $A_4\equiv A(1_{\bar q},2_q,4,3)$.


## Problem 82-1

% Original-book equations directly referenced in Problem 82-1.
% Source: PDF p. 532, printed p. 510.
\[
\langle0|W_C|0\rangle=\exp[-(\widetilde c g^2/a)P],\qquad\text{(82.18)}
\]
Here $W_C$ is the Wilson loop, and $\widetilde c$ is a numerical constant that depends on the shape of $C$ and the details of the cutoff procedure.


## Problem 83-2

% Original-book equations directly referenced in Problem 83-2.
Here $v$ is a parameter with dimensions of mass, and $a$ is an undotted spinor index.
% Source: PDF p. 541, printed p. 519.
\[
\langle0|\chi^a_{\alpha i}\xi_a^{\alpha\bar\jmath}|0\rangle=-v^3\delta_i{}^{\bar\jmath},\qquad\text{(83.7)}
\]


## Problem 83-3

% Original-book equations directly referenced in Problem 83-3.
Here $U(x)=\exp[2i\pi^a(x)T^a/f_\pi]$, where $T^a=\tfrac12\sigma^a$ with $a=1,2,3$ are the generator matrices of $\mathrm{SU}(2)$, $\pi^a(x)$ are three real scalar fields to be identified with the pions, and $f_\pi$ is a parameter with dimensions of mass, the \textit{pion decay constant}.
% Source: PDF p. 542, printed p. 520.
\[
\begin{aligned}
\mathcal L={}&-\frac12\partial^\mu\pi^a\partial_\mu\pi^a\\
&+\frac16f_\pi^{-2}(\pi^a\pi^a\partial^\mu\pi^b\partial_\mu\pi^b-\pi^a\pi^b\partial^\mu\pi^b\partial_\mu\pi^a)+\ldots.
\end{aligned}\qquad\text{(83.13)}
\]
% Source: PDF p. 542, printed p. 520.
\[
\mathcal L=-\frac14f_\pi^2\operatorname{Tr}\partial^\mu U^\dagger\partial_\mu U.\qquad\text{(83.12)}
\]


## Problem 83-4

% Original-book equations directly referenced in Problem 83-4.
Here $U(x)=\exp[2i\pi^a(x)T^a/f_\pi]$, $T^a=\tfrac12\sigma^a$, and $M=\operatorname{diag}(m_u,m_d)$ with $\theta=0$.
% Source: PDF p. 542, printed p. 520.
\[
\mathcal L=-\frac14f_\pi^2\operatorname{Tr}\partial^\mu U^\dagger\partial_\mu U.\qquad\text{(83.12)}
\]
% Source: PDF p. 543, printed p. 521.
\[
\mathcal L_{\mathrm{mass}}=v^3\operatorname{Tr}(MU+M^\dagger U^\dagger).\qquad\text{(83.16)}
\]


## Problem 83-5

% Original-book equations directly referenced in Problem 83-5.
Here $u(x)\equiv\exp[i\pi^a(x)T^a/f_\pi]$ and $U(x)\equiv u^2(x)$. The hermitian vector fields are $v_\mu\equiv\tfrac12i[u^\dagger(\partial_\mu u)+u(\partial_\mu u^\dagger)]$ and $a_\mu\equiv\tfrac12i[u^\dagger(\partial_\mu u)-u(\partial_\mu u^\dagger)]$.
% Source: PDF p. 545, printed p. 523.
\[
\mathcal L=i\overline{\mathcal N}\slashed\partial\mathcal N-m_N\overline{\mathcal N}\mathcal N+\overline{\mathcal N}\slashed v\mathcal N-g_{\mathrm A}\overline{\mathcal N}\slashed a\gamma_5\mathcal N,\qquad\text{(83.27)}
\]
% Source: PDF p. 545, printed p. 523.
\[
N=(uP_{\mathrm L}+u^\dagger P_{\mathrm R})\mathcal N.\qquad\text{(83.26)}
\]
% Source: PDF p. 544, printed p. 522.
\[
\begin{aligned}
\mathcal L={}&i\overline N\slashed\partial N-m_N\overline N(U^\dagger P_{\mathrm L}+UP_{\mathrm R})N\\
&-\frac12(g_{\mathrm A}-1)i\overline N\gamma^\mu(U\partial_\mu U^\dagger P_{\mathrm L}+U^\dagger\partial_\mu UP_{\mathrm R})N,
\end{aligned}\qquad\text{(83.23)}
\]


## Problem 87-3

% Original-book equations directly referenced in Problem 87-3.
Here $(\tau^a)_{ij}\equiv ig_a(\mathcal T^a)_{ij}$ are real antisymmetric matrices, and $\phi_i(x)=v_i+\chi_i(x)$.
% Source: PDF p. 561, printed p. 539.
\[
F^a{}_i\equiv(\tau^a)_{ij}v_j.\qquad\text{(86.12)}
\]


## Problem 87-4

% Original-book equations directly referenced in Problem 87-4.
% Source: PDF p. 568, printed p. 546.
\[
\begin{aligned}
\mathcal L={}&-\frac14F^{\mu\nu}F_{\mu\nu}-\frac14Z^{\mu\nu}Z_{\mu\nu}-D^{\dagger\mu}W^{-\nu}D_\mu W^+_\nu+D^{\dagger\mu}W^{-\nu}D_\nu W^+_\mu\\
&+ie(F^{\mu\nu}+\cot\theta_{\mathrm W}Z^{\mu\nu})W^+_\mu W^-_\nu\\
&-\frac12(e^2/\sin^2\theta_{\mathrm W})(W^{+\mu}W^-_\mu W^{+\nu}W^-_\nu-W^{+\mu}W^+_\mu W^{-\nu}W^-_\nu)\\
&-(M_{\mathrm W}^2W^{+\mu}W^-_\mu+\tfrac12M_{\mathrm Z}^2Z^\mu Z_\mu)(1+v^{-1}H)^2\\
&-\frac12\partial^\mu H\partial_\mu H-\frac12m_{\mathrm H}^2H^2-\frac12m_{\mathrm H}^2v^{-1}H^3-\frac18m_{\mathrm H}^2v^{-2}H^4,
\end{aligned}\qquad\text{(87.27)}
\]
Here $D_\mu=\partial_\mu-ie(A_\mu+\cot\theta_{\mathrm W}Z_\mu)$, $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$, and $Z_{\mu\nu}\equiv\partial_\mu Z_\nu-\partial_\nu Z_\mu$.


## Problem 88-1

% Original-book equations directly referenced in Problem 88-1.
% Source: PDF p. 571, printed p. 549.
\[
(\mathbf2,-\tfrac12)\otimes(\mathbf2,-\tfrac12)\otimes(\mathbf1,+1)=(\mathbf1,0)\oplus(\mathbf3,0).\qquad\text{(88.6)}
\]
There are no other gauge-invariant terms involving $\ell$ or $\bar e$ that have mass dimension four or less. Hence there are no other terms that we could add to $\mathcal L$ while preserving renormalizability.


## Problem 88-3

% Original-book equations directly referenced in Problem 88-3.
Let us consider the fields $\ell_{iI}$ and $\bar e_I$, where $I=1,2,3$ is a generation index.
% Source: PDF p. 574, printed p. 552.
\[
\mathcal L_{\mathrm{kin}}=i\ell_I^{\dagger i}\bar\sigma^\mu(D_\mu)_i{}^j\ell_{jI}+i\bar e_I^\dagger\bar\sigma^\mu D_\mu\bar e_I,\qquad\text{(88.32)}
\]
% Source: PDF p. 574, printed p. 552.
\[
\mathcal L_{\mathrm{Yuk}}=-\varepsilon^{ij}\varphi_i\ell_{jI}y_{IJ}\bar e_J+\mathrm{h.c.},\qquad\text{(88.33)}
\]
Here the repeated generation index is summed, and $y_{IJ}$ is a complex $3\times3$ matrix.


## Problem 88-4

% Original-book equations directly referenced in Problem 88-4.
Let the four-component fields be $\mathcal E$ for the electron, $\mathcal M$ for the muon, $\mathcal N_e$ for the electron neutrino, and $\mathcal N_m$ for the muon neutrino.
% Source: PDF p. 575, printed p. 553.
\[
\mathcal L_{\mathrm{eff}}=2\sqrt2\,G_{\mathrm F}(\overline{\mathcal E}_{\mathrm L}\gamma^\mu\mathcal N_{e\mathrm L})(\overline{\mathcal N}_{m\mathrm L}\gamma_\mu\mathcal M_{\mathrm L}).\qquad\text{(88.36)}
\]
% Source: PDF p. 575, printed p. 553.
\[
\mathcal L_{\mathrm{eff}}=-4\sqrt2\,G_{\mathrm F}(\overline{\mathcal M}^{\mathrm C}P_{\mathrm L}\mathcal N_e)(\overline{\mathcal E}P_{\mathrm R}\mathcal N_m^{\mathrm C}).\qquad\text{(88.37)}
\]
% Source: PDF p. 576, printed p. 554.
\[
\langle|\mathcal T|^2\rangle=64G_{\mathrm F}^2(p_1p_2^\prime)(p_1^\prime p_3^\prime).\qquad\text{(88.41)}
\]


## Problem 88-7

% Original-book equations directly referenced in Problem 88-7.
% Source: PDF p. 575, printed p. 553.
\[
\mathcal L_{\mathrm{eff}}=2\sqrt2\,G_{\mathrm F}(\overline{\mathcal E}_{\mathrm L}\gamma^\mu\mathcal N_{e\mathrm L})(\overline{\mathcal N}_{m\mathrm L}\gamma_\mu\mathcal M_{\mathrm L}).\qquad\text{(88.36)}
\]
% Source: PDF p. 574, printed p. 552.
\[
G_{\mathrm F}\equiv\frac{e^2}{4\sqrt2\sin^2\theta_{\mathrm W}M_{\mathrm W}^2}\qquad\text{(88.31)}
\]


## Problem 89-1

% Source: PDF pp. 578--579, printed pp. 556--557.
We introduce left-handed Weyl fields $q$, $\bar u$, and $\bar d$ in the representations
$(3,2,+\tfrac16)$, $(\bar3,1,-\tfrac23)$, and $(\bar3,1,+\tfrac13)$ of
$\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$.
Here the bar over the letter in the fields $\bar u$ and $\bar d$ is part of the name of the field, and does not denote any sort of conjugation.
\[
\mathcal L_{\mathrm{kin}}=i q^{\dagger\alpha i}\bar\sigma^\mu(D_\mu q)_{\alpha i}
+i\bar u^\dagger_\alpha\bar\sigma^\mu(D_\mu\bar u)^\alpha
+i\bar d^\dagger_\alpha\bar\sigma^\mu(D_\mu\bar d)^\alpha.
\qquad\text{(89.4)}
\]

The representation $(3,2,+\tfrac16)\oplus(\bar3,1,-\tfrac23)\oplus(\bar3,1,+\tfrac13)$ for the left-handed Weyl fields is complex; hence the gauge theory is chiral, and therefore parity violating.

We cannot write down a mass term involving $q$, $\bar u$, and/or $\bar d$ because there is no gauge-group singlet contained in any of the products of their representations.
\[
\mathcal L_{\mathrm{Yuk}}=-y^\prime\varepsilon^{ij}\phi_iq_{\alpha j}\bar d^\alpha-y^{\prime\prime}\phi^{\dagger i}q_{\alpha i}\bar u^\alpha+\mathrm{h.c.}
\qquad\text{(89.5)}
\]

where $\phi$ is the Higgs field in the $(1,2,-\tfrac12)$ representation, and $y^\prime$ and $y^{\prime\prime}$ are the Yukawa coupling constants.
\[
(1,2,+\tfrac12)\otimes(3,2,+\tfrac16)\otimes(\bar3,1,-\tfrac23)
=(1,1,0)\oplus\ldots.
\qquad\text{(89.7)}
\]

There are no other gauge-invariant terms involving $q$, $\bar u$, or $\bar d$ that have mass dimension four or less. Hence there are no other terms that we could add to $\mathcal L$ while preserving renormalizability.


## Problem 90-1

% Source: PDF pp. 584--585, printed pp. 562--563.
Here $L(x)$ and $R(x)$ are $2\times2$ unitary matrices that correspond to a general
$\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\times\mathrm{U}(1)_V$ gauge transformation;
we restrict the $\mathrm{U}(1)$ part of the transformation to the vector subgroup by requiring $\det L=\det R$ and $\operatorname{Tr}l_\mu=\operatorname{Tr}r_\mu$.
\[
l_\mu\to Ll_\mu L^\dagger+iL\partial_\mu L^\dagger.
\qquad\text{(90.2)}
\]

\[
r_\mu\to Rr_\mu R^\dagger+iR\partial_\mu R^\dagger.
\qquad\text{(90.3)}
\]

\[
U\to LUR^\dagger.
\qquad\text{(90.4)}
\]

\[
N_L\to LN_L.
\qquad\text{(90.5)}
\]

\[
N_R\to RN_R.
\qquad\text{(90.6)}
\]

where $N_L\equiv P_LN$ and $N_R\equiv P_RN$ are the left- and right-handed parts of the nucleon field.
\[
D_\mu U=\partial_\mu U-il_\mu U+iUr_\mu.
\qquad\text{(90.7)}
\]

\[
D_\mu U^\dagger=\partial_\mu U^\dagger+iU^\dagger l_\mu-ir_\mu U^\dagger.
\qquad\text{(90.8)}
\]

\[
D_\mu N_L=(\partial_\mu-il_\mu)N_L.
\qquad\text{(90.9)}
\]

\[
D_\mu N_R=(\partial_\mu-ir_\mu)N_R.
\qquad\text{(90.10)}
\]


## Problem 90-2

% Source: PDF pp. 584--585, printed pp. 562--563.
\[
\begin{aligned}
\mathcal L={}&-\tfrac14f_\pi^2\operatorname{Tr}\partial^\mu U^\dagger\partial_\mu U
+v^3\operatorname{Tr}(MU+M^\dagger U^\dagger)\\
&+i\bar N\slashed\partial N-m_N\bar N(U^\dagger P_L+UP_R)N\\
&-\tfrac12(g_A-1)i\bar N\gamma^\mu(U\partial_\mu U^\dagger P_L+U^\dagger\partial_\mu UP_R)N.
\end{aligned}
\qquad\text{(90.1)}
\]

where $U(x)=\exp[2i\pi^a(x)T^a/f_\pi]$, $\pi^a$ is the pion field, $N$ is the nucleon field,
$f_\pi$ is the pion decay constant, $M$ is the quark mass matrix, $v^3$ is the value of the quark condensate, $m_N$ is the nucleon mass, and $g_A$ is the axial vector coupling.
\[
D_\mu U=\partial_\mu U-il_\mu U+iUr_\mu.
\qquad\text{(90.7)}
\]

\[
D_\mu U^\dagger=\partial_\mu U^\dagger+iU^\dagger l_\mu-ir_\mu U^\dagger.
\qquad\text{(90.8)}
\]

\[
D_\mu N_L=(\partial_\mu-il_\mu)N_L.
\qquad\text{(90.9)}
\]

\[
D_\mu N_R=(\partial_\mu-ir_\mu)N_R.
\qquad\text{(90.10)}
\]
\[
N=(uP_L+u^\dagger P_R)\mathcal N.
\qquad\text{(90.11)}
\]
where $u^2=U$.
\[
\begin{aligned}
\mathcal L={}&-\tfrac14f_\pi^2\operatorname{Tr}\bigl(
\partial^\mu U^\dagger\partial_\mu U
-il^\mu U\overleftrightarrow\partial_\mu U^\dagger
-ir^\mu U^\dagger\overleftrightarrow\partial_\mu U\\
&\hspace{5em}+l^\mu l_\mu+r^\mu r_\mu-2l^\mu Ur_\mu U^\dagger\bigr)\\
&+v^3\operatorname{Tr}(MU+M^\dagger U^\dagger)
+i\overline{\mathcal N}\slashed\partial\mathcal N-m_N\overline{\mathcal N}\mathcal N\\
&+\overline{\mathcal N}(\slashed v+\tfrac12\slashed{\tilde l}+\tfrac12\slashed{\tilde r})\mathcal N
-g_A\overline{\mathcal N}(\slashed a+\tfrac12\slashed{\tilde l}-\tfrac12\slashed{\tilde r})\gamma_5\mathcal N.
\end{aligned}
\qquad\text{(90.12)}
\]

\[
v_\mu\equiv\tfrac12 i[u^\dagger(\partial_\mu u)+u(\partial_\mu u^\dagger)].
\qquad\text{(90.13)}
\]

\[
a_\mu\equiv\tfrac12 i[u^\dagger(\partial_\mu u)-u(\partial_\mu u^\dagger)].
\qquad\text{(90.14)}
\]

\[
\tilde l_\mu\equiv u^\dagger l_\mu u.
\qquad\text{(90.15)}
\]

\[
\tilde r_\mu\equiv ur_\mu u^\dagger.
\qquad\text{(90.16)}
\]


## Problem 90-4

% Source: PDF p. 589, printed p. 567.
Consider a neutron with four-momentum $p_n=(m_n,\vec0)$, and spin up along the $z$ axis; the decay amplitude is
\[
\mathcal T=\frac1{\sqrt2}G_Fc_1
[\bar u_p\gamma^\mu(1-g_A\gamma_5)u_n]
[\bar u_e\gamma_\mu(1-\gamma_5)v_{\bar\nu}].
\qquad\text{(90.42)}
\]

where $u_n\bar u_n=\tfrac12(1-\gamma_5\slashed z)(-\slashed p_n+m_n)$.
We take the absolute square of $\mathcal T$ and sum over the final spins.
Since the maximum available kinetic energy is $m_n-m_p-m_e=0.782\,\mathrm{MeV}\ll m_p$,
the proton is nonrelativistic, and we can use the approximations
$p_p\cdot p_e\simeq-m_pE_e$ and $p_p\cdot p_{\bar\nu}\simeq-m_pE_{\bar\nu}$
in addition to the exact formulae $p_n\cdot p_e=-m_nE_e$ and $p_n\cdot p_{\bar\nu}=-m_nE_{\bar\nu}$.
\[
\begin{aligned}
\langle|\mathcal T|^2\rangle={}&16G_F^2c_1^2(1+3g_A^2)m_nm_pE_eE_{\bar\nu}\\
&\times\left[1+a\frac{\vec p_e\cdot\vec p_{\bar\nu}}{E_eE_{\bar\nu}}
+A\frac{\hat{\vec z}\cdot\vec p_e}{E_e}
+B\frac{\hat{\vec z}\cdot\vec p_{\bar\nu}}{E_{\bar\nu}}\right].
\end{aligned}
\qquad\text{(90.43)}
\]

\[
a=\frac{1-g_A^2}{1+3g_A^2},\qquad
A=\frac{2g_A(1-g_A)}{1+3g_A^2},\qquad
B=\frac{2g_A(1+g_A)}{1+3g_A^2}.
\qquad\text{(90.44)}
\]


## Problem 90-7

% Source: PDF p. 592, printed p. 570.
This interaction leads to a $\pi^0\to\gamma\gamma$ decay amplitude of
\[
\mathcal T=-\frac{e^2}{4\pi^2 f_\pi}\varepsilon^{\mu\nu\rho\sigma}
k_{1\mu}\varepsilon_{1\nu}k_{2\rho}\varepsilon_{2\sigma}.
\qquad\text{(90.58)}
\]

\[
\Gamma=\frac{\alpha^2m_\pi^3}{64\pi^3f_\pi^2}.
\qquad\text{(90.59)}
\]


## Problem 92-2

% Source: PDF p. 601, printed p. 579.
Given a smooth map $U(\varphi)$, its winding number can be written as
\[
n=\frac{i}{2\pi}\int_0^{2\pi}d\varphi\,U\partial_\varphi U^\dagger.
\qquad\text{(92.11)}
\]
where $U^\dagger$ is the complex conjugate of $U$.


## Problem 92-4

% Source: PDF p. 604, printed p. 582.
It is convenient to define a dimensionless radial coordinate $\rho\equiv evr=m_Vr$.
Let us also define $\beta^2\equiv\lambda/e^2=m_S^2/m_V^2$.
A prime now denotes a derivative with respect to $\rho$.
\[
f''+\frac{f'}\rho-\frac{n^2f}{\rho^2}(1-a)^2+\tfrac12\beta^2(1-f^2)f=0.
\qquad\text{(92.30)}
\]

\[
a''-\frac{a'}\rho+(1-a)f^2=0.
\qquad\text{(92.31)}
\]

with the boundary conditions $a(0)=f(0)=0$ and $a(\infty)=f(\infty)=1$.
For $\rho\ll1$, we can show that $a(\rho)\sim\rho^2$ and $f(\rho)\sim\rho^n$;
and for $\rho\gg1$, that $1-a(\rho)\sim e^{-\rho}$ and $1-f(\rho)\sim e^{-c\rho}$,
where $c=\min(\beta,2)$.


## Problem 92-5

% Source: PDF p. 605, printed p. 583.
Given a smooth map $\hat\phi^a(\theta,\varphi)$, its winding number can be written as
\[
n=\frac1{8\pi}\int d^2\theta\,\varepsilon^{abc}\varepsilon^{ij}\hat\phi^a\partial_i\hat\phi^b\partial_j\hat\phi^c.
\qquad\text{(92.35)}
\]

where $d^2\theta=d\theta\,d\varphi$, $\partial_1=\partial/\partial\theta$,
$\partial_2=\partial/\partial\varphi$, and $\varepsilon^{12}=-\varepsilon^{21}=+1$.


## Problem 92-6

% Source: PDF p. 605, printed p. 583.
Given a smooth map $\hat\phi^a(\theta,\varphi)$, its winding number can be written as
\[
n=\frac1{8\pi}\int d^2\theta\,\varepsilon^{abc}\varepsilon^{ij}\hat\phi^a\partial_i\hat\phi^b\partial_j\hat\phi^c.
\qquad\text{(92.35)}
\]

where $d^2\theta=d\theta\,d\varphi$, $\partial_1=\partial/\partial\theta$,
$\partial_2=\partial/\partial\varphi$, and $\varepsilon^{12}=-\varepsilon^{21}=+1$.


## Problem 93-2

% Source: PDF p. 614, printed p. 592.
\[
|\theta\rangle=\sum_{n=-\infty}^{+\infty}e^{-in\theta}|n\rangle.
\qquad\text{(93.7)}
\]


## Problem 93-3

% Source: PDF p. 613, printed p. 591.
Given a smooth map $U(\vec x)$, its winding number can be written as
\[
n=-\frac1{24\pi^2}\int d^3x\,\varepsilon^{ijk}
\operatorname{Tr}[(U\partial_iU^\dagger)(U\partial_jU^\dagger)(U\partial_kU^\dagger)].
\qquad\text{(93.3)}
\]


## Problem 93-5

% Source: PDF pp. 617, 619, printed pp. 595, 597.
We begin by defining the polar angles $\chi$ and $\psi$, and the azimuthal angle $\varphi$, via
\[
\hat x_\mu=(\sin\chi\sin\psi\cos\varphi,\sin\chi\sin\psi\sin\varphi,\sin\chi\cos\psi,\cos\chi).
\qquad\text{(93.15)}
\]
\[
\begin{aligned}
n=-\frac1{24\pi^2}\int_0^\pi d\chi\int_0^\pi d\psi\int_0^{2\pi}d\varphi\,
\varepsilon^{\alpha\beta\gamma}\operatorname{Tr}[&(U\partial_\alpha U^\dagger)
(U\partial_\beta U^\dagger)\\[-2pt]&\times(U\partial_\gamma U^\dagger)].
\end{aligned}
\qquad\text{(93.16)}
\]

where $\alpha,\beta,\gamma$ run over $\chi,\psi,\varphi$;
$\partial_\varphi=\partial/\partial\varphi$, etc.; and $\varepsilon^{\chi\psi\varphi}=+1$.
\[
\begin{aligned}
U(\hat x)&=\frac{x_4+i\vec x\cdot\vec\sigma}{\rho}\\
&=\begin{pmatrix}
\cos\chi+i\sin\chi\cos\psi&i\sin\chi\sin\psi\,e^{-i\varphi}\\
i\sin\chi\sin\psi\,e^{+i\varphi}&\cos\chi-i\sin\chi\cos\psi
\end{pmatrix}.
\end{aligned}
\qquad\text{(93.29)}
\]


## Problem 93-6

% Source: PDF pp. 617, 619, printed pp. 595, 597.
We begin by defining the polar angles $\chi$ and $\psi$, and the azimuthal angle $\varphi$, via
\[
\hat x_\mu=(\sin\chi\sin\psi\cos\varphi,\sin\chi\sin\psi\sin\varphi,\sin\chi\cos\psi,\cos\chi).
\qquad\text{(93.15)}
\]
\[
\begin{aligned}
n=-\frac1{24\pi^2}\int_0^\pi d\chi\int_0^\pi d\psi\int_0^{2\pi}d\varphi\,
\varepsilon^{\alpha\beta\gamma}\operatorname{Tr}[&(U\partial_\alpha U^\dagger)
(U\partial_\beta U^\dagger)\\[-2pt]&\times(U\partial_\gamma U^\dagger)].
\end{aligned}
\qquad\text{(93.16)}
\]

where $\alpha,\beta,\gamma$ run over $\chi,\psi,\varphi$;
$\partial_\varphi=\partial/\partial\varphi$, etc.; and $\varepsilon^{\chi\psi\varphi}=+1$.
\[
\begin{aligned}
U(\hat x)&=\frac{x_4+i\vec x\cdot\vec\sigma}{\rho}\\
&=\begin{pmatrix}
\cos\chi+i\sin\chi\cos\psi&i\sin\chi\sin\psi\,e^{-i\varphi}\\
i\sin\chi\sin\psi\,e^{+i\varphi}&\cos\chi-i\sin\chi\cos\psi
\end{pmatrix}.
\end{aligned}
\qquad\text{(93.29)}
\]


## Problem 94-1

% Source: PDF pp. 625--627, printed pp. 603--605.
\[
MU_0=M_0-i\theta\tilde m I+O(\theta^2).
\qquad\text{(94.15)}
\]

\[
M_0=\begin{pmatrix}m_u&0\\0&m_d\end{pmatrix}.
\qquad\text{(94.16)}
\]

\[
\tilde m=\frac{m_um_d}{m_u+m_d}.
\qquad\text{(94.17)}
\]

\[
U(x)=u_0u^2(x)u_0.
\qquad\text{(94.18)}
\]

where $u_0^2=U_0$ and $u(x)=\exp[i\pi^a(x)T^a/f_\pi]$.
We also define $\tilde U(x)=u^2(x)$, and a new nucleon field $\mathcal N$ via
\[
N=(u_0uP_L+u_0^\dagger u^\dagger P_R)\mathcal N.
\qquad\text{(94.19)}
\]

\[
\begin{aligned}
\mathcal L={}&-\tfrac14f_\pi^2\operatorname{Tr}\partial^\mu\tilde U^\dagger\partial_\mu\tilde U
+v^3\operatorname{Tr}[(MU_0)\tilde U+(MU_0)^\dagger\tilde U^\dagger]\\
&+i\overline{\mathcal N}\slashed\partial\mathcal N-m_N\overline{\mathcal N}\mathcal N
+\overline{\mathcal N}\slashed v\mathcal N-g_A\overline{\mathcal N}\slashed a\gamma_5\mathcal N\\
&-\tfrac12c_+\overline{\mathcal N}[u(MU_0)u+u^\dagger(MU_0)^\dagger u^\dagger]\mathcal N\\
&+\tfrac12c_-\overline{\mathcal N}[u(MU_0)u-u^\dagger(MU_0)^\dagger u^\dagger]\gamma_5\mathcal N\\
&-c_3\operatorname{Tr}[(MU_0)\tilde U+(MU_0)^\dagger\tilde U^\dagger]\overline{\mathcal N}\mathcal N\\
&+c_4\operatorname{Tr}[(MU_0)\tilde U-(MU_0)^\dagger\tilde U^\dagger]\overline{\mathcal N}\gamma_5\mathcal N.
\end{aligned}
\qquad\text{(94.20)}
\]

where $v_\mu=\tfrac12i[u^\dagger(\partial_\mu u)+u(\partial_\mu u^\dagger)]$,
$a_\mu=\tfrac12i[u^\dagger(\partial_\mu u)-u(\partial_\mu u^\dagger)]$,
and $c_\pm=c_1\pm c_2$.
\[
\mathcal L_\theta=-i\theta\tilde m(c_-+4c_4)\overline{\mathcal N}\gamma_5\mathcal N
-(\theta c_+\tilde m/f_\pi)\pi^a\overline{\mathcal N}\sigma^a\mathcal N+\ldots.
\qquad\text{(94.22)}
\]

We can eliminate the first term with a field redefinition of the form
$\mathcal N\to e^{-i\alpha\gamma_5}\mathcal N$.


## Problem 94-2

% Source: PDF p. 625, printed p. 603.
\[
\begin{aligned}
\mathcal L={}&-\tfrac14f_\pi^2\operatorname{Tr}\partial^\mu U^\dagger\partial_\mu U
+v^3\operatorname{Tr}(MU+M^\dagger U^\dagger)\\
&+i\bar N\slashed\partial N-m_N\bar N(U^\dagger P_L+UP_R)N\\
&-\tfrac12(g_A-1)i\bar N\gamma^\mu(U\partial_\mu U^\dagger P_L+U^\dagger\partial_\mu UP_R)N\\
&-c_1\bar N(MP_L+M^\dagger P_R)N
-c_2\bar N(U^\dagger M^\dagger U^\dagger P_L+UMUP_R)N\\
&-c_3\operatorname{Tr}(MU+M^\dagger U^\dagger)\bar N(U^\dagger P_L+UP_R)N\\
&-c_4\operatorname{Tr}(MU-M^\dagger U^\dagger)\bar N(U^\dagger P_L-UP_R)N.
\end{aligned}
\qquad\text{(94.9)}
\]

\[
M=\begin{pmatrix}m_u&0\\0&m_d\end{pmatrix}e^{-i\theta/2}.
\qquad\text{(94.10)}
\]

\[
V(U)=-v^3\operatorname{Tr}MU+\mathrm{h.c.}
\qquad\text{(94.11)}
\]

where $U$ is a $2\times2$ special unitary matrix field representing the pions,
$N$ is the field for the nucleon doublet, $M$ is the quark mass matrix,
$v^3$ is the value of the quark condensate, and $g_A$ and $c_i$ are numerical constants.


## Problem 95-1

% Source: PDF p. 632, printed p. 610.
\[
\{Q_{aA},Q^\dagger_{\dot aB}\}=-2\delta_{AB}\sigma^\mu_{a\dot a}P_\mu.
\qquad\text{(95.6)}
\]

Here $a$ is a left-handed spinor index, and $A$ is an internal index that runs from $1$ to $\mathcal N$, where the allowed values of $\mathcal N$ are $1$, $2$, and $4$.


## Problem 95-2

% Source: PDF p. 635, printed p. 613.
\[
\{\psi_c,Q_a\}=-i\sqrt2\,\varepsilon_{ac}F,\qquad
\{\psi_c,Q^\dagger_{\dot a}\}=-\sqrt2\,\sigma^\mu_{c\dot a}\partial_\mu A.
\qquad\text{(95.34)}
\]


## Problem 97-3

% Source: PDF p. 652, printed p. 630.
\[
\begin{aligned}
\mathcal L_{X,\mathrm{eff}}^{|\Delta B|=1}
&=\frac{g_5^2}{2M_X^2}\varepsilon^{ij}\varepsilon^{\alpha\beta\gamma}
(\bar d^\dagger_\alpha\bar\sigma^\mu\ell_i-\bar e^\dagger\bar\sigma^\mu q_{i\alpha})
\bar u^\dagger_\beta\bar\sigma_\mu q_{j\gamma}+\mathrm{h.c.}\\
&=-\frac{g_5^2}{M_X^2}\varepsilon^{ij}\varepsilon^{\alpha\beta\gamma}
[(\ell_iq_{j\gamma})(\bar d^\dagger_\alpha\bar u^\dagger_\beta)
+(\bar e^\dagger\bar u^\dagger_\gamma)(q_{i\alpha}q_{j\beta})]+\mathrm{h.c.}
\end{aligned}
\qquad\text{(97.25)}
\]


## Problem 97-4

% Source: PDF pp. 574, 655, printed pp. 552, 633.
\[
\mathcal L_{\mathrm{eff}}=-Z_{C_1}C_1\mathcal O_1-Z_{C_2}C_2\mathcal O_2+\mathrm{h.c.},
\qquad\text{(97.43)}
\]

where $\mathcal O_1\equiv\varepsilon^{ij}\varepsilon^{\alpha\beta\gamma}(\ell_iq_{j\gamma})(\bar d_\alpha^\dagger\bar u_\beta^\dagger)$ and
$\mathcal O_2\equiv\varepsilon^{ij}\varepsilon^{\alpha\beta\gamma}(\bar e^\dagger\bar u_\gamma^\dagger)(q_{i\alpha}q_{j\beta})$.
\[
\begin{aligned}
\mathcal L_{\mathrm{eff}}&=\frac{g_2^2}{2M_W^2}J^{+\mu}J^-_\mu
+\frac{e^2}{2s_W^2c_W^2M_Z^2}J_Z^\mu J_{Z\mu}\\
&=\frac{e^2}{2s_W^2M_W^2}(J^{+\mu}J^-_\mu+J_Z^\mu J_{Z\mu})\\
&=2\sqrt2\,G_F(J^{+\mu}J^-_\mu+J_Z^\mu J_{Z\mu}).
\end{aligned}
\qquad\text{(88.30)}
\]

\textit{Source cross-reference note.} The source cites eq. (88.30), retained above;
the pion--nucleon vertex referred to is printed in eq. (83.30):
% Source: PDF p. 545, printed p. 523.
\[
\mathcal L=i\overline{\mathcal N}\slashed\partial\mathcal N
-m_N\overline{\mathcal N}\mathcal N
+(g_A/f_\pi)\partial_\mu\pi^a\overline{\mathcal N}T^a\gamma^\mu\gamma_5\mathcal N+\ldots.
\qquad\text{(83.30)}
\]

Here $\mathcal N$ is the Dirac field for the proton-neutron doublet, $\pi^a$ is the triplet of pion fields,
$m_N$ is the nucleon mass, $f_\pi$ is the pion decay constant, $g_A$ is the axial vector coupling,
and $T^a=\tfrac12\sigma^a$.


## Problem 97-5

% Source: PDF p. 655, printed p. 633.
\[
\begin{aligned}
(-1)(+1)e^2\ \to\ &\left[0+\frac{\varepsilon^{\alpha'\beta'\gamma}(T_3^a)_{\alpha'}{}^{\alpha}(T_3^a)_{\beta'}{}^{\beta}}{\varepsilon^{\alpha\beta\gamma}}\right]g_3^2
\\ &+\left[\frac{\varepsilon^{i'j'}(T_2^a)_{i'}{}^{i}(T_2^a)_{j'}{}^{j}}{\varepsilon^{ij}}+0\right]g_2^2
\\ &+\left[\left(-\frac12\right)\left(+\frac16\right)+\left(+\frac13\right)\left(-\frac23\right)\right]g_1^2.
\end{aligned}
\qquad\text{(97.44)}
\]

