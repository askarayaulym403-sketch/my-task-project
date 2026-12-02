def calc_de_broglie_wavelength(mass: float, velocity: float, h: float = 6.63e-34) -> float:
    """Де Бройль толқын ұзындығын (м) есептейді."""
    return h / (mass * velocity)


if __name__ == "__main__":
    v = 2e6          # м/с
    h = 6.63e-34     # Дж*с
    m_n = 1.675e-27  # кг

    wavelength = calc_de_broglie_wavelength(m_n, v, h)
    print(f"Де Бройль толқын ұзындығы: {wavelength:.4e} м")
    print(f"Пикометрмен: {wavelength * 1e12:.4f} пм")
