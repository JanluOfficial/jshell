# shell/core/panel.py

# For GTK4 Layer Shell to get linked before libwayland-client we must explicitly load it before importing with gi
from ctypes import CDLL
CDLL('libgtk4-layer-shell.so')

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Gtk4LayerShell', '1.0')

from gi.repository import Gtk, GLib
from gi.repository import Gtk4LayerShell as LayerShell
from enum import Enum


class Alignment(Enum):
    """Widget alignment options"""
    START = "start"
    CENTER = "center"
    END = "end"


class Panel:
    def __init__(self, app, edge=LayerShell.Edge.BOTTOM, layer=LayerShell.Layer.TOP, expand=True, width=400, height=32):
        """
        Initialize a new panel

        Args:
            app: GTK Application instance
            edge: Which edge to anchor to (BOTTOM, TOP, LEFT, RIGHT)
            layer: Layer level (TOP, BOTTOM, BACKGROUND, OVERLAY)
            expand: Whether panel should expand across the screen
            width: Panel width
            height: Panel height
        """
        self.app = app
        self.edge = edge
        self.layer = layer
        self.expand = expand
        self.width = width
        self.height = height

        # Create the window
        self.window = Gtk.Window(application=app)
        self.window.set_default_size(width, height)

        # Initialize LayerShell
        self._setup_layer_shell()

        # Create container structure for alignment
        self._setup_containers()

        # Store widgets for easy access
        self.widgets = {}

    def _setup_layer_shell(self):
        """Configure the layer shell settings"""
        LayerShell.init_for_window(self.window)
        LayerShell.set_layer(self.window, self.layer)

        # Anchor to the specified edge
        LayerShell.set_anchor(self.window, self.edge, True)
        if self.expand:
            if self.edge == LayerShell.Edge.BOTTOM:
                LayerShell.set_anchor(self.window, LayerShell.Edge.LEFT, True)
                LayerShell.set_anchor(self.window, LayerShell.Edge.RIGHT, True)
            elif self.edge == LayerShell.Edge.TOP:
                LayerShell.set_anchor(self.window, LayerShell.Edge.LEFT, True)
                LayerShell.set_anchor(self.window, LayerShell.Edge.RIGHT, True)
            elif self.edge == LayerShell.Edge.LEFT:
                LayerShell.set_anchor(self.window, LayerShell.Edge.TOP, True)
                LayerShell.set_anchor(self.window, LayerShell.Edge.BOTTOM, True)
            elif self.edge == LayerShell.Edge.RIGHT:
                LayerShell.set_anchor(self.window, LayerShell.Edge.TOP, True)
                LayerShell.set_anchor(self.window, LayerShell.Edge.BOTTOM, True)

        LayerShell.auto_exclusive_zone_enable(self.window)

    def _setup_containers(self):
        """Set up the container structure for widget alignment"""
        # Main container - spans the full panel
        self.main_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)

        # Three alignment sections
        self.start_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        self.center_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        self.end_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)

        # Set alignment properties
        self.start_box.set_halign(Gtk.Align.START)
        self.center_box.set_halign(Gtk.Align.CENTER)
        self.end_box.set_halign(Gtk.Align.END)

        # Center box should expand to center properly
        self.center_box.set_hexpand(True)

        # Add sections to main container
        self.main_box.append(self.start_box)
        self.main_box.append(self.center_box)
        self.main_box.append(self.end_box)

        # Set main container as window child
        self.window.set_child(self.main_box)

        # Keep reference to root box for backward compatibility
        self.root_box = self.main_box

    def _get_alignment_container(self, alignment):
        """Get the appropriate container for the given alignment"""
        if alignment == Alignment.START:
            return self.start_box
        elif alignment == Alignment.CENTER:
            return self.center_box
        elif alignment == Alignment.END:
            return self.end_box
        else:
            # Default to start for backward compatibility
            return self.start_box

    def add_button(self, label, callback=None, name=None, alignment=Alignment.START):
        """
        Add a button to the panel

        Args:
            label: Button text
            callback: Function to call when clicked
            name: Optional name to store widget reference
            alignment: Where to place the button (START, CENTER, END)
        """
        button = Gtk.Button(label=label)

        if callback:
            button.connect('clicked', callback)

        container = self._get_alignment_container(alignment)
        container.append(button)

        if name:
            self.widgets[name] = button

        return button

    def add_widget(self, widget, name=None, alignment=Alignment.START):
        """
        Add any GTK widget to the panel

        Args:
            widget: GTK widget to add
            name: Optional name to store widget reference
            alignment: Where to place the widget (START, CENTER, END)
        """
        container = self._get_alignment_container(alignment)
        container.append(widget)

        if name:
            self.widgets[name] = widget

        return widget

    def add_separator(self, alignment=Alignment.START):
        """
        Add a visual separator to the panel

        Args:
            alignment: Where to place the separator (START, CENTER, END)
        """
        separator = Gtk.Separator(orientation=Gtk.Orientation.VERTICAL)
        separator.add_css_class('panel-separator')
        return self.add_widget(separator, alignment=alignment)

    def add_spacer(self, alignment=Alignment.START, expand=True):
        """
        Add an expanding spacer to push widgets apart

        Args:
            alignment: Where to place the spacer (START, CENTER, END)
            expand: Whether the spacer should expand to fill available space
        """
        spacer = Gtk.Box()
        if expand:
            spacer.set_hexpand(True)
        return self.add_widget(spacer, alignment=alignment)

    def get_widget(self, name):
        """Get a stored widget by name"""
        return self.widgets.get(name)

    def set_edge(self, edge=LayerShell.Edge.TOP, enabled=False):
        """Set whether or not a panel should be attached to a certain edge or not"""
        LayerShell.set_anchor(self.window, edge, enabled)

    def set_margin(self, edge=LayerShell.Edge.TOP, margin=0):
        """Set the margin for a panels edge"""
        LayerShell.set_margin(self.window, edge, margin)

    def set_spacing(self, alignment, spacing):
        """
        Set the spacing between widgets in a specific alignment section

        Args:
            alignment: Which section to modify (START, CENTER, END)
            spacing: Spacing in pixels
        """
        container = self._get_alignment_container(alignment)
        container.set_spacing(spacing)

    def clear_section(self, alignment):
        """
        Remove all widgets from a specific alignment section

        Args:
            alignment: Which section to clear (START, CENTER, END)
        """
        container = self._get_alignment_container(alignment)
        while container.get_first_child():
            container.remove(container.get_first_child())

    def show(self):
        """Display the panel"""
        self.window.present()

    def hide(self):
        """Hide the panel"""
        self.window.hide()

    def close(self):
        """Close the panel"""
        self.window.close()
