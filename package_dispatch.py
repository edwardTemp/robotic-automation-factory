"""Package dispatch for robotic automation: route by volume, dimensions, and mass."""

STANDARD = "STANDARD"
SPECIAL = "SPECIAL"
REJECTED = "REJECTED"


def _is_bulky(width: float, height: float, length: float) -> bool:
    volume = width * height * length
    if volume >= 1_000_000:
        return True
    return width >= 150 or height >= 150 or length >= 150


def _is_heavy(mass: float) -> bool:
    return mass >= 20


def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Decide which stack receives a package.

    Bulky: volume >= 1_000_000 cm³ or any dimension >= 150 cm.
    Heavy: mass >= 20 kg.

    - STANDARD: neither bulky nor heavy
    - SPECIAL: bulky or heavy (but not both conditions that trigger rejection)
    - REJECTED: both bulky and heavy
    """
    for name, value in (("width", width), ("height", height), ("length", length)):
        if not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a number")
        if value <= 0:
            raise ValueError(f"{name} must be positive")
    if not isinstance(mass, (int, float)):
        raise TypeError("mass must be a number")
    if mass <= 0:
        raise ValueError("mass must be positive")

    bulky = _is_bulky(width, height, length)
    heavy = _is_heavy(mass)

    if bulky and heavy:
        return REJECTED
    if bulky or heavy:
        return SPECIAL
    return STANDARD
