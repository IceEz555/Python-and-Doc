# Implementation Plan: Python Course Restructure

## Overview

Two Python scripts are implemented using only stdlib (`pathlib`, `json`, `shutil`, `re`,
`dataclasses`). `run_restructure.py` handles all filesystem operations (folder creation,
file moves and renames). `run_formatter.py` parses each notebook's JSON and applies
content rules (header rewrite, emoji removal, markdown formalisation, incomplete-cell
completion). Tests are written with `pytest` and `hypothesis`.

---

## Tasks

- [x] 1. Set up project structure and shared utilities
  - Create `restructure/` package directory with `__init__.py`
  - Define `MoveSpec` dataclass in `restructure/models.py`
  - Define `NotebookLoader` helpers (`load_notebook`, `save_notebook`, `get_cells`,
    `cell_type`, `cell_source`, `set_cell_source`) in `restructure/notebook_io.py`
  - Set up `pytest` in `pyproject.toml` (or `setup.cfg`) with a `tests/` directory
  - _Requirements: 1.4, 6.2_

- [x] 2. Implement FolderBuilder
  - [x] 2.1 Implement `build_folder_structure(root)` in `restructure/folder_builder.py`
    - Use `Path.mkdir(parents=True, exist_ok=True)` for all 7 topic folders plus
      `Doc/` and `Live_Code/` subfolders, plus `00 Course Overview/`
    - Return the list of created / confirmed paths
    - Raise `FileExistsError` only when a *file* (not a folder) conflicts with a target path
    - _Requirements: 1.1, 1.2, 1.3, 9.1_

  - [ ]* 2.2 Write property test for FolderBuilder
    - **Property — idempotency**: calling `build_folder_structure` twice on the same
      `tmp_path` produces no error and leaves the same set of directories
    - Write as a `hypothesis` `@given` test parameterising arbitrary root paths under
      `tmp_path`
    - _Requirements: 1.1, 1.2, 1.3_

  - [ ]* 2.3 Write unit tests for FolderBuilder
    - Assert all 17 expected paths exist after one call
    - Assert re-running on an existing tree raises no exception
    - Assert a pre-existing *file* at a folder target raises `FileExistsError`
    - _Requirements: 1.1, 1.2, 1.3, 9.1_

- [x] 3. Implement FileMapper
  - [x] 3.1 Implement all four mapping functions in `restructure/file_mapper.py`
    - Encode `NOTEBOOK_MAP`, `PDF_MAP`, `LIVE_CODE_MAP`, `SPECIAL_FILE_MAP` as
      module-level dict constants (14, 6, 13, and 2 entries respectively)
    - Implement `build_notebook_moves`, `build_pdf_moves`, `build_live_code_moves`,
      `build_special_file_moves` — each returns `list[MoveSpec]` without touching
      the filesystem
    - _Requirements: 1.5, 2.1, 3.1, 8.2, 9.2, 9.3_

  - [ ]* 3.2 Write property test for FileMapper — destination uniqueness
    - **Property 2: Destination uniqueness — no collisions**
    - Generate all four `MoveSpec` lists and assert all destination paths across the
      combined list are distinct
    - **Validates: Requirements 2.2**

  - [ ]* 3.3 Write property test for FileMapper — kebab-case filenames
    - **Property 8: kebab-case filename format**
    - Assert every destination filename from `build_notebook_moves` matches
      `^[0-9]{2}-[0-9]-[a-z][a-z0-9-]+\.ipynb$`
    - **Validates: Requirements 2.1, 2.3**

  - [ ]* 3.4 Write unit tests for FileMapper
    - Assert `build_notebook_moves` returns exactly 14 `MoveSpec` items
    - Spot-check 3–4 entries for correct source and destination paths
    - Assert `build_pdf_moves` returns 6 items; `build_live_code_moves` 13 items;
      `build_special_file_moves` 2 items
    - _Requirements: 1.5, 2.1, 3.1, 8.2_

- [x] 4. Implement FileMover
  - [x] 4.1 Implement `check_conflicts`, `execute_moves`, and `verify_root_clean`
    in `restructure/file_mover.py`
    - `check_conflicts`: return any `MoveSpec` where destination already exists
    - `execute_moves`: move files one by one with `shutil.move`; return
      `(succeeded, failed)` — no rollback on partial failure; log each failure
    - `verify_root_clean`: return any `.ipynb` files found directly under `root`
    - _Requirements: 1.4, 1.6, 2.2, 9.4_

  - [ ]* 4.2 Write unit tests for FileMover
    - Plant a file at a destination path in `tmp_path`; assert `check_conflicts`
      detects it
    - Run `execute_moves` on a small fixture set; assert files land at the expected
      paths
    - Assert `verify_root_clean` returns an empty list when no notebooks remain at root
    - _Requirements: 1.4, 1.6, 2.2, 9.4_

- [x] 5. Implement `run_restructure.py` entry point
  - Wire FolderBuilder → FileMapper → FileMover in the execution order defined in
    the design (validate root → build folders → conflict-check → move notebooks →
    move PDFs → move Live_Code → move special files → verify root clean)
  - Print summary: `N files moved, M errors`; exit code 1 on any unresolved error
  - Remove the now-empty root-level `Doc/` and `Live_Code/` folders after all moves
    succeed
  - _Requirements: 1.1–1.6, 2.1–2.3, 3.1–3.3, 8.1–8.3, 9.1–9.4_

- [x] 6. Checkpoint — restructure script complete
  - Ensure all tests pass, ask the user if questions arise.

- [x] 7. Implement NotebookLoader and shared notebook utilities
  - [x] 7.1 Complete `restructure/notebook_io.py` with all helper functions
    - Implement `set_cell_source` to split text on `\n` and store as `list[str]`
      with `\n` retained on all lines except the last
    - _Requirements: 6.2, 6.3_

  - [ ]* 7.2 Write property test for NotebookLoader round-trip
    - **Property 3: Notebook round-trip preservation**
    - Use `hypothesis` to generate arbitrary minimal notebook dicts; load → save →
      reload; assert the two dicts are equal
    - **Validates: Requirements 6.2, 6.3**

  - [ ]* 7.3 Write unit tests for NotebookLoader
    - Load a small fixture `.ipynb` file, save it to a temp path, reload and assert
      equality
    - Assert `set_cell_source` correctly reconstructs the `list[str]` format
    - _Requirements: 6.2, 6.3_

- [x] 8. Implement HeaderFormatter
  - [x] 8.1 Implement `CHAPTER_META` dict and `format_header` in
    `restructure/header_formatter.py`
    - Populate `CHAPTER_META` with one entry per notebook (14 entries): chapter
      number, chapter title, learning objectives, and ToC items
    - `format_header` renders the `Standard_Template` from `CHAPTER_META[filename]`
      and replaces `cells[0]` source (must be a markdown cell)
    - _Requirements: 4.1, 4.2, 4.3, 4.4_

  - [ ]* 8.2 Write unit tests for HeaderFormatter
    - For each of the 14 notebooks, assert the rendered header starts with
      `# บทที่ N —`, contains `**วัตถุประสงค์การเรียนรู้ (Learning Objectives)**`,
      and contains `## สารบัญ`
    - Assert no emoji appears in the rendered header
    - _Requirements: 4.1, 4.2, 4.3_

- [x] 9. Implement EmojiStripper
  - [x] 9.1 Implement `EMOJI_PATTERN`, `strip_emoji_from_headings`,
    `strip_decorative_emoji_from_prose`, and `process_markdown_cell` in
    `restructure/emoji_stripper.py`
    - Heading pass: apply regex to lines starting with `#`; strip leading/trailing
      whitespace left by removal
    - Prose pass: skip lines inside fenced code blocks (tracked via toggle); skip
      lines starting with `#` (handled by heading pass); keep emoji adjacent to
      inline code spans
    - _Requirements: 5.1, 5.2, 5.3, 5.4_

  - [ ]* 9.2 Write property test for EmojiStripper — emoji-free headings
    - **Property 4: Emoji-free headings after stripping**
    - Use `hypothesis` to generate strings containing `#`-prefixed lines with random
      emoji injected; assert no emoji remains on heading lines after
      `process_markdown_cell`
    - **Validates: Requirements 5.1**

  - [ ]* 9.3 Write property test for EmojiStripper — code blocks untouched
    - **Property 5: Code block content is untouched by EmojiStripper**
    - Generate markdown strings with emoji inside ` ``` ` fenced blocks; assert the
      fenced content is byte-for-byte identical before and after
      `process_markdown_cell`
    - **Validates: Requirements 5.3**

  - [ ]* 9.4 Write unit tests for EmojiStripper
    - Table-driven tests: known heading inputs → expected outputs (e.g.
      `"## 📋 สารบัญ"` → `"## สารบัญ"`)
    - Assert prose emoji removed outside code blocks; kept inside code blocks
    - _Requirements: 5.1, 5.2, 5.3_

- [x] 10. Implement MarkdownFormaliser
  - [x] 10.1 Implement `INFORMAL_PATTERNS` list and `formalise` function in
    `restructure/markdown_formaliser.py`
    - Encode at least the two specified informal-to-formal substitution patterns
      (basket metaphor → data storage description; ready-made food metaphor →
      reusable code description)
    - Process source line by line; pass lines inside fenced code blocks unchanged
    - _Requirements: 7.1, 7.2, 7.3, 7.4_

  - [ ]* 10.2 Write property test for MarkdownFormaliser — idempotency
    - **Property 7: Informal pattern substitution is idempotent**
    - Use `hypothesis` to generate markdown strings containing the known informal
      patterns; assert `formalise(formalise(s)) == formalise(s)`
    - **Validates: Requirements 7.1**

  - [ ]* 10.3 Write unit tests for MarkdownFormaliser
    - Assert each `INFORMAL_PATTERNS` entry produces the expected formal output
    - Assert lines inside fenced code blocks are not changed
    - Assert already-formal text is returned unchanged
    - _Requirements: 7.1, 7.3, 7.4_

- [x] 11. Implement CodeCellCompleter
  - [x] 11.1 Implement `is_incomplete` in `restructure/code_cell_completer.py`
    - Return `True` for: empty source, comment-only source, `pass`-only source
    - Return `False` for any cell with at least one non-comment, non-pass code line
    - _Requirements: 6.1_

  - [ ]* 11.2 Write property test for CodeCellCompleter — exhaustive detection
    - **Property 6: Incomplete cell detection is exhaustive for the defined patterns**
    - Use `hypothesis` to generate cells whose source is drawn from (empty string,
      lines all starting with `#`, only `pass`); assert `is_incomplete` always
      returns `True`
    - Generate cells with at least one non-comment non-pass line; assert
      `is_incomplete` returns `False`
    - **Validates: Requirements 6.1**

  - [x] 11.3 Implement `complete_cell` in `restructure/code_cell_completer.py`
    - Implement rule-based lookup for the known comment patterns documented in the
      design (for loop, summation, filtering, pandas DataFrame)
    - For cells not matching any rule, fall back to an LLM call using the prompt
      template from the design (gated behind a `--llm` CLI flag in the entry point)
    - Log a warning and leave cell source unchanged if completion fails
    - _Requirements: 6.2, 6.3, 6.4_

  - [ ]* 11.4 Write unit tests for CodeCellCompleter
    - Assert `is_incomplete` returns `True` for all three incomplete variants and
      `False` for several complete variants
    - Assert `complete_cell` rule-based path returns runnable code for each known
      comment pattern
    - Assert an unknown pattern with `--llm` disabled leaves the source unchanged
      and logs a warning
    - _Requirements: 6.1, 6.2, 6.4_

- [x] 12. Implement `run_formatter.py` entry point
  - Walk the restructured tree (glob `**/*.ipynb`), skipping `Live_Code/` subfolders
    and the `.kiro/` and `.git/` directories
  - For each notebook: load → `format_header` → for each markdown cell apply
    `process_markdown_cell` then `formalise` → for each code cell apply
    `complete_cell` if `is_incomplete` → save
  - Log parse errors and skip malformed notebooks; log cell-completion warnings
  - Accept `--root` and optional `--llm` CLI flags
  - _Requirements: 4.1–4.4, 5.1–5.4, 6.1–6.4, 7.1–7.4_

- [x] 13. Integration test — full restructure on a copy of the repository
  - [x] 13.1 Write integration test in `tests/test_integration.py`
    - Copy the real repository directory into a `tmp_path` fixture
    - Run `run_restructure.py` against the copy
    - Assert all 14 notebooks exist at their expected new paths
    - Assert root contains zero `.ipynb` files
    - Assert all 6 PDFs exist at their expected `Doc/` sub-paths
    - Assert all 13 Live_Code files exist at their expected sub-paths
    - Assert `00 Course Overview/` contains `python-cheat-sheet.ipynb` and
      `เฉลยแบบฝึกหัด_ทุกบท.ipynb`
    - _Requirements: 1.1–1.6, 2.1–2.3, 3.1–3.3, 8.1–8.3, 9.1–9.4_

  - [ ]* 13.2 Write property test for file conservation
    - **Property 1: File conservation during restructuring**
    - Count `.ipynb` and `.pdf` files before running `run_restructure`; count again
      after; assert totals are equal
    - **Validates: Requirements 1.4, 3.3**

- [x] 14. Final checkpoint — Ensure all tests pass
  - Run `pytest` and confirm zero failures; ask the user if any questions arise.

---

## Notes

- Tasks marked with `*` are optional and can be skipped for a faster MVP
- Each task references specific requirements for traceability
- Checkpoints ensure incremental validation
- Property tests (`hypothesis`) validate universal correctness properties
- Unit tests validate specific examples and edge cases
- The `--llm` flag in `run_formatter.py` gates the optional LLM completion path;
  without it the rule-based fallback is used and no external dependency is needed

---

## Task Dependency Graph

```json
{
  "waves": [
    { "id": 0, "tasks": ["2.1", "3.1"] },
    { "id": 1, "tasks": ["2.2", "2.3", "3.2", "3.3", "3.4", "4.1", "7.1"] },
    { "id": 2, "tasks": ["4.2", "7.2", "7.3", "8.1", "9.1", "10.1", "11.1"] },
    { "id": 3, "tasks": ["8.2", "9.2", "9.3", "9.4", "10.2", "10.3", "11.2", "11.3"] },
    { "id": 4, "tasks": ["11.4", "13.1"] },
    { "id": 5, "tasks": ["13.2"] }
  ]
}
```
