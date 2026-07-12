"""
FileMapper: produce source→destination MoveSpec lists from mapping tables.

All mapping tables are module-level constants so they can be reviewed and
updated independently of the builder logic.
"""

from pathlib import Path

from restructure.models import MoveSpec

# ---------------------------------------------------------------------------
# Mapping constants
# ---------------------------------------------------------------------------

NOTEBOOK_MAP: dict[str, tuple[str, str]] = {
    # "old_filename": ("topic_folder", "new_filename")
    "00_Introduction.ipynb":               ("01 Python Basics",            "01-1-introduction.ipynb"),
    "01_DataType_and_Variable.ipynb":      ("02 Data Types and Variables", "02-1-data-types-variables.ipynb"),
    "02_List.ipynb":                       ("03 Data Structures",          "03-1-list.ipynb"),
    "03_Tuple.ipynb":                      ("03 Data Structures",          "03-2-tuple.ipynb"),
    "07_Dictionary_and_Set.ipynb":         ("03 Data Structures",          "03-3-dictionary-set.ipynb"),
    "04_If_Else.ipynb":                    ("04 Control Flow",             "04-1-if-else.ipynb"),
    "05_While.ipynb":                      ("04 Control Flow",             "04-2-while.ipynb"),
    "06_For_Loop.ipynb":                   ("04 Control Flow",             "04-3-for-loop.ipynb"),
    "08_Function copy.ipynb":              ("05 Functions",                "05-1-functions.ipynb"),
    "10_List_Comprehension.ipynb":         ("06 Advanced Topics",          "06-1-list-comprehension.ipynb"),
    "02_String_Advanced.ipynb":            ("06 Advanced Topics",          "06-2-string-advanced.ipynb"),
    "11_File_IO_and_Error_Handling.ipynb": ("06 Advanced Topics",          "06-3-file-io-error-handling.ipynb"),
    "12_NumPy_and_Scipy.ipynb":            ("07 Data Science",             "07-1-numpy-scipy.ipynb"),
    "13_CSV_and_Pandas.ipynb":             ("07 Data Science",             "07-2-csv-pandas.ipynb"),
}

PDF_MAP: dict[str, str] = {
    # "filename_in_Doc/": "topic_folder"
    "Introduction to Python.pdf":          "01 Python Basics",
    "Python_Data_Essentials.pdf":          "02 Data Types and Variables",
    "Mastering_Python_Lists.pdf":          "03 Data Structures",
    "Python_Tuple_Essentials.pdf":         "03 Data Structures",
    "Python_Control_Flow.pdf":             "04 Control Flow",
    "Python_Data_Science_Foundations.pdf": "07 Data Science",
}

LIVE_CODE_MAP: dict[str, str] = {
    # "filename": "topic_folder"
    "00_Introduction.ipynb":               "01 Python Basics",
    "01_DataType_and_Variable.ipynb":      "02 Data Types and Variables",
    "02_List.ipynb":                       "03 Data Structures",
    "03_Tuple.ipynb":                      "03 Data Structures",
    "04_If_Else.ipynb":                    "04 Control Flow",
    "05_While.ipynb":                      "04 Control Flow",
    "06_For_Loop.ipynb":                   "04 Control Flow",
    "07_Dictionary_and_Set.ipynb":         "03 Data Structures",
    "08_Function copy.ipynb":              "05 Functions",
    "09_String_Advanced.ipynb":            "06 Advanced Topics",
    "10_List_Comprehension.ipynb":         "06 Advanced Topics",
    "11_File_IO_and_Error_Handling.ipynb": "06 Advanced Topics",
    "12_NumPy_and_Scipy.ipynb":            "07 Data Science",
}

SPECIAL_FILE_MAP: dict[str, str] = {
    # "old_filename": "new_filename"
    "Python_Cheat_Sheet.ipynb":            "python-cheat-sheet.ipynb",
    "เฉลยแบบฝึกหัด_ทุกบท.ipynb":          "เฉลยแบบฝึกหัด_ทุกบท.ipynb",
}

# ---------------------------------------------------------------------------
# Builder functions
# ---------------------------------------------------------------------------


def build_notebook_moves(root: Path) -> list[MoveSpec]:
    """
    Return MoveSpec list for main notebooks.

    source      = root / old_filename
    destination = root / topic_folder / new_filename
    """
    moves: list[MoveSpec] = []
    for old_filename, (topic_folder, new_filename) in NOTEBOOK_MAP.items():
        moves.append(
            MoveSpec(
                source=root / old_filename,
                destination=root / topic_folder / new_filename,
            )
        )
    return moves


def build_pdf_moves(root: Path) -> list[MoveSpec]:
    """
    Return MoveSpec list for PDF documents.

    source      = root / "Doc" / pdf_filename
    destination = root / topic_folder / "Doc" / pdf_filename
    """
    moves: list[MoveSpec] = []
    for pdf_filename, topic_folder in PDF_MAP.items():
        moves.append(
            MoveSpec(
                source=root / "Doc" / pdf_filename,
                destination=root / topic_folder / "Doc" / pdf_filename,
            )
        )
    return moves


def build_live_code_moves(root: Path) -> list[MoveSpec]:
    """
    Return MoveSpec list for Live_Code notebooks.

    source      = root / "Live_Code" / filename
    destination = root / topic_folder / "Live_Code" / filename
    """
    moves: list[MoveSpec] = []
    for filename, topic_folder in LIVE_CODE_MAP.items():
        moves.append(
            MoveSpec(
                source=root / "Live_Code" / filename,
                destination=root / topic_folder / "Live_Code" / filename,
            )
        )
    return moves


def build_special_file_moves(root: Path) -> list[MoveSpec]:
    """
    Return MoveSpec list for special files (cheat sheet, answer key, etc.).

    source      = root / old_filename
    destination = root / "00 Course Overview" / new_filename
    """
    moves: list[MoveSpec] = []
    for old_filename, new_filename in SPECIAL_FILE_MAP.items():
        moves.append(
            MoveSpec(
                source=root / old_filename,
                destination=root / "00 Course Overview" / new_filename,
            )
        )
    return moves
