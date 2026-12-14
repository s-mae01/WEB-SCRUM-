# WEB-SCRUM-（販売管理システム）

社内向け販売管理システムです（第1期：見積・売上・入金・請求）。
構成：FastAPI ＋ Vue 3（TypeScript）＋ MySQL 8.4、開発環境は Docker Compose。

開発ルールの詳細は [CLAUDE.md](./CLAUDE.md) を、仕様は `docs/` を参照してください。

---

## 1. 事前に用意するもの

- Git
- Rancher Desktop（Docker Compose が使える状態にしておく）
- VS Code（推奨）
- GitHub アカウント（リポジトリへの招待を承認済みであること）

※ Node.js・Python・MySQL を PC に直接インストールする必要はありません（すべてコンテナ内で動きます）。

---

## 2. 初回セットアップ

### 2-1. リポジトリを clone する

```bash
cd D:\開発_販売管理\projects        # 置きたい場所（各自で変更可）
git clone https://github.com/s-mae01/WEB-SCRUM-.git hanbai
cd hanbai
```

### 2-2. `.env` を作る

`.env` は GitHub に上げていないため、clone しただけでは存在しません。
`.env.example` をコピーして `.env` を作り、値を自分の PC 用に書き換えてください。

```bash
copy .env.example .env      # Windows（コマンドプロンプト）
# cp .env.example .env      # WSL / Git Bash の場合
```

| 項目 | 内容 |
|---|---|
| MYSQL_ROOT_PASSWORD | MySQL の root パスワード（任意の値） |
| MYSQL_DATABASE | データベース名 |
| MYSQL_USER | アプリ用ユーザー名 |
| MYSQL_PASSWORD | アプリ用ユーザーのパスワード（任意の値） |

> `.env` は絶対にコミットしないこと（`.gitignore` で除外済み）。

### 2-3. 開発環境を起動する

```bash
docker compose up -d --build
```

初回はイメージの作成に数分かかります。

### 2-4. 動作確認

| 対象 | URL・接続先 |
|---|---|
| フロントエンド（Vue） | http://localhost:5173 |
| API（FastAPI） | http://localhost:8000 |
| API ドキュメント（Swagger） | http://localhost:8000/docs |
| MySQL（DB クライアントから接続する場合） | localhost:3307（ユーザー・パスワードは `.env` の値） |

---

## 3. よく使うコマンド

```bash
docker compose up -d            # 起動
docker compose down             # 停止
docker compose ps               # 状態確認
docker compose logs -f api      # API のログを見る（web / db も同様）
docker compose up -d --build    # Dockerfile・requirements.txt・package.json を変えたとき
```

### ライブラリを追加するとき

```bash
# フロントエンド
docker compose run --rm web npm install パッケージ名
#   → package.json と package-lock.json の両方をコミットする

# バックエンド
#   → backend/requirements.txt に追記し、docker compose up -d --build
```

他の人が追加したライブラリを取り込むときは、`git pull` のあとに `docker compose up -d --build` を実行してください。

---

## 4. 日々の作業の流れ

1. 作業前に最新を取り込む
   ```bash
   git switch main
   git pull
   ```
2. 作業用ブランチを作る（`main` に直接コミットしない）
   ```bash
   git switch -c feature/<課題番号>-<短い説明>     # 例: feature/12-quotation-list
   ```
3. 実装 → コミット
   - コミットメッセージは `種別: 内容`（例: `feat: 見積一覧APIを追加`）
   - 種別：feat / fix / docs / refactor / test / chore
   - 1つのコミットは1つの目的に絞る
4. push してプルリクエストを作る
   ```bash
   git push -u origin feature/<課題番号>-<短い説明>
   ```
5. レビューを受けて `main` にマージ

---

## 5. 注意事項

- 実データ（顧客情報・売上など）、パスワード、接続情報をコミットしない・Claude に渡さない。
- 外部の SaaS や CDN に依存する実装はしない（社内閉域で運用するため）。
- 仕様とコードが食い違う場合は、勝手に合わせずチームに相談する。決まったことは `docs/決定事項ログ.md` に記録する。

---

## 6. ディレクトリ構成（概要）

```
hanbai/
├── CLAUDE.md        # チーム共通の開発ルール（Claude Code 用指示書）
├── compose.yml      # Docker Compose 定義
├── .env.example     # 環境変数のサンプル
├── docs/            # 設計・テスト資料
├── backend/         # FastAPI
├── frontend/        # Vue 3 + TypeScript
└── db/              # DDL・マイグレーション・初期データ
```
