import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class UpdatesPage(Gtk.ScrolledWindow):
    def __init__(self, navigate_callback) -> None:
        super().__init__()

        self.navigate_callback = navigate_callback

        self.set_policy(
            Gtk.PolicyType.NEVER,
            Gtk.PolicyType.AUTOMATIC,
        )

        content = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18,
        )
        content.add_css_class("page-content")

        title = Gtk.Label(label="Updates")
        title.add_css_class("page-title")
        title.set_halign(Gtk.Align.START)

        subtitle = Gtk.Label(
            label="Keep MatthewOS and installed applications current."
        )
        subtitle.add_css_class("page-subtitle")
        subtitle.set_halign(Gtk.Align.START)
        subtitle.set_wrap(True)

        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=14,
        )
        card.add_css_class("content-card")

        status_title = Gtk.Label(label="System update status")
        status_title.add_css_class("card-title")
        status_title.set_halign(Gtk.Align.START)

        self.update_status = Gtk.Label(
            label="Update checking has not been run."
        )
        self.update_status.set_halign(Gtk.Align.START)
        self.update_status.set_wrap(True)

        card.append(status_title)
        card.append(self.update_status)

        action_box = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=12,
        )

        check_button = Gtk.Button(label="Check for Updates")
        check_button.add_css_class("secondary-button")
        check_button.connect("clicked", self._on_check_clicked)

        continue_button = Gtk.Button(label="Continue")
        continue_button.add_css_class("primary-button")
        continue_button.connect("clicked", self._on_continue_clicked)

        action_box.append(check_button)
        action_box.append(continue_button)

        back_button = Gtk.Button(label="Back")
        back_button.add_css_class("secondary-button")
        back_button.set_halign(Gtk.Align.START)
        back_button.connect("clicked", self._on_back_clicked)

        content.append(title)
        content.append(subtitle)
        content.append(card)
        content.append(action_box)
        content.append(back_button)

        self.set_child(content)

    def _on_check_clicked(self, _button: Gtk.Button) -> None:
        self.update_status.set_text(
            "Update checking will be connected to APT and Flatpak "
            "in a later build."
        )

    def _on_continue_clicked(self, _button: Gtk.Button) -> None:
        self.navigate_callback("about")

    def _on_back_clicked(self, _button: Gtk.Button) -> None:
        self.navigate_callback("appearance")
