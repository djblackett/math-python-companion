# Chapter 6 - Polynomial Functions (Lesson 6.4)
# Quadratic curve model with auto-check + DEBUG mode

DEBUG = True  # Set to False to hide breakdown details

# MINI-INVESTIGATION:
# Change coefficient a in a*v^2 + b*v + c and compare outputs.
INVESTIGATION_A = 0.010

# Model from lesson context:
# d(v) = 0.008*v^2 + 0.539*v - 10.449
# where v is speed (km/h) and d(v) is stopping distance (m).
def stopping_distance(v):
    # TODO: Replace this line with the correct expression.
    return None


# Fill these prediction values.
predicted_degree = None
predicted_turning_points = None
predicted_y_intercept = None


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_distance(v):
    return 0.008 * v**2 + 0.539 * v - 10.449


def _debug_breakdown(v):
    term1 = 0.008 * v**2
    term2 = 0.539 * v
    term3 = -10.449
    print(f"\nDEBUG for v = {v}")
    print(f" 0.008*v**2  = {term1:.4f}")
    print(f" 0.539*v     = {term2:.4f}")
    print(f" -10.449     = {term3:.4f}")
    print(" -----------------------")
    print(f" expected total = {term1 + term2 + term3:.4f}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _positive_root_for_target(target):
    # Solve 0.008*v^2 + 0.539*v - 10.449 = target
    # => 0.008*v^2 + 0.539*v + (-10.449 - target) = 0
    import math

    a = 0.008
    b = 0.539
    c = -10.449 - target
    disc = b**2 - 4 * a * c
    root1 = (-b + math.sqrt(disc)) / (2 * a)
    root2 = (-b - math.sqrt(disc)) / (2 * a)
    return max(root1, root2)


def _run_autochecks():
    test_values = [30, 50, 80]
    for v in test_values:
        student = stopping_distance(v)
        correct = _expected_distance(v)

        _check_is_number(student, label=f"stopping_distance({v})")

        if abs(student - correct) > 1e-6:
            print("❌ Mismatch detected in stopping_distance(v).")
            print(f"Your result:    d({v}) = {student}")
            print(f"Correct result: d({v}) = {correct}")

            if DEBUG:
                _debug_breakdown(v)

            raise AssertionError(
                "\nCheck your quadratic expression.\n"
                "Common issues:\n"
                "  • Use ** for powers: v**2, not v^2.\n"
                "  • Use * for multiplication: 0.539*v.\n"
                "  • Keep the constant term negative: -10.449.\n"
            )

    # Structural math checks
    if abs(stopping_distance(0) - (-10.449)) > 1e-9:
        raise AssertionError(
            "Constant term check failed: d(0) should equal -10.449."
        )

    if predicted_degree != 2:
        raise AssertionError(
            "Degree check failed: highest exponent is 2, so degree is 2."
        )

    if predicted_turning_points != 1:
        raise AssertionError(
            "Turning-point check failed: a quadratic has exactly one turning point."
        )

    if abs(predicted_y_intercept - (-10.449)) > 1e-9:
        raise AssertionError(
            "y-intercept check failed: y-intercept is (0, -10.449)."
        )

    if not (stopping_distance(50) > stopping_distance(30)):
        raise AssertionError(
            "Growth check failed: this model should give larger distance at 50 than at 30."
        )

    return True


def _print_table():
    print("\nStopping Distance Table")
    print("v (km/h)\td(v) (m)")
    for v in range(20, 101, 10):
        print(f"{v}\t\t{stopping_distance(v):.2f}")


def _print_summary():
    d30 = stopping_distance(30)
    d50 = stopping_distance(50)
    factor = d50 / d30
    speed_for_4m = _positive_root_for_target(4)

    print("\nModel Summary")
    print(f"d(30) = {d30:.2f} m")
    print(f"d(50) = {d50:.2f} m")
    print(f"Factor d(50)/d(30) = {factor:.2f}")
    print(f"Approx speed for stopping distance of 4 m: {speed_for_4m:.1f} km/h")


def _run_mini_investigation():
    print("\nMini-Investigation: Change Quadratic Coefficient a")
    print(f"Investigation a = {INVESTIGATION_A}")

    def new_model(v):
        return INVESTIGATION_A * v**2 + 0.539 * v - 10.449

    sample_speed = 60
    old_value = stopping_distance(sample_speed)
    new_value = new_model(sample_speed)

    print(f"At v={sample_speed}: original d(v) = {old_value:.2f} m")
    print(f"At v={sample_speed}: new d(v)      = {new_value:.2f} m")
    print("Larger positive a makes high-speed distances grow faster.")


if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your quadratic model is correct.")
        _print_table()
        _print_summary()
        _run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
