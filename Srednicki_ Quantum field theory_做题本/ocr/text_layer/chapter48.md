# Chapter 48: Spin-averaged cross sections

## Problem 48-1

The tedium of these calculations is greatly alleviated by making use of a symbolic manipulation program like Mathematica or Maple. One approach is brute force: compute $4\times4$ matrices like $\slashed p$ in the CM frame, and take their products and traces. If you are familiar with a symbolic-manipulation program, write one that does this. See if you can verify eqs. (48.26)–(48.29).

## Problem 48-2

Compute $\langle|\mathcal T|^2\rangle$ for $e^+e^-\to\varphi\varphi$. You should find that your result is the same as that for $e^-\varphi\to e^-\varphi$, but with $s\leftrightarrow t$, and an extra overall minus sign. This relationship is known as \emph{crossing symmetry}. There is an overall minus sign for each fermion that is moved from the initial to the final state.

## Problem 48-3

Compute $\langle|\mathcal T|^2\rangle$ for $e^-e^-\to e^-e^-$. You should find that your result is the same as that for $e^+e^-\to e^+e^-$, but with $s\leftrightarrow u$. This is another example of crossing symmetry.

## Problem 48-4

Suppose that $M>2m$, so that the scalar can decay to an electron-positron pair.
\par a) Compute the decay rate, summed over final spins.
\par b) Compute $|\mathcal T|^2$ for decay into an electron with spin $s_1$ and a positron with spin $s_2$. Take the fermion three-momenta to be along the $z$ axis, and let the $x$-axis be the spin-quantization axis. You should find that $|\mathcal T|^2=0$ if $s_1=-s_2$, or if $M=2m$ (so that the outgoing three-momentum of each fermion is zero). Discuss this in light of conservation of angular momentum and of parity. (Prerequisite: 40.)
\par c) Compute $|\mathcal T|^2$ for decay into an electron with helicity $s_1$ and a positron with helicity $s_2$. (See section 38 for the definition of helicity.) You should find that the decay rate is zero if $s_1=-s_2$. Discuss this in light of conservation of angular momentum and of parity.
\par d) Now consider changing the interaction to $\mathcal L_1=ig\varphi\overline\Psi\gamma_5\Psi$, and compute the spin-summed decay rate. Explain (in light of conservation of angular momentum and of parity) why the decay rate is larger than it was without the $i\gamma_5$ in the interaction.
\par e) Repeat parts (b) and (c) for the new form of the interaction, and explain any differences in the results.

## Problem 48-5

The charged pion $\pi^-$ is represented by a complex scalar field $\varphi$, the muon $\mu^-$ by a Dirac field $\mathcal M$, and the muon neutrino $\nu_\mu$ by a spin-projected Dirac field $P_L\mathcal N$, where $P_L=\frac12(1-\gamma_5)$. The charged pion can decay to a muon and a muon antineutrino via the interaction
\[\mathcal L_1=2c_1G_Ff_\pi\partial_\mu\varphi\overline{\mathcal M}\gamma^\mu P_L\mathcal N+\mathrm{h.c.},\qquad\text{(48.30)}\]
where $c_1$ is the cosine of the Cabibbo angle, $G_F$ is the Fermi constant, and $f_\pi$ is the pion decay constant.
\par a) Compute the charged pion decay rate $\Gamma$.
\par b) The charged pion mass is $m_\pi=139.6\,\mathrm{MeV}$, the muon mass is $m_\mu=105.7\,\mathrm{MeV}$, and the muon neutrino is massless. The Fermi constant is measured in muon decay to be $G_F=1.166\times10^{-5}\,\mathrm{GeV}^{-2}$, and the cosine of the Cabibbo angle is measured in nuclear beta decays to be $c_1=0.974$. The measured value of the charged pion lifetime is $2.603\times10^{-8}\,\mathrm s$. Determine the value of $f_\pi$ in MeV.
