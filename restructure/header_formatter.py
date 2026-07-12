"""
HeaderFormatter — rewrites the first markdown cell of each notebook
to follow the Standard_Template.
"""

import logging
from restructure.notebook_io import get_cells, cell_type, set_cell_source

# ---------------------------------------------------------------------------
# Chapter metadata: filename → (chapter_number, title, objectives, toc_items)
# ---------------------------------------------------------------------------

CHAPTER_META: dict[str, tuple[int, str, list[str], list[str]]] = {
    "01-1-introduction.ipynb": (
        1,
        "Introduction — Python และ Jupyter Notebook",
        [
            "เข้าใจโครงสร้างและการใช้งาน Jupyter Notebook รวมถึงประเภทของ Cell",
            "รู้จักคำสั่งพื้นฐาน print() รูปแบบ f-string และการ Comment Code",
            "เข้าใจความหมายของ Library และวิธีการ import ในรูปแบบต่างๆ",
        ],
        [
            "Jupyter Notebook คืออะไร?",
            "วิธีรัน Cell",
            "การ Comment Code",
            "การพิมพ์ข้อความด้วย print()",
            "Library คืออะไร และวิธี Import",
            "ตัวอย่าง Library ยอดนิยม",
        ],
    ),
    "02-1-data-types-variables.ipynb": (
        2,
        "ชนิดข้อมูลและตัวแปร (Data Types and Variables)",
        [
            "เข้าใจแนวคิดของตัวแปร (Variable) และกฎการตั้งชื่อที่ถูกต้อง",
            "รู้จักชนิดข้อมูลพื้นฐาน ได้แก่ int, float, str, bool และ None",
            "สามารถตรวจสอบและแปลงชนิดข้อมูล (Type Casting) ได้",
            "รับข้อมูลจากผู้ใช้ด้วยฟังก์ชัน input()",
        ],
        [
            "ตัวแปร (Variable) คืออะไร?",
            "ชนิดข้อมูลหลัก (Data Types)",
            "การตรวจสอบและแปลงชนิดข้อมูล",
            "ข้อผิดพลาดที่พบบ่อย",
            "แบบฝึกหัด",
        ],
    ),
    "03-1-list.ipynb": (
        3,
        "List",
        [
            "สร้างและเข้าถึงข้อมูลใน List ด้วย Indexing และ Slicing",
            "เพิ่ม ลบ และแก้ไขสมาชิกใน List ด้วย method ต่างๆ",
            "วนซ้ำข้อมูลใน List ด้วย for loop, enumerate() และ zip()",
            "เข้าใจ Nested List และการนำ List Comprehension มาใช้เบื้องต้น",
        ],
        [
            "List คืออะไร?",
            "การสร้าง List",
            "Indexing และ Slicing",
            "การแก้ไข List (เพิ่ม / ลบ / แก้ไข)",
            "Method ที่ใช้บ่อย",
            "การวนซ้ำกับ List",
            "List ซ้อน List (Nested List)",
            "ข้อผิดพลาดที่พบบ่อย",
            "แบบฝึกหัด",
        ],
    ),
    "03-2-tuple.ipynb": (
        4,
        "Tuple",
        [
            "เข้าใจความแตกต่างระหว่าง Tuple และ List รวมถึงคุณสมบัติ Immutable",
            "สร้างและเข้าถึงข้อมูลใน Tuple ด้วย Indexing และ Slicing",
            "ทราบกรณีการใช้งาน Tuple ที่เหมาะสมในโปรแกรม",
        ],
        [
            "Tuple คืออะไร?",
            "การสร้าง Tuple",
            "Indexing และ Slicing",
            "Tuple กับ List เปรียบเทียบ",
            "การใช้งาน Tuple ในทางปฏิบัติ",
            "แบบฝึกหัด",
        ],
    ),
    "03-3-dictionary-set.ipynb": (
        5,
        "Dictionary และ Set",
        [
            "สร้างและเข้าถึงข้อมูลใน Dictionary ด้วยคู่ Key-Value",
            "เพิ่ม ลบ และแก้ไขข้อมูลใน Dictionary",
            "เข้าใจคุณสมบัติของ Set และการดำเนินการแบบเซต (Union, Intersection, Difference)",
        ],
        [
            "Dictionary คืออะไร?",
            "การสร้างและเข้าถึง Dictionary",
            "การแก้ไข Dictionary",
            "Method ที่ใช้บ่อยใน Dictionary",
            "Set คืออะไร?",
            "การดำเนินการกับ Set",
            "แบบฝึกหัด",
        ],
    ),
    "04-1-if-else.ipynb": (
        6,
        "เงื่อนไข if-else",
        [
            "เขียนโครงสร้างเงื่อนไข if, if-else และ if-elif-else ได้ถูกต้อง",
            "ใช้ตัวดำเนินการเปรียบเทียบ (Comparison) และตรรกะ (Logical) ได้",
            "เข้าใจการซ้อนเงื่อนไข (Nested if) และ Ternary Expression",
        ],
        [
            "เงื่อนไข if คืออะไร?",
            "if-else",
            "if-elif-else",
            "ตัวดำเนินการเปรียบเทียบและตรรกะ",
            "Nested if",
            "แบบฝึกหัด",
        ],
    ),
    "04-2-while.ipynb": (
        7,
        "การวนซ้ำด้วย while",
        [
            "เขียน while loop ที่มีเงื่อนไขถูกต้องและไม่เกิด infinite loop",
            "ใช้คำสั่ง break และ continue เพื่อควบคุมการวนซ้ำ",
            "ประยุกต์ while loop กับการรับข้อมูลจากผู้ใช้",
        ],
        [
            "while loop คืออะไร?",
            "การใช้ break และ continue",
            "while กับ else",
            "ตัวอย่างการประยุกต์ใช้",
            "แบบฝึกหัด",
        ],
    ),
    "04-3-for-loop.ipynb": (
        8,
        "การวนซ้ำด้วย for",
        [
            "ใช้ for loop วนซ้ำข้อมูลใน Sequence ต่างๆ",
            "ใช้ range(), enumerate() และ zip() ร่วมกับ for loop",
            "เข้าใจ for loop แบบซ้อน (Nested for) และการใช้ break, continue",
        ],
        [
            "for loop คืออะไร?",
            "การใช้ range()",
            "enumerate() และ zip()",
            "Nested for loop",
            "break และ continue",
            "แบบฝึกหัด",
        ],
    ),
    "05-1-functions.ipynb": (
        9,
        "ฟังก์ชัน (Functions)",
        [
            "นิยามและเรียกใช้ฟังก์ชันด้วย def ได้ถูกต้อง",
            "เข้าใจ Parameters, Arguments, Default Values และ Return Value",
            "เข้าใจขอบเขตตัวแปร (Scope) แบบ Local และ Global",
        ],
        [
            "ฟังก์ชันคืออะไร?",
            "การนิยามและเรียกใช้ฟังก์ชัน",
            "Parameters และ Arguments",
            "Return Value",
            "Default Parameter และ Keyword Argument",
            "Scope ของตัวแปร",
            "แบบฝึกหัด",
        ],
    ),
    "06-1-list-comprehension.ipynb": (
        10,
        "List Comprehension",
        [
            "เขียน List Comprehension เพื่อสร้าง List อย่างกระชับ",
            "ใช้เงื่อนไข if ใน List Comprehension",
            "เปรียบเทียบ List Comprehension กับ for loop แบบเดิม",
        ],
        [
            "List Comprehension คืออะไร?",
            "รูปแบบพื้นฐาน",
            "List Comprehension กับเงื่อนไข",
            "Nested List Comprehension",
            "แบบฝึกหัด",
        ],
    ),
    "06-2-string-advanced.ipynb": (
        11,
        "String ขั้นสูง",
        [
            "ใช้ Method ของ String ที่ใช้บ่อย เช่น split(), join(), strip(), replace()",
            "จัดรูปแบบข้อความด้วย f-string และ format()",
            "ใช้ Slicing และ Regular Expression เบื้องต้นกับ String",
        ],
        [
            "การทบทวน String",
            "Method ที่ใช้บ่อย",
            "การจัดรูปแบบ String",
            "Slicing กับ String",
            "Regular Expression เบื้องต้น",
            "แบบฝึกหัด",
        ],
    ),
    "06-3-file-io-error-handling.ipynb": (
        12,
        "File I/O และการจัดการข้อผิดพลาด",
        [
            "เปิด อ่าน เขียน และปิดไฟล์ด้วย open() และ with statement",
            "จัดการข้อผิดพลาดด้วย try-except-finally",
            "เข้าใจประเภทของ Exception ที่พบบ่อยใน Python",
        ],
        [
            "การเปิดและอ่านไฟล์",
            "การเขียนไฟล์",
            "with statement",
            "try-except",
            "ประเภทของ Exception",
            "แบบฝึกหัด",
        ],
    ),
    "07-1-numpy-scipy.ipynb": (
        13,
        "NumPy และ SciPy",
        [
            "สร้างและดำเนินการกับ NumPy Array",
            "ใช้ฟังก์ชันทางสถิติและคณิตศาสตร์ของ NumPy",
            "เข้าใจการใช้งาน SciPy เบื้องต้นสำหรับการคำนวณทางวิทยาศาสตร์",
        ],
        [
            "NumPy คืออะไร?",
            "การสร้าง Array",
            "การดำเนินการกับ Array",
            "ฟังก์ชันทางสถิติ",
            "SciPy เบื้องต้น",
            "แบบฝึกหัด",
        ],
    ),
    "07-2-csv-pandas.ipynb": (
        14,
        "CSV และ Pandas",
        [
            "อ่านและเขียนไฟล์ CSV ด้วย Python และ Pandas",
            "ดำเนินการกับ DataFrame เช่น การกรอง การเรียงลำดับ และการรวมข้อมูล",
            "ใช้ฟังก์ชันสำรวจข้อมูลเบื้องต้น เช่น head(), describe(), info()",
        ],
        [
            "CSV คืออะไร?",
            "การอ่านไฟล์ CSV",
            "Pandas DataFrame",
            "การกรองและเรียงลำดับข้อมูล",
            "การสรุปและวิเคราะห์ข้อมูลเบื้องต้น",
            "แบบฝึกหัด",
        ],
    ),
}

# ---------------------------------------------------------------------------
# Standard_Template renderer
# ---------------------------------------------------------------------------

_TEMPLATE = """\
# บทที่ {n} — {title}

**วัตถุประสงค์การเรียนรู้ (Learning Objectives)**
{objectives}

---

## สารบัญ
{toc}"""


def _render_template(chapter_number: int, title: str, objectives: list[str], toc: list[str]) -> str:
    obj_lines = "\n".join(f"- {obj}" for obj in objectives)
    toc_lines = "\n".join(f"{i + 1}. {item}" for i, item in enumerate(toc))
    return _TEMPLATE.format(n=chapter_number, title=title, objectives=obj_lines, toc=toc_lines)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def format_header(notebook: dict, filename: str) -> None:
    """
    Replace cells[0] source with the Standard_Template for the given notebook filename.

    If filename is not in CHAPTER_META, logs a warning and skips.
    Raises ValueError if cells[0] is not a markdown cell.
    """
    if filename not in CHAPTER_META:
        logging.warning("HeaderFormatter: '%s' not in CHAPTER_META — skipping.", filename)
        return

    cells = get_cells(notebook)
    if not cells:
        logging.warning("HeaderFormatter: '%s' has no cells — skipping.", filename)
        return

    first_cell = cells[0]
    if cell_type(first_cell) != "markdown":
        logging.warning(
            "HeaderFormatter: cells[0] in '%s' is not a markdown cell — skipping.", filename
        )
        return

    chapter_number, title, objectives, toc = CHAPTER_META[filename]
    rendered = _render_template(chapter_number, title, objectives, toc)
    set_cell_source(first_cell, rendered)
