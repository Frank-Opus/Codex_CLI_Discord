#!/usr/bin/env bash
set -euo pipefail

REAL_CODEX="/home/wanguancheng/.nvm/versions/node/v25.8.2/bin/codex"

filtered=()
skip_next=0
for arg in "$@"; do
  if [[ "$skip_next" -eq 1 ]]; then
    skip_next=0
    continue
  fi
  case "$arg" in
    --sandbox|--ask-for-approval)
      skip_next=1
      continue
      ;;
    -s|-a|-m)
      skip_next=1
      continue
      ;;
    -c)
      skip_next=1
      continue
      ;;
    --model)
      skip_next=1
      continue
      ;;
  esac
  filtered+=("$arg")
done

exec "$REAL_CODEX" \
  --dangerously-bypass-approvals-and-sandbox \
  -m gpt-5.4 \
  -c 'model_reasoning_effort="high"' \
  "${filtered[@]}"
