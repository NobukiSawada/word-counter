import flet as ft
from calc import calculate_all
from i18n import t

IOS_BLUE = "#007AFF"
STORAGE_KEY = "wc_saved_text"


def main(page: ft.Page):
    # Window & theme
    page.title = "文字数カウンター"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.theme = ft.Theme(color_scheme_seed=IOS_BLUE)
    page.dark_theme = ft.Theme(color_scheme_seed=IOS_BLUE)
    page.padding = 0

    try:
        page.window.width = 900
        page.window.height = 700
        page.window.min_width = 640
        page.window.min_height = 520
    except Exception:
        pass

    # State
    current_lang = ["ja"]

    METRIC_KEYS = [
        ("with_spaces",          "label_with_spaces"),
        ("without_spaces",       "label_without_spaces"),
        ("without_whitespace",   "label_without_whitespace"),
        ("halfwidth_half",       "label_halfwidth_half"),
        ("lines",                "label_lines"),
        ("paragraphs",           "label_paragraphs"),
        ("fullwidth",            "label_fullwidth"),
        ("halfwidth",            "label_halfwidth"),
    ]

    card_value_refs: dict[str, ft.Text] = {}
    card_label_refs: dict[str, ft.Text] = {}

    def fmt(metric_key: str, val) -> str:
        if metric_key == "halfwidth_half":
            return str(int(val)) if val % 1 == 0 else f"{val:.1f}"
        return str(val)

    def update_metrics(text: str):
        results = calculate_all(text)
        for mk, _ in METRIC_KEYS:
            card_value_refs[mk].value = fmt(mk, results[mk])

    # Card builder
    def make_card(metric_key: str, label_key: str) -> ft.Card:
        vt = ft.Text(
            "0",
            size=30,
            weight=ft.FontWeight.BOLD,
            color=IOS_BLUE,
            text_align=ft.TextAlign.CENTER,
        )
        lt = ft.Text(
            t(current_lang[0], label_key),
            size=11,
            color=ft.Colors.ON_SURFACE_VARIANT,
            text_align=ft.TextAlign.CENTER,
        )
        card_value_refs[metric_key] = vt
        card_label_refs[label_key] = lt
        return ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [vt, lt],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=4,
                ),
                padding=ft.Padding(left=8, top=14, right=8, bottom=14),
                expand=True,
                alignment=ft.Alignment(x=0, y=0),
            ),
            elevation=2,
            expand=True,
        )

    cards = [make_card(mk, lk) for mk, lk in METRIC_KEYS]

    # Selection card
    sel_value = ft.Text(
        "-",
        size=30,
        weight=ft.FontWeight.BOLD,
        color=IOS_BLUE,
        text_align=ft.TextAlign.CENTER,
    )
    sel_label = ft.Text(
        t(current_lang[0], "label_selection"),
        size=11,
        color=ft.Colors.ON_SURFACE_VARIANT,
        text_align=ft.TextAlign.CENTER,
    )
    sel_card = ft.Card(
        content=ft.Container(
            content=ft.Row(
                [
                    ft.Column(
                        [sel_value, sel_label],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=4,
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            padding=12,
        ),
        elevation=2,
    )

    # Metrics grid: 4 cards per row + selection card (full width)
    metrics_grid = ft.Column(
        [
            ft.Row(cards[:4], spacing=8),
            ft.Row(cards[4:], spacing=8),
            sel_card,
        ],
        spacing=8,
    )

    # Text field
    def _update_selection(tf: ft.TextField):
        sel = tf.selection
        if sel is not None and sel.base_offset != sel.extent_offset:
            text = tf.value or ""
            s = min(sel.base_offset, sel.extent_offset)
            e_ = max(sel.base_offset, sel.extent_offset)
            sel_value.value = str(len(text[s:e_]))
        else:
            sel_value.value = "-"

    def on_text_change(e):
        text = e.control.value or ""
        update_metrics(text)
        _update_selection(e.control)
        try:
            page.client_storage.set(STORAGE_KEY, text)
        except Exception:
            pass
        page.update()

    def on_selection_change(e):
        _update_selection(e.control)
        page.update()

    text_field = ft.TextField(
        multiline=True,
        expand=True,
        min_lines=10,
        border=ft.InputBorder.OUTLINE,
        border_color=ft.Colors.OUTLINE_VARIANT,
        focused_border_color=IOS_BLUE,
        border_radius=12,
        hint_text=t(current_lang[0], "placeholder"),
        text_size=16,
        cursor_color=IOS_BLUE,
        bgcolor=ft.Colors.SURFACE,
        on_change=on_text_change,
        on_selection_change=on_selection_change,
    )

    # AppBar
    title_text = ft.Text(
        t(current_lang[0], "app_title"),
        size=18,
        weight=ft.FontWeight.W_600,
    )

    def on_lang_change(e):
        lang = e.control.value
        current_lang[0] = lang
        title_text.value = t(lang, "app_title")
        page.title = t(lang, "app_title")
        text_field.hint_text = t(lang, "placeholder")
        for _, lk in METRIC_KEYS:
            card_label_refs[lk].value = t(lang, lk)
        sel_label.value = t(lang, "label_selection")
        page.update()

    lang_dropdown = ft.Dropdown(
        value="ja",
        options=[
            ft.dropdown.Option(key="ja", text="日本語"),
            ft.dropdown.Option(key="en", text="English"),
        ],
        on_select=on_lang_change,
        width=130,
        border_radius=8,
        text_size=14,
        content_padding=ft.Padding(left=10, top=4, right=10, bottom=4),
    )

    page.appbar = ft.AppBar(
        title=title_text,
        center_title=False,
        bgcolor=ft.Colors.SURFACE,
        elevation=0,
        actions=[
            ft.Container(
                content=lang_dropdown,
                padding=ft.Padding(right=16),
                alignment=ft.Alignment(x=0, y=0),
            ),
        ],
    )

    # Restore saved text on startup
    try:
        saved = page.client_storage.get(STORAGE_KEY)
        if saved:
            text_field.value = saved
            update_metrics(saved)
    except Exception:
        pass

    # Build page layout
    page.add(
        ft.Column(
            [
                ft.Container(
                    content=text_field,
                    expand=True,
                    padding=ft.Padding(left=16, top=12, right=16, bottom=12),
                ),
                ft.Divider(height=1, thickness=0.5, color=ft.Colors.OUTLINE_VARIANT),
                ft.Container(
                    content=metrics_grid,
                    padding=16,
                ),
            ],
            expand=True,
            spacing=0,
        )
    )


ft.app(target=main)
