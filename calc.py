import re
import unicodedata


def _is_halfwidth(ch: str) -> bool:
    """east_asian_width が H (Halfwidth)・Na (Narrow)・N (Neutral) なら半角と判定"""
    return unicodedata.east_asian_width(ch) in ('H', 'Na', 'N')


def count_with_spaces(text: str) -> int:
    """文字数（空白・改行込み）: すべての文字をそのまま数える"""
    return len(text)


def count_without_spaces(text: str) -> int:
    """文字数（空白抜き）: 半角/全角スペース・タブを除外、改行は含む"""
    return len(re.sub(r'[ \t　]', '', text))


def count_without_whitespace(text: str) -> int:
    """文字数（改行・空白抜き）: \\s（スペース・タブ・改行すべて）を除外"""
    return len(re.sub(r'\s', '', text))


def count_halfwidth_half(text: str) -> float:
    """文字数（半角0.5換算）: 全角=1.0, 半角=0.5, 改行=1.0 で合算"""
    total = 0.0
    for ch in text:
        if ch in ('\n', '\r'):
            total += 1.0
        elif _is_halfwidth(ch):
            total += 0.5
        else:
            total += 1.0
    return total


def count_lines(text: str) -> int:
    """行数: 空テキストは 0、それ以外は改行で分割した行数"""
    if not text:
        return 0
    return len(text.split('\n'))


def count_paragraphs(text: str) -> int:
    """段落数: 空行（連続する改行）で区切られたブロック数"""
    if not text.strip():
        return 0
    blocks = re.split(r'\n\s*\n', text.strip())
    return sum(1 for b in blocks if b.strip())


def count_halfwidth_chars(text: str) -> int:
    """半角文字数: 半角英数字・記号・半角カタカナ（改行・タブ除く）"""
    return sum(1 for ch in text if ch not in ('\n', '\r', '\t') and _is_halfwidth(ch))


def count_fullwidth_chars(text: str) -> int:
    """全角文字数: 全文字（改行・タブ除く）から半角文字数を引いた数"""
    total = len(re.sub(r'[\n\r\t]', '', text))
    return total - count_halfwidth_chars(text)


def calculate_all(text: str) -> dict:
    """全8メトリクスを一括計算して辞書で返す"""
    return {
        "with_spaces":          count_with_spaces(text),
        "without_spaces":       count_without_spaces(text),
        "without_whitespace":   count_without_whitespace(text),
        "halfwidth_half":       count_halfwidth_half(text),
        "lines":                count_lines(text),
        "paragraphs":           count_paragraphs(text),
        "fullwidth":            count_fullwidth_chars(text),
        "halfwidth":            count_halfwidth_chars(text),
    }
