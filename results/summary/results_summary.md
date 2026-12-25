# Numerical Experiments & Benchmark Summary

## 1. Accuracy: Standard vs. Balanced Sampling
We evaluated the maximum pointwise error $\max_k |\hat{f}(\omega_k) - A F_k|$ on two test functions with known exact Fourier transforms:
1. **Gaussian:** $f(x) = e^{-\pi x^2}$, $\hat{f}(\omega) = e^{-\pi \omega^2}$ (infinitely smooth, super-exponential decay).
2. **Shifted Exponential:** $f(x) = e^{-2\pi |x - 1|}$, $\hat{f}(\omega) = \frac{1}{\pi(1+\omega^2)}e^{-i2\pi\omega}$ (exponential decay in $x$, $C^0$ with a cusp at $x=1$, giving $O(\omega^{-2})$ decay in frequency).

| $N$ | Gaussian (Standard, $A=\sqrt{N}$) | Shifted Exp (Standard, $A=\sqrt{N}$) | Shifted Exp (Balanced, $A \approx \frac{2}{\pi}\ln N + 2$) |
|---:|---:|---:|---:|
| 16 | $2.676 \times 10^{-6}$ | $1.004 \times 10^{-1}$ | $1.004 \times 10^{-1}$ |
| 32 | $1.017 \times 10^{-11}$ | $3.272 \times 10^{-2}$ | $1.982 \times 10^{-2}$ |
| 64 | $6.546 \times 10^{-17}$ | $2.799 \times 10^{-2}$ | $5.785 \times 10^{-3}$ |
| 128 | $1.210 \times 10^{-16}$ | $8.765 \times 10^{-3}$ | $1.892 \times 10^{-3}$ |
| 256 | $1.120 \times 10^{-16}$ | $7.219 \times 10^{-3}$ | $5.321 \times 10^{-4}$ |
| 512 | $2.229 \times 10^{-16}$ | $2.347 \times 10^{-3}$ | $1.529 \times 10^{-4}$ |
| 1024 | $2.248 \times 10^{-16}$ | $1.820 \times 10^{-3}$ | $4.558 \times 10^{-5}$ |
| 2048 | $2.299 \times 10^{-16}$ | $5.475 \times 10^{-4}$ | $1.277 \times 10^{-5}$ |
| 4096 | $2.286 \times 10^{-16}$ | $4.558 \times 10^{-4}$ | $4.019 \times 10^{-6}$ |

**Key takeaway:** For the Gaussian, $A = \sqrt{N}$ is already balanced and reaches machine precision by $N = 64$. For $e^{-2\pi|x-1|}$, balancing truncation and discretization errors achieves over **100×** higher accuracy at $N = 4096$ ($4.02 \times 10^{-6}$ vs. $4.56 \times 10^{-4}$), or reaches $\sim 5 \times 10^{-4}$ error with $N = 256$ instead of $N = 4096$.

See [error_comparison.png](../figures/error_comparison.png).

---

## 2. Computational Cost: Direct DFT vs. FFT

| $N$ | Direct DFT ($O(N^2)$) [s] | FFT ($O(N\log N)$) [s] | Speedup |
|---:|---:|---:|---:|
| 64 | 0.003543 | 0.000007 | 492.6× |
| 128 | 0.003613 | 0.000008 | 470.5× |
| 256 | 0.003598 | 0.000009 | 397.3× |
| 512 | 0.014832 | 0.000014 | 1069.3× |
| 1024 | 0.043691 | 0.000019 | 2338.2× |
| 2048 | 0.168455 | 0.000034 | 4977.6× |
| 4096 | 0.588120 | 0.000056 | 10494.4× |

**Key takeaway:** At $N = 4096$, the FFT is over **10,000× faster** than the direct $O(N^2)$ DFT.

See [runtime_comparison.png](../figures/runtime_comparison.png).
