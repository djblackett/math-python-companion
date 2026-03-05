# Math 12 - Chapter 7 (Lesson 7.2)
## Teacher Key: Relating Exponential Characteristics to the Equation

### Lesson Intent
Support textbook 7.2 by connecting parameters in \(f(x)=a(b)^x\) to function behaviour using a beginner-friendly Python scaffold.

### Model Used
\[
f(x)=6(0.5)^x
\]

### Expected Math Answers
1. \(a=6\)
2. \(b=0.5\)
3. y-intercept: \((0,6)\) because \(f(0)=6(0.5)^0=6\)
4. Since \(0<b<1\), function is decreasing
5. Constant ratio:
\[
\frac{f(x+1)}{f(x)}=0.5
\]
6. x-intercepts: none
7. Domain: all real numbers
8. Range: \(y>0\)

### Correct Python Edits
In `lesson7_2_autocheck_debug.py`:

```python
def f(x):
    return 6 * (0.5**x)

predicted_y_intercept = 6
predicted_is_increasing = False
predicted_has_x_intercepts = False
predicted_domain_all_real = True
predicted_range_positive_only = True
predicted_constant_ratio = 0.5
```

### Auto-Check Reinforcement
- \(a\) is the y-intercept
- base \(b\) controls increasing/decreasing
- exponential tables have a constant multiplicative ratio
- outputs remain positive for \(a>0,\ b>0\)

### Common Beginner Errors
1. Using `^` instead of `**`
2. Writing `6*0.5*x` instead of `6*(0.5**x)`
3. Mixing additive and multiplicative patterns
4. Saying range is “all real numbers”

### Mini-Investigation Answer
If base changes to `3`:
- y-intercept stays `6`
- function changes to increasing
- constant ratio becomes `3`
- x-intercepts remain none, range remains positive

### Suggested Timing (45-60 min)
1. 8 min prediction warm-up
2. 15-20 min scaffold coding + auto-check
3. 10 min ratio interpretation from table output
4. 10 min mini-investigation discussion

