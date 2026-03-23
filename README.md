# Robotic package dispatch

This project implements routing for a factory robotic arm: given a package’s width, height, length (centimeters), and mass (kilograms), it returns which **stack** the package should use.

## Rules

### When is a package bulky?

A package is **bulky** if **either**:

- its volume (width × height × length) is **≥ 1,000,000 cm³**, or  
- **any** single dimension is **≥ 150 cm**.

### When is a package heavy?

A package is **heavy** if its mass is **≥ 20 kg**.

### Stacks

| Stack       | Meaning |
|------------|---------|
| **STANDARD** | Not bulky and not heavy — normal handling. |
| **SPECIAL**  | Bulky **or** heavy, but **not** both — cannot be handled fully automatically. |
| **REJECTED** | **Both** bulky **and** heavy — rejected. |

If a package is **both** bulky and heavy, it goes to **REJECTED** (not SPECIAL). If it is bulky or heavy but **not** both, it goes to **SPECIAL**. If it is neither bulky nor heavy, it goes to **STANDARD**.

## Project layout

- `package_dispatch.py` — `sort(width, height, length, mass)` and constants `STANDARD`, `SPECIAL`, `REJECTED`.
- `tests/test_package_dispatch.py` — automated tests.
- `requirements.txt` — test dependency (`pytest`).

## Prerequisites

- [Python](https://www.python.org/downloads/) 3.10+ recommended (3.12 works).

## How to install and run tests

From the project root (`robotic_automation_factory`):

```bash
python -m pip install -r requirements.txt
python -m pytest tests -v
```

You should see all tests pass.

On Windows PowerShell, the same commands apply if `python` is on your PATH. If not, use the full path to `python.exe` or the **py** launcher: `py -m pip ...` and `py -m pytest ...`.

## How to use the function

In a Python shell or script:

```python
from package_dispatch import sort

# Small, light box → STANDARD
print(sort(10, 10, 10, 5))  # STANDARD

# One side 150 cm → bulky only → SPECIAL
print(sort(150, 10, 10, 5))  # SPECIAL

# Heavy only → SPECIAL
print(sort(10, 10, 10, 25))  # SPECIAL

# Bulky and heavy → REJECTED
print(sort(150, 10, 10, 20))  # REJECTED
```

Dimensions and mass must be **positive numbers**. Invalid values raise `ValueError` or `TypeError` (see tests for examples).
