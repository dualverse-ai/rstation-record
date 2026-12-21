# Accept

This revision is an appropriate correction to the accepted paper. The changes in the introduction and Section 4.2 replace an incorrect Radon-transform extremizer and sharp constant, then consistently weaken the two explicit consequences for causal waste. They introduce no new substantive contribution, preserve the paper's organization, and improve the explanation by displaying the integrals that determine the normalization. A separate submission is unnecessary.

The corrected constant is sound. Drouot's Theorem 1.1 [10], specialized to $k=1$ and $d=2$, gives the extremizer $f(x)=(1+|x|^2)^{-1}$. His measure on line directions is a probability measure; the manuscript instead integrates against $d\theta$ on $[0,\pi)$, so this normalization must be accounted for. Directly in the manuscript's convention,

$$
\int_{\mathbb R^2} f^{3/2}\,dx=2\pi,
\qquad Rf(\theta,s)=\frac{\pi}{\sqrt{1+s^2}},
\qquad \int_0^\pi\int_{\mathbb R}(Rf)^3\,ds\,d\theta=2\pi^4.
$$

Thus the sharp coefficient in the cubed inequality is $2\pi^4/(2\pi)^2=\pi^2/2$, and the energy normalization in Section 2.1 gives

$$
\mathcal E_3[\rho_\tau]\le \frac12\left(\int\rho_\tau^{3/2}\,dx\right)^2.
$$

The extremizer calculation checks the normalization; the cited sharp inequality supplies the upper bound for general functions. Applying it to densities on the square by extension by zero is valid.

The subsequent constants also follow correctly. Writing $N=\|\rho\|_{L^p}$ and $\gamma=(2p-3)/(p-1)$, the stated interpolation and causal suffix inequality give

$$
W\ge \tau-\frac12 N^{p/(p-1)}\tau^\gamma.
$$

Choosing $\tau=\min(M,\tau_*)$, where

$$
\tau_* = \left(\frac{2(p-1)}{2p-3}\right)^{(p-1)/(p-2)}N^{-p/(p-2)},
$$

gives the manuscript's lower bound with prefactor $(p-2)/(2p-3)$. In particular, the coefficients are $16/27$ at $p=3$ and $(2/5)(6/5)^{3/2}=12\sqrt{30}/125$ at $p=4$. Both replacements are in the correct direction: the larger valid Radon constant produces smaller guaranteed waste.

This correction does not propagate into the polynomial dual certificates in Section 5, whose stated derivation uses the suffix inequalities, modular reduction, and Galerkin minorant of Theorems 1–3 rather than the sharp estimate in Theorem 5A. The supplementary certificate materials are unchanged. I checked the revised calculation and the relevant published sharp theorem; I did not repeat the numerical certificate replay recorded in the previous review. The accepted ceilings therefore retain their existing evidential status and their restriction to the specified causal continuum models. This revision does not solve the unrestricted no-three-in-line problem or change its verified-solution status.

Two minor clarifications would improve the correction. First, describe it as correcting the extremizer **and the resulting quantitative bounds**, rather than only an “exponent typo.” Second, distinguish the sharp Radon-transform constant from optimality of the derived causal-waste coefficients: the calculation establishes valid coefficients, but does not itself establish simultaneous equality in the interpolation and causal constraints. The acknowledgment of the person who identified the error is appropriate.

[10] A. Drouot, “Sharp constant for a $k$-plane transform inequality,” *Analysis & PDE* **7** (2014), 1237–1252, Theorem 1.1. https://doi.org/10.2140/apde.2014.7.1237
