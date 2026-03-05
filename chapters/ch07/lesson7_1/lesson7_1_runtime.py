# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.1)
# Exponential characteristics with auto-check + DEBUG mode

DEBUG = True  # Set to False to hide detailed breakdown

# MINI-INVESTIGATION:
# Change base from 2 to 0.5 and compare characteristics.
INVESTIGATION_BASE = 0.5

# TASK 1: Define the function
# f(x) = 3*(2**x)
def f(x):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill prediction values from the equation.
predicted_y_intercept = None
predicted_has_x_intercepts = None      # True or False
predicted_is_increasing = None         # True or False
predicted_domain_all_real = None       # True or False
predicted_range_positive_only = None   # True or False


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_exponential(x):
    return 3 * (2**x)


def _debug_breakdown(x):
    power_part = 2**x
    scale_part = 3
    print(f"\nDEBUG for x = {x}")
    print(f" 2**x     = {power_part}")
    print(f" scale 3  = {scale_part}")
    print(f" total    = {scale_part * power_part}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _run_autochecks():
    test_values = [-3, -1, 0, 1, 3]
    for x in test_values:
        student = f(x)
        correct = _expected_exponential(x)

        _check_is_number(student, f"f({x})")

        if abs(student - correct) > 1e-12:
            print("❌ Mismatch detected in f(x).")
            print(f"Your result:    f({x}) = {student}")
            print(f"Correct result: f({x}) = {correct}")

            if DEBUG:
                _debug_breakdown(x)

            raise AssertionError(
                "\nCheck your exponential expression.\n"
                "Common issues:\n"
                "  • Use ** for exponent (2**x), not ^.\n"
                "  • Use * for multiplication (3*(2**x)).\n"
                "  • Keep the scale factor 3 outside the power.\n"
            )

    # Structural checks tied to math ideas
    if abs(f(0) - 3) > 1e-12:
        raise AssertionError(
            "y-intercept check failed: f(0) should be 3 because 2**0 = 1."
        )

    if predicted_y_intercept != 3:
        raise AssertionError(
            "Prediction check failed: predicted_y_intercept should be 3."
        )

    if predicted_has_x_intercepts is not False:
        raise AssertionError(
            "x-intercept check failed: for this exponential form, there are no x-intercepts."
        )

    if predicted_is_increasing is not True:
        raise AssertionError(
            "Increasing check failed: base 2 is greater than 1, so the function increases."
        )

    if predicted_domain_all_real is not True:
        raise AssertionError(
            "Domain check failed: exponential functions are defined for all real x."
        )

    if predicted_range_positive_only is not True:
        raise AssertionError(
            "Range check failed: outputs are always positive for 3*(2**x)."
        )

    if not (f(-1) < f(0) < f(1)):
        raise AssertionError(
            "Monotonicity check failed: function should increase left to right."
        )

    if not (f(2) > 0 and f(-5) > 0):
        raise AssertionError(
            "Positivity check failed: function outputs should stay above 0."
        )

    return True


def _print_table(x_min=-4, x_max=4):
    print("\nTable of Values")
    print("x\tf(x)")
    for x in range(x_min, x_max + 1):
        print(f"{x}\t{f(x)}")


def _print_summary():
    print("\nModel Summary")
    print("Function: f(x) = 3*(2**x)")
    print(f"y-intercept: (0, {f(0)})")
    print("x-intercepts: none")
    print("Domain: all real numbers")
    print("Range: y > 0")
    print("End behaviour: left approaches 0, right increases without bound")


def _run_mini_investigation():
    print("\nMini-Investigation: Change the Base")
    print(f"Investigation base = {INVESTIGATION_BASE}")

    def g(x):
        return 3 * (INVESTIGATION_BASE**x)

    print(f"Original y-intercept f(0) = {f(0)}")
    print(f"New y-intercept g(0)      = {g(0)}")
    print(f"Original trend: f(1)={f(1)} and f(2)={f(2)} (increasing)")
    print(f"New trend:      g(1)={g(1)} and g(2)={g(2)} (decreasing)")
    print("x-intercepts remain none, and outputs remain positive.")


if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your exponential model is correct.")
        _print_table()
        _print_summary()
        _run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
