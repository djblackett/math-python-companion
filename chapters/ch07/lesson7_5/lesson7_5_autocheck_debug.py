# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.5)
# Student file: edit this file only.

import lesson7_5_runtime as runtime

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


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_COEFFICIENT = INVESTIGATION_COEFFICIENT
    runtime.score_model = score_model
    runtime.predicted_value_at_1 = predicted_value_at_1
    runtime.predicted_has_y_intercept = predicted_has_y_intercept
    runtime.predicted_is_increasing = predicted_is_increasing
    runtime.predicted_domain_positive_only = predicted_domain_positive_only
    runtime.predicted_is_logarithmic = predicted_is_logarithmic


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your logarithmic model is correct.")
        runtime._print_table()
        runtime._print_summary()
        runtime._run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
