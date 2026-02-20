"""UI styling constants and configuration."""

from app.config.settings import COLORS


class UIStyles:
    """UI styling constants with modern design and theme support."""

    @classmethod
    def refresh_colors(cls):
        """Refresh color values from the current theme."""
        # Modern Color Palette - Dynamic from theme
        cls.BG_PRIMARY = COLORS["bg_primary"]
        cls.BG_SECONDARY = COLORS["bg_secondary"]
        cls.BG_TERTIARY = COLORS["bg_tertiary"]
        cls.FG_PRIMARY = COLORS["fg_primary"]
        cls.FG_SECONDARY = COLORS["fg_secondary"]
        cls.FG_ACCENT = COLORS["fg_accent"]
        cls.FG_SUCCESS = COLORS["fg_success"]
        cls.FG_WARNING = COLORS["fg_warning"]
        cls.FG_ERROR = COLORS["fg_error"]
        cls.FG_INFO = COLORS["fg_info"]
        cls.ACCENT_BLUE = COLORS["accent_blue"]
        cls.ACCENT_GREEN = COLORS["accent_green"]
        cls.ACCENT_GRAY = COLORS["accent_gray"]
        cls.ACCENT_RED = COLORS["accent_red"]
        cls.ACCENT_CYAN = COLORS["accent_cyan"]
        cls.PROGRESSBAR = COLORS["progressbar"]
        
        # Modern UI Colors - Dynamic from theme
        cls.CARD_BG = COLORS["card_bg"]
        cls.CARD_HOVER = COLORS["card_hover"]
        cls.GRADIENT_START = COLORS["gradient_start"]
        cls.GRADIENT_END = COLORS["gradient_end"]
        
        # Shadow color adapts to theme
        cls.SHADOW_COLOR = "#000000" if COLORS["bg_primary"] == "#121212" else "#00000020"
        cls.GLASS_BG = COLORS["bg_secondary"]

        cls.BLUE_HOVER = "#5a8bff"
        cls.GREEN_HOVER = "#4de69a"
        cls.YELLOW_HOVER = "#ffe34d"
        cls.RED_HOVER = "#ff6767"
        cls.GRAY_HOVER = "#8a94a1"

    # Initialize colors on class load
    BG_PRIMARY = COLORS["bg_primary"]
    BG_SECONDARY = COLORS["bg_secondary"]
    BG_TERTIARY = COLORS["bg_tertiary"]
    FG_PRIMARY = COLORS["fg_primary"]
    FG_SECONDARY = COLORS["fg_secondary"]
    FG_ACCENT = COLORS["fg_accent"]
    FG_SUCCESS = COLORS["fg_success"]
    FG_WARNING = COLORS["fg_warning"]
    FG_ERROR = COLORS["fg_error"]
    FG_INFO = COLORS["fg_info"]
    ACCENT_BLUE = COLORS["accent_blue"]
    ACCENT_GREEN = COLORS["accent_green"]
    ACCENT_GRAY = COLORS["accent_gray"]
    ACCENT_RED = COLORS["accent_red"]
    ACCENT_CYAN = COLORS["accent_cyan"]
    PROGRESSBAR = COLORS["progressbar"]
    
    # Modern UI Colors
    CARD_BG = COLORS["card_bg"]
    CARD_HOVER = COLORS["card_hover"]
    SHADOW_COLOR = "#000000"
    GLASS_BG = COLORS["bg_secondary"]
    GRADIENT_START = COLORS["gradient_start"]
    GRADIENT_END = COLORS["gradient_end"]
    
    # Button Hover Colors - Dark theme defaults
    BLUE_HOVER = "#5a8bff"
    GREEN_HOVER = "#4de69a"
    YELLOW_HOVER = "#ffe34d"
    RED_HOVER = "#ff6767"
    GRAY_HOVER = "#8a94a1"

    # Fonts - Modern Typography
    FONT_FAMILY = "Segoe UI"
    FONT_FAMILY_TITLE = "Segoe UI Light"
    FONT_SIZE_TITLE = 32
    FONT_SIZE_SUBTITLE = 16
    FONT_SIZE_HEADING = 13
    FONT_SIZE_NORMAL = 11
    FONT_SIZE_SMALL = 10
    FONT_SIZE_TINY = 9

    # Button styles - Modern flat design
    BUTTON_RELIEF = "flat"
    BUTTON_PADDING_X = 20
    BUTTON_PADDING_Y = 8
    BUTTON_BORDER_RADIUS = 8

    # Frame padding
    FRAME_PADDING = 12
    
    # Animation settings
    ANIMATION_DURATION = 200  # milliseconds
    FADE_STEPS = 10
    HOVER_SCALE = 1.05
    
    # Card styles
    CARD_PADDING = 10
    CARD_BORDER_RADIUS = 12
    SHADOW_OFFSET = 4
