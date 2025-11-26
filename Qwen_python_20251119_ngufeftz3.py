import numpy as np
import matplotlib.pyplot as plt

# --- Part B: Practical/Programming Component ---

# 1. Implement Lagrange Interpolation and Least Squares Approximation

def lagrange_interpolation(x_data, y_data, x_point):
    """
    Calculates the interpolated value at x_point using Lagrange Interpolation.

    Args:
        x_data (array-like): Array of known x-coordinates.
        y_data (array-like): Array of known y-coordinates corresponding to x_data.
        x_point (float): The x-coordinate at which to interpolate.

    Returns:
        float: The interpolated y-value at x_point.
    """
    n = len(x_data)
    if n != len(y_data):
        raise ValueError("x_data and y_data must have the same length.")

    # Calculate the Lagrange basis polynomials L_i(x_point) and sum the terms
    interpolated_value = 0.0
    for i in range(n):
        # Calculate L_i(x_point)
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x_point - x_data[j]) / (x_data[i] - x_data[j])
        # Add the term y_i * L_i(x_point) to the sum
        interpolated_value += y_data[i] * L_i

    return interpolated_value

def evaluate_lagrange_polynomial(x_data, y_data, x_points):
    """
    Evaluates the Lagrange interpolating polynomial at multiple x_points.

    Args:
        x_data (array-like): Array of known x-coordinates.
        y_data (array-like): Array of known y-coordinates.
        x_points (array-like): Array of x-coordinates to evaluate the polynomial at.

    Returns:
        numpy.ndarray: Array of interpolated y-values corresponding to x_points.
    """
    return np.array([lagrange_interpolation(x_data, y_data, x_p) for x_p in x_points])

def least_squares_approximation(x_data, y_data, degree):
    """
    Performs least squares polynomial approximation using numpy.polyfit.

    Args:
        x_data (array-like): Array of x-coordinates.
        y_data (array-like): Array of y-coordinates.
        degree (int): The degree of the polynomial to fit.

    Returns:
        tuple: A tuple containing:
            - coefficients (numpy.ndarray): Coefficients of the polynomial (highest degree first).
            - fitted_function (callable): A function object to evaluate the polynomial.
    """
    coefficients = np.polyfit(x_data, y_data, degree)
    fitted_function = np.poly1d(coefficients)
    return coefficients, fitted_function

# --- Example Usage and Demonstration ---

# Example Data for Lagrange Interpolation
x_data_lagrange = np.array([0.0, 1.0, 2.0, 3.0])
y_data_lagrange = np.array([1.0, 2.0, 0.0, 4.0])

print("--- Lagrange Interpolation Example ---")
print(f"Given Data Points (x, y): {list(zip(x_data_lagrange, y_data_lagrange))}")
x_interp = 1.5
y_interp = lagrange_interpolation(x_data_lagrange, y_data_lagrange, x_interp)
print(f"Interpolated value at x = {x_interp}: y = {y_interp:.4f}")
print("-" * 20)

# Example Data for Least Squares Approximation (Noisy Data)
# Generate a "true" function y = 2*x + 1 and add some noise
np.random.seed(42) # For reproducible results
x_true = np.linspace(0, 5, 20)
y_true = 2 * x_true + 1
noise = np.random.normal(0, 0.5, size=y_true.shape) # Add Gaussian noise
y_noisy = y_true + noise

print("\n--- Least Squares Approximation Example ---")
print("Generating noisy data based on y = 2*x + 1 with noise.")
degree_fit = 1 # Fit a line (degree 1 polynomial)
coeffs, fitted_poly_func = least_squares_approximation(x_true, y_noisy, degree_fit)
print(f"Fitted polynomial (degree {degree_fit}): y = {coeffs[0]:.4f}*x + {coeffs[1]:.4f}")

# Evaluate the fitted polynomial on the original x_true points
y_fitted = fitted_poly_func(x_true)

# Calculate the error
mse = np.mean((y_true - y_fitted)**2)
rmse = np.sqrt(mse)
max_abs_error = np.max(np.abs(y_true - y_fitted))
print(f"Mean Squared Error (MSE): {mse:.4f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
print(f"Maximum Absolute Error: {max_abs_error:.4f}")
print("-" * 20)


# 2. Compare and Evaluate using Plots

# Plot for Lagrange Interpolation
x_plot_lagrange = np.linspace(x_data_lagrange.min(), x_data_lagrange.max(), 100)
y_plot_lagrange = evaluate_lagrange_polynomial(x_data_lagrange, y_data_lagrange, x_plot_lagrange)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x_plot_lagrange, y_plot_lagrange, label='Lagrange Polynomial', marker='o', markevery=10, linestyle='-', markersize=4)
plt.scatter(x_data_lagrange, y_data_lagrange, color='red', s=50, zorder=5, label='Original Data Points')
plt.scatter([x_interp], [y_interp], color='green', s=60, zorder=5, label=f'Interpolated Point ({x_interp}, {y_interp:.4f})')
plt.title('Lagrange Interpolation')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

# Plot for Least Squares Approximation
plt.subplot(1, 2, 2)
plt.scatter(x_true, y_noisy, label='Noisy Data Points', alpha=0.6)
plt.plot(x_true, y_true, label='True Function (y=2x+1)', color='green', linestyle='--', linewidth=2)
plt.plot(x_true, y_fitted, label=f'Fitted Polynomial (deg {degree_fit})', color='red', linewidth=2)
plt.title('Least Squares Approximation')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()
