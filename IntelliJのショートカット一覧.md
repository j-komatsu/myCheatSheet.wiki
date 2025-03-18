# IntelliJのショートカット一覧

## はじめに
IntelliJ IDEA（インテリジェイ アイデア）は、JetBrainsが開発した高機能なIDE（統合開発環境）です。本記事では、IntelliJ IDEAのショートカットをWindows版とMac版に分けて紹介し、利用方法や設定方法も解説します。

---

## IntelliJ IDEA ショートカット一覧

以下の表は、IntelliJ IDEAのよく使われるショートカットをまとめたものです。

### 一般的な操作
| 操作内容         | Windows/Linux       | Mac                | 備考                          |
|-----------------|---------------------|---------------------|-------------------------------|
| プロジェクトを開く | `Ctrl + Shift + O`  | `Cmd + Shift + O`   | 最近のプロジェクトを開く      |
| 設定を開く       | `Ctrl + Alt + S`    | `Cmd + ,`           | 環境設定を開く                |
| ファイル検索     | `Ctrl + Shift + N`  | `Cmd + Shift + N`   | 指定したファイルを検索        |
| クラス検索       | `Ctrl + N`          | `Cmd + O`           | クラスの定義を検索            |
| シンボル検索     | `Ctrl + Shift + Alt + N` | `Cmd + Option + O` | メソッドやフィールドを検索   |
| 置換             | `Ctrl + R`          | `Cmd + R`           | 選択範囲の置換                |
| グローバル検索   | `Ctrl + Shift + F`  | `Cmd + Shift + F`   | プロジェクト全体の検索        |

### コード編集
| 操作内容         | Windows/Linux       | Mac                | 備考                          |
|-----------------|---------------------|---------------------|-------------------------------|
| コード補完       | `Ctrl + Space`       | `Cmd + Space`       | 変数・メソッドの補完          |
| スマート補完     | `Ctrl + Shift + Space` | `Cmd + Shift + Space` | 文脈に応じた補完            |
| 行の複製         | `Ctrl + D`          | `Cmd + D`           | 選択した行を複製              |
| 行の削除         | `Ctrl + Y`          | `Cmd + Delete`      | 選択した行を削除              |
| インデントを調整 | `Ctrl + Alt + I`    | `Cmd + Option + I`  | 自動インデント                 |

### デバッグ
| 操作内容         | Windows/Linux       | Mac                | 備考                          |
|-----------------|---------------------|---------------------|-------------------------------|
| ブレークポイントを設定 | `Ctrl + F8`    | `Cmd + F8`         | デバッグのブレークポイント設定 |
| ステップ実行     | `F8`                | `F8`                | 次の行へ移動                  |
| ステップイン     | `F7`                | `F7`                | メソッド内に入る               |

---

## IntelliJ IDEA のショートカット設定方法
ショートカットはカスタマイズ可能です。

1. **設定を開く**
   - Windows: `Ctrl + Alt + S`
   - Mac: `Cmd + ,`

2. **Keymap（キーマップ）を開く**
   - 「Keymap」タブを開く

3. **ショートカットを変更する**
   - 変更したいアクションを検索
   - 右クリックし「Add Mouse Shortcut」または「Add Keyboard Shortcut」を選択
   - 新しいショートカットを設定

4. **適用して保存**
   - `Apply` を押し、`OK` を押して保存

---

## IntelliJのショートカットを活用する流れ

```mermaid
flowchart TD
    A[コーディング中] -->|補完| B[コード補完: Ctrl+Space]
    A -->|削除| C[行削除: Ctrl+Y]
    A -->|移動| D[検索: Ctrl+N]
    A -->|デバッグ| E[ブレークポイント: Ctrl+F8]
    E -->|実行| F[ステップ実行: F8]
```

---

## 参考
- [公式ドキュメント](https://www.jetbrains.com/idea/documentation/)
- [IntelliJ IDEAのキーマップ](https://www.jetbrains.com/idea/download/)

---

これらのショートカットを日常的に活用し、開発効率を向上させてください！