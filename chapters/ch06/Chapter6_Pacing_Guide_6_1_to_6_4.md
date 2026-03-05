# Chapter 6 Pacing Guide (Lessons 6.1 to 6.4)

## Scope
This guide sequences the beginner-friendly Python companion lessons for Chapter 6:
- Lesson 6.1: Polynomial definition, table of values, degree, y-intercept, end behaviour
- Lesson 6.2: Reading graph characteristics from equation structure
- Lesson 6.3: Linear modelling (line of best fit)
- Lesson 6.4: Curved modelling (quadratic/cubic best fit)

Design priority: Python is used as a computational modelling tool to reinforce math outcomes, not as a standalone programming course.

## Suggested Timeline

### Day 1 (50-70 min): Lesson 6.1
1. Math warm-up:
- Evaluate \(f(0)\), identify degree, predict end behaviour.
2. Scaffold coding:
- Students complete one missing polynomial return expression.
3. Auto-check and DEBUG:
- Use assertion feedback to fix syntax/sign issues.
4. Mini-investigation:
- Flip leading coefficient sign and interpret end behaviour change.

Success criteria:
- Student correctly links constant term to y-intercept.
- Student uses table output to justify end behaviour.

### Day 2 (45-60 min): Lesson 6.2
1. Math prediction:
- Degree, leading coefficient sign, max x-intercepts, max turning points.
2. Scaffold coding:
- Fill function and structure predictions.
3. Auto-check and DEBUG:
- Confirm equation and structural predictions.
4. Mini-investigation:
- Change constant term, explain what changes vs what stays.

Success criteria:
- Student states “max x-intercepts = degree.”
- Student states “max turning points = degree - 1.”

### Day 3 (45-60 min): Lesson 6.3
1. Context setup:
- Bulk-order pricing data and line model.
2. Scaffold coding:
- Implement \(P(n)\) and key predictions.
3. Auto-check:
- Verify y-intercept meaning and target-price solve.
4. Mini-investigation:
- Change slope and compare shirts needed for \$1.50.

Success criteria:
- Student interprets slope in context (rate per shirt).
- Student distinguishes interpolation vs extrapolation.

### Day 4 (45-60 min): Lesson 6.4
1. Context setup:
- Speed vs stopping distance and curved trend.
2. Scaffold coding:
- Implement quadratic model and structural predictions.
3. Auto-check + DEBUG:
- Compare \(d(30)\), \(d(50)\), and growth factor.
4. Mini-investigation:
- Increase quadratic coefficient and interpret steeper growth.

Success criteria:
- Student explains why quadratic growth changes faster at higher speeds.
- Student connects coefficient changes to model behaviour.

## Assessment Strategy

### Formative checks (daily)
- Warm-up prediction completion
- Auto-check pass evidence
- One written interpretation of model output in context

### End-of-chapter companion check (20-30 min)
Students complete a short script with:
1. One missing polynomial model line
2. One constant-term/y-intercept explanation
3. One end-behaviour interpretation
4. One parameter-change prediction and verification

## Debugging Supports for Beginners
- Keep `DEBUG` default as `True` for first runs.
- Use explicit checklist language:
  - `**` for powers
  - `*` for multiplication
  - verify signs term-by-term
  - verify constant term against \(f(0)\)
- Encourage “predict first, run second” routine for investigations.

## Differentiation
- Support:
  - Provide partially completed prediction fields.
  - Limit table domains to small integer inputs.
- Extension:
  - Ask students to justify model limits and domain restrictions.
  - Add optional graphing only when graph interpretation is the focus.

