# Chapter 15: The one-loop correction in Lehmann--K\"all\'en form

## Problem 15-1

In this problem we will verify the result of problem 13.1 to $O(\alpha)$.

a) Let $\Pi_{\mathrm{loop}}(k^2)$ be given by the first line of eq.\ (14.32), with $\varepsilon>0$. Show that, up to $O(\alpha^2)$ corrections,
\[
A=\Pi'_{\mathrm{loop}}(-m^2).
\qquad\text{(15.14)}
\]
Then use Cauchy's integral formula to write this as
\[
A=\oint\frac{dw}{2\pi i}\frac{\Pi_{\mathrm{loop}}(w)}{(w+m^2)^2},
\qquad\text{(15.15)}
\]
where the contour of integration is a small counterclockwise circle around $-m^2$ in the complex $w$ plane.

b) By examining eq.\ (14.32), show that the only singularity of $\Pi_{\mathrm{loop}}(k^2)$ is a branch point at $k^2=-4m^2$. Take the cut to run along the negative real axis.

c) Distort the contour in eq.\ (15.15) to a circle at infinity with a detour around the branch cut. Examine eq.\ (14.32) to show that, for $\varepsilon>0$, the circle at infinity does not contribute. The contour around the branch cut then yields
\[
A=\int_{-\infty}^{-4m^2}\frac{dw}{2\pi i}\frac{1}{(w+m^2)^2}
\left[\Pi_{\mathrm{loop}}(w+i\epsilon)-\Pi_{\mathrm{loop}}(w-i\epsilon)\right],
\qquad\text{(15.16)}
\]
where $\epsilon$ is infinitesimal (and is not to be confused with $\varepsilon=6-d$).

d) Examine eq.\ (14.32) to show that the real part of $\Pi_{\mathrm{loop}}(w)$ is continuous across the branch cut, and that the imaginary part changes sign, so that
\[
\Pi_{\mathrm{loop}}(w+i\epsilon)-\Pi_{\mathrm{loop}}(w-i\epsilon)
=-2i\operatorname{Im}\Pi_{\mathrm{loop}}(w-i\epsilon).
\qquad\text{(15.17)}
\]

e) Let $w=-s$ in eq.\ (15.16) and use eq.\ (15.17) to get
\[
A=-\frac1\pi\int_{4m^2}^\infty ds\,
\frac{\operatorname{Im}\Pi_{\mathrm{loop}}(-s-i\epsilon)}{(s-m^2)^2}.
\qquad\text{(15.18)}
\]
Use this to verify the result of problem 13.1 to $O(\alpha)$.

## Problem 15-2

\textit{Dispersion relations.} Consider the exact $\Pi(k^2)$, with $\varepsilon=0$. Assume that its only singularity is a branch point at $k^2=-4m^2$, that it obeys eq.\ (15.17), and that $\Pi(k^2)$ grows more slowly than $|k^2|^2$ at large $|k^2|$. By recapitulating the analysis in the previous problem, show that
\[
\Pi''(k^2)=\frac2\pi\int_{4m^2}^\infty ds\,
\frac{\operatorname{Im}\Pi(-s-i\varepsilon)}{(k^2+s)^3}.
\qquad\text{(15.19)}
\]
This is a twice subtracted dispersion relation. It gives $\Pi''(k^2)$ throughout the complex $k^2$ plane in terms of the values of the imaginary part of $\Pi(k^2)$ along the branch cut.
