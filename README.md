# Autoservice Infrastructure Project

## Описание проекта

Проект представляет собой серверную инфраструктуру для автоматизации процессов автосервиса.

Система включает:
- CRM систему Odoo;
- базу данных PostgreSQL;
- reverse proxy nginx;
- контейнеризацию через Docker Compose;
- автоматизацию установки через Bash и Ansible;
- резервное копирование и восстановление PostgreSQL через Python.

---

## Используемые технологии

- Ubuntu Server 26.04
- Docker
- Docker Compose
- PostgreSQL 15
- Odoo 17
- Nginx
- Ansible
- Bash
- Python 3

---

## Структура проекта

```text
autoservice-project
├── ansible
│   ├── inventory.ini
│   └── playbook.yml
│
├── backup
│   ├── backup.py
│   ├── restore.py
│   └── files
│
├── docker
│   └── docker-compose.yml
│
├── nginx
│   └── default.conf
│
└── scripts
    └── deploy.sh
```

---

## Автоматизация

### Bash Script

`deploy.sh`
- обновление системы;
- установка Docker;
- установка Docker Compose;
- запуск Docker service.

### Python Scripts

`backup.py`
- создание backup PostgreSQL.

`restore.py`
- восстановление PostgreSQL из backup-файла.

### Ansible

`playbook.yml`
- автоматизация установки Docker;
- автоматизация установки Docker Compose;
- запуск Docker service;
- автоматизация конфигурации сервера.

---

## Docker Infrastructure

Контейнеры:
- PostgreSQL;
- Odoo;
- nginx.

Управление сервисами осуществляется через Docker Compose.

---

## Reverse Proxy

Nginx используется как reverse proxy для Odoo CRM.

---

## Backup System

Резервные копии PostgreSQL сохраняются в директории:

```text
backup/files
```

---

## Возможности системы

- управление клиентской базой;
- автоматизация записи клиентов;
- централизованное хранение данных;
- автоматизация развертывания инфраструктуры;
- резервное копирование и восстановление данных;
- контейнеризация серверных сервисов.

---

## Автор

Alina Kudusova
