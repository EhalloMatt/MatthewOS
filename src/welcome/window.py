from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gdk, Gtk

from pages.about_page import AboutPage
from pages.applications_page import ApplicationsPage
from pages.appearance_page import AppearancePage
from pages.performance_page import PerformancePage
from pages.updates_page import UpdatesPage
from pages.welcome_page import WelcomePage


class MatthewOSWelcomeWindow(Adw.ApplicationWindow):
    PAGE_DEFINITIONS = (
        ("welcome", "Welcome", "go-home-symbolic"),
        ("applications", "Applications", "system-software-install-symbolic"),
        ("performance", "Performance", "power-profile-performance-symbolic"),
        ("appearance", "Appearance", "preferences-desktop-theme-symbolic"),
        ("updates", "Updates", "software-update-available-symbolic"),
        ("about", "About", "help-about-symbolic"),
    )

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)

        self.set_title("MatthewOS Welcome")
        self.set_default_size(980, 650)
        self.set_size_request(760, 520)

        self._load_css()
        self._build_interface()

    def _build_interface(self) -> None:
        toolbar_view = Adw.ToolbarView()

        header_bar = Adw.HeaderBar()
        header_bar.set_title_widget(self._create_header_title())
        toolbar_view.add_top_bar(header_bar)

        root_box = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=0,
        )

        sidebar = self._create_sidebar()

        self.view_stack = Adw.ViewStack()
        self.view_stack.set_hexpand(True)
        self.view_stack.set_vexpand(True)

        self._add_pages()

        separator = Gtk.Separator(
            orientation=Gtk.Orientation.VERTICAL,
        )

        root_box.append(sidebar)
        root_box.append(separator)
        root_box.append(self.view_stack)

        toolbar_view.set_content(root_box)
        self.set_content(toolbar_view)

        first_row = self.sidebar_list.get_row_at_index(0)

        if first_row is not None:
            self.sidebar_list.select_row(first_row)

    def _create_header_title(self) -> Gtk.Box:
        title_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=0,
        )

        title = Gtk.Label(label="MatthewOS Welcome")
        title.add_css_class("header-title")

        subtitle = Gtk.Label(label="Aurora 1.0")
        subtitle.add_css_class("header-subtitle")

        title_box.append(title)
        title_box.append(subtitle)

        return title_box

    def _create_sidebar(self) -> Gtk.Box:
        sidebar = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=14,
        )
        sidebar.set_size_request(230, -1)
        sidebar.add_css_class("sidebar")

        brand_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=6,
        )
        brand_box.set_margin_top(24)
        brand_box.set_margin_start(20)
        brand_box.set_margin_end(20)

        logo = Gtk.Label(label="M")
        logo.add_css_class("brand-logo")
        logo.set_halign(Gtk.Align.CENTER)

        name = Gtk.Label(label="MatthewOS")
        name.add_css_class("brand-name")
        name.set_halign(Gtk.Align.CENTER)

        tagline = Gtk.Label(label="Fast • Lightweight • Beautiful")
        tagline.add_css_class("brand-tagline")
        tagline.set_halign(Gtk.Align.CENTER)
        tagline.set_wrap(True)

        brand_box.append(logo)
        brand_box.append(name)
        brand_box.append(tagline)

        self.sidebar_list = Gtk.ListBox()
        self.sidebar_list.set_selection_mode(Gtk.SelectionMode.SINGLE)
        self.sidebar_list.add_css_class("navigation-list")
        self.sidebar_list.set_margin_start(12)
        self.sidebar_list.set_margin_end(12)
        self.sidebar_list.connect(
            "row-selected",
            self._on_sidebar_row_selected,
        )

        for page_name, label, icon_name in self.PAGE_DEFINITIONS:
            row = self._create_sidebar_row(
                page_name=page_name,
                label=label,
                icon_name=icon_name,
            )
            self.sidebar_list.append(row)

        version_label = Gtk.Label(label="MatthewOS 1.0 Aurora")
        version_label.add_css_class("sidebar-version")
        version_label.set_margin_bottom(18)
        version_label.set_halign(Gtk.Align.CENTER)

        sidebar.append(brand_box)
        sidebar.append(self.sidebar_list)

        spacer = Gtk.Box()
        spacer.set_vexpand(True)
        sidebar.append(spacer)

        sidebar.append(version_label)

        return sidebar

    def _create_sidebar_row(
        self,
        page_name: str,
        label: str,
        icon_name: str,
    ) -> Gtk.ListBoxRow:
        row = Gtk.ListBoxRow()
        row.page_name = page_name
        row.add_css_class("navigation-row")

        content = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=12,
        )
        content.set_margin_top(11)
        content.set_margin_bottom(11)
        content.set_margin_start(14)
        content.set_margin_end(14)

        icon = Gtk.Image.new_from_icon_name(icon_name)
        icon.set_pixel_size(19)

        text = Gtk.Label(label=label)
        text.set_halign(Gtk.Align.START)
        text.set_hexpand(True)

        content.append(icon)
        content.append(text)
        row.set_child(content)

        return row

    def _add_pages(self) -> None:
        pages = {
            "welcome": WelcomePage(self.show_page),
            "applications": ApplicationsPage(self.show_page),
            "performance": PerformancePage(self.show_page),
            "appearance": AppearancePage(self.show_page),
            "updates": UpdatesPage(self.show_page),
            "about": AboutPage(),
        }

        for page_name, page_widget in pages.items():
            self.view_stack.add_named(page_widget, page_name)

    def show_page(self, page_name: str) -> None:
        self.view_stack.set_visible_child_name(page_name)

        for row_index in range(len(self.PAGE_DEFINITIONS)):
            row = self.sidebar_list.get_row_at_index(row_index)

            if row is not None and row.page_name == page_name:
                self.sidebar_list.select_row(row)
                break

    def _on_sidebar_row_selected(
        self,
        _list_box: Gtk.ListBox,
        row: Gtk.ListBoxRow | None,
    ) -> None:
        if row is not None:
            self.view_stack.set_visible_child_name(row.page_name)

    def _load_css(self) -> None:
        css_provider = Gtk.CssProvider()
        css_path = Path(__file__).resolve().parent / "style.css"

        try:
            css_provider.load_from_path(str(css_path))
        except Exception as error:
            print(f"Could not load CSS: {error}")
            return

        display = Gdk.Display.get_default()

        if display is not None:
            Gtk.StyleContext.add_provider_for_display(
                display,
                css_provider,
                Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
            )
