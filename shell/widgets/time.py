from shell.core.widget import BaseWidget
from datetime import datetime

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Gtk4LayerShell', '1.0')

from gi.repository import Gtk, GLib
from gi.repository import Gtk4LayerShell as LayerShell

class TimeWidget(BaseWidget):
    """
    Clock Widget to tell the time
    """

    def __init__(self, panel, text="Example", update_interval=1000, **kwargs):
        """
        Initialize the example widget

        Args:
            panel: Panel instance
            text: Initial text to display
            update_interval: How often to update (ms), 0 for no updates
            **kwargs: Additional config options
        """
        self.text = text
        self.update_interval = update_interval
        self.counter = 0

        super().__init__(panel, **kwargs)

    def _create_widget(self):
        """Create a label widget"""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.widget = Gtk.Label(label=current_time)

        # Add CSS class for styling
        self.widget.add_css_class('time-widget')

        # Set up click handler if needed
        click_controller = Gtk.GestureClick()
        click_controller.connect('pressed', self._on_click)
        self.widget.add_controller(click_controller)

    def _setup_updates(self):
        """Set up periodic updates"""
        if self.update_interval > 0:
            self._timeout_id = GLib.timeout_add(self.update_interval, self._update_callback)

    def _update_callback(self):
        """Internal update callback - calls update() and returns True to continue"""
        self.update()
        return True

    def update(self):
        """Update the widget content"""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.widget.set_text(current_time)
        return True

    def _on_click(self, gesture, n_press, x, y):
        """Handle click events"""
        print(f"Example widget clicked! Counter: {self.counter}")

        # You could show a menu, open a dialog, etc.
        # For example:
        # self.panel.show_context_menu(x, y)

