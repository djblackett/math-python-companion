# Chapter 6 - Polynomial Functions (Lesson 6.4)
# Student file: edit this file only.

import lesson6_4_runtime as runtime

DEBUG = True  # Set to False to hide breakdown details

# MINI-INVESTIGATION:
# Change coefficient a in a*v^2 + b*v + c and compare outputs.
INVESTIGATION_A = 0.010

# Model from lesson context:
# d(v) = 0.008*v^2 + 0.539*v - 10.449
# where v is speed (km/h) and d(v) is stopping distance (m).
def stopping_distance(v):
    # TODO: Replace this line with the correct expression.
    return None


# Fill these prediction values.
predicted_degree = None
predicted_turning_points = None
predicted_y_intercept = None


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_A = INVESTIGATION_A
    runtime.stopping_distance = stopping_distance
    runtime.predicted_degree = predicted_degree
    runtime.predicted_turning_points = predicted_turning_points
    runtime.predicted_y_intercept = predicted_y_intercept


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your quadratic model is correct.")
        runtime._print_table()
        runtime._print_summary()
        runtime._run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
