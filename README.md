# ECビジネス向け Pythonシステム開発ポートフォリオ

## 1. ポートフォリオの目的
**Pythonを用いたシステム開発経験（API・バッチ処理の設計と実装）**を、
採用担当・技術者に一目で伝えることを目的とする。

- FastAPIを用いた **API設計・実装**
- Pythonによる **バッチ処理設計・実装**
- ECビジネスのリアルな業務課題を想定
- データ分析・KPI設計との接続

---

## 2. テーマ概要（ECビジネス）

### サービス名（仮）
**EC Insight API**

### 想定ビジネス
- ファッションEC
- ユーザー行動ログ・注文データを蓄積
- 売上・CVR・商品別パフォーマンスを可視化

### システム全体像

```
[Client]
  ↓ REST API
[FastAPI]
  ├─ 商品・注文API
  ├─ KPI取得API
  └─ 管理API
  ↓
[PostgreSQL]

[Batch]
  ├─ 売上集計
  ├─ KPI計算
  └─ 日次レポート生成
```

---

## 3. 技術スタック

| レイヤ | 技術 |
|---|---|
| API | FastAPI |
| バッチ | Python（CLI） |
| ORM | SQLAlchemy |
| DB | PostgreSQL |
| スキーマ | Pydantic |
| 実行管理 | cron / Airflow（発展） |
| 環境 | Docker / Docker Compose |

---

## 4. データ設計（簡略）

### users
- id
- email
- created_at

### products
- id
- name
- category
- price

### orders
- id
- user_id
- total_price
- created_at

### order_items
- order_id
- product_id
- quantity
- price

---

## 5. FastAPI：API設計

### 5.1 商品取得API

**GET /products**
- 商品一覧を取得
- カテゴリ・価格帯でフィルタ

**レスポンス例**
```json
{
  "id": 1,
  "name": "T-shirt",
  "price": 3000
}
```

---

### 5.2 注文登録API

**POST /orders**

- 注文データを登録
- トランザクション管理

---

### 5.3 KPI取得API（ポートフォリオ的に重要）

**GET /kpi/daily-sales**

- 日次売上
- 注文件数
- 平均注文単価

👉 **API × データ分析スキルを強くアピールできるポイント**

---

## 6. バッチ処理設計

### 6.1 日次売上集計バッチ

**目的**
- 前日の売上を集計
- KPIテーブルに保存

**処理フロー**

1. 対象日付を取得
2. orders / order_items を集計
3. KPIテーブルにUPSERT
4. ログ出力

---

### 6.2 バッチの実装イメージ

- 実行単位：1日1回
- 引数で日付指定可能

```bash
python batch/daily_sales.py --date 2026-01-29
```

---

## 7. ディレクトリ構成（重要）

```
ec-insight-api/
├─ app/
│  ├─ main.py
│  ├─ api/
│  │  ├─ products.py
│  │  ├─ orders.py
│  │  └─ kpi.py
│  ├─ models/
│  ├─ schemas/
│  └─ db/
├─ batch/
│  ├─ daily_sales.py
│  └─ utils.py
├─ docker-compose.yml
├─ Dockerfile
└─ README.md
```

👉 **実務感が一気に上がる**

---

## 8. READMEに必ず書くこと（評価が上がる）

- システム構成図
- 想定ビジネス課題
- API一覧（Swagger URL）
- バッチ処理の役割
- 工夫した点（設計判断）
- 今後の改善案

---

## 9. 採用担当に刺さるアピール文（例）

> FastAPIを用いてEC向けAPIを設計・実装し、
> 注文データをもとに日次KPIを集計するバッチ処理をPythonで開発しました。
> API設計、DB設計、バッチ処理、KPI定義まで一貫して担当しています。

---

## 10. 次の拡張（やると強い）

- 非同期API（async）
- Airflowでのバッチ管理
- BI（Tableau / Looker）連携
- レコメンドAPI

---

### 次やれること
- FastAPIの**完全な実装コード**を書く
- Docker Composeまで含めた**動く構成**
- READMEを**転職用に添削**

