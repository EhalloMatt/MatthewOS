import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class WelcomePage(Gtk.ScrolledWindow):
    def __init__(self, navigate_callback) -> None:
        super().__init__()

        self.navigate_callback = navigate_callback

        self.set_policy(
            Gtk.PolicyType.NEVER,
            Gtk.PolicyType.AUTOMATIC,
        )

        content = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=22,
        )
        content.add_css_class("page-content")

        hero = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=8,
        )
        hero.add_css_class("hero-section")

        logo = Gtk.Label(label="M")
        logo.add_css_class("hero-logo")
        logo.set_halign(Gtk.Align.CENTER)

        title = Gtk.Label(label="Welcome to MatthewOS")
        title.add_css_class("page-title")
        title.set_halign(Gtk.Align.CENTER)

        subtitle = Gtk.Label(
            label="A lightweight system designed to make older computers useful again."
        )
        subtitle.add_css_class("page-subtitle")
        subtitle.set_halign(Gtk.Align.CENTER)
        subtitle.set_wrap(True)
        subtitle.set_justify(Gtk.Justification.CENTER)

        hero.append(logo)
        hero.append(title)
        hero.append(subtitle)

        status_card = self._create_status_card()

        start_button = Gtk.Button(label="Get Started")
        start_button.add_css_class("primary-button")
        start_button.set_halign(Gtk.Align.CENTER)
        start_button.connect(
            "clicked",
            self._on_get_started,
        )

        content.append(hero)
        content.append(status_card)
        content.append(start_button)

        self.set_child(content)

    def _create_status_card(self) -> Gtk.Box:
        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=14,
        )
        card.add_css_class("content-card")

        title = Gtk.Label(label="Your system is ready")
        title.add_css_class("card-title")
        title.set_halign(Gtk.Align.START)

        description = Gtk.Label(
            label=(
                "Complete the optional setup pages to install applications, "
                "configure performance settings, personalize the desktop, "
                "and check for updates."
            )
        )
        description.set_wrap(True)
        description.set_halign(Gtk.Align.START)
        description.set_xalign(0)

        checklist = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=10,
        )

        checklist.append(
            self._create_status_row(
                "object-select-symbolic",
                "MatthewOS installed",
            )
        )
        checklist.append(
            self._create_status_row(
                "object-select-symbolic",
                "Core applications available",
            )
        )
        checklist.append(
            self._create_status_row(
                "emblem-system-symbolic",
                "Optional setup remains",
            )
        )

        card.append(title)
        card.append(description)
        card.append(checklist)

        return card

    def _create_status_row(
        self,
        icon_name: str,
        text: str,
    ) -> Gtk.Box:
        row = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=10,
        )

        icon = Gtk.Image.new_from_icon_name(icon_name)
        icon.set_pixel_size(18)
        icon.add_css_class("status-icon")

        label = Gtk.Label(label=text)
        label.set_halign(Gtk.Align.START)

        row.append(icon)
        row.append(label)

        return row

    def _on_get_started(self, _button: Gtk.Button) -> None:
        self.navigate_callback("applications")
