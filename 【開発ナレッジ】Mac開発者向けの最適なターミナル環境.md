# 開発者向けの最適なターミナル環境

## 🚀 推奨セットアップ
開発者が快適にターミナルを使用できるように、最適なツールの組み合わせを紹介します。

| 項目 | 推奨ツール | 説明 |
|------|----------|------|
| **ターミナル** | iTerm2 or Warp | 高機能なターミナル。iTerm2はカスタマイズ性が高く、WarpはAI補助付き |
| **シェル** | Zsh | macOSのデフォルトシェル。カスタマイズ性と補完機能が強力 |
| **シェル設定** | Oh My Zsh | Zshのカスタマイズを簡単にするフレームワーク |
| **プロンプト** | Powerlevel10k | 高速＆美しいプロンプトカスタマイズ |
| **パッケージ管理** | Homebrew | Macの定番パッケージマネージャー |

## 🛠 インストール手順
以下のコマンドを実行することで、推奨環境をセットアップできます。

```sh
# 1. iTerm2のインストール
brew install --cask iterm2

# 2. Zshを使用（macOSではデフォルト）
chsh -s $(which zsh)

# 3. Oh My Zshのインストール
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"

# 4. Powerlevel10kのインストール
brew install romkatv/powerlevel10k/powerlevel10k
echo 'ZSH_THEME="powerlevel10k/powerlevel10k"' >> ~/.zshrc
source ~/.zshrc

# 5. Homebrewのインストール（未導入の場合）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

## ⚙ カスタマイズ例
以下の `.zshrc` の設定を追加すると、ターミナル操作が快適になります。

```sh
# ls を exa に変更（ls の強化版）
alias ls='exa -l --icons'

# cat を bat に変更（cat の強化版）
alias cat='bat'

# grep を ripgrep に変更（高速検索）
alias grep='rg'

# fzf を履歴検索に設定
export FZF_DEFAULT_COMMAND='fd --type f'
bindkey '^R' fzf-history-widget

# zoxide を有効化（cd を爆速化）
eval "$(zoxide init zsh)"

# Powerlevel10k の設定
[[ ! -f ~/.p10k.zsh ]] || source ~/.p10k.zsh
```

## 📌 まとめ
このセットアップを適用することで、開発環境を快適にカスタマイズできます。
ターミナルの操作がスムーズになり、作業効率が向上します。

必要に応じて、追加のツール（`lazygit`, `httpie`, `docker-compose` など）を導入してください！ 🚀

---


## 備考

## Oh My Zsh あり・なしの `.zshrc` 設定の違い

## **💡 `.zshrc` のカスタマイズは Oh My Zsh が前提？**

`.zshrc` のカスタマイズは **Oh My Zsh のインストールが前提ではない** ですが、Oh My Zsh を導入すると **追加の機能が使える** というメリットがあります。

---

## **✅ Oh My Zsh なしでも `.zshrc` はカスタマイズ可能**
Oh My Zsh がなくても、`~/.zshrc` を編集すればエイリアスや環境変数を自由に設定できます。

### **🔹 基本的な `.zshrc` 設定（Oh My Zsh なし）**
```sh
# カラー付き ls（exa を ls の代わりに）
alias ls='exa -l --icons'

# cat の代わりに bat を使用
alias cat='bat'

# grep の代わりに ripgrep を使用
alias grep='rg'

# cd を zoxide で強化（ディレクトリ移動を爆速化）
eval "$(zoxide init zsh)"

# fzf（履歴検索を強化）
export FZF_DEFAULT_COMMAND='fd --type f'
bindkey '^R' fzf-history-widget
```
**👆 これだけでも十分便利に使える。**

---

## **🔹 Oh My Zsh を入れるとできること**
Oh My Zsh をインストールすると、`.zshrc` の設定がよりパワフルになります。特に **プラグインの導入が簡単になる** のが大きなメリット。

### **🔹 Oh My Zsh の場合の `.zshrc`**
```sh
# テーマ（Powerlevel10k を適用）
ZSH_THEME="powerlevel10k/powerlevel10k"

# Oh My Zsh のプラグイン
plugins=(git zoxide fzf)

# exa, bat, ripgrep などの便利エイリアス
alias ls='exa -l --icons'
alias cat='bat'
alias grep='rg'

# fzf 履歴検索
bindkey '^R' fzf-history-widget
```
**👆 Oh My Zsh の `plugins` 設定を使うと、zoxide などの機能が自動で有効になる。**

---

## **🚀 結論**

| 項目 | Oh My Zsh なし | Oh My Zsh あり |
|------|---------------|---------------|
| **エイリアス設定** | `.zshrc` で手動設定 | `.zshrc` で簡単設定 |
| **プラグイン管理** | 自分でスクリプトを書く | `plugins=(git fzf zoxide)` で簡単導入 |
| **プロンプトの変更** | 手動でカスタマイズ | Powerlevel10k などのテーマを簡単適用 |
| **Git情報の表示** | 手動で設定 | デフォルトで Git 情報を表示 |

- **Oh My Zsh なし → シンプルで軽量、最低限のカスタマイズ**
- **Oh My Zsh あり → プラグインやテーマを活用して強力な環境構築が可能**

`.zshrc` のカスタマイズは **Oh My Zsh なしでもできるが、Oh My Zsh を入れるとより便利にカスタマイズしやすい** ということです！ 🎯🚀

