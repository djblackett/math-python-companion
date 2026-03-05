# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.4)
# Characteristics of logarithmic functions

import math

DEBUG = True  # Set to False to hide detailed breakdown

# MINI-INVESTIGATION:
# Change coefficient sign and compare behaviour.
INVESTIGATION_COEFFICIENT = -4

# TASK 1: Define the function
# L(x) = 4*log10(x)
def log_model(x):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill prediction values.
predicted_x_intercept = None
predicted_has_y_intercept = None      # True or False
predicted_is_increasing = None        # True or False
predicted_domain_positive_only = None # True or False
predicted_range_all_real = None       # True or False


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_model(x):
    return 4 * math.log10(x)


def _debug_breakdown(x):
    log_part = math.log10(x)
    output = 4 * log_part
    print(f"\nDEBUG for x = {x}")
    print(f" log10(x)  = {log_part}")
    print(" scale 4   = 4")
    print(f" total     = {output}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _run_autochecks():
    test_values = [0.1, 1, 10, 100]
    for x in test_values:
        student = log_model(x)
        correct = _expected_model(x)

        _check_is_number(student, f"log_model({x})")

        if abs(student - correct) > 1e-9:
            print("❌ Mismatch detected in log_model(x).")
            print(f"Your result:    L({x}) = {student}")
            print(f"Correct result: L({x}) = {correct}")

            if DEBUG:
                _debug_breakdown(x)

            raise AssertionError(
                "\nCheck your logarithmic model.\n"
                "Common issues:\n"
                "  • Use math.log10(x) for base-10 logarithm.\n"
                "  • Multiply by 4: 4*math.log10(x).\n"
                "  • Domain is x > 0.\n"
            )

    if abs(log_model(1)) > 1e-9:
        raise AssertionError("x-intercept check failed: L(1) should be 0.")

    if predicted_x_intercept != 1:
        raise AssertionError("Prediction check failed: predicted_x_intercept should be 1.")

    if predicted_has_y_intercept is not False:
        raise AssertionError("y-intercept check failed: logarithmic function has no y-intercept.")

    if predicted_is_increasing is not True:
        raise AssertionError("Increasing check failed: positive coefficient gives increasing function.")

    if predicted_domain_positive_only is not True:
        raise AssertionError("Domain check failed: domain should be x > 0.")

    if predicted_range_all_real is not True:
        raise AssertionError("Range check failed: logarithmic range is all real numbers.")

    if not (log_model(0.5) < log_model(1) < log_model(2)):
        raise AssertionError("Trend check failed: function should increase as x increases.")

    return True


def _print_table():
    x_values = [0.1, 0.2, 0.5, 1, 2, 5, 10]
    print("\nTable of Values")
    print("x\tL(x)")
    for x in x_values:
        print(f"{x}\t{log_model(x):.3f}")


def _print_summary():
    print("\nModel Summary")
    print("Model: L(x) = 4*log10(x)")
    print("x-intercept: (1, 0)")
    print("y-intercept: none")
    print("Domain: x > 0")
    print("Range: all real numbers")
    print("Trend: increasing")


def _run_mini_investigation():
    print("\nMini-Investigation: Change Coefficient Sign")
    print(f"Investigation coefficient = {INVESTIGATION_COEFFICIENT}")

    def g(x):
        return INVESTIGATION_COEFFICIENT * math.log10(x)

    print(f"Original L(10) = {log_model(10):.2f}")
    print(f"New g(10)      = {g(10):.2f}")
    print(f"Original L(0.5)={log_model(0.5):.2f}, L(2)={log_model(2):.2f}")
    print(f"New g(0.5)     ={g(0.5):.2f}, g(2)={g(2):.2f}")
    print("x-intercept stays at x = 1, domain/range stay the same.")


if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your logarithmic model is correct.")
        _print_table()
        _print_summary()
        _run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
