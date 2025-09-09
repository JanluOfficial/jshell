# shell/app.py

# For GTK4 Layer Shell to get linked before libwayland-client we must explicitly load it before importing with gi
from ctypes import CDLL
CDLL('libgtk4-layer-shell.so')

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Gtk4LayerShell', '1.0')

from gi.repository import Gtk
from gi.repository import Gtk4LayerShell as LayerShell

# Local Imports
from shell.core.panel import Panel
from shell.widgets.time import TimeWidget

def on_activate(app):
    # Create a bottom panel
    bottom_panel = Panel(app, edge=LayerShell.Edge.BOTTOM)

    # Add widgets to the panel
    #bottom_panel.add_time_widget()
    time_widget = TimeWidget(bottom_panel)
    bottom_panel.add_widget(time_widget.get_widget(), name="time_widget")
    bottom_panel.add_button('Close Panel', lambda btn: bottom_panel.close(), 'close_btn')

    # Show the panel
    bottom_panel.show()

    # Example: Create a second panel at the top (uncomment to test)
    # top_panel = Panel(app, edge=LayerShell.Edge.TOP, height=24)
    # top_panel.add_time_widget(format_str="%H:%M:%S")
    # top_panel.add_button('Top Panel', name='top_btn')
    # top_panel.show()


def main():
    app = Gtk.Application(application_id='de.janlu.shell.panel.py')
    app.connect('activate', on_activate)
    app.run(None)


if __name__ == '__main__':
    main()
