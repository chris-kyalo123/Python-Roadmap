"""
scientific_computing_assignment.py

Implements:
  - Lagrange interpolation
  - Least squares polynomial approximation (via numpy.polyfit)
  - Compares results and computes error metrics

Usage:
  python scientific_computing_assignment.py
Outputs:
  - Plots: Lagrange interpolation and Least Squares fit
  - Saved images: 'lagrange_plot.png', 'least_squares_plot.png'
  - Prints MSE and max absolute error
"""

import numpy as np
import matplotlib.pyplot as plt


def lagrange_interpolation(x_points, y_points, x_eval):
    """
    Evaluate Lagrange interpolation polynomial at points x_eval.
    x_points, y_points: arrays of same length n
    x_eval: scalar or 1D array
    Returns: value(s) of interpolation polynomial at x_eval
    """
    x_points = np.asarray(x_points)
    y_points = np.asarray(y_points)
    x_eval = np.asarray(x_eval)
    n = len(x_points)
    # Vectorized evaluation: build result array
    result = np.zeros_like(x_eval, dtype=float)
    for i in range(n):
        # Compute L_i(x_eval)
        xi = x_points[i]
        others = np.delete(x_points, i)
        # For numerical safety, compute product incrementally
        Li = np.ones_like(x_eval, dtype=float)
        for xj in others:
            Li *= (x_eval - xj) / (xi - xj)
        result += y_points[i] * Li
    return result


def generate_noisy_data(func, x, noise_std=0.5, seed=0):
    rng = np.random.default_rng(seed)
    y = func(x) + rng.normal(scale=noise_std, size=x.shape)
    return y


def mse(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)


def main():
    # Example: use a smooth function and sampled points
    f = lambda x: np.sin(x) + 0.5 * x  # underlying "true" function

    # Choose sample points
    x_samples = np.array([0.0, 0.8, 1.6, 2.4, 3.2])
    y_samples = f(x_samples)

    # Add noise to samples to simulate measurement noise (for least squares)
    y_noisy = generate_noisy_data(f, x_samples, noise_std=0.25, seed=42)

    # Domain for evaluation/plotting
    x_dense = np.linspace(min(x_samples), max(x_samples), 400)

    # Lagrange interpolation (uses original points -- here we use noisy or exact as needed)
    y_lagrange = lagrange_interpolation(
        x_samples, y_samples, x_dense
    )  # interpolation of exact samples
    y_lagrange_noisy = lagrange_interpolation(
        x_samples, y_noisy, x_dense
    )  # interpolation of noisy samples

    # Least squares polynomial fit (choose degree smaller than n-1, e.g., degree=2)
    degree = 2
    coeffs = np.polyfit(x_samples, y_noisy, degree)  # fits polynomial to noisy data
    poly = np.poly1d(coeffs)
    y_ls = poly(x_dense)

    # Compute errors on sample points for approximation
    y_ls_on_samples = poly(x_samples)
    approximation_mse = mse(y_noisy, y_ls_on_samples)
    max_err = np.max(np.abs(y_noisy - y_ls_on_samples))

    # Print error metrics
    print(f"Least Squares (degree {degree}) MSE on samples: {approximation_mse:.6f}")
    print(f"Least Squares max absolute error on samples: {max_err:.6f}")

    # Plot Lagrange interpolation (exact samples)
    plt.figure(figsize=(8, 5))
    plt.plot(x_dense, y_lagrange, label="Lagrange interp (exact samples)")
    plt.plot(x_samples, y_samples, "ro", label="Exact samples")
    plt.title("Lagrange Interpolation (exact samples)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("lagrange_plot.png", dpi=150)
    # plt.show()  # optional

    # Plot interpolation using noisy samples and least squares fit
    plt.figure(figsize=(8, 5))
    plt.plot(x_dense, y_lagrange_noisy, label="Lagrange interp (noisy samples)")
    plt.plot(x_dense, y_ls, label=f"Least squares fit (deg={degree})")
    plt.plot(x_samples, y_noisy, "ko", label="Noisy samples")
    plt.title("Interpolation (noisy) vs Least Squares Approximation")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("approx_vs_interp.png", dpi=150)
    # plt.show()  # optional


if __name__ == "__main__":
    main()
