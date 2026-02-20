"""Main UI application for AI Gallery Cleaner."""

import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from app.config.settings import WINDOW_GEOMETRY, WINDOW_TITLE
from app.core.file_ops import FileOperations
from app.core.grouping import ImageGrouper
from app.ui.animations import ButtonAnimator, LoadingSpinner, ProgressBarAnimator
from app.ui.components import GridViewBuilder, ThumbnailCache
from app.ui.styles import UIStyles


class GalleryCleanerApp:
    """Main application class for AI Gallery Cleaner."""

    def __init__(self, root: tk.Tk):
        """
        Initialize the application.

        Args:
            root: Root Tkinter window
        """
        self.root = root
        self.root.title(WINDOW_TITLE)

        # Get screen size
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set window to ~85% of screen (restored, not maximized)
        width = int(screen_width * 0.60)
        height = int(screen_height * 0.40)

        self.root.geometry(f"{width}x{height}")
        self.root.minsize(1200, 830)

        self.root.configure(bg=UIStyles.BG_PRIMARY)

        # Application state
        self.selected_folder = ""
        self.groups = []
        self.checkbox_vars = {}
        self.best_per_group = {}
        self.thumbnail_cache = ThumbnailCache()
        self.ui_lock = threading.Lock()

        # Core components
        self.grouper = ImageGrouper()
        self.file_ops = None

        # Animation components
        self.button_animators = []
        self.loading_spinner = None
        self.progress_animator = None

        # UI components
        self._setup_styles()
        self._build_ui()

        # Show initial empty message
        self.grid_builder.show_empty_message()

    def _setup_styles(self):
        """Configure ttk styles with modern appearance."""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Button styles
        style.configure("TButton", font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL))
        
        # Scale/Slider styles
        style.configure("Horizontal.TScale", background=UIStyles.BG_PRIMARY)
        
        # Modern progress bar with gradient effect
        style.configure(
            "Modern.Horizontal.TProgressbar",
            troughcolor=UIStyles.BG_TERTIARY,
            background=UIStyles.GRADIENT_START,
            bordercolor=UIStyles.BG_TERTIARY,
            lightcolor=UIStyles.GRADIENT_END,
            darkcolor=UIStyles.GRADIENT_START,
            thickness=8,
        )

    def _build_ui(self):
        """Build the user interface with modern design."""
        # Header container with gradient effect (simulated)
        header_container = tk.Frame(self.root, bg=UIStyles.BG_PRIMARY)
        header_container.pack(fill="x", pady=(15, 0))

        top_row = tk.Frame(header_container, bg=UIStyles.BG_PRIMARY)
        top_row.pack(fill="x", padx=15, pady=5)

        # Centered icon (same row, but centered)
        self.header_icon = tk.Label(
            top_row,
            text="✨",
            fg=UIStyles.GRADIENT_START,
            bg=UIStyles.BG_PRIMARY,
            font=(UIStyles.FONT_FAMILY, 32),
        )
        self.header_icon.pack(side="top", anchor="center")

        # Title with modern font
        self.title_label = tk.Label(
            header_container,
            text="AI Gallery Cleaner",
            fg=UIStyles.FG_ACCENT,
            bg=UIStyles.BG_PRIMARY,
            font=(UIStyles.FONT_FAMILY_TITLE, UIStyles.FONT_SIZE_TITLE, "bold"),
        )
        self.title_label.pack(pady=(5, 3))

        # Subtitle with improved styling
        self.subtitle = tk.Label(
            header_container,
            text="Sort · Clean · Keep the Best",
            fg=UIStyles.FG_INFO,
            bg=UIStyles.BG_PRIMARY,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_SUBTITLE),
        )
        self.subtitle.pack(pady=(0, 12))

        # Folder selection
        self._build_folder_section()

        # Threshold controls
        self._build_threshold_section()

        # Scan button
        self._build_scan_section()

        # Preview grid
        self._build_grid_section()

        # Control buttons
        self._build_controls_section()

        # Progress and status
        self._build_status_section()

    def _build_folder_section(self):
        """Build folder selection section with modern styling."""
        top_frame = tk.Frame(self.root, bg=UIStyles.BG_PRIMARY)
        top_frame.pack(fill="x", pady=(8, 5), padx=15)

        # Modern button with animation
        select_btn = tk.Button(
            top_frame,
            text="📁  Select Folder",
            command=self._choose_folder,
            bg=UIStyles.ACCENT_BLUE,
            fg="white",
            relief=UIStyles.BUTTON_RELIEF,
            padx=UIStyles.BUTTON_PADDING_X,
            pady=UIStyles.BUTTON_PADDING_Y,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL, "bold"),
            cursor="hand2",
            borderwidth=0,
        )
        select_btn.pack(side="left", padx=(0, 12))
        
        # Add hover animation
        animator = ButtonAnimator(select_btn, UIStyles.BLUE_HOVER, UIStyles.ACCENT_BLUE)
        self.button_animators.append(animator)

        # Folder path container with card styling
        folder_container = tk.Frame(
            top_frame,
            bg=UIStyles.CARD_BG,
            highlightbackground=UIStyles.BG_TERTIARY,
            highlightthickness=1,
        )
        folder_container.pack(side="left", fill="x", expand=True, padx=(0, 0))
        
        self.folder_label = tk.Label(
            folder_container,
            text="No folder selected",
            fg=UIStyles.FG_SECONDARY,
            bg=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL),
            anchor="w",
            padx=12,
            pady=6,
        )
        self.folder_label.pack(fill="x")

    def _build_threshold_section(self):
        """Build threshold controls section with modern card design."""
        # Card container for threshold controls
        threshold_card = tk.Frame(
            self.root,
            bg=UIStyles.CARD_BG,
            highlightbackground=UIStyles.BG_TERTIARY,
            highlightthickness=1,
        )
        threshold_card.pack(fill="x", pady=(8, 5), padx=15)
        
        threshold_frame = tk.Frame(threshold_card, bg=UIStyles.CARD_BG)
        threshold_frame.pack(fill="x", padx=12, pady=10)

        # Label with icon
        label_frame = tk.Frame(threshold_frame, bg=UIStyles.CARD_BG)
        label_frame.pack(side="left", padx=(0, 15))
        
        tk.Label(
            label_frame,
            text="🎯",
            fg=UIStyles.FG_ACCENT,
            bg=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, 14),
        ).pack(side="left", padx=(0, 5))
        
        tk.Label(
            label_frame,
            text="Similarity:",
            fg=UIStyles.FG_PRIMARY,
            bg=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL, "bold"),
        ).pack(side="left")

        # Radio buttons with modern styling
        self.threshold_var = tk.StringVar(value="Auto")

        radio_frame = tk.Frame(threshold_frame, bg=UIStyles.CARD_BG)
        radio_frame.pack(side="left", padx=(0, 10))

        auto_radio = tk.Radiobutton(
            radio_frame,
            text="🤖 Auto",
            variable=self.threshold_var,
            value="Auto",
            bg=UIStyles.CARD_BG,
            fg=UIStyles.FG_PRIMARY,
            activebackground=UIStyles.CARD_BG,
            selectcolor=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL),
            cursor="hand2",
            command=self._toggle_manual_slider,
        )
        auto_radio.pack(side="left", padx=5)

        manual_radio = tk.Radiobutton(
            radio_frame,
            text="⚙️ Manual",
            variable=self.threshold_var,
            value="Manual",
            bg=UIStyles.CARD_BG,
            fg=UIStyles.FG_PRIMARY,
            activebackground=UIStyles.CARD_BG,
            selectcolor=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL),
            cursor="hand2",
            command=self._toggle_manual_slider,
        )
        manual_radio.pack(side="left", padx=5)

        # Slider container with modern design
        self.slider_container = tk.Frame(threshold_frame, bg=UIStyles.CARD_BG)

        # Value display - larger and more prominent
        self.threshold_value_label = tk.Label(
            self.slider_container,
            text="50",
            fg=UIStyles.FG_ACCENT,
            bg=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, 16, "bold"),
        )
        self.threshold_value_label.pack(side="left", padx=(10, 15))

        # Slider with labels
        slider_frame = tk.Frame(self.slider_container, bg=UIStyles.CARD_BG)
        slider_frame.pack(side="left")
        
        labels_frame = tk.Frame(slider_frame, bg=UIStyles.CARD_BG)
        labels_frame.pack(fill="x")
        
        tk.Label(
            labels_frame,
            text="Strict 🔒",
            fg=UIStyles.ACCENT_RED,
            bg=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_SMALL, "bold"),
        ).pack(side="left")
        
        tk.Label(
            labels_frame,
            text="Loose 🔓",
            fg=UIStyles.ACCENT_CYAN,
            bg=UIStyles.CARD_BG,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_SMALL, "bold"),
        ).pack(side="right")

        # Modern slider
        self.threshold_slider = ttk.Scale(
            slider_frame, from_=0, to=100, orient="horizontal", length=280
        )
        self.threshold_slider.set(50)
        self.threshold_slider.configure(command=self._update_threshold_value)
        self.threshold_slider.pack(fill="x", pady=(5, 0))

        self._toggle_manual_slider()

    def _build_scan_section(self):
        """Build scan button section with modern styling."""
        scan_frame = tk.Frame(self.root, bg=UIStyles.BG_PRIMARY)
        scan_frame.pack(fill="x", pady=(8, 5), padx=15)

        # Large prominent scan button with icon
        scan_btn = tk.Button(
            scan_frame,
            text="🔍  Start Scanning",
            command=self._start_scanning,
            bg=UIStyles.ACCENT_GREEN,
            fg="white",
            relief=UIStyles.BUTTON_RELIEF,
            padx=UIStyles.BUTTON_PADDING_X + 8,
            pady=UIStyles.BUTTON_PADDING_Y + 2,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL, "bold"),
            cursor="hand2",
            borderwidth=0,
        )
        scan_btn.pack(side="left", padx=(0, 0))
        
        # Add hover animation
        animator = ButtonAnimator(scan_btn, UIStyles.GREEN_HOVER, UIStyles.ACCENT_GREEN)
        self.button_animators.append(animator)

    def _build_grid_section(self):
        """Build scrollable grid preview section."""
        grid_outer = tk.Frame(self.root, bg=UIStyles.BG_PRIMARY)
        grid_outer.pack(fill="both", expand=True, padx=10, pady=(5, 5))

        # Canvas and scrollbar
        self.canvas = tk.Canvas(grid_outer, bg=UIStyles.BG_SECONDARY, highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(grid_outer, orient="vertical", command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        # Inner frame for grid
        self.grid_inner = tk.Frame(self.canvas, bg=UIStyles.BG_SECONDARY)
        self.canvas.create_window((0, 0), window=self.grid_inner, anchor="nw")

        # Scroll events
        self.grid_inner.bind("<Configure>", self._on_configure)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Grid builder
        self.grid_builder = GridViewBuilder(self.canvas, self.grid_inner, self.thumbnail_cache)

    def _build_controls_section(self):
        """Build control buttons section with modern styling."""
        controls_frame = tk.Frame(self.root, bg=UIStyles.BG_PRIMARY)
        controls_frame.pack(fill="x", pady=(8, 8), padx=15)

        # Modern button with gradient-like effect
        clean_btn = tk.Button(
            controls_frame,
            text="🗑️  Start Cleaning",
            command=self._start_clean,
            bg=UIStyles.FG_WARNING,
            fg="#1a1a1a",
            relief=UIStyles.BUTTON_RELIEF,
            padx=UIStyles.BUTTON_PADDING_X,
            pady=UIStyles.BUTTON_PADDING_Y,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL, "bold"),
            cursor="hand2",
            borderwidth=0,
        )
        clean_btn.pack(side="left", padx=(0, 10))
        
        # Add hover animation
        animator = ButtonAnimator(clean_btn, UIStyles.YELLOW_HOVER, UIStyles.FG_WARNING)
        self.button_animators.append(animator)

        undo_btn = tk.Button(
            controls_frame,
            text="↩️  Undo",
            command=self._undo_restore,
            bg=UIStyles.ACCENT_GRAY,
            fg="white",
            relief=UIStyles.BUTTON_RELIEF,
            padx=UIStyles.BUTTON_PADDING_X,
            pady=UIStyles.BUTTON_PADDING_Y,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL, "bold"),
            cursor="hand2",
            borderwidth=0,
        )
        undo_btn.pack(side="left", padx=(0, 10))
        
        # Add hover animation
        animator = ButtonAnimator(undo_btn, UIStyles.GRAY_HOVER, UIStyles.ACCENT_GRAY)
        self.button_animators.append(animator)

        cancel_btn = tk.Button(
            controls_frame,
            text="❌  Cancel",
            command=self._cancel_current_process,
            bg=UIStyles.FG_ERROR,
            fg="white",
            relief=UIStyles.BUTTON_RELIEF,
            padx=UIStyles.BUTTON_PADDING_X,
            pady=UIStyles.BUTTON_PADDING_Y,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL, "bold"),
            cursor="hand2",
            borderwidth=0,
        )
        cancel_btn.pack(side="left", padx=(0, 0))
        
        # Add hover animation
        animator = ButtonAnimator(cancel_btn, UIStyles.RED_HOVER, UIStyles.FG_ERROR)
        self.button_animators.append(animator)

    def _build_status_section(self):
        """Build progress bar and status label section with modern styling."""
        bottom_frame = tk.Frame(self.root, bg=UIStyles.BG_PRIMARY)
        bottom_frame.pack(fill="x", pady=(8, 15), padx=15)

        # Modern progress bar with rounded appearance
        progress_container = tk.Frame(
            bottom_frame,
            bg=UIStyles.BG_TERTIARY,
            highlightthickness=0,
        )
        progress_container.pack(side="top", fill="x", pady=(0, 8))
        
        self.progress = ttk.Progressbar(
            progress_container,
            mode="determinate",
            style="Modern.Horizontal.TProgressbar"
        )
        self.progress.pack(fill="x", padx=2, pady=2)
        
        # Initialize progress animator
        self.progress_animator = ProgressBarAnimator(self.progress)

        # Status container with icon
        status_container = tk.Frame(bottom_frame, bg=UIStyles.BG_PRIMARY)
        status_container.pack(side="top", fill="x")
        
        # Status icon
        self.status_icon = tk.Label(
            status_container,
            text="💤",
            fg=UIStyles.FG_ACCENT,
            bg=UIStyles.BG_PRIMARY,
            font=(UIStyles.FONT_FAMILY, 14),
        )
        self.status_icon.pack(side="left", padx=(0, 8))
        
        # Status label with improved styling
        self.status_label = tk.Label(
            status_container,
            text="Ready to scan",
            fg=UIStyles.FG_ACCENT,
            bg=UIStyles.BG_PRIMARY,
            font=(UIStyles.FONT_FAMILY, UIStyles.FONT_SIZE_NORMAL),
        )
        self.status_label.pack(side="left", padx=(0, 10))
        
        # Loading spinner placeholder (will be shown during operations)
        self.spinner_container = tk.Frame(status_container, bg=UIStyles.BG_PRIMARY)
        self.spinner_container.pack(side="left")

    # Event handlers

    def _choose_folder(self):
        """Handle folder selection with visual feedback."""
        path = filedialog.askdirectory()
        if path:
            self.selected_folder = path
            # Update label with truncation if too long
            display_path = path if len(path) <= 60 else "..." + path[-57:]
            self.folder_label.config(
                text=display_path,
                fg=UIStyles.FG_PRIMARY
            )
            self.status_icon.config(text="📂")
            self.status_label.config(text="Folder selected - Ready to scan")
            self.file_ops = FileOperations(path)

    def _toggle_manual_slider(self):
        """Toggle manual slider visibility with smooth transition."""
        if self.threshold_var.get() == "Manual":
            self.slider_container.pack(side="left", padx=10)
            self.threshold_slider.state(["!disabled"])
            self.threshold_value_label.config(fg=UIStyles.FG_ACCENT)
            self._update_threshold_value()
        else:
            self.slider_container.pack_forget()
            self.threshold_slider.state(["disabled"])
            self.threshold_value_label.config(fg=UIStyles.FG_SECONDARY)

    def _update_threshold_value(self, *_args):
        """Update threshold value label."""
        value = int(self.threshold_slider.get())
        self.threshold_value_label.config(text=str(value))

    def _on_configure(self, _event):
        """Handle grid frame configuration changes."""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling."""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _start_scanning(self):
        """Start the scanning process with modern feedback."""
        if not self.selected_folder:
            messagebox.showwarning("Select Folder", "Please select image folder first.")
            return

        self.grouper.set_cancel_flag(False)
        self.grid_builder.clear()
        
        # Update status with animation
        self.status_icon.config(text="🔍")
        self.status_label.config(text="Preparing to scan...")
        
        # Show loading spinner
        if self.loading_spinner:
            self.loading_spinner.destroy()
        self.loading_spinner = LoadingSpinner(self.spinner_container, size=24, color=UIStyles.GRADIENT_START)
        self.loading_spinner.pack(side="left")
        self.loading_spinner.start()
        
        threading.Thread(target=self._scan_thread, daemon=True).start()

    def _scan_thread(self):
        """Background thread for scanning images with modern feedback."""
        self.best_per_group.clear()
        self.checkbox_vars.clear()

        threshold_mode = self.threshold_var.get()
        manual_value = self.threshold_slider.get()

        def status_callback(msg):
            self.status_label.config(text=msg)

        def progress_callback(current, total):
            try:
                self.progress["maximum"] = total
                if self.progress_animator:
                    self.progress_animator.set_progress((current / total) * 100, animate=True)
                else:
                    self.progress["value"] = current
            except tk.TclError:
                pass

        # Find groups
        with self.ui_lock:
            self.groups = self.grouper.find_groups(
                self.selected_folder,
                threshold_mode,
                manual_value,
                status_callback=status_callback,
                progress_callback=progress_callback,
            )

        if self.grouper.cancel_flag:
            self._reset_to_default("Scan cancelled.")
            return

        if not self.groups:
            self.status_icon.config(text="✅")
            self.status_label.config(text="No similar groups found.")
            if self.loading_spinner:
                self.loading_spinner.stop()
            self.progress["value"] = 0
            self.grid_builder.show_empty_message()
            return

        # Show loading message
        self.status_icon.config(text="⚡")
        self.status_label.config(
            text=f"Found {len(self.groups)} similar groups. Loading preview..."
        )
        self.progress.config(mode="indeterminate")
        self.progress.start(20)

        # Pick best from each group
        for group_idx, group in enumerate(self.groups):
            best = self.grouper.pick_best_from_group(group, self.selected_folder)
            self.best_per_group[group_idx] = best

        # Build grid view
        self.grid_builder.build_grid(
            self.groups, self.best_per_group, self.checkbox_vars, self.selected_folder
        )

        # Stop loading spinner
        if self.loading_spinner:
            self.loading_spinner.stop()
        self.progress.stop()
        self.progress.config(mode="determinate")
        self.progress["value"] = 0
        self.status_icon.config(text="✨")
        self.status_label.config(text="Preview loaded. Review and adjust selections.")

    def _start_clean(self):
        """Start the cleaning process."""
        if not self.groups:
            messagebox.showwarning("Scan First", "Scan images first.")
            return

        if not self.selected_folder:
            messagebox.showwarning("Select Folder", "Please select image folder first.")
            return

        confirm = messagebox.askyesno(
            "Confirm Cleaning",
            "This will move the checked duplicate photos to the 'Duplicates' folder.\n"
            "Unchecked duplicates and best photos will be kept.\n\nContinue?",
        )

        if not confirm:
            return

        self.file_ops.set_cancel_flag(False)
        threading.Thread(target=self._clean_thread, daemon=True).start()

    def _clean_thread(self):
        """Background thread for cleaning duplicates with modern feedback."""
        # Collect files to move
        to_move = []
        for group in self.groups:
            for filename in group:
                if filename in self.checkbox_vars and self.checkbox_vars[filename].get():
                    to_move.append(filename)

        def status_callback(msg):
            self.status_label.config(text=msg)

        def progress_callback(current, total):
            try:
                self.progress["maximum"] = total
                if self.progress_animator:
                    self.progress_animator.set_progress((current / total) * 100, animate=True)
                else:
                    self.progress["value"] = current
            except tk.TclError:
                pass

        # Move files
        self.status_icon.config(text="🗑️")
        moved = self.file_ops.move_duplicates(
            to_move, status_callback=status_callback, progress_callback=progress_callback
        )

        messagebox.showinfo("Done", f"✅ Moved {moved} files to Duplicates folder")
        self.status_icon.config(text="✅")
        self.status_label.config(text="Cleaning complete.")
        self.progress["value"] = 0

    def _undo_restore(self):
        """Undo and restore moved files."""
        if not self.selected_folder:
            messagebox.showwarning("Select Folder", "Please select image folder first.")
            return

        if not self.file_ops or not self.file_ops.has_restore_log():
            messagebox.showinfo("No Log", "No restore log found.")
            return

        self.file_ops.set_cancel_flag(False)
        threading.Thread(target=self._undo_thread, daemon=True).start()

    def _undo_thread(self):
        """Background thread for restoring files with modern feedback."""

        def status_callback(msg):
            self.status_label.config(text=msg)

        def progress_callback(current, total):
            try:
                self.progress["maximum"] = total
                if self.progress_animator:
                    self.progress_animator.set_progress((current / total) * 100, animate=True)
                else:
                    self.progress["value"] = current
            except tk.TclError:
                pass

        self.status_icon.config(text="↩️")
        restored = self.file_ops.restore_files(
            status_callback=status_callback, progress_callback=progress_callback
        )

        messagebox.showinfo("Restored", f"✅ Restored {restored} files successfully")
        self.status_icon.config(text="✅")
        self.status_label.config(text="Restore completed.")
        self.progress["value"] = 0

    def _cancel_current_process(self):
        """Cancel the current operation."""
        if self.grouper.cancel_flag:
            return

        confirm = messagebox.askyesno(
            "Cancel", "Cancel current operation and reset to default view?"
        )

        if confirm:
            self.grouper.set_cancel_flag(True)
            if self.file_ops:
                self.file_ops.set_cancel_flag(True)
            self.root.after(500, lambda: self._reset_to_default("Cancelled."))

    def _reset_to_default(self, message: str = "Ready to scan"):
        """Reset UI to default state with modern feedback."""
        self.groups = []
        self.checkbox_vars = {}
        self.best_per_group = {}
        self.grid_builder.clear()
        self.grid_builder.show_empty_message()
        self.progress["value"] = 0
        self.progress["maximum"] = 1
        self.status_icon.config(text="💤")
        self.status_label.config(text=message)
        if self.loading_spinner:
            self.loading_spinner.stop()

    def run(self):
        """Start the application main loop."""
        self.root.mainloop()


def create_app() -> GalleryCleanerApp:
    """Create and return a new application instance."""
    root = tk.Tk()
    return GalleryCleanerApp(root)
