import numpy as np
import scipy.integrate as sci
import matplotlib.pyplot as plt


# Визначення функції та межі інтегрування
def f(x):
    return x**2


a = 0  # Нижня межа
b = 2  # Верхня межа


# Функція для обчислення інтегралу методом Монте-Карло
def monte_carlo_integral(a, b, num_samples=10000):

    x_random = np.random.uniform(a, b, num_samples)
    y_random = np.random.uniform(0, f(b), num_samples)

    points_under_curve = np.sum(y_random <= f(x_random))
    area_ratio = points_under_curve / num_samples

    total_area = (b - a) * f(b)
    integral_estimate = total_area * area_ratio

    return integral_estimate


if __name__ == "__main__":
    # Обчислення інтеграла
    result, error = sci.quad(f, a, b)

    print(f"Аналітичне значення інтеграла (quad): {result:.5f} ± {error:.2e}")

    sample_sizes = [100, 1000, 10000, 100000]
    for sample in sample_sizes:
        mc_result = monte_carlo_integral(a, b, num_samples=sample)
        print(f"Monte Carlo інтеграл ({sample} точок): {mc_result}")

    # Створення діапазону значень для x
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # Створення графіка
    fig, ax = plt.subplots()

    # Малювання функції
    ax.plot(x, y, "r", linewidth=2)

    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")

    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title("Графік інтегрування f(x) = x^2 від " + str(a) + " до " + str(b))
    plt.grid()
    plt.show()
