#!/usr/bin/env bash
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ"

if [[ ! -d node_modules || ! -x .venv/bin/python ]]; then
  echo "Ambiente não preparado. Execute primeiro: ./scripts/preparar.sh"
  exit 1
fi

echo "Compilando a API..."
npm run build

echo "Iniciando o servidor de testes na porta 3100..."
PORT=3100 node dist/main.js > servidor-testes.log 2>&1 &
PID_SERVIDOR=$!

encerrar_servidor() {
  if kill -0 "$PID_SERVIDOR" >/dev/null 2>&1; then
    kill "$PID_SERVIDOR" >/dev/null 2>&1 || true
    wait "$PID_SERVIDOR" 2>/dev/null || true
  fi
}

trap encerrar_servidor EXIT INT TERM

BASE_URL=http://localhost:3100/api .venv/bin/python testes/testar_api.py
