import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gio

from window import MatthewOSWelcomeWindow


class MatthewOSWelcomeApplication(Adw.Application):
    def __init__(self) -> None:
        super().__init__(
            application_id="org.matthewos.Welcome",
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS,
        )

    def do_activate(self) -> None:
        window = self.props.active_window

        if window is None:
            window = MatthewOSWelcomeWindow(application=self)

        window.present()
