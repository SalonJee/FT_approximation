import time
import numpy as np
import matplotlib.pyplot as plt


def dft_approx_fft(f_func, N, A):
    """Approximate FT at omega_k = k/A using centered DFT via FFT."""
    dx = A / N
    n = np.arange(-N // 2 + 1, N // 2 + 1)
    x = n * dx
    fx = f_func(x)

    # n = -N/2+1 .. N/2 has n=0 at index (N//2 - 1).
    # Roll so n=0 is at index 0 for np.fft.fft, then roll back so k=0 is at (N//2 - 1).
    shift = N // 2 - 1
    F_k = np.roll(np.fft.fft(np.roll(fx, -shift)), shift) / N
    k = np.arange(-N // 2 + 1, N // 2 + 1)
    omega = k / A
    return omega, A * F_k


def direct_dft(fx):
    """Direct O(N^2) DFT computation."""
    N = len(fx)
    n = np.arange(N)
    k = n.reshape((N, 1))
    M = np.exp(-2j * np.pi * k * n / N)
    return np.dot(M, fx) / N


def gaussian(x):
    return np.exp(-np.pi * x**2)


def gaussian_ft(omega):
    return np.exp(-np.pi * omega**2)


def shifted_exp(x, delta=1.0):
    return np.exp(-2 * np.pi * np.abs(x - delta))


def shifted_exp_ft(omega, delta=1.0):
    return (1.0 / (np.pi * (1.0 + omega**2))) * np.exp(-2j * np.pi * omega * delta)


def run_accuracy_experiments():
    Ns = [16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
    gauss_std_err = []
    exp_std_err = []
    exp_bal_err = []

    for N in Ns:
        # 1. Gaussian with standard choice A = sqrt(N)
        A_std = np.sqrt(N)
        omega, f_hat_approx = dft_approx_fft(gaussian, N, A_std)
        err_g = np.max(np.abs(gaussian_ft(omega) - f_hat_approx))
        gauss_std_err.append(err_g)

        # 2. Shifted exponential with standard choice A = sqrt(N)
        omega, f_hat_approx = dft_approx_fft(shifted_exp, N, A_std)
        err_e_std = np.max(np.abs(shifted_exp_ft(omega) - f_hat_approx))
        exp_std_err.append(err_e_std)

        # 3. Shifted exponential with balanced choice A ~ (2/pi)*ln(N) + offset
        # Ensures truncation O(e^{-pi A}) balances discretization O((A/N)^2)
        A_bal = max(4.0, (2.0 / np.pi) * np.log(N) + 2.0)
        omega, f_hat_approx = dft_approx_fft(shifted_exp, N, A_bal)
        err_e_bal = np.max(np.abs(shifted_exp_ft(omega) - f_hat_approx))
        exp_bal_err.append(err_e_bal)

    # Plot error comparison
    plt.figure(figsize=(8, 5))
    plt.loglog(Ns, gauss_std_err, 'o-', label=r'Gaussian ($A=\sqrt{N}$)')
    plt.loglog(Ns, exp_std_err, 's--', label=r'$e^{-2\pi|x-1|}$ Standard ($A=\sqrt{N}$)')
    plt.loglog(Ns, exp_bal_err, '^-', label=r'$e^{-2\pi|x-1|}$ Balanced ($A \approx \frac{2}{\pi}\ln N + 2$)')
    plt.xlabel('Number of samples $N$')
    plt.ylabel(r'Max pointwise error $\max_k |\hat{f}(\omega_k) - A F_k|$')
    plt.title('DFT Approximation Error vs. Sample Size $N$')
    plt.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig('assistance_direc/error_comparison.png', dpi=150)
    plt.close()

    return Ns, gauss_std_err, exp_std_err, exp_bal_err


def run_runtime_benchmarks():
    Ns = [64, 128, 256, 512, 1024, 2048, 4096]
    dft_times = []
    fft_times = []

    for N in Ns:
        x = np.linspace(-5, 5, N, endpoint=False)
        fx = gaussian(x)

        # Time Direct DFT
        t0 = time.perf_counter()
        _ = direct_dft(fx)
        t1 = time.perf_counter()
        dft_times.append(t1 - t0)

        # Time FFT (average over 50 runs for stability)
        t0 = time.perf_counter()
        for _ in range(50):
            _ = np.fft.fft(fx) / N
        t1 = time.perf_counter()
        fft_times.append((t1 - t0) / 50.0)

    plt.figure(figsize=(8, 5))
    plt.loglog(Ns, dft_times, 'o-', label=r'Direct DFT ($O(N^2)$)')
    plt.loglog(Ns, fft_times, 's-', label=r'FFT ($O(N \log N)$)')
    plt.xlabel('Number of samples $N$')
    plt.ylabel('Execution time (seconds)')
    plt.title('Computational Cost: Direct DFT vs. FFT')
    plt.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig('assistance_direc/runtime_comparison.png', dpi=150)
    plt.close()

    return Ns, dft_times, fft_times


if __name__ == '__main__':
    Ns_err, g_err, e_std, e_bal = run_accuracy_experiments()
    Ns_rt, dft_t, fft_t = run_runtime_benchmarks()

    with open('assistance_direc/results_summary.txt', 'w') as f:
        f.write("=== Accuracy Experiments ===\n")
        f.write(f"{'N':>6} | {'Gaussian (Std)':>15} | {'Exp (Std)':>15} | {'Exp (Balanced)':>15}\n")
        f.write("-" * 60 + "\n")
        for N, g, es, eb in zip(Ns_err, g_err, e_std, e_bal):
            f.write(f"{N:>6} | {g:>15.3e} | {es:>15.3e} | {eb:>15.3e}\n")

        f.write("\n=== Runtime Benchmarks (seconds) ===\n")
        f.write(f"{'N':>6} | {'Direct DFT':>15} | {'FFT':>15} | {'Speedup':>10}\n")
        f.write("-" * 55 + "\n")
        for N, dt, ft in zip(Ns_rt, dft_t, fft_t):
            f.write(f"{N:>6} | {dt:>15.6f} | {ft:>15.6f} | {dt/ft:>9.1f}x\n")

    print("Experiments completed successfully.")
