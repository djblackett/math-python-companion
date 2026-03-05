# Math 12 - Chapter 6 (Lesson 6.4)
## Teacher Key: Modelling Data with a Curve of Best Fit

### Lesson Intent
Support textbook 6.4 by using a quadratic model computationally, while keeping programming entry-level and algebra-visible through DEBUG output.

### Model Used
\[
d(v) = 0.008v^2 + 0.539v - 10.449
\]

### Expected Student Answers
1. Degree: `2`
2. Leading coefficient sign: `positive`
3. Expected turning points (quadratic): `1`
4. Distance factor from 30 to 50 km/h:
   - \(d(30) \approx 13.20\)
   - \(d(50) \approx 37.26\)
   - factor \(\approx 2.82\) (about 3 times)

### Correct Python Edits
In `lesson6_4_autocheck_debug.py`:

```python
def stopping_distance(v):
    return 0.008*v**2 + 0.539*v - 10.449

predicted_degree = 2
predicted_turning_points = 1
predicted_y_intercept = -10.449
```

### Auto-Check Reinforcement
- correct quadratic syntax (`**` for powers)
- constant term = y-intercept (`d(0)`)
- quadratic degree implies exactly one turning point
- output comparison supports interpretation of non-linear growth

### Common Beginner Errors
1. `v^2` instead of `v**2`
2. Sign mistake on constant term
3. Forgetting multiplication (`0.539v`)
4. Rounding too early before comparisons

### DEBUG Support
Shows each term separately so students can trace where the final distance comes from and connect symbolic and numeric forms.

### Mini-Investigation Answer
When coefficient \(a\) changes from `0.008` to `0.010`:
- high-speed stopping distances increase
- the curve grows more steeply for larger \(v\)

### Suggested Timing (45-60 min)
1. 8 min: model context + predictions
2. 15-20 min: scaffold + auto-check
3. 10 min: compare \(d(30)\), \(d(50)\), and factor
4. 10 min: mini-investigation + interpretation

