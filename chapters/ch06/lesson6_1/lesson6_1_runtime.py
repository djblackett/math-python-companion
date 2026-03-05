# Chapter 6 - Polynomial Functions (Lesson 6.1)
# Auto-check template with DEBUG mode

DEBUG = True  # Set to False to hide the detailed breakdown

# TASK: Define the polynomial function
# f(x) = 2x^3 - 3x^2 + x - 2

def f(x):
    # TODO: Replace the line below with the correct expression
    return None


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_polynomial(x):
    return 2*x**3 - 3*x**2 + x - 2

def _debug_breakdown(x):
    term1 = 2*x**3
    term2 = -3*x**2
    term3 = x
    term4 = -2

    print(f"\nDEBUG for x = {x}")
    print(f"  2*x^3  = {term1}")
    print(f" -3*x^2  = {term2}")
    print(f" +x      = {term3}")
    print(f" -2      = {term4}")
    print(f" -----------------")
    print(f" Expected total = {term1 + term2 + term3 + term4}")

def _check_is_number(value, label="value"):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} should be a number (int or float), got {type(value).__name__}."
        )

def _run_autochecks():
    test_values = [-2, -1, 0, 1, 2]

    for x in test_values:
        student = f(x)
        correct = _expected_polynomial(x)

        _check_is_number(student, label=f"f({x})")

        if student != correct:
            print("❌ Mismatch detected.")
            print(f"Your result:     f({x}) = {student}")
            print(f"Correct result:  f({x}) = {correct}")

            if DEBUG:
                _debug_breakdown(x)

            raise AssertionError(
                "\nCheck your expression carefully.\n"
                "Common issues:\n"
                "  • Use ** for powers (x**2, x**3).\n"
                "  • Use * for multiplication (2*x, 3*x**2).\n"
                "  • Check the signs (+ / -).\n"
                "  • The constant term should be -2.\n"
            )

    # Extra structural check: constant term is the y-intercept
    if f(0) != -2:
        raise AssertionError(
            "Remember: the constant term is the y-intercept.\n"
            "f(0) should equal -2."
        )

    return True

def _print_table(x_min=-5, x_max=5):
    print("\nTable of Values")
    print("x\tf(x)")
    for x in range(x_min, x_max + 1):
        print(f"{x}\t{f(x)}")

if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your function is correct.")
        _print_table()

    except AssertionError as e:
        print("❌ Auto-check failed.")
        print(e)
