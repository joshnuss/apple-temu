"""Capture Plank's own RGBA window before Xvfb composites it against black."""
import sys

import gi
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GdkPixbuf

Gdk.init([])
screen = Gdk.Screen.get_default()
for window in screen.get_window_stack() or []:
    if window.get_type_hint() != Gdk.WindowTypeHint.DOCK:
        continue
    _, x, y = window.get_origin()
    width, height = window.get_width(), window.get_height()
    if width < 200 or y + height < 880:
        continue
    image = Gdk.pixbuf_get_from_window(window, 0, 0, width, height)
    if image and image.get_has_alpha():
        # Keep the original placement even when the window has invisible margins.
        strip = GdkPixbuf.Pixbuf.new(GdkPixbuf.Colorspace.RGB, True, 8, 1440, 120)
        strip.fill(0)
        image.copy_area(max(0, -x), max(0, 780-y), min(1440, x+width)-max(x, 0),
                        min(900, y+height)-max(780, y), strip, max(x, 0), max(y-780, 0))
        strip.savev(sys.argv[1], 'png', [], [])
        break
