# Chapter 6 - Polynomial Functions (Lesson 6.2)
# Characteristics from equation with auto-check + DEBUG mode

DEBUG = True  # Set to False to hide breakdown details

# MINI-INVESTIGATION:
# Predict what changes if the constant term changes.
INVESTIGATION_CONSTANT = -4

# TASK 1: Define the polynomial function from standard form.
# f(x) = -2x^3 + 4x^2 - 3x + 1
def f(x):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill these prediction values from the equation above.
predicted_degree = None
predicted_y_intercept = None
predicted_leading_sign = None  # Use "positive" or "negative"
predicted_max_x_intercepts = None
predicted_max_turning_points = None


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_polynomial(x):
    return -2 * x**3 + 4 * x**2 - 3 * x + 1


def _debug_breakdown(x):
    term1 = -2 * x**3
    term2 = 4 * x**2
    term3 = -3 * x
    term4 = 1

    print(f"\nDEBUG for x = {x}")
    print(f" -2*x**3 = {term1}")
    print(f" +4*x**2 = {term2}")
    print(f" -3*x    = {term3}")
    print(f" +1      = {term4}")
    print(" ----------------")
    print(f" Expected total = {term1 + term2 + term3 + term4}")


def _end_behaviour(degree, leading_sign):
    is_even = (degree % 2 == 0)

    if is_even and leading_sign == "positive":
        return "left up, right up"
    if is_even and leading_sign == "negative":
        return "left down, right down"
    if (not is_even) and leading_sign == "positive":
        return "left down, right up"
    return "left up, right down"


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _run_autochecks():
    # Check function values
    test_values = [-2, -1, 0, 1, 2]
    for x in test_values:
        student = f(x)
        correct = _expected_polynomial(x)

        _check_is_number(student, label=f"f({x})")

        if student != correct:
            print("❌ Mismatch detected in f(x).")
            print(f"Your result:    f({x}) = {student}")
            print(f"Correct result: f({x}) = {correct}")

            if DEBUG:
                _debug_breakdown(x)

            raise AssertionError(
                "\nCheck your polynomial expression.\n"
                "Common issues:\n"
                "  • Use ** for powers (x**2, x**3), not ^.\n"
                "  • Use * for multiplication (-2*x**3, 4*x**2).\n"
                "  • Check signs carefully.\n"
                "  • Constant term should be +1.\n"
            )

    # Structural math checks
    if f(0) != 1:
        raise AssertionError(
            "Constant term check failed: for standard form, f(0) equals the constant term.\n"
            "Here, f(0) should be 1."
        )

    if predicted_degree != 3:
        raise AssertionError(
            "Degree check failed: the highest exponent is 3, so predicted_degree must be 3."
        )

    if predicted_y_intercept != 1:
        raise AssertionError(
            "y-intercept check failed: constant term is 1, so y-intercept is (0, 1)."
        )

    if not isinstance(predicted_leading_sign, str):
        raise AssertionError(
            "predicted_leading_sign must be text: use 'positive' or 'negative'."
        )

    student_sign = predicted_leading_sign.strip().lower()
    if student_sign not in ("positive", "negative"):
        raise AssertionError(
            "predicted_leading_sign must be exactly 'positive' or 'negative'."
        )
    if student_sign != "negative":
        raise AssertionError(
            "Leading coefficient is -2, so predicted_leading_sign should be 'negative'."
        )

    if predicted_max_x_intercepts != 3:
        raise AssertionError(
            "Maximum x-intercepts check failed: degree 3 means at most 3 x-intercepts."
        )

    if predicted_max_turning_points != 2:
        raise AssertionError(
            "Turning points check failed: maximum turning points = degree - 1 = 2."
        )

    return True


def _print_table(x_min=-3, x_max=3):
    print("\nTable of Values")
    print("x\tf(x)")
    for x in range(x_min, x_max + 1):
        print(f"{x}\t{f(x)}")


def _print_model_summary():
    degree = 3
    leading_sign = "negative"
    print("\nModel Summary")
    print(f"Degree: {degree}")
    print(f"y-intercept: (0, {f(0)})")
    print(f"Max possible x-intercepts: {degree}")
    print(f"Max possible turning points: {degree - 1}")
    print(f"End behaviour: {_end_behaviour(degree, leading_sign)}")


def _run_mini_investigation():
    print("\nMini-Investigation: Change the Constant Term")
    print(f"Investigation constant = {INVESTIGATION_CONSTANT}")

    def g(x):
        return -2 * x**3 + 4 * x**2 - 3 * x + INVESTIGATION_CONSTANT

    print(f"Original y-intercept f(0) = {f(0)}")
    print(f"New y-intercept g(0)      = {g(0)}")
    print("Degree stays 3, so max turning points stay 2.")
    print("Leading coefficient stays negative, so end behaviour stays the same.")


if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your equation and predictions are correct.")
        _print_table()
        _print_model_summary()
        _run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
