# 文字数カウンター / Word Counter

Python + [Flet](https://flet.dev/) で作ったローカル動作のリアルタイム文字数カウンターデスクトップアプリ。

A modern, real-time character counter desktop app built with Python + Flet.

---

## 特徴 / Features

- **リアルタイム計測** — 入力のたびに即座にカウント更新
- **8種のメトリクス** — 空白込み/抜き、半角0.5換算、行数、段落数、全角/半角文字数
- **選択範囲カウント** — テキスト変更時に選択中の文字数を表示
- **自動保存・復元** — 前回の入力を次回起動時に復元
- **日英2言語対応** — 右上のドロップダウンで切替（デフォルト: 日本語）
- **ライト/ダークモード** — OSのテーマに自動追従
- **iOSライクUI** — カードUI、iOS Blue (#007AFF) アクセント

---

## 計測項目 / Metrics

| # | 項目 | 説明 |
|---|------|------|
| 1 | 文字数（空白・改行込み） | 全文字を単純にカウント |
| 2 | 文字数（空白抜き） | スペース・タブを除外、改行は含む |
| 3 | 文字数（改行・空白抜き） | 空白・タブ・改行をすべて除外 |
| 4 | 文字数（半角0.5換算） | 全角=1、半角=0.5 で合算 |
| 5 | 行数 | 改行で分割した行数（空テキストは0）|
| 6 | 段落数 | 空行で区切られたブロック数 |
| 7 | 全角文字数 | ひらがな・漢字・全角記号など |
| 8 | 半角文字数 | 半角英数字・半角記号・半角カタカナ |

---

## 必要環境 / Requirements

- Python 3.8+
- Flet 0.80.0+ (動作確認: 0.85.3)

---

## インストール & 起動 / Installation & Run

```bash
# 依存パッケージのインストール
pip install -r requirements.txt

# アプリ起動
python main.py
```

---

## ファイル構成 / Project Structure

```
word-counter/
├── main.py          # Flet UI（メインアプリ）
├── calc.py          # 文字数計算ロジック
├── i18n.py          # 日英翻訳テーブル
├── requirements.txt # 依存パッケージ
└── docs/
    ├── requirements.md  # 要件定義
    ├── plan.md          # 実装計画
    └── progress.md      # 実装進捗
```

---

## ビルド / Build

### flet pack（推奨）

```bash
# インストール
pip install flet

# ビルド（Windows: .exe、macOS: .app）
flet pack main.py --name "WordCounter"

# アイコンを指定する場合
flet pack main.py --name "WordCounter" --icon icon.png
```

### PyInstaller（代替）

```bash
pip install pyinstaller

# Windows (.exe)
pyinstaller --onefile --windowed --name "WordCounter" \
    --add-data "calc.py;." \
    --add-data "i18n.py;." \
    main.py

# macOS / Linux
pyinstaller --onefile --windowed --name "WordCounter" \
    --add-data "calc.py:." \
    --add-data "i18n.py:." \
    main.py
```

> **Note:** Flet アプリは `flet pack` を使う方が Flutter ランタイムを適切に同梱できるため推奨。

---

## ライセンス / License

MIT License
