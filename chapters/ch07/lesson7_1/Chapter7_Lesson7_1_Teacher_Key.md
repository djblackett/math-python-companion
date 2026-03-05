# Math 12 - Chapter 7 (Lesson 7.1)
## Teacher Key: Exploring Exponential Function Characteristics

### Lesson Intent
Support textbook 7.1 by helping beginners connect the equation \(f(x)=a(b)^x\) to graph characteristics using a scaffolded Python model.

### Model Used
\[
f(x)=3(2)^x
\]

### Expected Math Answers
1. \(f(0)=3(2)^0=3\)
2. y-intercept: `(0, 3)`
3. x-intercepts: `none`
4. Since \(b=2>1\), function is `increasing`
5. Domain: all real numbers
6. Range: \(y>0\)
7. End behaviour:
- as \(x \to -\infty\), \(f(x)\to 0^+\)
- as \(x \to +\infty\), \(f(x)\to +\infty\)

### Correct Python Edits
In `lesson7_1_autocheck_debug.py`:

```python
def f(x):
    return 3*(2**x)

predicted_y_intercept = 3
predicted_has_x_intercepts = False
predicted_is_increasing = True
predicted_domain_all_real = True
predicted_range_positive_only = True
```

### Auto-Check Reinforcement
- \(f(0)=a\) gives the y-intercept
- exponential outputs stay positive for this form
- base \(b>1\) leads to increasing behaviour

### Common Beginner Errors
1. Using `^` instead of `**`
2. Omitting `*` in `3*(2**x)`
3. Entering `2*x` instead of `2**x`
4. Stating range as “all real numbers”

### Mini-Investigation Answer
When base changes from `2` to `0.5`:
- y-intercept stays `3` (because \(b^0=1\))
- function changes from increasing to decreasing
- still no x-intercepts
- range stays \(y>0\)

### Suggested Timing (45-60 min)
1. 8 min warm-up predictions
2. 15-20 min scaffold coding + auto-check
3. 10 min interpretation of printed summary/table
4. 10 min mini-investigation and comparison discussion

