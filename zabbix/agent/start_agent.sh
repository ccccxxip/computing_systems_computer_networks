#!/bin/bash
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

if [ ! -f "$DIR/sbin/zabbix_agentd" ]; then
    echo "Скачивание Zabbix Agent 7.0.32..."
    curl -sL https://cdn.zabbix.com/zabbix/binaries/stable/7.0/7.0.32/zabbix_agent-7.0.32-macos-arm64-openssl.tar.gz -o /tmp/zbx_agent.tar.gz
    tar -xzf /tmp/zbx_agent.tar.gz -C "$DIR" --strip-components=0 sbin bin
    rm -f /tmp/zbx_agent.tar.gz
fi

if [ -f /tmp/zabbix_agentd.pid ]; then
    kill "$(cat /tmp/zabbix_agentd.pid)" 2>/dev/null || true
    sleep 1
fi

"$DIR/sbin/zabbix_agentd" -c "$DIR/zabbix_agentd.conf"
echo "Zabbix Agent запущен (порт 10050, Hostname: Workstation)"
