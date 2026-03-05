# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.5)
# Modelling data with a logarithmic function

import math

DEBUG = True  # Set to False to hide detailed breakdown

# MINI-INVESTIGATION:
# Change coefficient and compare steepness.
INVESTIGATION_COEFFICIENT = 7

# TASK 1: Define the model
# S(h) = 12*ln(h) + 5
def score_model(h):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill prediction values.
predicted_value_at_1 = None
predicted_has_y_intercept = None      # True or False
predicted_is_increasing = None        # True or False
predicted_domain_positive_only = None # True or False
predicted_is_logarithmic = None       # True or False


# ------------------------------------------------------------
# Internal helpers (do not edit)
# ------------------------------------------------------------

def _expected_model(h):
    return 12 * math.log(h) + 5


def _debug_breakdown(h):
    log_part = math.log(h)
    scaled = 12 * log_part
    total = scaled + 5
    print(f"\nDEBUG for h = {h}")
    print(f" ln(h)      = {log_part}")
    print(f" 12*ln(h)   = {scaled}")
    print(" +5 shift   = 5")
    print(f" total      = {total}")


def _check_is_number(value, label):
    if not isinstance(value, (int, float)):
        raise AssertionError(
            f"{label} must be a number (int or float), got {type(value).__name__}."
        )


def _run_autochecks():
    test_values = [1, 2, 4, 8, 16]
    for h in test_values:
        student = score_model(h)
        correct = _expected_model(h)

        _check_is_number(student, f"score_model({h})")

        if abs(student - correct) > 1e-9:
            print("❌ Mismatch detected in score_model(h).")
            print(f"Your result:    S({h}) = {student}")
            print(f"Correct result: S({h}) = {correct}")

            if DEBUG:
                _debug_breakdown(h)

            raise AssertionError(
                "\nCheck your logarithmic model.\n"
                "Common issues:\n"
                "  • Use math.log(h) for natural log.\n"
                "  • Use 12*math.log(h) + 5.\n"
                "  • Domain is h > 0.\n"
            )

    if abs(score_model(1) - 5) > 1e-9:
        raise AssertionError("Value check failed: S(1) should be 5.")

    if abs(predicted_value_at_1 - 5) > 1e-9:
        raise AssertionError("Prediction check failed: predicted_value_at_1 should be 5.")

    if predicted_has_y_intercept is not False:
        raise AssertionError("y-intercept check failed: logarithmic model has no y-intercept.")

    if predicted_is_increasing is not True:
        raise AssertionError("Trend check failed: positive coefficient means increasing model.")

    if predicted_domain_positive_only is not True:
        raise AssertionError("Domain check failed: domain should be h > 0.")

    if predicted_is_logarithmic is not True:
        raise AssertionError("Model-type check failed: this is a logarithmic model.")

    delta_1_to_2 = score_model(2) - score_model(1)
    delta_8_to_9 = score_model(9) - score_model(8)
    if not (delta_1_to_2 > delta_8_to_9):
        raise AssertionError("Rate check failed: logarithmic growth should slow over time.")

    return True


def _print_table():
    h_values = [1, 2, 3, 4, 6, 8, 10, 12]
    print("\nModel Table")
    print("h\tS(h)")
    for h in h_values:
        print(f"{h}\t{score_model(h):.2f}")


def _print_summary():
    s6 = score_model(6)
    s10 = score_model(10)
    print("\nModel Summary")
    print("Model: S(h) = 12*ln(h) + 5")
    print(f"S(1) = {score_model(1):.2f}")
    print(f"Interpolation examples: S(6)={s6:.2f}, S(10)={s10:.2f}")
    print("Domain: h > 0")
    print("Trend: increasing, but gains get smaller as h grows.")


def _run_mini_investigation():
    print("\nMini-Investigation: Change Coefficient")
    print(f"Investigation coefficient = {INVESTIGATION_COEFFICIENT}")

    def g(h):
        return INVESTIGATION_COEFFICIENT * math.log(h) + 5

    print(f"Original S(1) = {score_model(1):.2f}, New g(1) = {g(1):.2f}")
    print(f"Original S(8) = {score_model(8):.2f}, New g(8) = {g(8):.2f}")
    print("Smaller positive coefficient makes growth less steep.")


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
