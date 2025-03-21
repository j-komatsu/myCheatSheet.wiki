# WindowsでのZsh + Oh My Zsh + Powerlevel10k環境構築手順（WSL向け）

## 🧭 対象者
- Windows 10 / 11 を使っているエンジニア
- `.zshrc` ベースのカスタマイズを Windows 上で実現したい方
- WSL（Windows Subsystem for Linux）を使って Linux 開発環境を構築したい方

---

## 🚀 構築の全体フロー（Mermaid フローチャート）
```mermaid
graph TD;
    A[WSLを有効化] --> B[Linuxディストリビューションをインストール]
    B --> C[Zshをインストール]
    C --> D[Oh My Zshを導入]
    D --> E[Powerlevel10kを導入]
    E --> F[フォント設定（MesloLGS NF）]
    F --> G[必要なツールを導入（exa, bat, fzfなど）]
    G --> H[`.zshrc` カスタマイズを適用]
```

---

## ✅ ステップ1：WSLの有効化
```powershell
# PowerShell（管理者権限）で実行
wsl --install
```

### 🔍 確認方法
- 再起動後、自動的に Ubuntu 等の Linux ディストリビューションの初期セットアップ画面が表示されます。
- `cmd` または `Windows Terminal` を開いて、以下を実行：
```cmd
wsl
```
- 表示が `user@xxxx:~$` のようになれば WSL に入れています。

---

## ✅ ステップ2：Linux上でZsh環境を整備
```bash
sudo apt update && sudo apt install zsh git curl -y
chsh -s $(which zsh)
```

### 🔍 確認方法
```bash
zsh --version
echo $SHELL
```
- `zsh 5.x.x` のように表示されればOK。
- `$SHELL` の出力が `/usr/bin/zsh` になっていればログインシェルとして設定済みです。

---

## ✅ ステップ3：Oh My Zsh のインストール
```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

### 🔍 確認方法
- `~/.oh-my-zsh` フォルダが作成されていれば成功
```bash
ls ~/.oh-my-zsh
```

---

## ✅ ステップ4：Powerlevel10k のインストール
```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/themes/powerlevel10k
```

`.zshrc` に以下を追加：
```bash
ZSH_THEME="powerlevel10k/powerlevel10k"
```

反映：
```bash
source ~/.zshrc
```

初回に以下を実行してプロンプトをカスタマイズ：
```bash
p10k configure
```

### 🔍 確認方法
```bash
ls ~/.oh-my-zsh/custom/themes/powerlevel10k
```
- `README.md`, `powerlevel10k.zsh-theme` などがあればOK

---

## ✅ ステップ5：フォント設定（MesloLGS NF）
Powerlevel10k を正しく表示するには Nerd Font が必要です。

### 1. MesloLGS NF フォントをダウンロード＆インストール
以下のリンクから、4種類のフォントファイル（*.ttf）をそれぞれダウンロードしてください：

🔗 [MesloLGS NF フォント一覧](https://github.com/romkatv/powerlevel10k-media)

- `MesloLGS NF Regular.ttf`
- `MesloLGS NF Bold.ttf`
- `MesloLGS NF Italic.ttf`
- `MesloLGS NF Bold Italic.ttf`

⬇ 各ファイルを右クリック →「インストール」を選択。

### 2. Windows Terminal の設定を変更
#### ✅ 操作手順：
1. **Windows Terminal を起動**（スタートメニューから「Windows Terminal」と検索）
2. 上部タブ右の「▼」から `設定` を選択
3. 左側の「プロファイル」一覧から `Ubuntu` を選択
4. 「外観」セクションをクリック
5. 「フォントフェイス」欄に `MesloLGS NF` と入力（正確に）
6. 保存して閉じる

> フォント名を正しく入力（`MesloLGS NF`）しないと反映されません。

#### 💡 Windows Terminal が見つからない場合
以下のいずれかの方法でインストールできます：

- **Microsoft Store からインストール**：
  - スタートメニューから「Microsoft Store」を開き、「Windows Terminal」で検索 → 「インストール」

- **公式GitHubリリースページからインストール**：
  - [https://github.com/microsoft/terminal/releases](https://github.com/microsoft/terminal/releases) にアクセスし、最新版の `.msixbundle` をダウンロード・実行

- **代替手段として `wsl.exe` を直接使用**：
  - `cmd` から `wsl` と入力して WSL に入ったあと、そのまま `zsh` を使うことも可能です（ただしPowerlevel10kの表示は不完全になる可能性あり）

> フォント名を正しく入力（`MesloLGS NF`）しないと反映されません。

### 🔍 確認方法
- ターミナルを再起動し、Powerlevel10k のプロンプトが表示されているか確認します。
- `p10k configure` が「command not found」になる場合、Powerlevel10k の設定ファイルがまだ読み込まれていない可能性があります。

### 🛠 トラブルシューティング：p10k configure が使えない場合
```bash
# Powerlevel10k が正しく読み込まれるように、.zshrc の末尾に以下を追記
[[ ! -f ~/.p10k.zsh ]] || source ~/.p10k.zsh

# さらにテーマが読み込まれているか確認するために、この行も追加（明示的に）
source ~/.oh-my-zsh/custom/themes/powerlevel10k/powerlevel10k.zsh-theme
```
その後、以下を実行：
```bash
exec zsh
```
または WSL を再起動し、再度 `p10k configure` を試してください。

---

### 🔍 確認方法
- ターミナルで `p10k configure` を再実行し、アイコンやシンボルが **すべて正しく表示されるか** 確認してください。
  - ✔ アイコンが文字化けせず見える
  - ✔ Gitアイコン、ブランチマーク、フォルダアイコンなどがカラーで表示される

---

## ✅ ステップ6：開発者向け便利ツールのインストール（任意）
以下は `.zshrc` カスタマイズの利便性を高めるためのツールですが、**すべて必須ではありません**。
必要に応じて個別にインストールしてください。

```bash
sudo apt install exa bat ripgrep fd-find fzf zoxide -y
```

> ⚠ `bat` は `batcat` という名前でインストールされることがあります。

### 🔍 確認方法（各ツールがインストールされたか確認）
```bash
exa --version       # exa の確認
batcat --version    # bat の確認（エイリアス設定で bat に変更可）
rg --version         # ripgrep
fzf --version        # fzf
zoxide --version     # zoxide
```

### 💡 バージョンが表示されない場合の対応
- ツールが未インストールの可能性があります → `apt install` コマンドを再実行してください。
- 使用しない場合は `.zshrc` に対応エイリアスを設定しなければ問題ありません。

---

## ✅ ステップ7：`.zshrc` カスタマイズの適用
あなたの `.zshrc` に以下のような設定を追記・適用してください：

```bash
# exa を ls に
alias ls='exa -l --icons'

# cat を bat に
alias cat='bat'

# grep を rg に
alias grep='rg'

# zoxide の初期化
eval "$(zoxide init zsh)"

# fzf の履歴検索
export FZF_DEFAULT_COMMAND='fd --type f'
bindkey '^R' fzf-history-widget
```

反映：
```bash
source ~/.zshrc
```

### 🔍 確認方法
```bash
ls        # exa の出力形式で表示されるか？
cat file  # bat の出力になっているか？
grep xxx  # rg が使われているか？
z foo     # zoxide による移動ができるか？
```

---

## 🎉 完了！

これで **Windows + WSL 上で Zsh + Oh My Zsh + Powerlevel10k** を活用したターミナル環境が整いました。  
Mac 同様の快適な `.zshrc` カスタマイズもそのまま使えます！

**必要に応じて `.zshrc` カスタマイズテンプレートを別途参照してください。**