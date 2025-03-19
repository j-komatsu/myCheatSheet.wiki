# Dockerチートシート

## 目的
Dockerを活用して、アプリケーションのコンテナ化、デプロイ、管理を効率化する。

---

## インデックス

1. [Dockerイメージの取得](#1-dockerイメージの取得)
2. [コンテナの作成と起動](#2-コンテナの作成と起動)
3. [実行中のコンテナの確認](#3-実行中のコンテナの確認)
4. [コンテナの停止と削除](#4-コンテナの停止と削除)
5. [Dockerfileを使ったイメージのビルド](#5-dockerfileを使ったイメージのビルド)
6. [Dockerネットワークの管理](#6-dockerネットワークの管理)
7. [ボリュームの管理](#7-ボリュームの管理)
8. [Docker Composeの基本操作](#8-docker-composeの基本操作)
9. [コンテナ内での作業](#9-コンテナ内での作業)
10. [Dockerログの確認](#10-dockerログの確認)
11. [Docker Composeでのデーモン起動](#11-docker-composeでのデーモン起動)
12. [コンテナとホスト間のファイル操作](#12-コンテナとホスト間のファイル操作)

---

### 1. Dockerイメージの取得
- **目的:** Docker Hubなどから必要なイメージをダウンロードする。
- **構文:**
  ```bash
  docker pull [イメージ名]
  ```
- **使用例:**
  最新のUbuntuイメージを取得。
  ```bash
  docker pull ubuntu:latest
  ```

---

### 2. コンテナの作成と起動
- **目的:** イメージからコンテナを作成し、起動する。
- **構文:**
  ```bash
  docker run [オプション] [イメージ名]
  ```
- **使用例:**
  Ubuntuコンテナをインタラクティブモードで起動。
  ```bash
  docker run -it ubuntu
  ```

---

### 3. 実行中のコンテナの確認
- **目的:** 現在実行中のコンテナを確認する。
- **構文:**
  ```bash
  docker ps
  ```
- **使用例:**
  全コンテナ（停止中も含む）を確認。
  ```bash
  docker ps -a
  ```

---

### 4. コンテナの停止と削除
- **目的:** 実行中のコンテナを停止し、不要なコンテナを削除する。
- **構文:**
  ```bash
  docker stop [コンテナIDまたは名前]
  docker rm [コンテナIDまたは名前]
  ```
- **使用例:**
  コンテナを停止して削除。
  ```bash
  docker stop my_container
  docker rm my_container
  ```

---

### 5. Dockerfileを使ったイメージのビルド
- **目的:** カスタムDockerイメージを作成する。
- **構文:**
  ```bash
  docker build -t [イメージ名] [Dockerfileのパス]
  ```
- **使用例:**
  現在のディレクトリにあるDockerfileを使用してイメージをビルド。
  ```bash
  docker build -t my_image .
  ```

---

### 6. Dockerネットワークの管理
- **目的:** コンテナ間の通信を設定する。
- **構文:**
  ```bash
  docker network [コマンド]
  ```
- **使用例:**
  カスタムネットワークを作成。
  ```bash
  docker network create my_network
  ```

---

### 7. ボリュームの管理
- **目的:** コンテナ間でデータを共有する。
- **構文:**
  ```bash
  docker volume [コマンド]
  ```
- **使用例:**
  ボリュームを作成して確認。
  ```bash
  docker volume create my_volume
  docker volume ls
  ```

---

### 8. Docker Composeの基本操作
- **目的:** 複数のコンテナを一括管理する。
- **構文:**
  ```bash
  docker-compose [コマンド]
  ```
- **使用例:**
  Docker Composeでサービスを起動。
  ```bash
  docker-compose up
  ```

---

### 9. コンテナ内での作業
- **目的:** 実行中のコンテナに入って操作する。
- **構文:**
  ```bash
  docker exec -it [コンテナIDまたは名前] /bin/bash
  ```
- **使用例:**
  コンテナ内でシェルを起動。
  ```bash
  docker exec -it my_container /bin/bash
  ```

---

### 10. Dockerログの確認
- **目的:** コンテナのログを確認する。
- **構文:**
  ```bash
  docker logs [コンテナIDまたは名前]
  ```
- **使用例:**
  実行中のコンテナのログを確認。
  ```bash
  docker logs my_container
  ```

---

### 11. バックグラウンドでDocker Composeの起動
- **目的:** バックグラウンドでサービスを起動する。
- **構文:**
  ```bash
  docker-compose up -d
  ```
- **使用例:**
  バックグラウンドでDocker Composeのサービスを起動。
  ```bash
  docker-compose up -d
  ```

---

### 12. コンテナとホスト間のファイル操作
- **目的:** コンテナとホスト間でファイルをコピー・同期する。
- **構文:**
  ```bash
  docker cp [ホストファイルパス] [コンテナIDまたは名前]:[コンテナ内パス]
  docker cp [コンテナIDまたは名前]:[コンテナ内パス] [ホストファイルパス]
  ```
- **使用例:**
  ホストからコンテナにファイルをコピー。
  ```bash
  docker cp ./myfile.txt my_container:/root/
  ```
  コンテナからホストにファイルをコピー。
  ```bash
  docker cp my_container:/root/myfile.txt ./
  ```

---

