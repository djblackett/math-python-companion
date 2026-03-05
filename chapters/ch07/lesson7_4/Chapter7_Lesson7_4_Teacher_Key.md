# Math 12 - Chapter 7 (Lesson 7.4)
## Teacher Key: Characteristics of Logarithmic Functions

### Lesson Intent
Support textbook 7.4 by connecting equation structure to logarithmic graph characteristics with a scaffolded Python activity.

### Model Used
\[
L(x)=4\log_{10}(x)
\]

### Expected Math Answers
1. \(x=0\) is not in domain
2. x-intercept: `x=1` (since \(\log_{10}(1)=0\))
3. y-intercept: none
4. Since coefficient is positive, function is increasing
5. Domain: \(x>0\)
6. Range: all real numbers

### Correct Python Edits
In `lesson7_4_autocheck_debug.py`:

```python
def log_model(x):
    return 4 * math.log10(x)

predicted_x_intercept = 1
predicted_has_y_intercept = False
predicted_is_increasing = True
predicted_domain_positive_only = True
predicted_range_all_real = True
```

### Auto-Check Reinforcement
- domain restriction \(x>0\)
- x-intercept at \(x=1\)
- no y-intercept
- increasing trend for positive coefficient

### Common Beginner Errors
1. Using `math.log10` without `import math`
2. Trying to evaluate at `x=0` or negative values
3. Confusing x-intercept and y-intercept

### Mini-Investigation Answer
If coefficient changes to `-4`:
- x-intercept stays at `x=1`
- graph becomes decreasing
- domain stays \(x>0\)
- range stays all real numbers

### Suggested Timing (45-60 min)
1. 8 min warm-up predictions
2. 15-20 min scaffold coding + auto-check
3. 10 min interpretation of domain/x-intercept
4. 10 min coefficient-sign mini-investigation

