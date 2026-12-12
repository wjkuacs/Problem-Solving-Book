# Chapter 11: Cross sections and decay rates

## Problem 11-1

a) Consider a theory of a two real scalar fields $A$ and $B$ with an interaction $\mathcal{L}_1=gAB^2$. Assuming that $m_A>2m_B$, compute the total decay rate of the $A$ particle at tree level.
\par b) Consider a theory of a real scalar field $\varphi$ and a complex scalar field $\chi$ with $\mathcal{L}_1=g\varphi\chi^\dagger\chi$. Assuming that $m_\varphi>2m_\chi$, compute the total decay rate of the $\varphi$ particle at tree level.

## Problem 11-2

Consider Compton scattering, in which a massless photon is scattered by an electron, initially at rest. (This is the FT frame.) In problem 59.1, we will compute $|\mathcal{T}|^2$ for this process (summed over the possible spin states of the scattered photon and electron, and averaged over the possible spin states of the initial photon and electron), with the result
\[
\begin{aligned}
|\mathcal{T}|^2=32\pi^2\alpha^2\biggl[&\frac{m^4+m^2(3s+u)-su}{(m^2-s)^2}+\frac{m^4+m^2(3u+s)-su}{(m^2-u)^2}\\
&+\frac{2m^2(s+u+2m^2)}{(m^2-s)(m^2-u)}\biggr]+O(\alpha^4),
\end{aligned}\quad\text{(11.50)}
\]
where $\alpha=1/137.036$ is the fine-structure constant.
\par a) Express the Mandelstam variables $s$ and $u$ in terms of the initial and final photon energies $\omega$ and $\omega'$.
\par b) Express the scattering angle $\theta_{\mathrm{FT}}$ between the initial and final photon three-momenta in terms of $\omega$ and $\omega'$.
\par c) Express the differential scattering cross section $d\sigma/d\Omega_{\mathrm{FT}}$ in terms of $\omega$ and $\omega'$. Show that your result is equivalent to the Klein--Nishina formula
\[
\frac{d\sigma}{d\Omega_{\mathrm{FT}}}=\frac{\alpha^2}{2m^2}\frac{\omega'^2}{\omega^2}\left[\frac{\omega}{\omega'}+\frac{\omega'}{\omega}-\sin^2\theta_{\mathrm{FT}}\right].\qquad\text{(11.51)}
\]

## Problem 11-3

Consider the process of muon decay, $\mu^-\to e^-\overline\nu_e\nu_\mu$. In section 88, we will compute $|\mathcal{T}|^2$ for this process (summed over the possible spin states of the decay products, and averaged over the possible spin states of the initial muon), with the result
\[
|\mathcal{T}|^2=64G_F^2(k_1\cdot k'_2)(k'_1\cdot k'_3),\qquad\text{(11.52)}
\]
where $G_F$ is the Fermi constant, $k_1$ is the four-momentum of the muon, and $k'_{1,2,3}$ are the four-momenta of the $\overline\nu_e$, $\nu_\mu$, and $e^-$, respectively. In the rest frame of the muon, its decay rate is therefore
\[
\Gamma=\frac{32G_F^2}{m}\int(k_1\cdot k'_2)(k'_1\cdot k'_3)\,d\mathrm{LIPS}_3(k_1),\qquad\text{(11.53)}
\]
where $k_1=(m,\vec0)$, and $m$ is the muon mass. The neutrinos are massless, and the electron mass is 200 times less than the muon mass, so we can take the electron to be massless as well. To evaluate $\Gamma$, we perform the following analysis.
\par a) Show that
\[
\Gamma=\frac{32G_F^2}{m}\int\widetilde{d k'_3}\,k_{1\mu}k'_{3\nu}\int k_2'{}^\mu k_1'{}^\nu\,d\mathrm{LIPS}_2(k_1-k'_3).\qquad\text{(11.54)}
\]
b) Use Lorentz invariance to argue that, for $m_{1'}=m_{2'}=0$,
\[
\int k_1'{}^\mu k_2'{}^\nu\,d\mathrm{LIPS}_2(k)=Ak^2g^{\mu\nu}+Bk^\mu k^\nu,\qquad\text{(11.55)}
\]
where $A$ and $B$ are numerical constants.
\par c) Show that, for $m_{1'}=m_{2'}=0$,
\[\int d\mathrm{LIPS}_2(k)=\frac1{8\pi}.\qquad\text{(11.56)}\]
d) By contracting both sides of eq. (11.55) with $g_{\mu\nu}$ and with $k_\mu k_\nu$, and using eq. (11.56), evaluate $A$ and $B$.
\par e) Use the results of parts (b) and (d) in eq. (11.54). Set $k_1=(m,\vec0)$, and compute $d\Gamma/dE_e$; here $E_e\equiv E'_3$ is the energy of the electron. Note that the maximum value of $E_e$ is reached when the electron is emitted in one direction, and the two neutrinos in the opposite direction; what is this maximum value?
\par f) Perform the integral over $E_e$ to obtain the muon decay rate $\Gamma$.
\par g) The measured lifetime of the muon is $2.197\times10^{-6}\,\mathrm{s}$. The muon mass is $105.66\,\mathrm{MeV}$. Determine the value of $G_F$ in $\mathrm{GeV}^{-2}$. (Your answer is too low by about 0.2\%, due to loop corrections to the decay rate.)
\par h) Define the energy spectrum of the electron $P(E_e)\equiv\Gamma^{-1}d\Gamma/dE_e$. Note that $P(E_e)\,dE_e$ is the probability for the electron to be emitted with energy between $E_e$ and $E_e+dE_e$. Draw a graph of $P(E_e)$ versus $E_e/m_\mu$.

## Problem 11-4

Consider a theory of three real scalar fields ($A$, $B$, and $C$) with
\[
\begin{aligned}
\mathcal{L}={}&-\frac12\partial^\mu A\partial_\mu A-\frac12m_A^2A^2\\
&-\frac12\partial^\mu B\partial_\mu B-\frac12m_B^2B^2\\
&-\frac12\partial^\mu C\partial_\mu C-\frac12m_C^2C^2+gABC.
\end{aligned}\qquad\text{(11.57)}
\]
Write down the tree-level scattering amplitude (given by the sum of the contributing tree diagrams) for each of the following processes:
\[
\begin{array}{lll}AA\to AA,&AA\to AB,&AA\to BB,\\AA\to BC,&AB\to AB,&AB\to AC.\end{array}\qquad\text{(11.58)}
\]
Your answers should take the form
\[
\mathcal{T}=g^2\left[\frac{c_s}{m_s^2-s}+\frac{c_t}{m_t^2-t}+\frac{c_u}{m_u^2-u}\right],\qquad\text{(11.59)}
\]
where, in each case, each $c_i$ is a positive integer, and each $m_i^2$ is $m_A^2$ or $m_B^2$ or $m_C^2$. Hint: $\mathcal{T}$ may be zero for some processes.
