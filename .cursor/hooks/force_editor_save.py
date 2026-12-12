#!/usr/bin/env python3
"""
Force Cursor to flush unsaved editor buffers to disk (Save All).

Hooks only see disk. Unsaved buffer text is invisible until Save.
This module triggers macOS Save All in Cursor before narration edits.
"""
from __future__ import annotations

import subprocess
import time
from typing import Tuple


# VS Code / Cursor Mac default: Save All = Option+Command+S
_SAVE_ALL_APPLESCRIPT = r"""
tell application "Cursor" to activate
delay 0.15
tell application "System Events"
  if not (exists process "Cursor") then error "Cursor process not found"
  tell process "Cursor"
    keystroke "s" using {command down, option down}
  end tell
end tell
delay 0.35
"""


def force_save_all(timeout_sec: float = 8.0) -> Tuple[bool, str]:
    """
    Ask Cursor to Save All via AppleScript keystroke.

    Returns (ok, detail). ok=False if Accessibility is denied or Cursor missing.
    """
    try:
        completed = subprocess.run(
            ["osascript", "-e", _SAVE_ALL_APPLESCRIPT],
            capture_output=True,
            text=True,
            timeout=timeout_sec,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return False, "Save All timed out"
    except OSError as exc:
        return False, f"osascript failed: {exc}"

    if completed.returncode != 0:
        err = (completed.stderr or completed.stdout or "").strip()
        return False, err or f"osascript exit {completed.returncode}"

    # Give the filesystem a beat to flush.
    time.sleep(0.25)
    return True, "Save All (⌥⌘S) sent to Cursor"
