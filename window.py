from gi.repository import Adw, Gtk

class KiriWindow(Adw.ApplicationWindow):
    def __init__(self, application):
        super().__init__(application=application)

        self.set_title("Kiri")
        self.set_default_size(900, 600)

        label = Gtk.Label(label="Welcome to Kiri")
        self.set_content(label)

