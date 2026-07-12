# Design Document: Python Course Restructure

## Overview

This design covers two Python scripts that restructure the course directory layout and
reformat notebook content. The **Restructurer** script handles all file-system operations
(folder creation, moves, renames), while the **Content_Formatter** script parses `.ipynb`
JSON and applies content rules (emoji removal, markdown standardisation, incomplete-cell
completion). Both scripts are idempotent where possible and report errors without silently
discarding data.

---

## Architecture

```mermaid
graph TD
    A[run_restructure.py] --> B[FolderBuilder]
    A --> C[FileMapper]
    A --> D[FileMover]
    B --> E[Create topic folders + Doc/ + Live_Code/ subfolders]
    C --> F[Build source→destination maps for notebooks, PDFs, Live_Code, special files]
    D --> G[Conflict check]
    D --> H[Move + rename files]
    D --> I[Verify no notebooks remain at root]

    J[run_formatter.py] --> K[NotebookLoader]
    J --> L[HeaderFormatter]
    J --> M[EmojiStripper]
    J --> N[CodeCellCompleter]
    J --> O[MarkdownFormaliser]
    K --> P[Load JSON, iterate cells]
    L --> Q[Rewrite first markdown cell to Standard_Template]
    M --> R[Strip decorative emoji from headings + prose]
    N --> S[Detect and complete incomplete code cells]
    O --> T[Replace informal comparisons with formal Thai]
```

---

## Components and Interfaces

### Component 1: FolderBuilder

**Purpose**: Create the seven topic folders plus `Doc/` and `Live_Code/` sub-folders under each.

**Interface**:
```python
def build_folder_structure(root: Path) -> list[Path]:
    """
    Create all required topic folders and sub-folders.
    Returns the list of created paths.
    Raises FileExistsError only if a *file* (not a folder) conflicts with a target path.
    """
```

**Folder map** (created under `root`):
```
00 Course Overview/
01 Python Basics/
    Doc/
    Live_Code/
02 Data Types and Variables/
    Doc/
    Live_Code/
03 Data Structures/
    Doc/
    Live_Code/
04 Control Flow/
    Doc/
    Live_Code/
05 Functions/
    Doc/
    Live_Code/
06 Advanced Topics/
    Doc/
    Live_Code/
07 Data Science/
    Doc/
    Live_Code/
```

`Path.mkdir(parents=True, exist_ok=True)` is used throughout — creating an already-existing
folder is a no-op and not treated as an error.

---

### Component 2: FileMapper

**Purpose**: Produce concrete source→destination path pairs from the mapping tables in the
requirements, without touching the filesystem.

**Interface**:
```python
@dataclass
class MoveSpec:
    source: Path
    destination: Path   # full path including new filename

def build_notebook_moves(root: Path) -> list[MoveSpec]: ...
def build_pdf_moves(root: Path) -> list[MoveSpec]: ...
def build_live_code_moves(root: Path) -> list[MoveSpec]: ...
def build_special_file_moves(root: Path) -> list[MoveSpec]: ...
```

All four mapping tables are encoded as module-level constants (dicts) so they can be
reviewed and updated without touching logic code:

```python
NOTEBOOK_MAP: dict[str, tuple[str, str]] = {
    # "old_filename": ("topic_folder", "new_filename")
    "00_Introduction.ipynb":              ("01 Python Basics",            "01-1-introduction.ipynb"),
    "01_DataType_and_Variable.ipynb":     ("02 Data Types and Variables", "02-1-data-types-variables.ipynb"),
    "02_List.ipynb":                      ("03 Data Structures",          "03-1-list.ipynb"),
    "03_Tuple.ipynb":                     ("03 Data Structures",          "03-2-tuple.ipynb"),
    "07_Dictionary_and_Set.ipynb":        ("03 Data Structures",          "03-3-dictionary-set.ipynb"),
    "04_If_Else.ipynb":                   ("04 Control Flow",             "04-1-if-else.ipynb"),
    "05_While.ipynb":                     ("04 Control Flow",             "04-2-while.ipynb"),
    "06_For_Loop.ipynb":                  ("04 Control Flow",             "04-3-for-loop.ipynb"),
    "08_Function copy.ipynb":             ("05 Functions",                "05-1-functions.ipynb"),
    "10_List_Comprehension.ipynb":        ("06 Advanced Topics",          "06-1-list-comprehension.ipynb"),
    "02_String_Advanced.ipynb":           ("06 Advanced Topics",          "06-2-string-advanced.ipynb"),
    "11_File_IO_and_Error_Handling.ipynb":("06 Advanced Topics",          "06-3-file-io-error-handling.ipynb"),
    "12_NumPy_and_Scipy.ipynb":           ("07 Data Science",             "07-1-numpy-scipy.ipynb"),
    "13_CSV_and_Pandas.ipynb":            ("07 Data Science",             "07-2-csv-pandas.ipynb"),
}

PDF_MAP: dict[str, str] = {
    # "filename_in_Doc/": "topic_folder"
    "Introduction to Python.pdf":         "01 Python Basics",
    "Python_Data_Essentials.pdf":         "02 Data Types and Variables",
    "Mastering_Python_Lists.pdf":         "03 Data Structures",
    "Python_Tuple_Essentials.pdf":        "03 Data Structures",
    "Python_Control_Flow.pdf":            "04 Control Flow",
    "Python_Data_Science_Foundations.pdf":"07 Data Science",
}

LIVE_CODE_MAP: dict[str, str] = {
    # "filename": "topic_folder"
    "00_Introduction.ipynb":              "01 Python Basics",
    "01_DataType_and_Variable.ipynb":     "02 Data Types and Variables",
    "02_List.ipynb":                      "03 Data Structures",
    "03_Tuple.ipynb":                     "03 Data Structures",
    "04_If_Else.ipynb":                   "04 Control Flow",
    "05_While.ipynb":                     "04 Control Flow",
    "06_For_Loop.ipynb":                  "04 Control Flow",
    "07_Dictionary_and_Set.ipynb":        "03 Data Structures",
    "08_Function copy.ipynb":             "05 Functions",
    "09_String_Advanced.ipynb":           "06 Advanced Topics",
    "10_List_Comprehension.ipynb":        "06 Advanced Topics",
    "11_File_IO_and_Error_Handling.ipynb":"06 Advanced Topics",
    "12_NumPy_and_Scipy.ipynb":           "07 Data Science",
}

SPECIAL_FILE_MAP: dict[str, str] = {
    "Python_Cheat_Sheet.ipynb":          "python-cheat-sheet.ipynb",
    "เฉลยแบบฝึกหัด_ทุกบท.ipynb":        "เฉลยแบบฝึกหัด_ทุกบท.ipynb",  # name unchanged
}
```

---

### Component 3: FileMover

**Purpose**: Execute `MoveSpec` items safely — conflict-check first, then move, then
verify no notebooks remain at root.

**Interface**:
```python
def check_conflicts(moves: list[MoveSpec]) -> list[MoveSpec]:
    """Return any MoveSpec where destination already exists."""

def execute_moves(moves: list[MoveSpec]) -> tuple[list[MoveSpec], list[tuple[MoveSpec, Exception]]]:
    """
    Move files one by one.
    Returns (succeeded, failed).
    Does NOT rollback on partial failure — folder structure is kept.
    Each failure is logged with the exception message.
    """

def verify_root_clean(root: Path) -> list[Path]:
    """Return any .ipynb files found directly under root after all moves."""
```

The execution order matters:
1. Build folder structure
2. Conflict-check all moves (abort entirely if any conflict found)
3. Move main notebooks
4. Move PDFs
5. Move Live_Code notebooks
6. Move special files (`00 Course Overview/`)
7. Verify root is clean

---

### Component 4: NotebookLoader

**Purpose**: Load an `.ipynb` file as a Python dict, provide typed access to cells, and
write it back to disk preserving JSON formatting.

**Interface**:
```python
def load_notebook(path: Path) -> dict:
    """json.load with UTF-8 encoding."""

def save_notebook(notebook: dict, path: Path) -> None:
    """json.dump with indent=1, ensure_ascii=False, UTF-8 encoding."""

def get_cells(notebook: dict) -> list[dict]:
    """Return notebook['cells']."""

def cell_type(cell: dict) -> str:       # 'markdown' | 'code'
def cell_source(cell: dict) -> str:     # joins the source list into one string
def set_cell_source(cell: dict, text: str) -> None:
    """Split text on newlines and store back as list[str] with \\n retained."""
```

The `.ipynb` format stores cell source as a JSON array of strings, each ending with `\n`
except the last line:

```json
"source": [
  "# หัวข้อ\n",
  "เนื้อหา"
]
```

`set_cell_source` must reconstruct this exact layout to avoid diff noise:

```python
def set_cell_source(cell: dict, text: str) -> None:
    lines = text.split("\n")
    cell["source"] = [line + "\n" for line in lines[:-1]] + [lines[-1]]
```

---

### Component 5: HeaderFormatter

**Purpose**: Rewrite the first markdown cell of each main notebook to follow
`Standard_Template`.

**Interface**:
```python
CHAPTER_META: dict[str, tuple[int, str, list[str], list[str]]] = {
    # "new_filename": (chapter_number, "chapter_title", [objectives], [toc_items])
    "01-1-introduction.ipynb": (
        1, "Introduction — Python & Jupyter Notebook",
        ["เข้าใจโครงสร้างของ Jupyter Notebook และประเภทของ Cell",
         "รู้จักคำสั่งพื้นฐาน print() และการ Comment Code",
         "เข้าใจความหมายของ Library และวิธี import"],
        ["Jupyter Notebook คืออะไร?",
         "วิธีรัน Cell",
         "การ Comment Code",
         "การพิมพ์ข้อความด้วย print()",
         "Library คืออะไร และวิธี Import",
         "ตัวอย่าง Library ยอดนิยม"],
    ),
    # ... one entry per notebook
}

def format_header(notebook: dict, filename: str) -> None:
    """
    Replace the source of cells[0] (must be markdown) with the
    Standard_Template rendered from CHAPTER_META[filename].
    """
```

**Standard_Template** (rendered as a string):
```
# บทที่ {N} — {title}

**วัตถุประสงค์การเรียนรู้ (Learning Objectives)**
- {objective_1}
- {objective_2}

---

## สารบัญ
1. {toc_1}
2. {toc_2}
```

---

### Component 6: EmojiStripper

**Purpose**: Remove decorative emoji from heading lines and inline prose.

**Interface**:
```python
EMOJI_PATTERN = re.compile(
    "["
    "\U0001F300-\U0001F9FF"   # Misc symbols and pictographs
    "\U00002600-\U000027BF"   # Misc symbols
    "\U0001FA00-\U0001FA6F"   # Chess symbols, etc.
    "\U0001FA70-\U0001FAFF"   # Symbols and pictographs extended-A
    "]+",
    flags=re.UNICODE,
)

def strip_emoji_from_headings(source: str) -> str:
    """Remove emoji from lines starting with #, ##, ###."""

def strip_decorative_emoji_from_prose(source: str) -> str:
    """
    Remove emoji from non-heading lines using context heuristics.
    Emoji inside fenced code blocks (``` ... ```) are NEVER touched.
    """

def process_markdown_cell(source: str) -> str:
    """Apply both passes in order."""
```

**Heading pass** — line-by-line processing:
```
input:  "## 📋 สารบัญ"
output: "## สารบัญ"

input:  "### ⌨️ Shortcut ที่ใช้บ่อย"
output: "### Shortcut ที่ใช้บ่อย"
```

The regex is applied to the whole heading line after the `#` prefix; leading/trailing
whitespace left by the removal is stripped.

**Prose pass** — applied only to lines that are NOT inside a fenced code block (tracked
by a toggle variable `inside_code_block`). Lines starting with `#` are skipped (already
handled). Emoji occurring immediately before or after a backtick-enclosed word are treated
as technical and kept.

**What is kept**:
- Emoji inside `` ` `` inline code spans or ```` ``` ```` fenced blocks
- Emoji immediately adjacent to a technical term in a table cell
- The specific `✅` / `⚠️` pattern used in the matplotlib font-setup code cell (that is
  a code cell, not markdown, so it is untouched anyway)

---

### Component 7: CodeCellCompleter

**Purpose**: Detect incomplete code cells and fill them with runnable Python.

**Interface**:
```python
def is_incomplete(cell: dict) -> bool:
    """
    Returns True if the cell source:
    - is empty, OR
    - contains only comment lines (every non-blank line starts with #), OR
    - contains `pass` as the only non-comment statement
    """

def complete_cell(cell: dict, context: dict) -> str:
    """
    Generate complete, runnable code for the cell.
    context = {
        "notebook_filename": str,
        "preceding_cells": list[str],   # source of previous cells
        "cell_index": int,
    }
    Returns the completed source string.
    """
```

**Detection logic** (`is_incomplete`):
```python
def is_incomplete(cell: dict) -> bool:
    source = cell_source(cell).strip()
    if not source:
        return True
    lines = [l.strip() for l in source.splitlines() if l.strip()]
    code_lines = [l for l in lines if not l.startswith("#")]
    if not code_lines:
        return True                          # only comments
    if code_lines == ["pass"]:
        return True                          # placeholder
    return False
```

**Completion strategy**:

The completing agent (LLM call or rule-based lookup) receives the notebook filename, the
comment text in the cell, and the surrounding cell sources for context. A rule-based
fallback covers the known exercise pattern found in the repository:

| Comment pattern | Completed code |
|---|---|
| `# for loop ธรรมดา` | `for i in range(5):\n    print(i)` |
| `# เขียน code ตรงนี้` in a summation exercise | `for n in numbers:\n    total += n` |
| `# เขียน code ตรงนี้` in a filtering exercise | `for name in names:\n    if len(name) > 5:\n        print(name)` |
| empty cell following a `pandas` import | `df = pd.DataFrame(data)\nprint(df)` |

For cells not matching any pattern, the completer falls back to an LLM call with the
following prompt template:

```
You are completing an incomplete Python code cell in a Thai-language Jupyter Notebook.
Notebook: {filename}
Cell index: {index}
Comment in cell: {comments}
Previous cell context: {preceding_source}

Complete the cell with runnable Python code that:
- Satisfies the comment description
- Uses Thai comments and English variable/function names
- Is consistent with the surrounding cells
Return ONLY the Python source, no markdown fences.
```

---

### Component 8: MarkdownFormaliser

**Purpose**: Replace known informal Thai comparisons with formal equivalents.

**Interface**:
```python
INFORMAL_PATTERNS: list[tuple[re.Pattern, str]] = [
    (
        re.compile(r"เหมือนตะกร้าที่ใส่ของได้หลายอย่าง\s*🧺?"),
        "ใช้สำหรับเก็บข้อมูลหลายค่าในตัวแปรเดียว",
    ),
    (
        re.compile(r"เหมือนการซื้อของสำเร็จรูปมาทำอาหาร\s*🍳?"),
        "คือชุดของ code สำเร็จรูปที่สามารถนำมาใช้งานได้ทันที",
    ),
    # additional patterns added during implementation
]

def formalise(source: str) -> str:
    """Apply all INFORMAL_PATTERNS substitutions. Skip lines inside code blocks."""
```

The function processes the source line by line; lines inside fenced code blocks are
passed through unchanged.

---

## Data Models

### Notebook cell (read from `.ipynb`)

```python
# markdown cell
{
    "cell_type": "markdown",
    "metadata": {},
    "source": ["line1\n", "line2\n", "last line"]
}

# code cell
{
    "cell_type": "code",
    "execution_count": None,   # or int
    "metadata": {},
    "outputs": [],
    "source": ["# comment\n", "x = 1"]
}
```

The scripts read and write `source` as `list[str]`. All other keys are preserved exactly.

### MoveSpec

```python
@dataclass
class MoveSpec:
    source: Path       # absolute path of existing file
    destination: Path  # absolute path of target (may not exist yet)
```

---

## Processing Pipelines

### run_restructure.py — execution order

```
1. Validate root exists and contains expected files
2. FolderBuilder.build_folder_structure(root)
3. FileMapper: build all four MoveSpec lists
4. FileMover.check_conflicts(all_moves) → abort if any conflict
5. FileMover.execute_moves(notebook_moves)
6. FileMover.execute_moves(pdf_moves)
7. FileMover.execute_moves(live_code_moves)
8. FileMover.execute_moves(special_file_moves)
9. FileMover.verify_root_clean(root) → report error if notebooks remain
10. Print summary: N files moved, M errors
```

### run_formatter.py — per-notebook execution order

```
For each .ipynb under the restructured tree (excluding Live_Code/ subfolders):
  1. NotebookLoader.load_notebook(path)
  2. HeaderFormatter.format_header(notebook, filename)
  3. For each markdown cell:
       a. EmojiStripper.process_markdown_cell(source)
       b. MarkdownFormaliser.formalise(source)
       c. set_cell_source(cell, modified_source)
  4. For each code cell:
       a. if CodeCellCompleter.is_incomplete(cell):
            completed = CodeCellCompleter.complete_cell(cell, context)
            set_cell_source(cell, completed)
  5. NotebookLoader.save_notebook(notebook, path)
```

---

## Error Handling

| Scenario | Behaviour |
|---|---|
| Destination file already exists before any move | Abort all moves, print conflict list, exit code 1 |
| Source file missing from root | Report as error, skip that file, continue with remaining moves |
| Notebook JSON is malformed | Log parse error, skip that notebook, continue |
| Code cell completion fails (LLM or rule) | Leave cell source as-is, log warning with cell index and filename |
| Root still has `.ipynb` files after moves | Log error, exit code 1 |
| PDF has no matching topic folder | Keep in `Doc/` root, log info message |

No rollback is performed on the folder structure after `FolderBuilder` succeeds — partial
completion is intentional to avoid re-creating folders on a re-run.

---

## File Layout After Restructuring

```
Python-and-Doc/
├── 00 Course Overview/
│   ├── python-cheat-sheet.ipynb
│   └── เฉลยแบบฝึกหัด_ทุกบท.ipynb
├── 01 Python Basics/
│   ├── 01-1-introduction.ipynb
│   ├── Doc/
│   │   └── Introduction to Python.pdf
│   └── Live_Code/
│       └── 00_Introduction.ipynb
├── 02 Data Types and Variables/
│   ├── 02-1-data-types-variables.ipynb
│   ├── Doc/
│   │   └── Python_Data_Essentials.pdf
│   └── Live_Code/
│       └── 01_DataType_and_Variable.ipynb
├── 03 Data Structures/
│   ├── 03-1-list.ipynb
│   ├── 03-2-tuple.ipynb
│   ├── 03-3-dictionary-set.ipynb
│   ├── Doc/
│   │   ├── Mastering_Python_Lists.pdf
│   │   └── Python_Tuple_Essentials.pdf
│   └── Live_Code/
│       ├── 02_List.ipynb
│       ├── 03_Tuple.ipynb
│       └── 07_Dictionary_and_Set.ipynb
├── 04 Control Flow/
│   ├── 04-1-if-else.ipynb
│   ├── 04-2-while.ipynb
│   ├── 04-3-for-loop.ipynb
│   ├── Doc/
│   │   └── Python_Control_Flow.pdf
│   └── Live_Code/
│       ├── 04_If_Else.ipynb
│       ├── 05_While.ipynb
│       └── 06_For_Loop.ipynb
├── 05 Functions/
│   ├── 05-1-functions.ipynb
│   ├── Doc/
│   └── Live_Code/
│       └── 08_Function copy.ipynb
├── 06 Advanced Topics/
│   ├── 06-1-list-comprehension.ipynb
│   ├── 06-2-string-advanced.ipynb
│   ├── 06-3-file-io-error-handling.ipynb
│   ├── Doc/
│   └── Live_Code/
│       ├── 09_String_Advanced.ipynb
│       ├── 10_List_Comprehension.ipynb
│       └── 11_File_IO_and_Error_Handling.ipynb
└── 07 Data Science/
    ├── 07-1-numpy-scipy.ipynb
    ├── 07-2-csv-pandas.ipynb
    ├── Doc/
    │   └── Python_Data_Science_Foundations.pdf
    └── Live_Code/
        └── 12_NumPy_and_Scipy.ipynb
```

The original flat `Doc/` and `Live_Code/` folders at root are removed once empty
(after all files have been moved out). `Doc/Return_Guide.md` has no matching topic folder
and is left in place (per Requirement 3.2).

---

## Testing Strategy

### Unit Testing Approach

Each component is tested independently with small fixtures:

- **FolderBuilder**: Assert folder paths exist after `build_folder_structure`; re-running
  on an existing tree produces no error.
- **FileMapper**: Assert that `build_notebook_moves` returns exactly 14 `MoveSpec` items
  with correct source/destination paths; no filesystem required.
- **FileMover.check_conflicts**: Create a temp dir, plant a file at a destination path,
  assert conflict is detected.
- **NotebookLoader round-trip**: Load a minimal fixture notebook, save it, load again —
  result must be identical.
- **EmojiStripper**: Table-driven tests over known heading patterns and prose patterns.
- **is_incomplete**: Test all three incomplete variants (empty, comment-only, `pass`-only)
  and several complete variants.
- **MarkdownFormaliser**: Assert each `INFORMAL_PATTERNS` entry transforms correctly;
  assert lines inside code blocks are unchanged.

### Property-Based Testing Approach

**Property Test Library**: `hypothesis`

See Correctness Properties section for the full list of properties.

### Integration Testing Approach

A single integration test copies the real repository directory into a `tmp_path` fixture,
runs `run_restructure.py` on it, then asserts:

1. All 14 notebooks exist at their expected new paths.
2. Root contains zero `.ipynb` files.
3. All PDFs exist at their expected `Doc/` sub-paths.
4. All Live_Code files exist at their expected sub-paths.

---

## Dependencies

| Package | Purpose |
|---|---|
| `pathlib` (stdlib) | All file-system operations |
| `json` (stdlib) | Read/write `.ipynb` files |
| `shutil` (stdlib) | `shutil.move()` for atomic file moves |
| `re` (stdlib) | Emoji removal and informal-pattern substitution |
| `dataclasses` (stdlib) | `MoveSpec` definition |
| `pytest` | Unit and integration tests |
| `hypothesis` | Property-based tests |

No third-party libraries are required for the restructurer or formatter. The optional LLM
completion path in `CodeCellCompleter` may add `openai` or similar, but that is an
optional dependency gated behind a flag.

---

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid
executions of a system — essentially, a formal statement about what the system should do.*

### Property 1: File conservation during restructuring

*For any* set of source files that are valid inputs to the Restructurer, after all moves
complete the total number of `.ipynb` and `.pdf` files in the tree equals the number that
existed before the operation.

**Validates: Requirements 1.4, 3.3**

### Property 2: Destination uniqueness — no collisions

*For any* `MoveSpec` list produced by `FileMapper`, all destination paths are distinct
(no two files map to the same destination).

**Validates: Requirements 2.2**

### Property 3: Notebook round-trip preservation

*For any* valid `.ipynb` file, loading it with `NotebookLoader.load_notebook` and
immediately saving it with `NotebookLoader.save_notebook` produces a byte-for-byte
equivalent file (modulo JSON key ordering, which is preserved by `json.dump`).

**Validates: Requirements 6.2, 6.3**

### Property 4: Emoji-free headings after stripping

*For any* markdown source string, after `EmojiStripper.process_markdown_cell` is applied,
no line that begins with one or more `#` characters contains a Unicode emoji codepoint.

**Validates: Requirements 5.1**

### Property 5: Code block content is untouched by EmojiStripper

*For any* markdown source string, emoji characters located inside fenced code blocks
(between ` ``` ` delimiters) are identical before and after `EmojiStripper.process_markdown_cell`.

**Validates: Requirements 5.3**

### Property 6: Incomplete cell detection is exhaustive for the defined patterns

*For any* code cell whose source is either empty, contains only comment lines, or contains
only `pass`, `CodeCellCompleter.is_incomplete` returns `True`; for any cell that contains
at least one non-comment, non-pass line of code, it returns `False`.

**Validates: Requirements 6.1**

### Property 7: Informal pattern substitution is idempotent

*For any* markdown source string, applying `MarkdownFormaliser.formalise` twice produces
the same result as applying it once (the formal replacements do not themselves match any
informal pattern).

**Validates: Requirements 7.1**

### Property 8: kebab-case filename format

*For any* destination filename produced by `FileMapper.build_notebook_moves`, the filename
matches the pattern `^[0-9]{2}-[0-9]-[a-z][a-z0-9-]+\.ipynb$`.

**Validates: Requirements 2.1, 2.3**
