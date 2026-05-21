#!/bin/bash

echo "Обновление системы..."
sudo apt update && sudo apt upgrade -y

echo "Установка Docker..."
sudo apt install docker.io -y

echo "Установка Docker Compose..."
sudo apt install docker-compose-v2 -y

echo "Запуск Docker..."
sudo systemctl enable docker
sudo systemctl start docker

echo "Создание проекта..."
mkdir -p ~/autoservice-project/docker

echo "Готово."
