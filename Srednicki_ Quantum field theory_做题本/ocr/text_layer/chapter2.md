# Chapter 2: Lorentz invariance

## Problem 2-1

Verify that eq. (2.8) follows from eq. (2.3).

## Problem 2-2

Verify that eq. (2.14) follows from $U(\Lambda)^{-1}U(\Lambda')U(\Lambda)=U(\Lambda^{-1}\Lambda'\Lambda)$.

## Problem 2-3

Verify that eq. (2.16) follows from eq. (2.14).

## Problem 2-4

Verify that eq. (2.17) follows from eq. (2.16).

## Problem 2-5

Verify that eq. (2.18) follows from eq. (2.15).

## Problem 2-6

Verify that eq. (2.19) follows from eq. (2.18).

## Problem 2-7

What property should be attributed to the translation operator $T(a)$ that could be used to prove eq. (2.20)?

## Problem 2-8

a) Let $\Lambda=1+\delta\omega$ in eq. (2.26), and show that
\[
[\varphi(x),M^{\mu\nu}]=\mathcal{L}^{\mu\nu}\varphi(x),\qquad\text{(2.29)}
\]
where
\[
\mathcal{L}^{\mu\nu}\equiv\frac{\hbar}{i}(x^\mu\partial^\nu-x^\nu\partial^\mu).\qquad\text{(2.30)}
\]
b) Show that $[[\varphi(x),M^{\mu\nu}],M^{\rho\sigma}]=\mathcal{L}^{\mu\nu}\mathcal{L}^{\rho\sigma}\varphi(x)$.
\par c) Prove the Jacobi identity, $[[A,B],C]+[[B,C],A]+[[C,A],B]=0$. Hint: write out all the commutators.
\par d) Use your results from parts (b) and (c) to show that
\[
[\varphi(x),[M^{\mu\nu},M^{\rho\sigma}]]=(\mathcal{L}^{\mu\nu}\mathcal{L}^{\rho\sigma}-\mathcal{L}^{\rho\sigma}\mathcal{L}^{\mu\nu})\varphi(x).\qquad\text{(2.31)}
\]
e) Simplify the right-hand side of eq. (2.31) as much as possible.
\par f) Use your results from part (e) to verify eq. (2.16), up to the possibility of a term on the right-hand side that commutes with $\varphi(x)$ and its derivatives. (Such a term, called a central charge, in fact does not arise for the Lorentz algebra.)

## Problem 2-9

Let us write
\[
\Lambda^\rho{}_{\tau}=\delta^\rho{}_{\tau}+\frac{i}{2\hbar}\delta\omega_{\mu\nu}(S_V^{\mu\nu})^\rho{}_{\tau},\qquad\text{(2.32)}
\]
where
\[
(S_V^{\mu\nu})^\rho{}_{\tau}\equiv\frac{\hbar}{i}(g^{\mu\rho}\delta^\nu{}_{\tau}-g^{\nu\rho}\delta^\mu{}_{\tau})\qquad\text{(2.33)}
\]
are matrices which constitute the vector representation of the Lorentz generators.
\par a) Let $\Lambda=1+\delta\omega$ in eq. (2.27), and show that
\[
[\partial^\rho\varphi(x),M^{\mu\nu}]=\mathcal{L}^{\mu\nu}\partial^\rho\varphi(x)+(S_V^{\mu\nu})^\rho{}_{\tau}\partial^\tau\varphi(x).\qquad\text{(2.34)}
\]
b) Show that the matrices $S_V^{\mu\nu}$ must have the same commutation relations as the operators $M^{\mu\nu}$. Hint: see the previous problem.
\par c) For a rotation by an angle $\theta$ about the $z$ axis, we have
\[
\Lambda^\mu{}_{\nu}=\begin{pmatrix}1&0&0&0\\0&\cos\theta&-\sin\theta&0\\0&\sin\theta&\cos\theta&0\\0&0&0&1\end{pmatrix}.\qquad\text{(2.35)}
\]
Show that
\[\Lambda=\exp(-i\theta S_V^{12}/\hbar).\qquad\text{(2.36)}\]
d) For a boost by rapidity $\eta$ in the $z$ direction, we have
\[
\Lambda^\mu{}_{\nu}=\begin{pmatrix}\cosh\eta&0&0&\sinh\eta\\0&1&0&0\\0&0&1&0\\\sinh\eta&0&0&\cosh\eta\end{pmatrix}.\qquad\text{(2.37)}
\]
Show that
\[\Lambda=\exp(+i\eta S_V^{30}/\hbar).\qquad\text{(2.38)}\]
