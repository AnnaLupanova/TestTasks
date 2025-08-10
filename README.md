**Getting started**

git clone <path_repo>

**Create .env file and insert data**
```
POSTGRES_USER=<POSTGRES_USER>
POSTGRES_PASSWORD=<POSTGRES_PASSWORD>
POSTGRES_DB=<POSTGRES_DB>
DATABASE_URL=postgresql+asyncpg://<POSTGRES_USER>:<POSTGRES_PASSWORD>@db:5432/<POSTGRES_DB>
API_KEY=<API_KEY>
```


**Run in cmd on local computer**
```commandline
docker-compose up --build -d
docker cp .\test_data.sql postgres_db:test_data.sql
docker exec -it postgres_db psql -U <POSTGRES_USER> -d <POSTGRES_DB> -f /test_data.sql
```


**API documentation:**

127.0.0.1:8000/docs
127.0.0.1:8000/redoc