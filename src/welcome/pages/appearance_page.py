import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class AppearancePage(Gtk.ScrolledWindow):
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

        title = Gtk.Label(label="Appearance")
        title.add_css_class("page-title")
        title.set_halign(Gtk.Align.START)

        subtitle = Gtk.Label(
            label="Personalize the MatthewOS desktop."
        )
        subtitle.add_css_class("page-subtitle")
        subtitle.set_halign(Gtk.Align.START)

        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18,
        )
        card.add_css_class("content-card")

        theme_label = Gtk.Label(label="Theme")
        theme_label.add_css_class("setting-title")
        theme_label.set_halign(Gtk.Align.START)

        self.theme_dropdown = Gtk.DropDown.new_from_strings(
            [
                "MatthewOS Dark",
                "MatthewOS Light",
                "System Default",
            ]
        )

        wallpaper_label = Gtk.Label(label="Wallpaper")
        wallpaper_label.add_css_class("setting-title")
        wallpaper_label.set_halign(Gtk.Align.START)

        self.wallpaper_dropdown = Gtk.DropDown.new_from_strings(
            [
                "Aurora Mountains",
                "Midnight Sky",
                "Minimal Gradient",
            ]
        )

        accent_label = Gtk.Label(label="Accent color")
        accent_label.add_css_class("setting-title")
        accent_label.set_halign(Gtk.Align.START)

        self.accent_dropdown = Gtk.DropDown.new_from_strings(
            [
                "Aurora Blue",
                "Aurora Purple",
                "Ocean",
                "Emerald",
            ]
        )

        card.append(theme_label)
        card.append(self.theme_dropdown)
        card.append(Gtk.Separator())
        card.append(wallpaper_label)
        card.append(self.wallpaper_dropdown)
        card.append(Gtk.Separator())
        card.append(accent_label)
        card.append(self.accent_dropdown)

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

        content.append(title)
        content.append(subtitle)
        content.append(card)
        content.append(button_box)

        self.set_child(content)

    def _on_back_clicked(self, _button: Gtk.Button) -> None:
        self.navigate_callback("performance")

    def _on_apply_clicked(self, _button: Gtk.Button) -> None:
        print(
            "[MatthewOS Welcome] Appearance selections saved: "
            f"theme={self.theme_dropdown.get_selected()}, "
            f"wallpaper={self.wallpaper_dropdown.get_selected()}, "
            f"accent={self.accent_dropdown.get_selected()}"
        )

        self.navigate_callback("updates")
