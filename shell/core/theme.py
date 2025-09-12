# shell/core/theme.py

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gdk
import os
from pathlib import Path


class ThemeManager:
    """Manages CSS themes for the shell"""

    def __init__(self, themes_dir="themes"):
        self.themes_dir = Path(themes_dir)
        self.current_theme = None
        self.css_provider = None

    def load_theme(self, theme_name="default"):
        """
        Load a CSS theme from file

        Args:
            theme_name: Name of the theme (without .css extension)
        """
        theme_path = self.themes_dir / f"{theme_name}.css"

        if not theme_path.exists():
            print(f"Warning: Theme file {theme_path} not found")
            return False

        try:
            # Remove old provider if it exists
            if self.css_provider:
                Gtk.StyleContext.remove_provider_for_display(
                    Gdk.Display.get_default(),
                    self.css_provider
                )

            # Create new provider and load CSS
            self.css_provider = Gtk.CssProvider()
            self.css_provider.load_from_path(str(theme_path))

            # Apply to all widgets
            Gtk.StyleContext.add_provider_for_display(
                Gdk.Display.get_default(),
                self.css_provider,
                Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )

            self.current_theme = theme_name
            print(f"Loaded theme: {theme_name}")
            return True

        except Exception as e:
            print(f"Error loading theme {theme_name}: {e}")
            return False

    def load_css_string(self, css_content):
        """
        Load CSS from a string (useful for testing or dynamic themes)

        Args:
            css_content: CSS content as string
        """
        try:
            # Remove old provider if it exists
            if self.css_provider:
                Gtk.StyleContext.remove_provider_for_display(
                    Gdk.Display.get_default(),
                    self.css_provider
                )

            # Create new provider and load CSS
            self.css_provider = Gtk.CssProvider()
            self.css_provider.load_from_string(css_content)

            # Apply to all widgets
            Gtk.StyleContext.add_provider_for_display(
                Gdk.Display.get_default(),
                self.css_provider,
                Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )

            print("Loaded CSS from string")
            return True

        except Exception as e:
            print(f"Error loading CSS string: {e}")
            return False

    def get_available_themes(self):
        """Get list of available theme files"""
        if not self.themes_dir.exists():
            return []

        themes = []
        for css_file in self.themes_dir.glob("*.css"):
            themes.append(css_file.stem)  # Filename without extension

        return sorted(themes)

    def reload_current_theme(self):
        """Reload the currently active theme (useful for development)"""
        if self.current_theme:
            self.load_theme(self.current_theme)

    def create_default_theme(self):
        """Create a default theme file if none exists"""
        default_css = """
/* Default Shell Theme */

/* Panel styling */
window {
    background: rgba(40, 44, 52, 0.95);
    color: #abb2bf;
    border-radius: 8px;
    font-family: "Inter", "Segoe UI", sans-serif;
    font-size: 13px;
}

/* Widget containers */
box {
    padding: 2px 4px;
}

/* Time widget */
.time-widget {
    font-family: "Fira Code", "JetBrains Mono", monospace;
    font-size: 14px;
    font-weight: 500;
    color: #61afef;
    padding: 4px 12px;
    border-radius: 4px;
    background: rgba(97, 175, 239, 0.1);
}

.time-widget:hover {
    background: rgba(97, 175, 239, 0.2);
    transition: background 0.2s ease;
}

/* Battery widget */
.battery-widget {
    padding: 4px 8px;
    border-radius: 4px;
    font-weight: 500;
    color: #98c379;
    background: rgba(152, 195, 121, 0.1);
}

.battery-widget:hover {
    background: rgba(152, 195, 121, 0.2);
}

.battery-low {
    color: #e5c07b;
    background: rgba(229, 192, 123, 0.1);
}

.battery-critical {
    color: #e06c75;
    background: rgba(224, 108, 117, 0.1);
    font-weight: bold;
}

.battery-charging {
    color: #56b6c2;
    background: rgba(86, 182, 194, 0.1);
}

/* Buttons */
button {
    padding: 4px 12px;
    border-radius: 4px;
    background: rgba(171, 178, 191, 0.1);
    color: #abb2bf;
    border: 1px solid rgba(171, 178, 191, 0.2);
    font-weight: 500;
}

button:hover {
    background: rgba(171, 178, 191, 0.2);
    border-color: rgba(171, 178, 191, 0.3);
}

button:active {
    background: rgba(171, 178, 191, 0.3);
}

/* Separators */
.panel-separator {
    background: rgba(255, 255, 255, 0.1);
    margin: 4px 0;
    min-width: 1px;
}

/* Popovers */
/* The main popover container */
popover.background {
    padding: 0; /* Important: let contents handle padding */
}

/* The arrow/pointer */
popover.background > arrow {
    background: rgba(40, 44, 52, 0.98);
    border: 1px solid rgba(171, 178, 191, 0.2);
    min-height: 8px;
    min-width: 8px;
}

/* Content area */
popover.background > contents {
    background: rgba(40, 44, 52, 0.98);
    border: 1px solid rgba(171, 178, 191, 0.2);
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    padding: 8px;
}

/* If you're using a box inside */
popover box {
    padding: 4px;
}


/* Calendar */
calendar.view {
    background: rgba(50, 55, 64, 0.98);
    border: 0px solid rgba(0, 0, 0, 0);
    border-radius: 12px;
    padding: 4px;
}

calendar.view > header {
    border: 0px solid rgba(0, 0, 0, 0);
    color: white;
}

calendar.view > header > button {
    margin: 2px;
    border-radius: 8px;
    border: 0px solid rgba(0, 0, 0, 0);
}

calendar.view > grid > label {
    color: white;
    border-radius: 8px;
    border: 0px solid rgba(0, 0, 0, 0);
}

calendar.view > grid > label.day-name, calendar.view > grid > label.other-month {
    opacity: 50%;
}

calendar.view > grid > label.today {
    background: rgba(53, 132, 228, 0.2);
    color: rgba(53, 132, 228, 1);
    border-bottom: 0px solid rgba(0, 0, 0, 0);
}

calendar.view > grid > label:selected, calendar.view > grid > label.today:selected {
    background: rgba(53, 132, 228, 1);
    color: white;
}
"""

        # Create themes directory if it doesn't exist
        self.themes_dir.mkdir(exist_ok=True)

        default_path = self.themes_dir / "default.css"
        if not default_path.exists():
            default_path.write_text(default_css)
            print(f"Created default theme at {default_path}")


# Global theme manager instance
theme_manager = ThemeManager()

# Convenience functions for backward compatibility
def load_css(css_file_path):
    """Load CSS from a file path"""
    css_provider = Gtk.CssProvider()
    css_provider.load_from_path(css_file_path)

    Gtk.StyleContext.add_provider_for_display(
        Gdk.Display.get_default(),
        css_provider,
        Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
    )

def load_css_string(css_string):
    """Load CSS from a string"""
    return theme_manager.load_css_string(css_string)

def init_theming(theme_name="default"):
    """Initialize theming system - call this from your app startup"""
    theme_manager.create_default_theme()  # Create default theme if needed
    return theme_manager.load_theme(theme_name)
