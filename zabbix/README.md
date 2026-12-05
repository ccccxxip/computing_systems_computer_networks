# Zabbix 7.0 LTS — мониторинг сетевого интерфейса

## 1. Запуск системы

Запуск стека Zabbix (Server + Nginx Web + MariaDB):
```bash
docker compose up -d
```

Запуск агента для сбора статистики трафика сетевого интерфейса (`en0`):
```bash
bash agent/start_agent.sh
```

Веб-интерфейс доступен по адресу `http://localhost:8080` (логин `Admin`, пароль `zabbix`).

Остановка контейнеров:
```bash
docker compose down
```

---

## 2. Настройки агента и мониторинга

Для сбора статистики трафика сетевого интерфейса `en0` подключён Zabbix Agent `7.0.32` ([`agent/zabbix_agentd.conf`](agent/zabbix_agentd.conf)):

```ini
PidFile=/tmp/zabbix_agentd.pid
LogFile=/tmp/zabbix_agentd.log
LogFileSize=0

Server=127.0.0.1,::1,172.16.0.0/12,192.168.0.0/16
ListenPort=10050
ServerActive=127.0.0.1:10051
Hostname=Workstation
```

**Параметры в Zabbix:**
- Создан узел сети `Workstation` (порт агента `10050`).
- Подключены элементы данных:
  - `net.if.in[en0]` — входящий трафик (интервал опроса `10s`)
  - `net.if.out[en0]` — исходящий трафик (интервал опроса `10s`)
- Настроен график `Network traffic on en0`.

---

## 3. Проверка под нагрузкой и результаты

Нагрузка на сеть создана скачиванием тестовых данных по HTTP (`curl`):
```bash
curl -o /dev/null https://speed.cloudflare.com/__down?bytes=200000000
```

На графике в Zabbix зафиксирован всплеск входящего трафика до **64.41 Mbps** и исходящего до **3.54 Mbps**.

