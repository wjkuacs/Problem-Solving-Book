# Chapter 97: Grand unification

## Problem 97-1

Is the gauge symmetry of the $\mathrm{SU}(5)$ model anomalous? If it is, modify the model to turn it into a consistent quantum field theory. Prerequisite: section 75. Hint: see problem 70.4.

## Problem 97-2

Compute the $\Delta B=\pm1$ terms in the effective lagrangian that arise from $\phi$ exchange.

## Problem 97-3

Let us write eq. (97.25) as
\[
\mathcal L_{\mathrm{eff}}=-Z_{C_1}C_1\mathcal O_1-Z_{C_2}C_2\mathcal O_2+\mathrm{h.c.},
\qquad\text{(97.43)}
\]
where $\mathcal O_1\equiv\varepsilon^{ij}\varepsilon^{\alpha\beta\gamma}(\ell_iq_{j\gamma})(\bar d_\alpha^\dagger\bar u_\beta^\dagger)$ and $\mathcal O_2\equiv\varepsilon^{ij}\varepsilon^{\alpha\beta\gamma}(\bar e^\dagger\bar u_\gamma^\dagger)(q_{i\alpha}q_{j\beta})$, $Z_{C_1}$ and $Z_{C_2}$ are renormalizing factors, and $C_1$ and $C_2$ are coefficients that depend on the $\overline{\mathrm{MS}}$ renormalization scale $\mu$. At $\mu=M_X$, we have $C_1(M_X)=C_2(M_X)=4\pi\alpha_5(M_X)/M_X^2$.
\begin{enumerate}[label=\alph*)]
\item Working in Lorenz gauge, and using the results of problems 88.7 and 89.5, show that the one-loop contribution to $Z_{C_1}$ from gauge-boson exchange is given by $Z_m$ in spinor electrodynamics in Lorenz gauge, with
\[
\begin{aligned}
(-1)(+1)e^2\ \to\ &\left[0+\frac{\varepsilon^{\alpha'\beta'\gamma}(T_3^a)_{\alpha'}{}^{\alpha}(T_3^a)_{\beta'}{}^{\beta}}{\varepsilon^{\alpha\beta\gamma}}\right]g_3^2
\\ &+\left[\frac{\varepsilon^{i'j'}(T_2^a)_{i'}{}^{i}(T_2^a)_{j'}{}^{j}}{\varepsilon^{ij}}+0\right]g_2^2
\\ &+\left[\left(-\frac12\right)\left(+\frac16\right)+\left(+\frac13\right)\left(-\frac23\right)\right]g_1^2.
\end{aligned}
\qquad\text{(97.44)}
\]
Evaluate these coefficients.
\item Similarly, compute the one-loop contribution to $Z_{C_2}$ from gauge-boson exchange.
\item Compute the corresponding anomalous dimensions $\gamma_1$ and $\gamma_2$ of $C_1$ and $C_2$.
\item Compute the numerical values of $C_1(\mu)$ and $C_2(\mu)$ at $\mu=2\,\mathrm{GeV}$. For simplicity, take the top quark mass equal to $M_Z$, and all other quark masses less than $2\,\mathrm{GeV}$. Ignore electromagnetic renormalization below $M_Z$.
\end{enumerate}

## Problem 97-4

Consider the proton decay mode with the most stringent experimental bound, $p\to e^+\pi^0$. The terms in eq. (97.43) relevant for this mode are
\[
\mathcal L_{\mathrm{eff}}=C_1\varepsilon^{\alpha\beta\gamma}(eu_\gamma)(\bar d_\alpha^\dagger\bar u_\beta^\dagger)
+2C_2\varepsilon^{\alpha\beta\gamma}(\bar e^\dagger\bar u_\gamma^\dagger)(d_\alpha u_\beta)+\mathrm{h.c.}.
\qquad\text{(97.45)}
\]
Note that, under the $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ global symmetry of QCD that we discussed in section 83, the operator $u(\bar d^\dagger\bar u^\dagger)$ transforms as the first component of a $(2,1)$ representation, while the operator $\bar u^\dagger(du)$ is related by parity, and transforms as the first component of a $(1,2)$ representation. At low energies, we can replace these operators (up to an overall constant factor) with hadron fields with the same properties under Lorentz and $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\times\mathrm{U}(1)_V$ transformations.
\begin{enumerate}[label=\alph*)]
\item Show that $P_L(u\mathcal N)_1$ and $P_R(u^\dagger\mathcal N)_1$ transform appropriately. Here $u=\exp[i\pi^aT^a/f_\pi]$, where $\pi^a$ is the triplet of pion fields, and $\mathcal N_i$ is the Dirac field for the proton-neutron doublet.
\item Show that the low-energy version of eq. (97.45) is then
\[
\mathcal L_{\mathrm{eff}}=C_1A\overline{\mathcal E^{\mathrm C}}P_L(u\mathcal N)_1
+2C_2A\overline{\mathcal E^{\mathrm C}}P_R(u^\dagger\mathcal N)_1+\mathrm{h.c.},
\qquad\text{(97.46)}
\]
where $\mathcal E^{\mathrm C}$ is the charge conjugate of the Dirac field for the electron (in other words, $\mathcal E^{\mathrm C}$ is the Dirac field for the positron), and $A$ is a constant with dimensions of mass-cubed. Lattice calculations have yielded a value of $A=0.0090\,\mathrm{GeV}^3$ for $\mu=2\,\mathrm{GeV}$.
\item Write out the terms in eq. (97.46) that contain the proton field and either zero or one $\pi^0$ fields.
\item Compute the amplitude for $p\to e^+\pi^0$. Note that there are two contributing Feynman diagrams: one where eq. (97.46) supplies the proton-positron-pion vertex, and one where the proton emits a pion via the interaction in eq. (88.30), and then converts to a positron via the no-pion terms in eq. (97.46). Neglect the positron mass. Hint: your result should be proportional to $1+g_A$.
\item Compute the spin-averaged decay rate for $p\to e^+\pi^0$. Use the values of $C_1$ and $C_2$ for $\mu=2\,\mathrm{GeV}$ that you computed in problem 97.3. How does your answer compare with the naive estimate we made earlier? Hint: your result should be proportional to $C_1^2+4C_2^2$.
\end{enumerate}

## Problem 97-5

Consider the Yukawa couplings for the the down quark and charged lepton of one generation,
\[
\mathcal L_{\mathrm{Yuk}}=-Z_yy\varepsilon^{ij}\phi_i\ell_j\bar e
-Z_{y'}y'\varepsilon^{ij}\phi_iq_{\alpha j}\bar d^\alpha,
\qquad\text{(97.47)}
\]
where we have included renormalizing factors.
\begin{enumerate}[label=\alph*)]
\item Consider one-loop contributions from gauge-boson exchange to $Z_{y'}/Z_y$. Show that the only contributions of this type that do not cancel in the ratio are those where the gauge boson connects the two fermion lines.
\item Show that, in Lorenz gauge, these contributions to $Z_{y'}$ and $Z_y$ are given by $Z_m$ in spinor electrodynamics in Lorenz gauge, with a replacement analogous to eq. (97.44) that you should specify.
\item Let $r\equiv y'/y$, and compute the anomalous dimension of $r$.
\item Take $r(M_X)=1$, and evaluate $r(M_Z)$. For simplicity, take the top quark mass equal to $M_Z$.
\item Below $M_Z$, treat the top quark as heavy, and neglect the small electromagnetic contribution to the anomalous dimension of $r$. Compute $r(m_b)$, where $m_b=m_b(m_b)=4.3\,\mathrm{GeV}$ is the bottom quark mass parameter. Use your results to predict the tau lepton mass. How does your prediction compare with its observed value, $m_\tau=1.8\,\mathrm{GeV}$?
\end{enumerate}
