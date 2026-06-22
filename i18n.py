TRANSLATIONS: dict[str, dict[str, str]] = {
    "ja": {
        "app_title":                "文字数カウンター",
        "placeholder":              "ここにテキストを入力してください...",
        "label_with_spaces":        "文字数（空白・改行込み）",
        "label_without_spaces":     "文字数（空白抜き）",
        "label_without_whitespace": "文字数（改行・空白抜き）",
        "label_halfwidth_half":     "文字数（半角0.5換算）",
        "label_lines":              "行数",
        "label_paragraphs":         "段落数",
        "label_fullwidth":          "全角文字数",
        "label_halfwidth":          "半角文字数",
        "label_selection":          "選択範囲の文字数",
    },
    "en": {
        "app_title":                "Word Counter",
        "placeholder":              "Type or paste your text here...",
        "label_with_spaces":        "Chars (incl. spaces)",
        "label_without_spaces":     "Chars (no spaces)",
        "label_without_whitespace": "Chars (no whitespace)",
        "label_halfwidth_half":     "Chars (half = 0.5)",
        "label_lines":              "Lines",
        "label_paragraphs":         "Paragraphs",
        "label_fullwidth":          "Full-width chars",
        "label_halfwidth":          "Half-width chars",
        "label_selection":          "Selection length",
    },
}


def t(lang: str, key: str) -> str:
    """翻訳キーに対応する文字列を返す。未定義の場合はキーをそのまま返す"""
    return TRANSLATIONS.get(lang, TRANSLATIONS["ja"]).get(key, key)
