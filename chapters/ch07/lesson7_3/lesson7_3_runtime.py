# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.3)
# Modelling data with an exponential function

DEBUG = True  # Set to False to hide detailed breakdown

# MINI-INVESTIGATION:
# Change growth factor and compare behaviour.
INVESTIGATION_FACTOR = 0.85

# TASK 1: Define the function from the model
# P(t) = 500*(1.3**t)
def population(t):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill prediction values.
predicted_initial_value = None
predicted_growth_factor = None
predicted_is_growth = None  # True for growth, False for decay


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_population(t):
    return 500 * (1.3**t)


def _debug_breakdown(t):
    power_part = 1.3**t
    output = 500 * power_part
    print(f"\nDEBUG for t = {t}")
    print(f" 1.3**t   = {power_part}")
    print(" scale    = 500")
    print(f" total    = {output}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _run_autochecks():
    test_values = [0, 1, 3, 5]
    for t in test_values:
        student = population(t)
        correct = _expected_population(t)

        _check_is_number(student, f"population({t})")

        if abs(student - correct) > 1e-9:
            print("❌ Mismatch detected in population(t).")
            print(f"Your result:    P({t}) = {student}")
            print(f"Correct result: P({t}) = {correct}")

            if DEBUG:
                _debug_breakdown(t)

            raise AssertionError(
                "\nCheck your exponential model.\n"
                "Common issues:\n"
                "  • Use ** for exponents (1.3**t), not ^.\n"
                "  • Use multiplication 500*(1.3**t).\n"
                "  • Growth factor should be 1.3, not 30.\n"
            )

    if abs(population(0) - 500) > 1e-9:
        raise AssertionError("Initial value check failed: P(0) should be 500.")

    if predicted_initial_value != 500:
        raise AssertionError("Prediction check failed: predicted_initial_value should be 500.")

    ratio = population(2) / population(1)
    if abs(predicted_growth_factor - ratio) > 1e-9:
        raise AssertionError(
            f"Growth-factor check failed: expected {ratio} from P(t+1)/P(t)."
        )

    if predicted_is_growth is not True:
        raise AssertionError(
            "Growth/decay check failed: b = 1.3 > 1, so this is growth."
        )

    if not (population(0) < population(1) < population(2)):
        raise AssertionError("Trend check failed: values should increase over time.")

    return True


def _print_table(t_min=0, t_max=6):
    print("\nPopulation Table")
    print("t\tP(t)")
    for t in range(t_min, t_max + 1):
        print(f"{t}\t{population(t):.2f}")


def _print_summary():
    import math

    ratio = population(2) / population(1)
    doubling_time = math.log(2) / math.log(1.3)

    print("\nModel Summary")
    print("Model: P(t) = 500*(1.3**t)")
    print(f"Initial value P(0): {population(0):.2f}")
    print(f"Constant ratio P(t+1)/P(t): {ratio:.2f}")
    print(f"Approx doubling time: {doubling_time:.2f} hours")


def _run_mini_investigation():
    print("\nMini-Investigation: Change the Factor")
    print(f"Investigation factor = {INVESTIGATION_FACTOR}")

    def g(t):
        return 500 * (INVESTIGATION_FACTOR**t)

    print(f"Original P(4) = {population(4):.2f}")
    print(f"New P(4)      = {g(4):.2f}")
    if INVESTIGATION_FACTOR > 1:
        print("New model shows growth.")
    else:
        print("New model shows decay.")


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
