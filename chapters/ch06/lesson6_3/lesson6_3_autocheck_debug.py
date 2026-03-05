# Chapter 6 - Polynomial Functions (Lesson 6.3)
# Student file: edit this file only.

import lesson6_3_runtime as runtime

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


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_SLOPE = INVESTIGATION_SLOPE
    runtime.price_per_shirt = price_per_shirt
    runtime.predicted_y_intercept = predicted_y_intercept
    runtime.predicted_shirts_for_150 = predicted_shirts_for_150


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your linear model is correct.")
        runtime._print_table()
        runtime._print_summary()
        runtime._run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
