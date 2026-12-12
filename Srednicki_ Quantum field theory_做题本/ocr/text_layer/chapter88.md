# Chapter 88: The standard model: lepton sector

## Problem 88-1

Verify the claim made immediately after eq. (88.6).

## Problem 88-2

Show that a neutrino always has negative helicity, and that an antineutrino always has positive helicity. Hint: see section 75.

## Problem 88-3

Show that the sum of eqs. (88.32) and (88.33), when rewritten in terms of fields of definite mass, has a global symmetry $\mathrm{U}(1)\times\mathrm{U}(1)\times\mathrm{U}(1)$. The corresponding charges are called \textit{electron number}, \textit{muon number}, and \textit{tau number}; the sum of the charges is the \textit{lepton number}. List the value of each charge for each Dirac field $\mathcal E_I$ and $\mathcal N_{LI}$.

## Problem 88-4

Compute $\langle|\mathcal T|^2\rangle$ for muon decay using eq. (88.36), without making the Fierz transformation to eq. (88.37), and verify eq. (88.41).

## Problem 88-5

\begin{enumerate}[label=\alph*)]
\item Write down the term in $\mathcal L_{\mathrm{eff}}$ that is relevant for and $\nu_\mu e^-\to\nu_\mu e^-$. Express your answer in the form
\[
\mathcal L_{\mathrm{eff}}=\frac1{\sqrt2}G_{\mathrm F}\overline{\mathcal N}\gamma^\mu(1-\gamma_5)\mathcal N\,\overline{\mathcal E}\gamma_\mu(C_{\mathrm V}-C_{\mathrm A}\gamma_5)\mathcal E,
\qquad\text{(88.43)}
\]
where $\mathcal N$ is the muon neutrino field, and determine the values of $C_{\mathrm V}$ and $C_{\mathrm A}$.
\item Repeat part (a) for $\nu_e e^-\to\nu_e e^-$.
\item Compute $\langle|\mathcal T|^2\rangle$ as a function of the Mandelstam variables, and $C_{\mathrm V}$ and $C_{\mathrm A}$.
\end{enumerate}

## Problem 88-6

Compute the rates for the decay processes $W^+\to e^+\nu_e$, $Z^0\to e^+e^-$, and $Z^0\to\nu_e\overline\nu_e$. Neglect the electron mass. Express your results in GeV.

## Problem 88-7

\textit{Anomalous dimension of the Fermi constant.} The coefficient of the effective interaction for muon decay, eq. (88.36), is subject to renormalization by quantum electrodynamic processes. In particular, we can compute its anomalous dimension $\gamma_G$, defined via
\[
\mu\frac{d}{d\mu}G_{\mathrm F}(\mu)=\gamma_G(\alpha)G_{\mathrm F}(\mu),
\qquad\text{(88.44)}
\]
where $\alpha=e^2/4\pi$ is the fine-structure constant in the $\overline{\mathrm{MS}}$ scheme with renormalization scale $\mu$.
\begin{enumerate}[label=\alph*)]
\item Argue that it is $G_{\mathrm F}(M_{\mathrm W})$ that is given by eq. (88.31).
\item Multiply eq. (88.36) by a renormalzing factor $Z_G$, and define
\[
\ln(Z_G/Z_2)=\sum_{n=1}^{\infty}\frac{\mathcal G_n(\alpha)}{\varepsilon^n},
\qquad\text{(88.45)}
\]
where $Z_2$ is the renormalizing factor for a field of unit charge in spinor electrodynamics. Show that
\[
\gamma_G(\alpha)=\alpha\mathcal G'_1(\alpha).
\qquad\text{(88.46)}
\]
\item If $\gamma_G(\alpha)=c_1\alpha+O(\alpha^2)$ and $\beta(\alpha)=b_1\alpha^2+O(\alpha^3)$, show that
\[
G_{\mathrm F}(\mu)=\left[\frac{\alpha(\mu)}{\alpha(M_{\mathrm W})}\right]^{c_1/b_1}G_{\mathrm F}(M_{\mathrm W})
\qquad\text{(88.47)}
\]
for $\mu<M_{\mathrm W}$. (For $\mu>M_{\mathrm W}$, we should not be using an effective interaction.)
\item If $\alpha(\mu)\ln(M_{\mathrm W}/\mu)\ll1$, show that eq. (88.47) becomes
\[
G_{\mathrm F}(\mu)=\bigl[1-c_1\alpha(\mu)\ln(M_{\mathrm W}/\mu)\bigr]G_{\mathrm F}(M_{\mathrm W}).
\qquad\text{(88.48)}
\]
\item Use a Fierz identity to rewrite eq. (88.36) in \textit{charge retention form},
\[
\mathcal L_{\mathrm{eff}}=2\sqrt2\,Z_GG_{\mathrm F}(\overline{\mathcal E}_{\mathrm L}\gamma^\mu\mathcal M_{\mathrm L})(\overline{\mathcal N}_{m\mathrm L}\gamma_\mu\mathcal N_{e\mathrm L}).
\qquad\text{(88.49)}
\]
\item Consider the process of muon decay with an extra photon connecting the $\mu$ and $e$ lines. Work in Lorenz gauge, and with the four-fermion vertex provided by eq. (88.49). Use your results from problem 62.2 to show that, in this gauge, there is no $O(\alpha)$ contribution to $Z_G$ in the $\overline{\mathrm{MS}}$ scheme.
\item Use your result from part (d), and your result for $Z_2$ in Lorenz gauge from problem 62.2, to show that $c_1=0$, and hence that $G_{\mathrm F}(\mu)=G_{\mathrm F}(M_{\mathrm W})$ at the one-loop level.
\end{enumerate}
