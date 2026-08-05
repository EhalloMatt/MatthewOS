import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class AboutPage(Gtk.ScrolledWindow):
    def __init__(self) -> None:
        super().__init__()

        self.set_policy(
            Gtk.PolicyType.NEVER,
            Gtk.PolicyType.AUTOMATIC,
        )

        content = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=20,
        )
        content.add_css_class("page-content")

        title = Gtk.Label(label="About MatthewOS")
        title.add_css_class("page-title")
        title.set_halign(Gtk.Align.START)

        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=14,
        )
        card.add_css_class("content-card")

        logo = Gtk.Label(label="M")
        logo.add_css_class("about-logo")
        logo.set_halign(Gtk.Align.CENTER)

        name = Gtk.Label(label="MatthewOS")
        name.add_css_class("about-name")
        name.set_halign(Gtk.Align.CENTER)

        version = Gtk.Label(label="Version 1.0 Aurora")
        version.add_css_class("page-subtitle")
        version.set_halign(Gtk.Align.CENTER)

        description = Gtk.Label(
            label=(
                "MatthewOS is a lightweight Linux distribution based on "
                "Linux Mint XFCE. It is designed to provide a clean, modern, "
                "and responsive experience on older Intel Macs and PCs."
            )
        )
        description.set_wrap(True)
        description.set_justify(Gtk.Justification.CENTER)
        description.set_halign(Gtk.Align.CENTER)
        description.set_max_width_chars(65)

        repository = Gtk.LinkButton(
            uri="https://github.com/EhalloMatt/MatthewOS",
            label="MatthewOS on GitHub",
        )
        repository.set_halign(Gtk.Align.CENTER)

        card.append(logo)
        card.append(name)
        card.append(version)
        card.append(description)
        card.append(repository)

        content.append(title)
        content.append(card)

        self.set_child(content)
