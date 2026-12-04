#!/usr/bin/env bash
# framework-alert.sh — 盯脚本工具包的健康状态：两个 systemd 定时器任一失活
# （换代清 /etc 的信号）、套件停跑（status.json 超期）或 ALERT.txt 出现新报警
# 时才叫醒代理，其余安静。定时器检查于 2026-11-30 加入（用户批准 Gemini
# 规约任务二方向、Q-05 就此收口：哨兵兼管定时器存活，不恢复 LLM 看门狗）。
set -euo pipefail
source "$HATCH_HOOK_RUNTIME"

STATUS="$HOME/workspace/tools/scripts/status.json"
ALERT="$HOME/workspace/tools/scripts/ALERT.txt"
STATE_DIR="$HOME/hooks/state"
mkdir -p "$STATE_DIR"
STATE="$STATE_DIR/framework-alert.last"

now=$(date +%s)
stale=0
if [ -f "$STATUS" ]; then
  mtime=$(stat -c %Y "$STATUS")
  age=$(( now - mtime ))
  if [ "$age" -gt 4500 ]; then stale=1; fi
else
  stale=1
fi

timers_dead=0
for u in memory-maintain.timer framework-scripts.timer; do
  if ! systemctl is-active --quiet "$u" 2>/dev/null; then timers_dead=1; fi
done

alert_hash=""
if [ -s "$ALERT" ]; then
  alert_hash=$(md5sum "$ALERT" | cut -d' ' -f1)
fi
last_hash=""
if [ -f "$STATE" ]; then last_hash=$(cat "$STATE" || true); fi

new_alert=0
if [ -n "$alert_hash" ] && [ "$alert_hash" != "$last_hash" ]; then new_alert=1; fi

if [ "${HATCH_HOOK_DRY_RUN:-0}" != "1" ]; then
  printf '%s' "$alert_hash" > "$STATE"
fi

log "check" "{\"stale\":$stale,\"new_alert\":$new_alert,\"timers_dead\":$timers_dead}"

if [ "$timers_dead" = "1" ]; then
  wake "systemd timers missing" '{"detail":"memory-maintain.timer or framework-scripts.timer not active (likely wiped by machine rotation)"}'
elif [ "$stale" = "1" ]; then
  wake "script suite stale" '{"detail":"status.json missing or older than 75 minutes"}'
elif [ "$new_alert" = "1" ]; then
  wake "script suite alert" "$(jq -n --arg a "$(cat "$ALERT")" '{alert: $a}')"
else
  silent "healthy" '{}'
fi
