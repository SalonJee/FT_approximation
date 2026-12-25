# Project Workplan: FT Approximation with DFT and FFT

**Workspace:** `/home/salon-timsina/Documents/projects/FT_approximation`  
**Primary Reference (Language & Foundations):** Briggs & Henson, *The DFT: An Owner's Manual for the Discrete Fourier Transform* (`docs/feismo.com-an-ownerx27s-manual-for-dft-pr_8c4e7a6519e3b6920040f10fa926b28c.pdf`)  
**Secondary References (Error Bounds & Sampling):**
- Ehler, Gröchenig, & Klotz (`docs/ecler_paper.pdf`)
- Epstein (`docs/AccuracyOfTheDFT_s1064827593247023.pdf`)

## Operating Rule
We work **step by step**. At the end of each step, we cross-check every checkpoint below.
- If **all checkpoints pass**, we move to the next step.
- If **any checkpoint fails**, we stay on the current step and resolve it before moving on.

---

## Step 1: Review & Fix the Current Derivation
**Goal:** Align the existing derivation in `tex_FT_approximation/sections/introduction.tex` (and related `.tex` files) with the Owner's Manual notation and fix mathematical/formatting errors.

**Checkpoints:**
- [ ] Read `tex_FT_approximation/main.tex` and all files in `tex_FT_approximation/sections/` to audit current content.
- [ ] Verify the FT-via-DFT derivation against the Owner's Manual (definitions, scaling factors, indexing, and $\Delta x$ / $\Delta \omega$ reciprocity).
- [ ] Fix all identified mathematical, notation, and LaTeX errors in the derivation.
- [ ] Confirm `main.tex` compiles cleanly with no errors.

---

## Step 2: Build the Foundations Section
**Goal:** Write `definitions.tex`, `foundation.tex`, and `background.tex` using the language, notation, and structure of the Owner's Manual.

**Checkpoints:**
- [ ] `definitions.tex` clearly defines the continuous FT, inverse FT, DFT, and IDFT with consistent notation.
- [ ] `foundation.tex` / `background.tex` covers Fourier series, sampling, truncation, aliasing, and the FFT ($O(N \log N)$ vs. $O(N^2)$) in the style of the Owner's Manual.
- [ ] All notation matches Step 1's derivation.
- [ ] `main.tex` compiles cleanly.

---

## Step 3: Error Analysis & Optimal Sampling
**Goal:** Complete `errors.tex` using `ecler_paper.pdf` and `AccuracyOfTheDFT_s1064827593247023.pdf` (topics beyond the Owner's Manual).

**Checkpoints:**
- [ ] Document how function smoothness and decay ($f$ and $\hat{f}$) govern the DFT approximation error.
- [ ] Derive/state the number of samples $N$ needed for a given accuracy $\varepsilon$.
- [ ] Contrast the **standard choice** ($A = \sqrt{N}$, $\Delta x = 1/\sqrt{N}$) with the **balanced/optimized choice** of $\Delta x$, $A$, and $N$.
- [ ] `main.tex` compiles cleanly.

---

## Step 4: Python Experiments & Benchmarks
**Goal:** Implement numerical experiments in Python (NumPy/SciPy) inside `assistance_direc/` (until ready to move) to verify the theory.

**Checkpoints:**
- [ ] Implement exact FT vs. DFT/FFT approximation for test functions (Gaussian and $e^{-2\pi|x-\delta|}$).
- [ ] Numerically confirm predicted error rates for functions of different smoothness.
- [ ] Compare standard vs. balanced choices of $\Delta x$, $A$, and $N$ for reaching a target accuracy.
- [ ] Measure and compare computational cost (runtime) of direct DFT vs. FFT.
- [ ] Save reproducible scripts, tables, and plots.

---

## Step 5: Results Integration & Final Polish
**Goal:** Integrate experimental results into `application.tex` (and/or results section) and finalize the full document.

**Checkpoints:**
- [ ] All plots and tables from Step 4 are integrated into the LaTeX document.
- [ ] All objectives from `docs/dft_concept_paper_it7.pdf` are addressed.
- [ ] Full `main.tex` compiles cleanly with all references and figures intact.
