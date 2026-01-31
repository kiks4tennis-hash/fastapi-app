
# initialize docker project

docker-compose up --build

if run without any error, API is working.

# check whether API works

in terminal, run this.
curl http://localhost:8000/products

# when you change docker-compose.yaml file

docker-compose down
docker-compose up

# when you change Dockerfile and want to initialize it

docker-compose down -v
    - down: stop and delete container
    - -v: delete volume, which means remove db like postgreSQL data

docker-compose up --build  
    - up: initialize new container
    - --build: with a new Dockerfile

# when you change Dockerfile and just want to build it

docker-compose build

# when you run a specific service

docker-compose up [service_name]

# when you check api created table in postgreSQL successfully on docker project

docker exec -it ec-insight-db psql -U postgres -d ec_insight
\dt : list all table 
\d [table_name] : list columns in one table


# when you check log on a container. you can write log just 
with print()

docker-compose logs [container_name]



