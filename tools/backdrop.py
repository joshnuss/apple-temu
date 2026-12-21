"""Show the selected wallpaper behind Nemo in the minimal Xvfb session."""
import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gdk, GdkPixbuf, Gio, Gtk

settings = Gio.Settings.new("org.cinnamon.desktop.background")
window = Gtk.Window()
window.set_title("Apple-Temu wallpaper")
window.set_decorated(False)
window.set_accept_focus(False)
window.set_keep_below(True)
window.set_skip_taskbar_hint(True)
window.set_skip_pager_hint(True)
window.maximize()
image = Gtk.Image()
image.set_valign(Gtk.Align.START)
window.add(image)


def refresh(*args):
    path = Gio.File.new_for_uri(settings.get_string("picture-uri")).get_path()
    image.set_from_pixbuf(GdkPixbuf.Pixbuf.new_from_file_at_scale(path, 1440, 870, False))


settings.connect("changed::picture-uri", refresh)
refresh()
window.show_all()
Gtk.main()
