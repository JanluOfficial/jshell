from shell.core.widget import BaseWidget
import subprocess
import os
import glob

import gi
gi.require_version('Gtk', '4.0')

from gi.repository import Gtk, GLib


class BatteryWidget(BaseWidget):
    """
    Battery status widget showing charge percentage and status
    """

    def __init__(self, panel, show_percentage=True, show_icon=True, update_interval=5000, **kwargs):
        """
        Initialize the battery widget

        Args:
            panel: Panel instance
            show_percentage: Whether to show battery percentage
            show_icon: Whether to show battery icon/symbol
            update_interval: How often to update (ms)
            **kwargs: Additional config options
        """
        self.show_percentage = show_percentage
        self.show_icon = show_icon
        self.update_interval = update_interval
        self.last_percentage = None
        self.last_status = None

        super().__init__(panel, **kwargs)

    def _create_widget(self):
        """Create the battery display widget"""
        self.widget = Gtk.Label(label="Battery: --")
        self.widget.add_css_class('battery-widget')
        
        # Set up click handler for battery details
        click_controller = Gtk.GestureClick()
        click_controller.connect('pressed', self._on_click)
        self.widget.add_controller(click_controller)

    def _setup_updates(self):
        """Set up periodic updates"""
        if self.update_interval > 0:
            self._timeout_id = GLib.timeout_add(self.update_interval, self._update_callback)

    def _update_callback(self):
        """Internal update callback"""
        self.update()
        return True

    def _get_battery_info(self):
        """Get battery information from the system"""
        try:
            # Try to find battery info in /sys/class/power_supply/
            battery_paths = glob.glob('/sys/class/power_supply/BAT*')
            
            if not battery_paths:
                return None, None
            
            battery_path = battery_paths[0]  # Use first battery
            
            # Read capacity (percentage)
            try:
                with open(f'{battery_path}/capacity', 'r') as f:
                    capacity = int(f.read().strip())
            except:
                capacity = None
            
            # Read status (charging/discharging/full)
            try:
                with open(f'{battery_path}/status', 'r') as f:
                    status = f.read().strip().lower()
            except:
                status = 'unknown'
            
            return capacity, status
            
        except Exception as e:
            print(f"Battery info error: {e}")
            return None, None

    def _get_battery_icon(self, percentage, status):
        """Get appropriate battery icon/symbol"""
        if status == 'charging':
            return "🔌"
        elif percentage is None:
            return "❓"
        elif percentage <= 10:
            return "🪫"  # Very low battery
        elif percentage <= 25:
            return "🔋"  # Low battery
        elif percentage <= 75:
            return "🔋"  # Medium battery
        else:
            return "🔋"  # High battery

    def update(self):
        """Update the battery display"""
        percentage, status = self._get_battery_info()
        
        if percentage is None:
            self.widget.set_text("Battery: N/A")
            return
        
        # Build display text
        parts = []
        
        if self.show_icon:
            icon = self._get_battery_icon(percentage, status)
            parts.append(icon)
        
        if self.show_percentage:
            parts.append(f"{percentage}%")
        
        # Add status indicator if charging
        if status == 'charging':
            if not self.show_icon:  # Only show text if no icon
                parts.append("(charging)")
        elif status == 'full':
            if not self.show_icon:
                parts.append("(full)")
        
        display_text = " ".join(parts) if parts else f"{percentage}%"
        
        # Update widget
        self.widget.set_text(display_text)
        
        # Update CSS classes for styling based on battery level
        self.widget.remove_css_class('battery-low')
        self.widget.remove_css_class('battery-critical')
        self.widget.remove_css_class('battery-charging')
        
        if status == 'charging':
            self.widget.add_css_class('battery-charging')
        elif percentage <= 10:
            self.widget.add_css_class('battery-critical')
        elif percentage <= 25:
            self.widget.add_css_class('battery-low')

    def _on_click(self, gesture, n_press, x, y):
        """Handle click events - show detailed battery info"""
        percentage, status = self._get_battery_info()
        
        if percentage is not None:
            print(f"Battery: {percentage}% ({status})")
            # You could show a popup with more detailed info here
        else:
            print("Battery information not available")


# Convenience function
def create_battery_widget(panel, **kwargs):
    """
    Create and add a battery widget to a panel
    
    Args:
        panel: Panel instance to add widget to
        **kwargs: Widget configuration options
    
    Returns:
        The created battery widget instance
    """
    widget = BatteryWidget(panel, **kwargs)
    panel.add_widget(widget.get_widget(), name=kwargs.get('name'))
    return widget