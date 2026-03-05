# Chapter 6 - Polynomial Functions (Lesson 6.3)
# Modelling with a line of best fit + auto-check + DEBUG mode

DEBUG = True  # Set to False to hide breakdown details

# MINI-INVESTIGATION:
# Change the slope and compare how quickly the price drops.
INVESTIGATION_SLOPE = -0.008

# Model from lesson context:
# P(n) = -0.0065n + 6.5
# where n is number of shirts and P(n) is price per shirt in dollars.
def price_per_shirt(n):
    # TODO: Replace this line with the correct expression.
    return None


# Fill these prediction values.
predicted_y_intercept = None
predicted_shirts_for_150 = None  # Use a whole number of shirts


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_price(n):
    return -0.0065 * n + 6.5


def _debug_breakdown(n):
    slope_term = -0.0065 * n
    intercept_term = 6.5
    print(f"\nDEBUG for n = {n}")
    print(f" slope part (-0.0065*n) = {slope_term:.4f}")
    print(f" intercept (+6.5)        = {intercept_term:.4f}")
    print(f" expected total          = {slope_term + intercept_term:.4f}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _shirts_needed_for_target(target_price):
    # Solve target_price = -0.0065*n + 6.5
    raw = (target_price - 6.5) / -0.0065
    # Need a whole number of shirts that meets (or beats) target.
    shirts = int(raw)
    if shirts < raw:
        shirts += 1
    return shirts


def _run_autochecks():
    test_values = [200, 500, 740]
    for n in test_values:
        student = price_per_shirt(n)
        correct = _expected_price(n)

        _check_is_number(student, label=f"price_per_shirt({n})")

        if abs(student - correct) > 1e-9:
            print("❌ Mismatch detected in price_per_shirt(n).")
            print(f"Your result:    P({n}) = {student}")
            print(f"Correct result: P({n}) = {correct}")

            if DEBUG:
                _debug_breakdown(n)

            raise AssertionError(
                "\nCheck your linear expression.\n"
                "Common issues:\n"
                "  • Include multiplication: -0.0065*n\n"
                "  • Keep the slope negative.\n"
                "  • Include +6.5 as the intercept.\n"
            )

    # Math-meaning checks
    if abs(price_per_shirt(0) - 6.5) > 1e-9:
        raise AssertionError(
            "y-intercept check failed: P(0) should be 6.5."
        )

    if abs(predicted_y_intercept - 6.5) > 1e-9:
        raise AssertionError(
            "Prediction check failed: predicted_y_intercept should be 6.5."
        )

    if not (price_per_shirt(700) < price_per_shirt(500)):
        raise AssertionError(
            "Slope check failed: with a negative slope, price should decrease as n increases."
        )

    required = _shirts_needed_for_target(1.50)
    if predicted_shirts_for_150 != required:
        raise AssertionError(
            "Target-price check failed: solve 1.50 = -0.0065*n + 6.5.\n"
            "Then round up to a whole number of shirts.\n"
            f"Expected: {required}"
        )

    return True


def _print_table():
    print("\nPrice Table")
    print("n shirts\tP(n) dollars per shirt")
    for n in range(200, 901, 100):
        print(f"{n}\t\t{price_per_shirt(n):.2f}")


def _print_summary():
    slope = price_per_shirt(1) - price_per_shirt(0)
    y_intercept = price_per_shirt(0)
    shirts_150 = _shirts_needed_for_target(1.50)

    print("\nModel Summary")
    print(f"Slope (change per shirt): {slope:.4f}")
    print(f"y-intercept P(0): {y_intercept:.2f}")
    print(f"Minimum shirts for $1.50 target: {shirts_150}")


def _run_mini_investigation():
    print("\nMini-Investigation: Change the Slope")
    print(f"Investigation slope = {INVESTIGATION_SLOPE}")

    def new_model(n):
        return INVESTIGATION_SLOPE * n + 6.5

    original_needed = _shirts_needed_for_target(1.50)

    raw = (1.50 - 6.5) / INVESTIGATION_SLOPE
    new_needed = int(raw)
    if new_needed < raw:
        new_needed += 1

    print(f"Original shirts needed for $1.50: {original_needed}")
    print(f"New shirts needed for $1.50:      {new_needed}")
    print("More negative slope -> faster price drop per shirt.")
    print(f"At n=700: original={price_per_shirt(700):.2f}, new={new_model(700):.2f}")


if __name__ == "__main__":
    try:
        _run_autochecks()
        print("✅ Auto-check passed: your linear model is correct.")
        _print_table()
        _print_summary()
        _run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
