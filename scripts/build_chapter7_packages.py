from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from pypdf import PdfWriter
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas

PAGE_WIDTH, PAGE_HEIGHT = letter
MARGIN_LEFT = 54
MARGIN_RIGHT = 54
MARGIN_TOP = 54
MARGIN_BOTTOM = 54
REPO_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class LessonPackage:
    lesson_id: str
    subtitle: str
    student_md: Path
    teacher_md: Path
    code_py: Path
    output_pdf: Path


LESSON_PACKAGES = [
    LessonPackage(
        lesson_id="7.1",
        subtitle="Exploring Exponential Function Characteristics",
        student_md=REPO_ROOT / "chapters/ch07/lesson7_1/Chapter7_Lesson7_1_Student_Worksheet.md",
        teacher_md=REPO_ROOT / "chapters/ch07/lesson7_1/Chapter7_Lesson7_1_Teacher_Key.md",
        code_py=REPO_ROOT / "chapters/ch07/lesson7_1/lesson7_1_autocheck_debug.py",
        output_pdf=REPO_ROOT / "chapters/ch07/lesson7_1/Chapter7_Lesson7_1_Python_Package.pdf",
    ),
    LessonPackage(
        lesson_id="7.2",
        subtitle="Relating Exponential Characteristics to the Equation",
        student_md=REPO_ROOT / "chapters/ch07/lesson7_2/Chapter7_Lesson7_2_Student_Worksheet.md",
        teacher_md=REPO_ROOT / "chapters/ch07/lesson7_2/Chapter7_Lesson7_2_Teacher_Key.md",
        code_py=REPO_ROOT / "chapters/ch07/lesson7_2/lesson7_2_autocheck_debug.py",
        output_pdf=REPO_ROOT / "chapters/ch07/lesson7_2/Chapter7_Lesson7_2_Python_Package.pdf",
    ),
    LessonPackage(
        lesson_id="7.3",
        subtitle="Modelling Data with an Exponential Function",
        student_md=REPO_ROOT / "chapters/ch07/lesson7_3/Chapter7_Lesson7_3_Student_Worksheet.md",
        teacher_md=REPO_ROOT / "chapters/ch07/lesson7_3/Chapter7_Lesson7_3_Teacher_Key.md",
        code_py=REPO_ROOT / "chapters/ch07/lesson7_3/lesson7_3_autocheck_debug.py",
        output_pdf=REPO_ROOT / "chapters/ch07/lesson7_3/Chapter7_Lesson7_3_Python_Package.pdf",
    ),
    LessonPackage(
        lesson_id="7.4",
        subtitle="Characteristics of Logarithmic Functions",
        student_md=REPO_ROOT / "chapters/ch07/lesson7_4/Chapter7_Lesson7_4_Student_Worksheet.md",
        teacher_md=REPO_ROOT / "chapters/ch07/lesson7_4/Chapter7_Lesson7_4_Teacher_Key.md",
        code_py=REPO_ROOT / "chapters/ch07/lesson7_4/lesson7_4_autocheck_debug.py",
        output_pdf=REPO_ROOT / "chapters/ch07/lesson7_4/Chapter7_Lesson7_4_Python_Package.pdf",
    ),
    LessonPackage(
        lesson_id="7.5",
        subtitle="Modelling Data with a Logarithmic Function",
        student_md=REPO_ROOT / "chapters/ch07/lesson7_5/Chapter7_Lesson7_5_Student_Worksheet.md",
        teacher_md=REPO_ROOT / "chapters/ch07/lesson7_5/Chapter7_Lesson7_5_Teacher_Key.md",
        code_py=REPO_ROOT / "chapters/ch07/lesson7_5/lesson7_5_autocheck_debug.py",
        output_pdf=REPO_ROOT / "chapters/ch07/lesson7_5/Chapter7_Lesson7_5_Python_Package.pdf",
    ),
]

MASTER_PACKAGE = REPO_ROOT / "chapters/ch07/Chapter7_Master_Python_Companion_Package.pdf"
MASTER_SOURCES = [
    REPO_ROOT / "chapters/ch07/lesson7_1/Chapter7_Lesson7_1_Python_Package.pdf",
    REPO_ROOT / "chapters/ch07/lesson7_2/Chapter7_Lesson7_2_Python_Package.pdf",
    REPO_ROOT / "chapters/ch07/lesson7_3/Chapter7_Lesson7_3_Python_Package.pdf",
    REPO_ROOT / "chapters/ch07/lesson7_4/Chapter7_Lesson7_4_Python_Package.pdf",
    REPO_ROOT / "chapters/ch07/lesson7_5/Chapter7_Lesson7_5_Python_Package.pdf",
]


def _wrap_text(
    c: canvas.Canvas,
    text: str,
    font_name: str,
    font_size: float,
    max_width: float,
) -> list[str]:
    if not text:
        return [""]

    words = text.split(" ")
    lines: list[str] = []
    current = ""

    for word in words:
        candidate = word if not current else f"{current} {word}"
        if pdfmetrics.stringWidth(candidate, font_name, font_size) <= max_width:
            current = candidate
            continue

        if current:
            lines.append(current)
            current = ""

        if pdfmetrics.stringWidth(word, font_name, font_size) > max_width:
            chunk = ""
            for ch in word:
                candidate_chunk = chunk + ch
                if pdfmetrics.stringWidth(candidate_chunk, font_name, font_size) <= max_width:
                    chunk = candidate_chunk
                else:
                    if chunk:
                        lines.append(chunk)
                    chunk = ch
            current = chunk
        else:
            current = word

    if current:
        lines.append(current)
    return lines


def _draw_line(
    c: canvas.Canvas,
    y: float,
    text: str,
    font_name: str,
    font_size: float,
    line_gap: float = 1.25,
) -> float:
    max_width = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
    wrapped = _wrap_text(c, text, font_name, font_size, max_width)
    line_height = font_size * line_gap

    for line in wrapped:
        if y < MARGIN_BOTTOM + line_height:
            c.showPage()
            y = PAGE_HEIGHT - MARGIN_TOP
        c.setFont(font_name, font_size)
        c.drawString(MARGIN_LEFT, y, line)
        y -= line_height

    return y


def _draw_cover(c: canvas.Canvas, lesson: LessonPackage) -> None:
    c.setTitle(f"Chapter7_Lesson{lesson.lesson_id}_Python_Package")

    c.setFont("Helvetica-Bold", 22)
    c.drawString(70, 690, "Math 12 - Chapter 7 (Exponential and Logarithmic Functions)")

    c.setFont("Helvetica-Bold", 16)
    c.drawString(70, 660, f"Python Lesson {lesson.lesson_id} Package")

    c.setFont("Helvetica", 13)
    c.drawString(70, 635, lesson.subtitle)

    c.setFont("Helvetica", 11)
    c.drawString(70, 590, f"Date: {date.today().strftime('%B %-d, %Y')}")
    c.drawString(70, 570, "Audience: Grade 12 students with no prior programming experience")
    c.drawString(70, 550, "Format: Student worksheet + runnable Python file + teacher key")

    c.setFont("Helvetica-Bold", 11)
    c.drawString(70, 510, "Lesson design principles:")
    c.setFont("Helvetica", 11)
    c.drawString(90, 490, "- Clarity over cleverness")
    c.drawString(90, 472, "- Scaffolded code with one small student edit")
    c.drawString(90, 454, "- Assertion-based auto-checks tied to mathematical structure")
    c.drawString(90, 436, "- DEBUG mode to make algebraic terms visible")

    c.showPage()


def _render_markdown(c: canvas.Canvas, title: str, content: str) -> None:
    y = PAGE_HEIGHT - MARGIN_TOP
    y = _draw_line(c, y, title, "Helvetica-Bold", 16)
    y -= 8

    in_code_block = False
    for raw in content.splitlines():
        line = raw.rstrip()

        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            y -= 6
            continue

        if not line.strip():
            y -= 8
            if y < MARGIN_BOTTOM + 20:
                c.showPage()
                y = PAGE_HEIGHT - MARGIN_TOP
            continue

        if in_code_block:
            y = _draw_line(c, y, line, "Courier", 9.2)
            continue

        if line.startswith("# "):
            y -= 4
            y = _draw_line(c, y, line[2:].strip(), "Helvetica-Bold", 15)
            continue

        if line.startswith("## "):
            y -= 2
            y = _draw_line(c, y, line[3:].strip(), "Helvetica-Bold", 13)
            continue

        if line.startswith("### "):
            y = _draw_line(c, y, line[4:].strip(), "Helvetica-Bold", 11.5)
            continue

        if line.startswith("- "):
            y = _draw_line(c, y, f"• {line[2:].strip()}", "Helvetica", 11)
            continue

        y = _draw_line(c, y, line, "Helvetica", 11)

    c.showPage()


def _render_code(c: canvas.Canvas, title: str, code: str) -> None:
    y = PAGE_HEIGHT - MARGIN_TOP
    y = _draw_line(c, y, title, "Helvetica-Bold", 16)
    y -= 8

    for number, line in enumerate(code.splitlines(), start=1):
        numbered = f"{number:>3}: {line}"
        y = _draw_line(c, y, numbered, "Courier", 8.8, line_gap=1.2)

    c.showPage()


def build_package(lesson: LessonPackage) -> None:
    student_text = lesson.student_md.read_text(encoding="utf-8")
    teacher_text = lesson.teacher_md.read_text(encoding="utf-8")
    code_text = lesson.code_py.read_text(encoding="utf-8")

    c = canvas.Canvas(str(lesson.output_pdf), pagesize=letter)
    _draw_cover(c, lesson)
    _render_markdown(c, "Student Handout", student_text)
    _render_code(c, f"Python File: {lesson.code_py.name}", code_text)
    _render_markdown(c, "Teacher Guide", teacher_text)
    c.save()


def main() -> None:
    for lesson in LESSON_PACKAGES:
        build_package(lesson)
        print(f"Built {lesson.output_pdf}")

    writer = PdfWriter()
    for source in MASTER_SOURCES:
        if not source.exists():
            raise FileNotFoundError(f"Missing source PDF for master package: {source}")
        writer.append(str(source))

    with MASTER_PACKAGE.open("wb") as out_file:
        writer.write(out_file)
    print(f"Built {MASTER_PACKAGE}")


if __name__ == "__main__":
    main()
