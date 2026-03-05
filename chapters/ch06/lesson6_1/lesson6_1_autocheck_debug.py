# Chapter 6 - Polynomial Functions (Lesson 6.1)
# Student file: edit this file only.

import lesson6_1_runtime as runtime

DEBUG = True  # Set to False to hide the detailed breakdown

# TASK: Define the polynomial function
# f(x) = 2x^3 - 3x^2 + x - 2
def f(x):
    # TODO: Replace the line below with the correct expression
    return None


def _sync_to_runtime():
    runtime.DEBUG = DEBUG
    runtime.f = f


if __name__ == "__main__":
    _sync_to_runtime()
    try:
        runtime._run_autochecks()
        print("✅ Auto-check passed: your function is correct.")
        runtime._print_table()
    except AssertionError as error:
        print("❌ Auto-check failed.")
        print(error)
