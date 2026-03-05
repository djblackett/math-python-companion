# Math 12 - Chapter 7 (Lesson 7.3)
## Teacher Key: Modelling Data with an Exponential Function

### Lesson Intent
Support textbook 7.3 by using a regression-style exponential model in Python, while keeping code beginner-readable and tightly connected to math meaning.

### Model Used
\[
P(t)=500(1.3)^t
\]

### Expected Math Answers
1. Initial value: `500`
2. Growth factor: `1.3`
3. Model type: `growth`
4. \(P(3)=500(1.3)^3=1098.5\)

### Correct Python Edits
In `lesson7_3_autocheck_debug.py`:

```python
def population(t):
    return 500 * (1.3**t)

predicted_initial_value = 500
predicted_growth_factor = 1.3
predicted_is_growth = True
```

### Auto-Check Reinforcement
- \(P(0)=a\) is the initial value
- consecutive ratio \(P(t+1)/P(t)=b\)
- \(b>1\) implies growth

### Common Beginner Errors
1. Using `^` instead of `**`
2. Writing `500*1.3*t` instead of `500*(1.3**t)`
3. Entering growth factor as percent `30` instead of multiplier `1.3`

### Mini-Investigation Answer
If factor changes to `0.85`:
- model becomes decay
- outputs shrink over time
- \(P(4)\) is much smaller than in growth model

### Suggested Timing (45-60 min)
1. 8 min warm-up predictions
2. 15-20 min scaffold coding + auto-check
3. 10 min table interpretation in context
4. 10 min growth-vs-decay mini-investigation

