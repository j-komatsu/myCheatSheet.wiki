# Go言語の環境構築 (Windows/Mac)

## はじめに
このページでは、Go言語の開発環境をWindowsとMacでセットアップし、最終的にブラウザで「Hello, World!」を表示する方法を説明します。

---

## 1. 環境構築の概要
| OS | IDE | インストール方法 |
|----|-----|-----------------|
| Windows | VSCode, GoLand | Go公式サイト, Winget, Chocolatey |
| Mac | VSCode, GoLand | Homebrew, Go公式サイト |

```mermaid
graph TD;
    A[Go公式サイトからGoをインストール] --> B[VSCode/GoLandのセットアップ];
    B --> C[Goプロジェクトを作成];
    C --> D[Hello, World!をブラウザに表示];
```

---

## 2. Goのインストール
### 2.1 Windowsの場合
#### 1. 公式サイトからインストール
1. [Go公式サイト](https://go.dev/dl/) からWindows用のインストーラをダウンロード
2. インストーラを実行し、指示に従ってインストール

#### 2. パッケージマネージャを利用（Winget / Chocolatey）
```sh
# Winget
winget install -e --id Golang.Go

# Chocolatey
choco install golang
```

### 2.2 Macの場合
#### 1. Homebrewでインストール
```sh
brew install go
```
#### 2. 公式サイトからインストール
1. [Go公式サイト](https://go.dev/dl/) からMac用のインストーラをダウンロード
2. 指示に従ってインストール

---

## 3. IDEのセットアップ
### 3.1 VSCode
1. [VSCode](https://code.visualstudio.com/) をインストール
2. 拡張機能「Go」をインストール（`Ctrl + Shift + X` → 「Go」で検索）
3. ターミナルを開き、`go version` で動作確認

### 3.2 GoLand
1. [GoLand](https://www.jetbrains.com/go/) をインストール
2. 新規プロジェクト作成 → `GOPATH` 設定 → `main.go` を作成

---

## 4. プロジェクトの作成
```sh
mkdir go-web-app
cd go-web-app
go mod init example.com/go-web-app
```

### `main.go` の作成
```go
package main

import (
    "fmt"
    "net/http"
)

func handler(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintln(w, "Hello, World!")
}

func main() {
    http.HandleFunc("/", handler)
    fmt.Println("Starting server on :8080")
    http.ListenAndServe(":8080", nil)
}
```

---

## 5. 実行と確認
### サーバーの起動
```sh
go run main.go
```

### ブラウザで確認
[http://localhost:8080](http://localhost:8080) にアクセスし、`Hello, World!` が表示されることを確認。

---

## 6. まとめ
この手順でGoの開発環境を構築し、ブラウザに「Hello, World!」を表示できました。
