"""FolderBuilder — creates the topic-based folder structure for the Python course."""

from pathlib import Path

# All folder paths to create, relative to root.
# Each entry is a tuple of path segments that will be joined with root.
_FOLDER_STRUCTURE: list[tuple[str, ...]] = [
    ("00 Course Overview",),
    ("01 Python Basics", "Doc"),
    ("01 Python Basics", "Live_Code"),
    ("02 Data Types and Variables", "Doc"),
    ("02 Data Types and Variables", "Live_Code"),
    ("03 Data Structures", "Doc"),
    ("03 Data Structures", "Live_Code"),
    ("04 Control Flow", "Doc"),
    ("04 Control Flow", "Live_Code"),
    ("05 Functions", "Doc"),
    ("05 Functions", "Live_Code"),
    ("06 Advanced Topics", "Doc"),
    ("06 Advanced Topics", "Live_Code"),
    ("07 Data Science", "Doc"),
    ("07 Data Science", "Live_Code"),
]


def build_folder_structure(root: Path) -> list[Path]:
    """Create all required topic folders and sub-folders under *root*.

    Uses ``Path.mkdir(parents=True, exist_ok=True)`` throughout, so calling
    this function on an already-existing tree is a no-op and does not raise.

    Returns:
        A list of every path that was created or confirmed to exist.

    Raises:
        FileExistsError: If a *file* (not a folder) already exists at a target
            path.  Folder collisions are silently accepted.
    """
    created: list[Path] = []

    for segments in _FOLDER_STRUCTURE:
        target = root.joinpath(*segments)

        # Guard: if the path exists but is a file, raise immediately.
        if target.exists() and not target.is_dir():
            raise FileExistsError(
                f"Cannot create directory '{target}': a file already exists at that path."
            )

        target.mkdir(parents=True, exist_ok=True)
        created.append(target)

    return created
