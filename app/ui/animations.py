"""Animation utilities for modern UI effects."""

import tkinter as tk
from typing import Callable


class AnimationEngine:
    """Handles smooth animations for UI elements."""

    @staticmethod
    def fade_in(widget: tk.Widget, duration: int = 200, callback: Callable | None = None):
        """
        Fade in animation for a widget.
        
        Args:
            widget: Widget to animate
            duration: Duration in milliseconds
            callback: Optional callback after animation completes
        """
        steps = 10
        delay = duration // steps
        
        def animate(step: int = 0):
            if step <= steps:
                # Simulate fade by updating widget state
                widget.update_idletasks()
                if step < steps:
                    widget.after(delay, lambda: animate(step + 1))
                elif callback:
                    callback()
        
        animate()

    @staticmethod
    def slide_in(widget: tk.Widget, direction: str = "left", duration: int = 300):
        """
        Slide in animation for a widget.
        
        Args:
            widget: Widget to animate
            direction: Direction to slide from ("left", "right", "top", "bottom")
            duration: Duration in milliseconds
        """
        steps = 15
        delay = duration // steps
        
        # Get initial position
        try:
            x = widget.winfo_x()
            y = widget.winfo_y()
            
            # Calculate offset based on direction
            offset_x = -100 if direction == "left" else (100 if direction == "right" else 0)
            offset_y = -100 if direction == "top" else (100 if direction == "bottom" else 0)
            
            def animate(step: int = 0):
                if step <= steps:
                    progress = step / steps
                    current_x = x + offset_x * (1 - progress)
                    current_y = y + offset_y * (1 - progress)
                    
                    try:
                        widget.place(x=current_x, y=current_y)
                    except tk.TclError:
                        pass
                    
                    if step < steps:
                        widget.after(delay, lambda: animate(step + 1))
            
            animate()
        except tk.TclError:
            # Widget not yet placed or destroyed
            pass

    @staticmethod
    def pulse(widget: tk.Widget, cycles: int = 1):
        """
        Pulse animation for emphasis.
        
        Args:
            widget: Widget to animate
            cycles: Number of pulse cycles
        """
        original_bg = widget.cget("bg")
        highlight = "#ffffff"
        
        def animate(cycle: int = 0, expanding: bool = True):
            if cycle < cycles:
                if expanding:
                    widget.after(50, lambda: animate(cycle, False))
                else:
                    widget.configure(bg=original_bg)
                    widget.after(100, lambda: animate(cycle + 1, True))
        
        animate()


class ButtonAnimator:
    """Adds hover and click animations to buttons."""

    def __init__(self, button: tk.Button, hover_bg: str, original_bg: str):
        """
        Initialize button animator.
        
        Args:
            button: Button widget to animate
            hover_bg: Background color on hover
            original_bg: Original background color
        """
        self.button = button
        self.hover_bg = hover_bg
        self.original_bg = original_bg
        self.is_hovering = False
        
        # Bind events
        self.button.bind("<Enter>", self._on_enter)
        self.button.bind("<Leave>", self._on_leave)
        self.button.bind("<Button-1>", self._on_click)
        self.button.bind("<ButtonRelease-1>", self._on_release)

    def _on_enter(self, _event):
        """Handle mouse enter event."""
        self.is_hovering = True
        self.button.configure(
            bg=self.hover_bg,
            cursor="hand2",
        )
        # Slight lift effect
        try:
            current_config = self.button.configure()
            pady = int(current_config.get("pady", ["0", "0"])[1])
            self.button.configure(pady=pady + 2)
        except (ValueError, KeyError, AttributeError):
            pass

    def _on_leave(self, _event):
        """Handle mouse leave event."""
        self.is_hovering = False
        self.button.configure(bg=self.original_bg)
        # Reset lift effect
        try:
            current_config = self.button.configure()
            pady = int(current_config.get("pady", ["0", "0"])[1])
            if pady >= 2:
                self.button.configure(pady=pady - 2)
        except (ValueError, KeyError, AttributeError):
            pass

    def _on_click(self, _event):
        """Handle mouse click event."""
        # Press down effect
        try:
            current_config = self.button.configure()
            pady = int(current_config.get("pady", ["0", "0"])[1])
            if pady >= 1:
                self.button.configure(pady=pady - 1)
        except (ValueError, KeyError, AttributeError):
            pass

    def _on_release(self, _event):
        """Handle mouse button release event."""
        # Release effect
        if self.is_hovering:
            try:
                current_config = self.button.configure()
                pady = int(current_config.get("pady", ["0", "0"])[1])
                self.button.configure(pady=pady + 1)
            except (ValueError, KeyError, AttributeError):
                pass


class LoadingSpinner:
    """Modern loading spinner animation."""

    def __init__(self, parent: tk.Widget, size: int = 40, color: str = "#667eea"):
        """
        Initialize loading spinner.
        
        Args:
            parent: Parent widget
            size: Size of the spinner
            color: Color of the spinner
        """
        self.canvas = tk.Canvas(
            parent,
            width=size,
            height=size,
            bg=parent.cget("bg"),
            highlightthickness=0,
        )
        self.size = size
        self.color = color
        self.angle = 0
        self.running = False
        self._animation_id = None

    def pack(self, **kwargs):
        """Pack the spinner canvas."""
        self.canvas.pack(**kwargs)

    def grid(self, **kwargs):
        """Grid the spinner canvas."""
        self.canvas.grid(**kwargs)

    def start(self):
        """Start the spinner animation."""
        self.running = True
        self._animate()

    def stop(self):
        """Stop the spinner animation."""
        self.running = False
        if self._animation_id:
            self.canvas.after_cancel(self._animation_id)
            self._animation_id = None
        self.canvas.delete("all")

    def _animate(self):
        """Animate the spinner."""
        if not self.running:
            return

        self.canvas.delete("all")
        
        # Draw arc
        padding = 5
        self.canvas.create_arc(
            padding, padding,
            self.size - padding, self.size - padding,
            start=self.angle,
            extent=300,
            outline=self.color,
            width=3,
            style=tk.ARC,
        )
        
        self.angle = (self.angle + 10) % 360
        self._animation_id = self.canvas.after(30, self._animate)

    def destroy(self):
        """Destroy the spinner."""
        self.stop()
        self.canvas.destroy()


class ProgressBarAnimator:
    """Smooth progress bar animations."""

    def __init__(self, progressbar: tk.Widget):
        """
        Initialize progress bar animator.
        
        Args:
            progressbar: Progress bar widget
        """
        self.progressbar = progressbar
        self.target_value = 0
        self.current_value = 0
        self._animating = False

    def set_progress(self, value: float, animate: bool = True):
        """
        Set progress bar value with optional animation.
        
        Args:
            value: Target value (0-100)
            animate: Whether to animate the transition
        """
        self.target_value = value
        
        if animate and not self._animating:
            self._animate_to_target()
        else:
            self.progressbar["value"] = value
            self.current_value = value

    def _animate_to_target(self):
        """Animate progress bar to target value."""
        self._animating = True
        
        def step():
            if abs(self.current_value - self.target_value) < 0.5:
                self.current_value = self.target_value
                self.progressbar["value"] = self.current_value
                self._animating = False
                return
            
            # Ease towards target
            diff = self.target_value - self.current_value
            self.current_value += diff * 0.2
            self.progressbar["value"] = self.current_value
            
            self.progressbar.after(20, step)
        
        step()