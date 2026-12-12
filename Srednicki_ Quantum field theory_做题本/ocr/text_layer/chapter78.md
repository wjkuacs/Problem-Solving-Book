# Chapter 78: Background field gauge

## Problem 78-1

Compute the tree-level vertex factors in background field gauge for all vertices that connect one or more external gluons with two or more internal lines (ghost or gluon).

## Problem 78-2

Our one-loop corrections can be interpreted as functional determinants. Define
\[
\square_{\mathrm{R},(a,b)}\equiv\overline D^{\,2}+gT_{\mathrm R}^a\overline F^a_{\mu\nu}S^{\mu\nu}_{(a,b)},
\qquad\text{(78.38)}
\]
where $\overline D_\mu=\partial_\mu-ig(T^a_{\mathrm R})\overline A^a_\mu$ is the background-covariant derivative in the representation $\mathrm{R}$, implicitly multiplied by the indentity matrix for the $(a,b)$ representation of the Lorentz group, and $S^{\mu\nu}_{(a,b)}$ are the Lorentz generators for that representation; in particular,
\[
S^{\mu\nu}_{(1,1)}=0,
\qquad\text{(78.39)}
\]
\[
S^{\mu\nu}_{(2,1)\oplus(1,2)}=\frac{i}{4}[\gamma^\mu,\gamma^\nu],
\qquad\text{(78.40)}
\]
\[
(S^{\mu\nu}_{(2,2)})_{\alpha\beta}=-i(\delta^\mu_\alpha\delta^\nu_\beta-\delta^\nu_\alpha\delta^\mu_\beta).
\qquad\text{(78.41)}
\]
Show that the one-loop contribution to the terms in the quantum action that do not depend on the ghost fields is given by
\[
\begin{aligned}
\exp i\Gamma_{\text{1-loop}}(\overline A,0,0;\overline A)
&\propto(\det\square_{\mathrm A,(1,1)})^{+1}\\
&\quad\times(\det\square_{\mathrm A,(2,2)})^{-1/2}\\
&\quad\times(\det\square_{\mathrm R_{DF},(2,1)\oplus(1,2)})^{+1/2}\\
&\quad\times(\det\square_{\mathrm R_{CS},(1,1)})^{-1}.
\end{aligned}
\qquad\text{(78.42)}
\]
Verify that this expression agrees with the diagrammatic analysis in this section.
