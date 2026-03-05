# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.2)
# Relating characteristics to equation with auto-check + DEBUG mode

DEBUG = True  # Set to False to hide detailed breakdown

# MINI-INVESTIGATION:
# Change base from 0.5 to 3 and compare characteristics.
INVESTIGATION_BASE = 3

# TASK 1: Define the function
# f(x) = 6*(0.5**x)
def f(x):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill prediction values from the equation.
predicted_y_intercept = None
predicted_is_increasing = None         # True or False
predicted_has_x_intercepts = None      # True or False
predicted_domain_all_real = None       # True or False
predicted_range_positive_only = None   # True or False
predicted_constant_ratio = None        # f(x+1)/f(x)


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_exponential(x):
    return 6 * (0.5**x)


def _debug_breakdown(x):
    power_part = 0.5**x
    output = 6 * power_part
    print(f"\nDEBUG for x = {x}")
    print(f" 0.5**x   = {power_part}")
    print(f" scale 6  = 6")
    print(f" total    = {output}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _run_autochecks():
    test_values = [-2, -1, 0, 1, 2]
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
                "  • Use ** for exponent: 0.5**x (not ^).\n"
                "  • Keep multiplication explicit: 6*(0.5**x).\n"
                "  • Do not change 0.5 to 5.\n"
            )

    # Structural checks from equation characteristics
    if abs(f(0) - 6) > 1e-12:
        raise AssertionError(
            "y-intercept check failed: f(0) should be 6."
        )

    if predicted_y_intercept != 6:
        raise AssertionError(
            "Prediction check failed: predicted_y_intercept should be 6."
        )

    if predicted_is_increasing is not False:
        raise AssertionError(
            "Increase/decrease check failed: since 0 < b < 1, this function is decreasing."
        )

    if predicted_has_x_intercepts is not False:
        raise AssertionError(
            "x-intercept check failed: this exponential function has no x-intercepts."
        )

    if predicted_domain_all_real is not True:
        raise AssertionError(
            "Domain check failed: domain is all real numbers."
        )

    if predicted_range_positive_only is not True:
        raise AssertionError(
            "Range check failed: outputs stay positive, so range is y > 0."
        )

    ratio = f(1) / f(0)
    if abs(predicted_constant_ratio - ratio) > 1e-12:
        raise AssertionError(
            f"Constant ratio check failed: f(x+1)/f(x) should be {ratio}."
        )

    if not (f(-1) > f(0) > f(1) > f(2)):
        raise AssertionError(
            "Monotonicity check failed: outputs should decrease as x increases."
        )

    return True


def _print_table(x_min=-4, x_max=4):
    print("\nTable of Values")
    print("x\tf(x)")
    for x in range(x_min, x_max + 1):
        print(f"{x}\t{f(x)}")


def _print_ratio_table(x_min=-2, x_max=2):
    print("\nConsecutive Ratio Check")
    print("x\tf(x+1)/f(x)")
    for x in range(x_min, x_max):
        ratio = f(x + 1) / f(x)
        print(f"{x}\t{ratio}")


def _print_summary():
    print("\nModel Summary")
    print("Function: f(x) = 6*(0.5**x)")
    print(f"y-intercept: (0, {f(0)})")
    print("x-intercepts: none")
    print("Domain: all real numbers")
    print("Range: y > 0")
    print("Trend: decreasing (because 0 < base < 1)")


def _run_mini_investigation():
    print("\nMini-Investigation: Change the Base")
    print(f"Investigation base = {INVESTIGATION_BASE}")

    def g(x):
        return 6 * (INVESTIGATION_BASE**x)

    original_ratio = f(1) / f(0)
    new_ratio = g(1) / g(0)

    print(f"Original y-intercept f(0) = {f(0)}")
    print(f"New y-intercept g(0)      = {g(0)}")
    print(f"Original ratio f(x+1)/f(x) = {original_ratio}")
    print(f"New ratio g(x+1)/g(x)      = {new_ratio}")
    print(f"Original trend sample: f(1)={f(1)}, f(2)={f(2)}")
    print(f"New trend sample:      g(1)={g(1)}, g(2)={g(2)}")


if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your equation and predictions are correct.")
        _print_table()
        _print_ratio_table()
        _print_summary()
        _run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
