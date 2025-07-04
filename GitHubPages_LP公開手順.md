
# GitHub PagesでLPテンプレートを公開する手順

このドキュメントは、`index.html`を含む静的なLPテンプレートをGitHub Pagesで無料公開する方法を説明します。

---

## ✅ 前提

- GitHubアカウントを持っている（要ログイン）
- 公開したいファイル（例）:
  - `index.html`
  - `style.css`
  - `script.js`
  - `images/` フォルダ

---

## 🪜 手順（最短）

### ① GitHubで新しいリポジトリを作成

1. [https://github.com](https://github.com) にログイン
2. 右上「＋」→「New repository」
3. 設定を入力：
   - Repository name: 例）`lp-beauty-demo`
   - Public を選択
   - ✅ `Initialize with a README` は **チェックを外す**
4. 「Create repository」をクリック

---

### ② ファイルをアップロード

1. 作成したリポジトリにアクセス
2. 「Add file」→「Upload files」
3. 以下のファイルをアップロード：
   - `index.html`
   - `style.css`
   - `script.js`
   - `images/`（あれば）
4. 「Commit changes」で保存

---

### ③ GitHub Pagesを有効化

1. 上部メニュー「Settings」タブを開く
2. 左側「Pages」をクリック
3. 設定する：
   - **Source:** `Deploy from a branch`
   - **Branch:** `main` / `(root)`
4. 数秒待つと、公開URLが表示される  
   例：`https://ユーザー名.github.io/リポジトリ名/`

---

## 📁 アップロード構成例

```
├── index.html
├── style.css
├── script.js
└── images/
    ├── main.jpg
    └── logo.png
```

---

## ✅ 補足

| 項目 | 内容 |
|------|------|
| HTMLファイル名 | `index.html`がトップページとして使われます |
| CSS/JSパス | 相対パス（例：`./style.css`）にする |
| 商用利用 | OK（ココナラ・BASEなどでも利用可能） |
| LP管理 | LPごとに別リポジトリ推奨（またはディレクトリ分け） |

---

## ✅ こんなときは？

- **カスタムドメインを使いたい** → GitHub Pages設定で追加可能（やや中級）
- **複数ページ管理したい** → `プロジェクトごとに1リポジトリ`がシンプル
- **公開したくない** → GitHub Pagesは公開前提。プライベートは有料アカウントが必要

---

以上でGitHub Pagesによる公開手順は完了です。
