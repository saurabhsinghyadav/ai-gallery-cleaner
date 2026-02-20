"""UI components for the AI Gallery Cleaner application."""

import os
import tkinter as tk

from PIL import Image, ImageTk

from app.config.settings import GRID_COLUMNS, THUMBNAIL_SIZE
from app.ui.animations import AnimationEngine
from app.ui.styles import UIStyles


class ThumbnailCache:
    """Cache for thumbnail images."""

    def __init__(self):
        """Initialize the thumbnail cache."""
        self.cache = {}

    def get_thumbnail(
        self, path: str, size: tuple[int, int] = THUMBNAIL_SIZE
    ) -> ImageTk.PhotoImage | None:
        """
        Get or create a thumbnail for an image.

        Args:
            path: Path to the image file
            size: Thumbnail size (width, height)

        Returns:
            PhotoImage object or None if loading fails
        """
        if path in self.cache:
            return self.cache[path]

        try:
            img = Image.open(path)
            img.thumbnail(size)
            tk_img = ImageTk.PhotoImage(img)
            self.cache[path] = tk_img
            return tk_img
        except Exception:
            return None

    def clear(self):
        """Clear the thumbnail cache."""
        self.cache.clear()


class GridViewBuilder:
    """Builds the grid view for displaying grouped images."""

    def __init__(
        self,
        canvas: tk.Canvas,
        grid_inner: tk.Frame,
        thumbnail_cache: ThumbnailCache,
    ):
        """
        Initialize the grid view builder.

        Args:
            canvas: Parent canvas widget
            grid_inner: Inner frame for grid layout
            thumbnail_cache: Thumbnail cache instance
        """
        self.canvas = canvas
        self.grid_inner = grid_inner
        self.thumbnail_cache = thumbnail_cache

    def clear(self):
        """Clear all widgets from the grid."""
        for widget in self.grid_inner.winfo_children():
            widget.destroy()

    def show_empty_message(self):
        """Display empty state message with modern styling."""
        self.clear()
        
        # Container with padding
        container = tk.Frame(self.grid_inner, bg=UIStyles.BG_SECONDARY)
        container.pack(pady=60)
        
        # Icon (using text emoji)
        icon_label = tk.Label(
            container,
            text="     🖼️",
            fg=UIStyles.FG_ACCENT,
            bg=UIStyles.BG_SECONDARY,
            font=(UIStyles.FONT_FAMILY, 48),
        )
        icon_label.pack(padx=(15), pady=(15))
        
        # Main message
        message_label = tk.Label(
            container,
            text="No similar groups found",
            fg=UIStyles.FG_PRIMARY,
            bg=UIStyles.BG_SECONDARY,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_HEADING, "bold"),
        )
        message_label.pack(pady=(0, 8))
        
        # Subtitle
        subtitle_label = tk.Label(
            container,
            text="Start scanning to detect duplicate images",
            fg=UIStyles.FG_SECONDARY,
            bg=UIStyles.BG_SECONDARY,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL),
        )
        subtitle_label.pack()
        
        # Fade in animation
        AnimationEngine.fade_in(container, duration=300)

    def build_grid(
        self,
        groups: list[list[str]],
        best_per_group: dict[int, str],
        checkbox_vars: dict[str, tk.BooleanVar],
        folder: str,
    ):
        """
        Build the grid view for grouped images with modern card design.

        Args:
            groups: List of image groups
            best_per_group: Dictionary mapping group index to best filename
            checkbox_vars: Dictionary mapping filename to checkbox variable
            folder: Base folder containing images
        """
        self.clear()
        row = 0

        for group_idx, group in enumerate(groups):
            # Group card container with modern styling
            group_container = tk.Frame(
                self.grid_inner,
                bg=UIStyles.CARD_BG,
                highlightbackground=UIStyles.FG_ACCENT,
                highlightthickness=1,
            )
            group_container.grid(
                row=row, column=0, columnspan=GRID_COLUMNS,
                sticky="ew", padx=12, pady=10
            )
            
            # Group header with gradient effect simulation
            header_frame = tk.Frame(group_container, bg=UIStyles.CARD_BG)
            header_frame.pack(fill="x", padx=UIStyles.CARD_PADDING, pady=(UIStyles.CARD_PADDING, 5))
            
            # Group icon
            icon_label = tk.Label(
                header_frame,
                text="📸",
                fg=UIStyles.FG_ACCENT,
                bg=UIStyles.CARD_BG,
                font=(UIStyles.FONT_FAMILY, 16),
            )
            icon_label.pack(side="left", padx=(0, 8))
            
            # Group title
            group_label = tk.Label(
                header_frame,
                text=f"Group {group_idx + 1}",
                fg=UIStyles.FG_ACCENT,
                bg=UIStyles.CARD_BG,
                font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_HEADING, "bold"),
            )
            group_label.pack(side="left")
            
            # Group size badge
            size_badge = tk.Label(
                header_frame,
                text=f"{len(group)} images",
                fg=UIStyles.FG_INFO,
                bg=UIStyles.BG_TERTIARY,
                font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_SMALL),
                padx=8,
                pady=2,
            )
            size_badge.pack(side="left", padx=10)
            
            row += 1

            # Images container within group card
            images_frame = tk.Frame(group_container, bg=UIStyles.CARD_BG)
            images_frame.pack(fill="both", expand=True, padx=UIStyles.CARD_PADDING, pady=(0, UIStyles.CARD_PADDING))
            
            # Image thumbnails in grid
            img_row = 0
            col = 0
            best_filename = best_per_group.get(group_idx)

            for idx, filename in enumerate(group):
                path = os.path.join(folder, filename)
                thumbnail = self.thumbnail_cache.get_thumbnail(path)

                if thumbnail is None:
                    continue

                # Create modern card frame for each image
                card = tk.Frame(
                    images_frame,
                    bg=UIStyles.BG_SECONDARY,
                    padx=8,
                    pady=8,
                    highlightthickness=0,
                )
                card.grid(row=img_row, column=col, padx=8, pady=8, sticky="n")
                
                # Add subtle shadow effect (simulated with border)
                is_best = filename == best_filename
                if is_best:
                    card.config(
                        highlightbackground=UIStyles.FG_SUCCESS,
                        highlightthickness=2
                    )
                else:
                    card.config(
                        highlightbackground=UIStyles.BG_TERTIARY,
                        highlightthickness=1
                    )

                # Image container with hover effect
                img_container = tk.Frame(card, bg=UIStyles.BG_SECONDARY)
                img_container.pack()
                
                # Image thumbnail
                img_label = tk.Label(img_container, image=thumbnail, bg=UIStyles.BG_SECONDARY)
                img_label.image = thumbnail  # Keep reference
                img_label.pack()
                
                # Add hover effect to image
                def on_enter(e, c=card, is_b=is_best):
                    if is_b:
                        c.config(highlightbackground=UIStyles.GREEN_HOVER, highlightthickness=3)
                    else:
                        c.config(highlightbackground=UIStyles.FG_ACCENT, highlightthickness=2)
                
                def on_leave(e, c=card, is_b=is_best):
                    if is_b:
                        c.config(highlightbackground=UIStyles.FG_SUCCESS, highlightthickness=2)
                    else:
                        c.config(highlightbackground=UIStyles.BG_TERTIARY, highlightthickness=1)
                
                card.bind("<Enter>", on_enter)
                card.bind("<Leave>", on_leave)
                img_label.bind("<Enter>", on_enter)
                img_label.bind("<Leave>", on_leave)

                # Filename label with truncation
                name_label = tk.Label(
                    card,
                    text=filename if len(filename) <= 20 else filename[:17] + "...",
                    fg=UIStyles.FG_SECONDARY,
                    bg=UIStyles.BG_SECONDARY,
                    font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_TINY),
                    wraplength=130,
                    justify="center",
                )
                name_label.pack(pady=(6, 0))

                # Status badge or checkbox with modern styling
                if not is_best:
                    # Checkbox container
                    check_frame = tk.Frame(card, bg=UIStyles.BG_SECONDARY)
                    check_frame.pack(pady=(4, 0))
                    
                    var = tk.BooleanVar(value=True)
                    checkbox_vars[filename] = var
                    checkbox = tk.Checkbutton(
                        check_frame,
                        text="Delete",
                        variable=var,
                        onvalue=True,
                        offvalue=False,
                        fg=UIStyles.FG_WARNING,
                        bg=UIStyles.BG_SECONDARY,
                        selectcolor=UIStyles.BG_SECONDARY,
                        activebackground=UIStyles.BG_SECONDARY,
                        font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_TINY, "bold"),
                        cursor="hand2",
                    )
                    checkbox.pack()
                else:
                    # Best badge with emoji
                    best_badge = tk.Frame(
                        card,
                        bg=UIStyles.FG_SUCCESS,
                        highlightthickness=0,
                    )
                    best_badge.pack(pady=(4, 0))
                    
                    best_label = tk.Label(
                        best_badge,
                        text="⭐ Best Quality",
                        fg="white",
                        bg=UIStyles.FG_SUCCESS,
                        font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_TINY, "bold"),
                        padx=6,
                        pady=2,
                    )
                    best_label.pack()
                
                # Animate card appearance with delay
                card.after(idx * 50, lambda c=card: AnimationEngine.fade_in(c, duration=200))

                col += 1
                if col >= GRID_COLUMNS:
                    col = 0
                    img_row += 1

            if col != 0:
                img_row += 1
            
            row += 1
            
            # Animate group container
            AnimationEngine.fade_in(group_container, duration=300)

        # Update scroll region
        self.grid_inner.update_idletasks()
        self.canvas.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def render(
        self,
        groups: list[list[str]],
        best_per_group: dict[int, str],
        checkbox_vars: dict[str, tk.BooleanVar],
        folder: str = None,
    ):
        """
        Render the grid view (used for theme switching and updates).

        Args:
            groups: List of image groups
            best_per_group: Dictionary mapping group index to best filename
            checkbox_vars: Dictionary mapping filename to checkbox variable
            folder: Base folder containing images (optional, will be extracted if not provided)
        """
        if not groups or not checkbox_vars:
            self.show_empty_message()
            return
            
        # Extract folder path if not provided
        if folder is None:
            # Try to get folder from checkbox_vars keys
            if checkbox_vars:
                first_image = next(iter(checkbox_vars.keys()))
                folder = os.path.dirname(first_image)
            else:
                self.show_empty_message()
                return
        
        # Rebuild the grid
        self.build_grid(groups, best_per_group, checkbox_vars, folder)
