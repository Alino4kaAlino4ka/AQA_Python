-- SQL скрипт для создания базы данных PostgreSQL
-- Выполните этот скрипт в psql или через pgAdmin

-- Создание базы данных
CREATE DATABASE auth_system
    WITH 
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'Russian_Russia.1251'
    LC_CTYPE = 'Russian_Russia.1251'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- Комментарий к базе данных
COMMENT ON DATABASE auth_system IS 'База данных для системы аутентификации и авторизации';

