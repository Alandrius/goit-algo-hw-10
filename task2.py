import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi


def f(x: np.ndarray | float) -> np.ndarray | float:
    return x**2


A = 0
B = 2
N_SAMPLES = 500_000


def monte_carlo_integral(
    func,
    lower: float,
    upper: float,
    n_samples: int = N_SAMPLES,
    seed: int = 42,
) -> tuple[float, float]:
    """
    Оцінка визначеного інтеграла методом Монте-Карло.
    """
    rng = np.random.default_rng(seed)
    x = rng.uniform(lower, upper, n_samples)
    values = func(x)
    area = (upper - lower) * np.mean(values)
    std_error = (upper - lower) * np.std(values, ddof=1) / np.sqrt(n_samples)
    return area, std_error


def analytical_integral(lower: float, upper: float) -> float:
    """Аналітично: int x^2 dx = x^3 / 3."""
    return (upper**3 - lower**3) / 3


def plot_integration(func, lower: float, upper: float) -> None:
    x = np.linspace(-0.5, 2.5, 400)
    y = func(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, "r", linewidth=2)

    ix = np.linspace(lower, upper)
    iy = func(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=lower, color="gray", linestyle="--")
    ax.axvline(x=upper, color="gray", linestyle="--")
    ax.set_title(
        f"Графік інтегрування f(x) = x^2 від {lower} до {upper}"
    )
    plt.grid()
    plt.show()


def main() -> None:
    mc_value, mc_error = monte_carlo_integral(f, A, B)
    exact_value = analytical_integral(A, B)
    quad_value, quad_error = spi.quad(f, A, B)

    print(f"Функція: f(x) = x^2, інтервал [{A}, {B}]")
    print(f"Кількість випадкових точок (Монте-Карло): {N_SAMPLES:,}")
    print()
    print(f"Monte Carlo:  {mc_value:.10f}  (std error ~ {mc_error:.10f})")
    print(f"Analytical:   {exact_value:.10f}")
    print(f"scipy.quad:   {quad_value:.10f}  (abs error est. {quad_error:.2e})")
    print()
    print(f"|MC - exact|:  {abs(mc_value - exact_value):.10f}")
    print(f"|quad - exact|: {abs(quad_value - exact_value):.2e}")
    print()
    print("Висновки:")
    print("- Аналітичний розрахунок і quad дають 8/3 ≈ 2,6667 із машинною точністю.")
    print("- Монте-Карло збігається з тією ж площею; похибка зменшується пропорційно 1/√N.")
    print("- Для гладкої невід'ємної f на [a, b] усереднення випадкових x стабільне й просте.")
    print("- Більше випадкових точок підвищує точність; quad зручніший, коли f задана аналітично.")

    plot_integration(f, A, B)


if __name__ == "__main__":
    main()
