# Math 12 - Chapter 7 (Lesson 7.5)
## Teacher Key: Modelling Data with a Logarithmic Function

### Lesson Intent
Support textbook 7.5 by using a logarithmic regression-style equation as a model and interpreting it with beginner-accessible Python scaffolding.

### Model Used
\[
S(h)=12\ln(h)+5
\]

### Expected Math Answers
1. \(h=0\) is not in the domain
2. \(S(1)=12\ln(1)+5=5\)
3. Model is increasing (positive coefficient)
4. Increase is larger from \(1 \to 2\) than from \(8 \to 9\) (slowing growth pattern)

### Correct Python Edits
In `lesson7_5_autocheck_debug.py`:

```python
def score_model(h):
    return 12 * math.log(h) + 5

predicted_value_at_1 = 5
predicted_has_y_intercept = False
predicted_is_increasing = True
predicted_domain_positive_only = True
predicted_is_logarithmic = True
```

### Auto-Check Reinforcement
- natural logarithm with `math.log`
- domain \(h>0\)
- no y-intercept for log model
- increasing trend for positive coefficient

### Common Beginner Errors
1. Using `math.log10` instead of `math.log`
2. Trying to evaluate at `h=0`
3. Forgetting the `+5` vertical shift
4. Missing multiplication `12*math.log(h)`

### Mini-Investigation Answer
If coefficient changes from `12` to `7`:
- \(S(1)\) stays `5` (since \(\ln(1)=0\))
- model remains increasing
- growth is less steep

### Suggested Timing (45-60 min)
1. 8 min warm-up predictions
2. 15-20 min scaffold coding + auto-check
3. 10 min interpretation of changing increases
4. 10 min mini-investigation comparison

