import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class ApplicationsPage(Gtk.ScrolledWindow):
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

        title = Gtk.Label(label="Applications")
        title.add_css_class("page-title")
        title.set_halign(Gtk.Align.START)

        subtitle = Gtk.Label(
            label="Choose optional applications to install after setup."
        )
        subtitle.add_css_class("page-subtitle")
        subtitle.set_halign(Gtk.Align.START)
        subtitle.set_wrap(True)

        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=0,
        )
        card.add_css_class("content-card")

        self.application_switches = {}

        applications = (
            (
                "Discord",
                "Voice, video, and text communication.",
                "discord",
            ),
            (
                "Steam",
                "Install and manage supported PC games.",
                "steam",
            ),
            (
                "Visual Studio Code",
                "Code editor for development projects.",
                "vscode",
            ),
            (
                "Spotify",
                "Music streaming desktop application.",
                "spotify",
            ),
            (
                "Google Chrome",
                "Google's Chromium-based web browser.",
                "chrome",
            ),
        )

        for index, application in enumerate(applications):
            name, description, key = application

            card.append(
                self._create_application_row(
                    name=name,
                    description=description,
                    key=key,
                )
            )

            if index < len(applications) - 1:
                card.append(Gtk.Separator())

        button_box = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=12,
        )

        skip_button = Gtk.Button(label="Skip")
        skip_button.add_css_class("secondary-button")
        skip_button.connect(
            "clicked",
            self._on_skip_clicked,
        )

        install_button = Gtk.Button(label="Install Selected Applications")
        install_button.add_css_class("primary-button")
        install_button.connect(
            "clicked",
            self._on_install_clicked,
        )

        button_box.append(skip_button)
        button_box.append(install_button)

        self.status_label = Gtk.Label()
        self.status_label.add_css_class("status-message")
        self.status_label.set_halign(Gtk.Align.START)
        self.status_label.set_wrap(True)

        content.append(title)
        content.append(subtitle)
        content.append(card)
        content.append(button_box)
        content.append(self.status_label)

        self.set_child(content)

    def _create_application_row(
        self,
        name: str,
        description: str,
        key: str,
    ) -> Gtk.Box:
        row = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=16,
        )
        row.add_css_class("setting-row")

        text_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=4,
        )
        text_box.set_hexpand(True)

        name_label = Gtk.Label(label=name)
        name_label.add_css_class("setting-title")
        name_label.set_halign(Gtk.Align.START)

        description_label = Gtk.Label(label=description)
        description_label.add_css_class("setting-description")
        description_label.set_halign(Gtk.Align.START)
        description_label.set_wrap(True)

        application_switch = Gtk.Switch()
        application_switch.set_valign(Gtk.Align.CENTER)

        self.application_switches[key] = application_switch

        text_box.append(name_label)
        text_box.append(description_label)

        row.append(text_box)
        row.append(application_switch)

        return row

    def _on_install_clicked(self, _button: Gtk.Button) -> None:
        selected = [
            key
            for key, application_switch in self.application_switches.items()
            if application_switch.get_active()
        ]

        if selected:
            print(
                "[MatthewOS Welcome] Selected applications: "
                + ", ".join(selected)
            )
        else:
            print("[MatthewOS Welcome] No optional applications selected.")

        self.navigate_callback("performance")

    def _on_skip_clicked(self, _button: Gtk.Button) -> None:
        self.navigate_callback("performance")
