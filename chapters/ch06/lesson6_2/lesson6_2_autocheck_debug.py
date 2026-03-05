# Chapter 6 - Polynomial Functions (Lesson 6.2)
# Student file: edit this file only.

import lesson6_2_runtime as runtime

DEBUG = True  # Set to False to hide breakdown details

# MINI-INVESTIGATION:
# Predict what changes if the constant term changes.
INVESTIGATION_CONSTANT = -4

# TASK 1: Define the polynomial function from standard form.
# f(x) = -2x^3 + 4x^2 - 3x + 1
def f(x):
    # TODO: Replace this line with the correct expression.
    return None


# TASK 2: Fill these prediction values from the equation above.
predicted_degree = None
predicted_y_intercept = None
predicted_leading_sign = None  # Use "positive" or "negative"
predicted_max_x_intercepts = None
predicted_max_turning_points = None


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_CONSTANT = INVESTIGATION_CONSTANT
    runtime.f = f
    runtime.predicted_degree = predicted_degree
    runtime.predicted_y_intercept = predicted_y_intercept
    runtime.predicted_leading_sign = predicted_leading_sign
    runtime.predicted_max_x_intercepts = predicted_max_x_intercepts
    runtime.predicted_max_turning_points = predicted_max_turning_points


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your equation and predictions are correct.")
        runtime._print_table()
        runtime._print_model_summary()
        runtime._run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
