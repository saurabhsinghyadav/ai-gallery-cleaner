"""Configuration settings for AI Gallery Cleaner."""

import os

# Suppress TensorFlow warnings
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

# Image processing settings
IMAGE_TARGET_SIZE = (224, 224)
THUMBNAIL_SIZE = (140, 140)

# Quality scoring weights
QUALITY_WEIGHTS = {
    "sharpness": 0.6,
    "brightness": 0.2,
    "face_score": 0.2,
}

# Face detection settings
FACE_DETECTION_SCALE_FACTOR = 1.3
FACE_DETECTION_MIN_NEIGHBORS = 5
FACE_SCORE_MULTIPLIER = 50

# Grouping settings
AUTO_THRESHOLD_MEDIAN_OFFSET = 0.05
AUTO_THRESHOLD_MIN = 0.1
AUTO_THRESHOLD_MAX = 0.5
MANUAL_THRESHOLD_MIN = 0.1
MANUAL_THRESHOLD_MAX = 0.6

# UI settings
WINDOW_TITLE = "AI Gallery Cleaner v3 (CNN)"
WINDOW_GEOMETRY = "1200x810"

# Dark theme color scheme - Enhanced contrast and readability
DARK_THEME = {
    "bg_primary": "#121212",
    "bg_secondary": "#1c1c1c",
    "bg_tertiary": "#333333",
    "fg_primary": "#ffffff",
    "fg_secondary": "#e0e0e0",
    "fg_accent": "#00e5ff",
    "fg_success": "#00ff7f",
    "fg_warning": "#ffa500",
    "fg_error": "#ff4757",
    "fg_info": "#d0d0d0",
    "accent_blue": "#3b8fff",
    "accent_green": "#2ea043",
    "accent_gray": "#8b949e",
    "accent_red": "#ff6b6b",
    "accent_cyan": "#56d9d9",
    "progressbar": "#0a84ff",
    "card_bg": "#1e2430",
    "card_hover": "#252b3a",
    "gradient_start": "#7c8fff",
    "gradient_end": "#8b5fcf",
}

# Default to dark theme
COLORS = DARK_THEME.copy()

# Grid layout
GRID_COLUMNS = 5
GRID_ROW_SPACING = 6
GRID_COL_SPACING = 4

# File operations
DUPLICATES_FOLDER_NAME = "Duplicates"
RESTORE_LOG_FILENAME = "restore_log.txt"
