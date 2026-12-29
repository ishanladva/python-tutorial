"""Unit conversions."""

CM_PER_INCH = 2.54


def cm_to_inches(cm):
    """Convert centimetres to inches."""
    return cm / CM_PER_INCH


if __name__ == "__main__":
    # Runs only with "python -m geometry.units", not on import.
    print("10 cm is", cm_to_inches(10), "inches")
