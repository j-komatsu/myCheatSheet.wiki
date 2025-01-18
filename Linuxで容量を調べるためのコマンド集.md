
# Linuxで大きい容量のフォルダやファイルを調べるためのコマンド集

## インデックス

- [1. ディスク使用量を確認する基本的なコマンド](#1-ディスク使用量を確認する基本的なコマンド)
- [2. 特定フォルダのサイズを調べる](#2-特定フォルダのサイズを調べる)
- [3. ファイルサイズが大きいファイルを検索](#3-ファイルサイズが大きいファイルを検索)
- [4. ディスク使用量全体を把握](#4-ディスク使用量全体を把握)
- [5. ファイルシステムの容量を詳細に調べる](#5-ファイルシステムの容量を詳細に調べる)
- [6. ディスク使用量の視覚化](#6-ディスク使用量の視覚化)
- [7. バックアップや一時ファイルの確認](#7-バックアップや一時ファイルの確認)
- [8. サブフォルダを含めた容量の調査](#8-サブフォルダを含めた容量の調査)

---

## 1. ディスク使用量を確認する基本的なコマンド

- **コマンド**: `du -h`  

  - **オプション説明**:  
    - `-h`: サイズを人間が読みやすい形式で表示（KB, MB, GBなど）。

  ```bash
  du -h
  ```

  - **表示結果サンプル**:
    ```
    1.2M    ./folder1
    2.4M    ./folder2
    3.6M    .
    ```

- **コマンド**: `du -sh *`  

  - **オプション説明**:  
    - `-s`: 合計サイズのみを表示。  
    - `-h`: サイズを人間が読みやすい形式で表示。  
    - `*`: 全ファイル・フォルダを対象にするワイルドカード。

  ```bash
  du -sh *
  ```

  - **表示結果サンプル**:
    ```
    1.2M    folder1
    2.4M    folder2
    3.6M    folder3
    ```

---

## 2. 特定フォルダのサイズを調べる

- **コマンド**: `du -h --max-depth=1 /path/to/directory`  

  - **オプション説明**:  
    - `-h`: サイズを人間が読みやすい形式で表示。  
    - `--max-depth=1`: 指定階層内のみ表示（サブフォルダを含まない）。

  ```bash
  du -h --max-depth=1 /path/to/directory
  ```

  - **表示結果サンプル**:
    ```
    1.5G    /path/to/directory/subfolder1
    800M    /path/to/directory/subfolder2
    2.3G    /path/to/directory
    ```

- **コマンド**: `du -ah /path/to/directory | sort -h | tail -10`  

  - **オプション説明**:  
    - `-a`: ファイルとフォルダを含む全てを対象にする。  
    - `-h`: サイズを人間が読みやすい形式で表示。  
    - `| sort -h`: **昇順（小さい順）**で並べる。  
    - `| tail -10`: 上位10件を表示。

  ```bash
  du -ah /path/to/directory | sort -h | tail -10
  ```

  - **表示結果サンプル**:
    ```
    100K    /path/to/directory/file1
    500M    /path/to/directory/large_file
    1.5G    /path/to/directory/subfolder
    ```

---

## 3. ファイルサイズが大きいファイルを検索

- **コマンド**: `find /path/to/directory -type f -size +100M`  

  - **オプション説明**:  
    - `-type f`: ファイルのみを対象。  
    - `-size +100M`: サイズが100MB以上のファイルを検索。

  ```bash
  find /path/to/directory -type f -size +100M
  ```

  - **表示結果サンプル**:
    ```
    /path/to/directory/large_file1.zip
    /path/to/directory/large_file2.mp4
    /path/to/directory/large_file3.tar.gz
    ```

- **コマンド**: `find /path/to/directory -type f -exec ls -lh {} + | sort -k5 -h | tail -10`  

  - **オプション説明**:  
    - `-exec ls -lh {}`: ファイルの詳細（サイズ、権限、作成日など）を表示。  
    - `sort -k5 -h`: **昇順（小さい順）**で並べる。  
    - `tail -10`: 上位10件を表示。

  ```bash
  find /path/to/directory -type f -exec ls -lh {} + | sort -k5 -h | tail -10
  ```

  - **表示結果サンプル**:
    ```
    -rw-r--r-- 1 user group 100M /path/to/directory/large_file1.zip
    -rw-r--r-- 1 user group 200M /path/to/directory/large_file2.mp4
    -rw-r--r-- 1 user group 300M /path/to/directory/large_file3.tar.gz
    ```

---

## 8. サブフォルダを含めた容量の調査

- **コマンド**: `for folder in /path/to/directory/*/; do du -sh "$folder"; done`  

  - **オプション説明**:  
    - `for folder in ...; do`: 各サブフォルダを対象にループ処理。  
    - `du -sh "$folder"`: サブフォルダの合計サイズを表示。

  ```bash
  for folder in /path/to/directory/*/; do
      echo "Directory: $folder"
      du -sh "$folder"
  done
  ```

  - **表示結果サンプル**:
    ```
    Directory: /path/to/directory/subfolder1/
    1.5G    /path/to/directory/subfolder1

    Directory: /path/to/directory/subfolder2/
    800M    /path/to/directory/subfolder2
    ```

- **コマンド**: `du -h --max-depth=1 /path/to/directory | sort -rh`  

  - **オプション説明**:  
    - `-h`: サイズを人間が読みやすい形式で表示。  
    - `--max-depth=1`: 指定階層内のみを対象。  
    - `| sort -rh`: **降順（大きい順）**で並べる。

  ```bash
  du -h --max-depth=1 /path/to/directory | sort -rh
  ```

  - **表示結果サンプル**:
    ```
    2.3G    /path/to/directory
    1.5G    /path/to/directory/subfolder1
    800M    /path/to/directory/subfolder2
    ```

---
