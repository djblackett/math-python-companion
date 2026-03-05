# Math Python Companion (Grade 12)

Beginner-friendly Python companion lessons for Grade 12 math.

Goal: use Python as a computational modelling tool to reinforce textbook concepts, not to teach programming as a separate course.

## Who This Is For
- Teachers running Math 12 lessons with students who have little or no coding experience.
- Students using scaffolded Python files with built-in checks and guided debugging.

## What Is In This Repo
- `chapters/ch06/` and `chapters/ch07/`:
  Lessons grouped by chapter and lesson folder.
- `chapters/chXX/lessonY_Z/lessonY_Z_autocheck_debug.py`:
  Student-facing editable file.
- `chapters/chXX/lessonY_Z/lessonY_Z_runtime.py`:
  Internal auto-check/debug logic (not usually edited by students).
- `Chapter*_Lesson*_Student_Worksheet.md`:
  Student-facing handouts (inside each lesson folder).
- `Chapter*_Lesson*_Teacher_Key.md`:
  Teacher notes and answer keys (inside each lesson folder).
- `Chapter*_Lesson*_Python_Package.pdf`:
  Printable package files (inside each lesson folder).
- `scripts/build_chapter6_packages.py` and `scripts/build_chapter7_packages.py`:
  Generate package PDFs from Markdown + Python files.

## Current Lesson Coverage
- Chapter 6:
  Lessons `6.1` to `6.4`, plus master package PDF.
- Chapter 7:
  Lessons `7.1` to `7.5`, plus master package PDF.

## First-Time Setup
1. Install Python 3.10+ and `uv`.
2. From repo root, install dependencies:

```bash
uv sync
```

If `uv` cache permissions cause problems in your environment, use:

```bash
UV_CACHE_DIR=/tmp/uvcache uv sync
```

## Running a Lesson
Example with Lesson 7.2:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python chapters/ch07/lesson7_2/lesson7_2_autocheck_debug.py
```

Classroom workflow:
1. Students open the lesson `.py` file.
2. Students fill only the marked `TODO` and prediction fields.
3. Students run until auto-check passes.
4. Students use `DEBUG = True` feedback when checks fail.
5. Students complete the mini-investigation by changing one parameter and interpreting results.

## Regenerating PDF Packages
Build Chapter 6 packages and master package:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python scripts/build_chapter6_packages.py
```

Build Chapter 7 packages:

```bash
UV_CACHE_DIR=/tmp/uvcache uv run python scripts/build_chapter7_packages.py
```

This also rebuilds `chapters/ch07/Chapter7_Master_Python_Companion_Package.pdf`.

## Design Principles Used
- Clarity over cleverness.
- Explicit code and beginner-readable structure.
- Assertions reinforce math structure (not just syntax).
- `DEBUG` output makes algebra visible step by step.
- No external runtime dependencies for lessons unless graphing is the lesson goal.

## Notes
- Textbook source PDFs are stored in `pdfs/` for planning/alignment.
- Student lesson scripts are intentionally scaffolded to fail before student edits.
- Debug/autocheck internals are separated into `*_runtime.py` files to reduce student cognitive load.
- Passing auto-check means both coding and key math structure are correct for that lesson.
