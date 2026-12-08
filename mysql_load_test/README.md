# MySQL + PHP PDO (10 000 записей)

## 1. Запуск БД и создание таблицы

```bash
docker compose up -d --wait
docker exec -i mysql-lab mysql -uroot -proot_pwd < init.sql
```

## 2. Вставка 10 000 записей и замер времени

```bash
time php insert_movies.php
```

## 3. Проверка в БД

```bash
docker exec -it mysql-lab mysql -uuser -puser123 test
```

Внутри SQL-консоли:
```sql
SHOW TABLES;
DESC movies;
SELECT COUNT(*) FROM movies;
SELECT * FROM movies LIMIT 5;
```
