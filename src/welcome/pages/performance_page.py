import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class PerformancePage(Gtk.ScrolledWindow):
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

        title = Gtk.Label(label="Performance")
        title.add_css_class("page-title")
        title.set_halign(Gtk.Align.START)

        subtitle = Gtk.Label(
            label="Configure lightweight performance and laptop settings."
        )
        subtitle.add_css_class("page-subtitle")
        subtitle.set_halign(Gtk.Align.START)
        subtitle.set_wrap(True)

        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=0,
        )
        card.add_css_class("content-card")

        settings = (
            (
                "Laptop power optimization",
                "Use TLP to reduce unnecessary battery usage.",
                True,
            ),
            (
                "Periodic SSD TRIM",
                "Maintain SSD performance automatically.",
                True,
            ),
            (
                "Reduce desktop animations",
                "Use simpler visual effects on older hardware.",
                True,
            ),
            (
                "Enable firewall",
                "Enable the uncomplicated firewall with safe defaults.",
                False,
            ),
        )

        self.switches = []

        for index, setting in enumerate(settings):
            name, description, enabled = setting

            card.append(
                self._create_setting_row(
                    name=name,
                    description=description,
                    enabled=enabled,
                )
            )

            if index < len(settings) - 1:
                card.append(Gtk.Separator())

        button_box = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=12,
        )

        back_button = Gtk.Button(label="Back")
        back_button.add_css_class("secondary-button")
        back_button.connect("clicked", self._on_back_clicked)

        apply_button = Gtk.Button(label="Apply and Continue")
        apply_button.add_css_class("primary-button")
        apply_button.connect("clicked", self._on_apply_clicked)

        button_box.append(back_button)
        button_box.append(apply_button)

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

    def _create_setting_row(
        self,
        name: str,
        description: str,
        enabled: bool,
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

        setting_switch = Gtk.Switch()
        setting_switch.set_active(enabled)
        setting_switch.set_valign(Gtk.Align.CENTER)

        self.switches.append(setting_switch)

        text_box.append(name_label)
        text_box.append(description_label)

        row.append(text_box)
        row.append(setting_switch)

        return row

    def _on_back_clicked(self, _button: Gtk.Button) -> None:
        self.navigate_callback("applications")

    def _on_apply_clicked(self, _button: Gtk.Button) -> None:
        enabled_count = sum(
            setting_switch.get_active()
            for setting_switch in self.switches
        )

        print(
            f"[MatthewOS Welcome] {enabled_count} performance options selected."
        )

        self.navigate_callback("appearance")
