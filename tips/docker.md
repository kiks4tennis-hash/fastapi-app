
# initialize docker project

docker-compose up --build

if run without any error, API is working.

# check whether API works

in terminal, run this.
curl http://localhost:8000/products

# when you change docker-compose.yaml file

docker-compose down
docker-compose up
    - -d: detached mode

# when you change Dockerfile and want to initialize it

docker-compose down -v
    - down: stop and delete container
    - -v: delete volume, which means remove db like postgreSQL data

docker-compose up --build  
    - up: initialize new container
    - --build: when you modify Dockerfile, "build" command makes a new image.

# when you change Dockerfile and just want to build it

docker-compose build

# when you run a specific service

docker-compose up [service_name]

# when you modify file, you need to build again if "COPY batch ./batch" in Dockerfile.
# because COPY make a copy of previous batch/ files in image

docker-compose build [service_name]

docker-compose run --rm [service_name]

# when you check api created table in postgreSQL successfully on docker project

docker exec -it ec-insight-db psql -U postgres -d ec_insight
\dt : list all table 
\d [table_name] : list columns in one table


# when you check log on a container. you can write log just 
with print()

docker-compose logs [container_name]

# when you just want to check one modified file works with built image

docker-compose run --rm batch python batch/insert_rakuten_products.py

docker-compose run --rm [service_name] python [file_path]
    - run: just run command and end it
        * up: run and make the container stay
    - --rm: delete container after runnning command automately

# when you up one service after another

write [profiles: ["manual"] ] under the service statement in docker-compose.yml file 
run [docker-compose run --rm [service_name] ]

# when you check the container is working

docker ps

# enter airflow in docker

docker exec -it [container_name] bash
    -> docker-compose exec: in this container,
    -> bash: initialize bash shell
    -> -it: interactive mode

cd /app
python batch/insert_rakuten_products.py

# Dockerfile vs docker-compose.yml

Dockerfile: make image (= environment blueprint)
    1つのサービス（アプリ）を動かすための環境を定義するファイル。
    どの OS を使うか（FROM）
    どの依存パッケージを入れるか（RUN）
    どのコードをコピーするか（COPY）
    どのコマンドで起動するか（CMD）

docker-compose.yml: manage multiple services
    複数のコンテナ（サービス）をまとめて起動・停止・連携させるための設定ファイル。
    どの Dockerfile を使うか（build）
    どのポートを開けるか（ports）
    どの環境変数を渡すか（environment）
    どのボリュームを使うか（volumes）
    どのサービスと通信するか（depends_on）
    つまり、アプリ全体の構成図（オーケストレーション）。


