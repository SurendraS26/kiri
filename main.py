import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gtk, Adw
from window import KiriWindow


class KiriApplication(Adw.Application):
    def __init__(self):
        super().__init__(application_id="com.kiri.App")

    def do_activate(self):
        window = KiriWindow(application=self)
        window.present()


app = KiriApplication()
app.run()
