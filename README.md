# FastAPI Learning Auth API

SQLite + SQLAlchemy + JWT を使った、学習用のシンプルな認証APIです。  
過剰な抽象化は避けつつ、責務分離と最低限の安全性を意識した構成にしています。

## ファイル構成

```text
app/
  main.py        FastAPIアプリの起動とルーター登録
  db.py          DB接続とセッション管理
  models.py      SQLAlchemyのモデル定義
  schemas.py     リクエスト/レスポンスのバリデーション
  auth.py        パスワードハッシュ化とJWT処理
  routes/
    auth.py      登録とログインAPI
    users.py     認証が必要なユーザーAPI
tests/
  conftest.py    テスト用DBとTestClient
  test_auth.py   最低限のAPIテスト
```

## セットアップ

1. 仮想環境を作成します。

```powershell
python -m venv .venv
```

2. 仮想環境を有効化します。

```powershell
.venv\Scripts\Activate.ps1
```

3. 依存関係をインストールします。

```powershell
pip install -r requirements.txt
```

## 実行方法

```powershell
uvicorn app.main:app --reload
```

起動後、以下で動作確認できます。

- APIルート: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`

## API仕様

### 1. ユーザー登録

- `POST /auth/signup`
- 入力: `name`, `email`, `password`
- `email` は重複不可
- `password` はハッシュ化して保存

#### curl

```bash
curl -X POST http://127.0.0.1:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Alice\",\"email\":\"alice@example.com\",\"password\":\"password123\"}"
```

#### HTTPie

```bash
http POST :8000/auth/signup name=Alice email=alice@example.com password=password123
```

### 2. ログイン

- `POST /auth/login`
- 入力: `email`, `password`
- 成功時にJWTアクセストークンを返す

#### curl

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"alice@example.com\",\"password\":\"password123\"}"
```

#### HTTPie

```bash
http POST :8000/auth/login email=alice@example.com password=password123
```

### 3. 自分の情報取得

- `GET /users/me`
- `Authorization: Bearer <token>` が必要

#### curl

```bash
curl http://127.0.0.1:8000/users/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### HTTPie

```bash
http GET :8000/users/me "Authorization:Bearer YOUR_ACCESS_TOKEN"
```

## テスト実行

```powershell
pytest
```

## バリデーションとエラー処理

- 不正な入力: `422`
- メール重複: `409`
- ログイン失敗: `401`
- 認証なし: `401`

バリデーション内容:

- `email`: メール形式
- `password`: 8文字以上
- `name`: 空文字不可

## 実装のポイント

- `schemas.py` で入力チェックをまとめています。
- `auth.py` にパスワードハッシュ化とJWT処理を集約しています。
- `/users/me` は認証依存関数 `get_current_user` を通して保護しています。
- 将来 refresh token を追加しやすいように、認証関連処理を `auth.py` に寄せています。

## セキュリティ上の注意点

この実装は学習用です。本番運用にはそのまま使わないでください。

- `SECRET_KEY` をコードに直書きしているため、本番では環境変数やシークレット管理が必要です。
- アクセストークンのみで、refresh token や失効管理がありません。
- メール認証、パスワードリセット、ログイン試行制限がありません。
- HTTPS 前提の運用、CORS設定、監査ログなども未対応です。
- SQLite は小規模学習には向きますが、本番の同時アクセスには弱いです。

## この実装の改善ポイント

- 設定値を `.env` や設定クラスに分離する
- Alembic を導入してDBマイグレーションを管理する
- refresh token と token blacklist を追加する
- ユーザーの有効化状態や権限管理を追加する
- ログイン回数制限や監査ログを追加する
- テストを増やして異常系やJWT期限切れも確認する
- 本番では PostgreSQL などのDBに切り替える
