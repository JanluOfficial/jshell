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
from shell.core.theme import init_theming

# Local Widget
from shell.core.panel import Panel, Alignment
from shell.widgets.time import TimeWidget
from shell.widgets.battery import BatteryWidget

def on_activate(app):
    # Create a status panel (top)
    status_panel = Panel(app, edge=LayerShell.Edge.TOP)
    status_panel.set_margin(LayerShell.Edge.TOP, 4)
    status_panel.set_margin(LayerShell.Edge.LEFT, 4)
    status_panel.set_margin(LayerShell.Edge.RIGHT, 4)

    # Add widgets to the panel
    time_widget = TimeWidget(status_panel)
    battery_widget = BatteryWidget(status_panel)
    status_panel.add_widget(time_widget.get_widget(), name="time_widget", alignment=Alignment.END)
    status_panel.add_widget(battery_widget.get_widget(), name="battery_widget", alignment=Alignment.END)
    status_panel.add_button('X', lambda btn: status_panel.close(), 'close_btn', alignment=Alignment.END)

    # Show the panel
    status_panel.show()


    # Create a launcher panel (bottom)
    launcher = Panel(app, edge=LayerShell.Edge.BOTTOM, expand=False, height=64)
    launcher.set_margin(LayerShell.Edge.BOTTOM, 8)

    # Add widgets to the launcher
    launcher.add_button('Close Panel', lambda btn: launcher.close(), 'close_btn')

    # Show the launcher
    #launcher.show()

def main():
    init_theming("default")

    app = Gtk.Application(application_id='de.janlu.shell.panel.py')
    app.connect('activate', on_activate)
    app.run(None)


if __name__ == '__main__':
    main()
