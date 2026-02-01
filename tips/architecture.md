                ┌──────────────────────┐
                │   Client / Frontend  │
                │ (Web / BI / curl)    │
                └─────────┬────────────┘
                          │ HTTP (JSON)
                          ▼
                ┌──────────────────────┐
                │      FastAPI API     │
                │  (Online Processing)│
                │──────────────────────│
                │ /products            │
                │ /orders              │
                │ /kpi/daily-sales     │
                └─────────┬────────────┘
                          │ ORM (SQLAlchemy)
                          ▼
                ┌──────────────────────┐
                │     PostgreSQL DB    │
                │──────────────────────│
                │ users                │
                │ products             │
                │ orders               │
                │ order_items          │
                │ kpi_daily_sales      │
                └─────────┬────────────┘
                          ▲
        ORM (SQLAlchemy)  │
          ┌───────────────┴───────────────┐
          │                               │
┌──────────────────────┐       ┌──────────────────────┐
│   Batch Processing   │       │   Batch Scheduler    │
│ (Offline Processing) │       │ (cron / Airflow)     │
│──────────────────────│       └──────────────────────┘
│ daily_sales.py       │
│ ・rakutenAPI         │
│ ・KPI計算            │
│ ・UPSERT             │
└──────────────────────┘

models → DBテーブル（SQLAlchemy）
schemas → API入出力（Pydantic）
db → DB接続・初期化

----

・楽天市場のAPIから商品情報を取得

・外部APIを利用し、EC売上データを取得する（batch processing）

・DBは実際にPostgreSQL上にテーブルを作成し、接続


