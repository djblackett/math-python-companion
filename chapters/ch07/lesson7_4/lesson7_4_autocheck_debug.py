# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.4)
# Student file: edit this file only.

import lesson7_4_runtime as runtime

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


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_COEFFICIENT = INVESTIGATION_COEFFICIENT
    runtime.log_model = log_model
    runtime.predicted_x_intercept = predicted_x_intercept
    runtime.predicted_has_y_intercept = predicted_has_y_intercept
    runtime.predicted_is_increasing = predicted_is_increasing
    runtime.predicted_domain_positive_only = predicted_domain_positive_only
    runtime.predicted_range_all_real = predicted_range_all_real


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
