"""Safe local file creation for PurposeForgeAI."""

from pathlib import Path
from typing import Union


class FileMakingAgent:
    """Create text-based files inside a configured workspace directory.

    Existing files are protected by default. Set overwrite=True explicitly
    when replacing a file is intended.
    """

    def __init__(self, workspace: Union[str, Path]) -> None:
        self.workspace = Path(workspace).expanduser().resolve()
        self.workspace.mkdir(parents=True, exist_ok=True)

    def create_file(
        self,
        filename: Union[str, Path],
        content: str,
        *,
        overwrite: bool = False,
    ) -> Path:
        """Create a UTF-8 text file and return its resolved path.

        Absolute paths, parent traversal, and paths resolving outside the
        workspace are rejected.
        """
        if not isinstance(content, str):
            raise TypeError("content must be a string")

        requested = Path(filename)
        if requested.is_absolute():
            raise ValueError("absolute file paths are not allowed")
        if not requested.name or requested.name in {".", ".."}:
            raise ValueError("a valid filename is required")

        target = (self.workspace / requested).resolve()
        if not target.is_relative_to(self.workspace):
            raise ValueError("file path must stay inside the workspace")
        if target == self.workspace:
            raise ValueError("a filename is required")

        target.parent.mkdir(parents=True, exist_ok=True)

        if overwrite:
            target.write_text(content, encoding="utf-8")
        else:
            # Exclusive creation prevents accidentally replacing an existing file.
            with target.open("x", encoding="utf-8", newline="") as handle:
                handle.write(content)

        return target
