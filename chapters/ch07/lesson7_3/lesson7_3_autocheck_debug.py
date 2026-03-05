# Chapter 7 - Exponential and Logarithmic Functions (Lesson 7.3)
# Student file: edit this file only.

import lesson7_3_runtime as runtime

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


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.INVESTIGATION_FACTOR = INVESTIGATION_FACTOR
    runtime.population = population
    runtime.predicted_initial_value = predicted_initial_value
    runtime.predicted_growth_factor = predicted_growth_factor
    runtime.predicted_is_growth = predicted_is_growth


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your exponential model is correct.")
        runtime._print_table()
        runtime._print_summary()
        runtime._run_mini_investigation()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
