"""File operations for moving and restoring images."""

from __future__ import annotations

import os
import shutil
from collections.abc import Callable

from app.config.settings import DUPLICATES_FOLDER_NAME, RESTORE_LOG_FILENAME


class FileOperations:
    """Handles file moving and restoration operations."""

    def __init__(self, folder: str):
        """
        Initialize file operations for a specific folder.

        Args:
            folder: Base folder path
        """
        self.folder = folder
        self.duplicates_folder = os.path.join(folder, DUPLICATES_FOLDER_NAME)
        self.restore_log_path = os.path.join(folder, RESTORE_LOG_FILENAME)
        self.log_entries = []
        self.cancel_flag = False

    def set_cancel_flag(self, value: bool):
        """Set the cancellation flag."""
        self.cancel_flag = value

    def move_duplicates(
        self,
        filenames: list[str],
        status_callback: Callable[[str], None] | None = None,
        progress_callback: Callable[[int, int], None] | None = None,
    ) -> int:
        """
        Move duplicate files to the Duplicates folder.

        Args:
            filenames: List of filenames to move
            status_callback: Optional callback for status updates
            progress_callback: Optional callback for progress updates

        Returns:
            Number of files successfully moved
        """
        # Create duplicates folder
        os.makedirs(self.duplicates_folder, exist_ok=True)

        self.log_entries = []
        total = len(filenames)
        moved_count = 0

        for idx, filename in enumerate(filenames):
            if self.cancel_flag:
                if status_callback:
                    status_callback("Cleaning cancelled.")
                return moved_count

            src = os.path.join(self.folder, filename)
            dst = os.path.join(self.duplicates_folder, filename)

            if os.path.exists(src):
                try:
                    shutil.move(src, dst)
                    self.log_entries.append(f"{dst}|{src}")
                    moved_count += 1
                except Exception:
                    pass  # Skip files that can't be moved

            if status_callback:
                status_callback(f"Moving {idx + 1}/{total}: {filename}")

            if progress_callback:
                progress_callback(idx + 1, total)

        # Save restore log
        self._save_log()

        return moved_count

    def restore_files(
        self,
        status_callback: Callable[[str], None] | None = None,
        progress_callback: Callable[[int, int], None] | None = None,
    ) -> int:
        """
        Restore files from the Duplicates folder using the restore log.

        Args:
            status_callback: Optional callback for status updates
            progress_callback: Optional callback for progress updates

        Returns:
            Number of files successfully restored
        """
        if not os.path.exists(self.restore_log_path):
            return 0

        with open(self.restore_log_path, encoding="utf-8") as f:
            lines = f.readlines()

        total = len(lines)
        restored_count = 0

        for idx, line in enumerate(lines):
            if self.cancel_flag:
                if status_callback:
                    status_callback("Restore cancelled.")
                return restored_count

            try:
                src, dst = line.strip().split("|")
                if os.path.exists(src):
                    shutil.move(src, dst)
                    restored_count += 1
            except Exception:
                pass  # Skip malformed log entries

            if status_callback:
                status_callback(f"Restoring {idx + 1}/{total}: {os.path.basename(dst)}")

            if progress_callback:
                progress_callback(idx + 1, total)

        return restored_count

    def has_restore_log(self) -> bool:
        """Check if a restore log exists."""
        return os.path.exists(self.restore_log_path)

    def _save_log(self):
        """Save the restore log to disk."""
        with open(self.restore_log_path, "w", encoding="utf-8") as f:
            for entry in self.log_entries:
                f.write(entry + "\n")
