import matplotlib.pyplot as plt
import numpy as np


def de_broglie_model(velocity: np.ndarray | float, mass: float = 1.675e-27, h: float = 6.63e-34):
    """Модель: де Бройль толқын ұзындығы lambda(v) = h / (m * v), метрмен."""
    return h / (mass * velocity)


def main():
    v_target = 2e6        # м/с (есептегі жылдамдық)
    h = 6.63e-34          # Дж*с
    m_n = 1.675e-27       # кг

    # 1. Жауапты есептеу
    lambda_target = float(de_broglie_model(v_target, m_n, h))
    print(f"Жауабы: lambda = {lambda_target:.4e} м ({lambda_target * 1e12:.4f} пм)")

    # 2. Модель бойынша график құру (1e5 м/с - 1e7 м/с аралығы)
    velocities = np.linspace(1e5, 1e7, 400)
    wavelengths_pm = de_broglie_model(velocities, m_n, h) * 1e12  # пикометрмен

    plt.figure(figsize=(8, 5))
    plt.plot(velocities / 1e6, wavelengths_pm, label="Модель: λ(v) = h / (m_n · v)")
    plt.scatter([v_target / 1e6], [lambda_target * 1e12], color="red", zorder=5,
                label=f"Нүкте: v = 2·10⁶ м/с, λ ≈ {lambda_target * 1e12:.3f} пм")

    plt.title("Нейтронның де Бройль толқын ұзындығының жылдамдыққа тәуелділігі")
    plt.xlabel("Жылдамдық v (×10⁶ м/с)")
    plt.ylabel("Толқын ұзындығы λ (пм)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("de_broglie_plot.png", dpi=200)
    plt.close()
    print("График de_broglie_plot.png файлына сақталды.")


if __name__ == "__main__":
    main()
