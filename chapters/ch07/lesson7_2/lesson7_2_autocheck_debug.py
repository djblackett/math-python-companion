# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.2)
# Student file: edit this file only.

import lesson7_2_runtime as runtime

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


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_BASE = INVESTIGATION_BASE
    runtime.f = f
    runtime.predicted_y_intercept = predicted_y_intercept
    runtime.predicted_is_increasing = predicted_is_increasing
    runtime.predicted_has_x_intercepts = predicted_has_x_intercepts
    runtime.predicted_domain_all_real = predicted_domain_all_real
    runtime.predicted_range_positive_only = predicted_range_positive_only
    runtime.predicted_constant_ratio = predicted_constant_ratio


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your equation and predictions are correct.")
        runtime._print_table()
        runtime._print_ratio_table()
        runtime._print_summary()
        runtime._run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
