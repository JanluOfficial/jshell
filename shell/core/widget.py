# Foundational class for widgets

import gi
gi.require_version('Gtk', '4.0')

from gi.repository import Gtk
from gi.repository import Gtk4LayerShell as LayerShell

from gi.repository import Gtk, GLib
from abc import ABC, abstractmethod


class BaseWidget(ABC):
    """
    Base class for all panel widgets
    Provides common functionality and enforces interface
    """

    def __init__(self, panel, **kwargs):
        """
        Initialize the widget

        Args:
            panel: Reference to the Panel instance
            **kwargs: Widget-specific configuration options
        """
        self.panel = panel
        self.config = kwargs
        self.widget = None
        self._timeout_id = None

        # Create the actual GTK widget
        self._create_widget()

        # Set up any recurring updates
        self._setup_updates()

    @abstractmethod
    def _create_widget(self):
        """Create and configure the GTK widget - must be implemented by subclasses"""
        pass

    def _setup_updates(self):
        """Set up any recurring updates (override if needed)"""
        pass

    def get_widget(self):
        """Get the GTK widget to add to the panel"""
        return self.widget

    def update(self):
        """Update the widget content (override if needed)"""
        pass

    def destroy(self):
        """Clean up resources when widget is removed"""
        if self._timeout_id:
            GLib.source_remove(self._timeout_id)
            self._timeout_id = None
