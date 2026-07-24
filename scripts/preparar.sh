#!/usr/bin/env bash
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ"

if ! command -v node >/dev/null 2>&1; then
  echo "Erro: Node.js 20 ou superior não foi encontrado."
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Erro: Python 3 não foi encontrado."
  exit 1
fi

VERSAO_NODE="$(node -p 'Number(process.versions.node.split(".")[0])')"
if (( VERSAO_NODE < 20 )); then
  echo "Erro: é necessário Node.js 20 ou superior."
  exit 1
fi

echo "1/2 - Instalando as dependências locais do NestJS..."
NPM_CONFIG_CACHE="$RAIZ/.npm-cache" npm install

echo "2/2 - Criando a .venv e instalando o HTTPie..."
python3 -m venv --copies .venv
PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_CACHE_DIR="$RAIZ/.pip-cache" \
  .venv/bin/python -m pip install -r testes/requirements.txt

echo
echo "Preparação concluída. Execute: ./scripts/executar-testes.sh"
