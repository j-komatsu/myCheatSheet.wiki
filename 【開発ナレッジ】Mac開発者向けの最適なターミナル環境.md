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
