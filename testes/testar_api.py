from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


BASE_URL = os.environ.get("BASE_URL", "http://localhost:3100/api")
HTTP_EXECUTAVEL = Path(sys.executable).parent / (
    "http.exe" if os.name == "nt" else "http"
)
TOTAL = 0
APROVADOS = 0
RESULTADOS: list[tuple[str, str, str]] = []


class FalhaNoTeste(Exception):
    pass


def aguardar_servidor(tentativas: int = 30) -> None:
    """Espera a API começar a responder antes de iniciar os testes."""
    url = f"{BASE_URL}/produtos"
    for _ in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=1):
                return
        except (urllib.error.URLError, TimeoutError):
            time.sleep(0.5)
    raise FalhaNoTeste(f"O servidor não respondeu em {url}.")


def requisicao(
    metodo: str, caminho: str, dados: dict[str, Any] | None = None
) -> tuple[int, Any]:
    """Executa o HTTPie e devolve o status HTTP e o corpo convertido de JSON."""
    comando = [
        str(HTTP_EXECUTAVEL),
        "--ignore-stdin",
        "--pretty=none",
        "--print=hb",
        metodo,
        f"{BASE_URL}{caminho}",
    ]

    if dados is not None:
        comando.extend(
            ["Content-Type:application/json", "--raw", json.dumps(dados)]
        )

    resultado = subprocess.run(
        comando,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )

    if resultado.returncode not in (0, 4):
        raise FalhaNoTeste(
            f"O HTTPie falhou ao executar {metodo} {caminho}:\n{resultado.stderr}"
        )

    resposta = resultado.stdout.replace("\r\n", "\n")
    cabecalhos, separador, corpo_texto = resposta.partition("\n\n")
    correspondencia = re.search(r"^HTTP/\S+\s+(\d{3})", cabecalhos, re.MULTILINE)

    if not correspondencia:
        raise FalhaNoTeste(f"Não foi possível identificar o status HTTP:\n{resposta}")

    status = int(correspondencia.group(1))
    corpo_texto = corpo_texto.strip() if separador else ""

    if not corpo_texto:
        return status, None

    try:
        return status, json.loads(corpo_texto)
    except json.JSONDecodeError:
        return status, corpo_texto


def verificar(requisicao: str, verificacao: str, condicao: bool) -> None:
    global TOTAL, APROVADOS
    TOTAL += 1
    resultado = "✓ APROVADO" if condicao else "✗ REPROVADO"
    RESULTADOS.append((requisicao, verificacao, resultado))

    if condicao:
        APROVADOS += 1
        return

    raise FalhaNoTeste(f"{requisicao}: {verificacao}")


def imprimir_tabela() -> None:
    """Apresenta as verificações em uma tabela sem dependências adicionais."""
    if not RESULTADOS:
        return

    cabecalhos = ("Nº", "Requisição", "Verificação realizada", "Resultado")
    linhas = [
        (str(numero), requisicao, verificacao, resultado)
        for numero, (requisicao, verificacao, resultado) in enumerate(
            RESULTADOS, start=1
        )
    ]
    larguras = [
        max(len(cabecalhos[coluna]), *(len(linha[coluna]) for linha in linhas))
        for coluna in range(len(cabecalhos))
    ]

    def borda(esquerda: str, meio: str, direita: str) -> str:
        return esquerda + meio.join("─" * (largura + 2) for largura in larguras) + direita

    def linha(valores: tuple[str, ...]) -> str:
        celulas = [
            valor.ljust(larguras[indice]) for indice, valor in enumerate(valores)
        ]
        return "│ " + " │ ".join(celulas) + " │"

    print("\nRELATÓRIO DOS TESTES AUTOMATIZADOS")
    print(f"Cliente: HTTPie | API: {BASE_URL}\n")
    print(borda("┌", "┬", "┐"))
    print(linha(cabecalhos))
    print(borda("├", "┼", "┤"))
    for valores in linhas:
        print(linha(valores))
    print(borda("└", "┴", "┘"))


def executar_testes() -> None:
    print(f"Executando testes em {BASE_URL} com HTTPie...")
    aguardar_servidor()

    status, produto = requisicao(
        "POST",
        "/produtos",
        {"nome": "Teclado mecânico", "preco": 249.90, "quantidade": 10},
    )
    verificar("POST /produtos", "Status 201 Created", status == 201)
    verificar(
        "POST /produtos",
        "Corpo contém o produto criado",
        produto["nome"] == "Teclado mecânico",
    )
    produto_id = produto["id"]

    status, produtos = requisicao("GET", "/produtos")
    verificar("GET /produtos", "Status 200 OK", status == 200)
    verificar(
        "GET /produtos",
        "Lista contém o produto criado",
        any(p["id"] == produto_id for p in produtos),
    )

    status, produto = requisicao("GET", f"/produtos/{produto_id}")
    verificar("GET /produtos/:id", "Status 200 OK", status == 200)
    verificar(
        "GET /produtos/:id", "Retorna o produto correto", produto["id"] == produto_id
    )

    status, produto = requisicao(
        "PUT",
        f"/produtos/{produto_id}",
        {"nome": "Mouse sem fio", "preco": 159.90, "quantidade": 20},
    )
    verificar("PUT /produtos/:id", "Status 200 OK", status == 200)
    verificar(
        "PUT /produtos/:id",
        "Substitui todos os dados",
        produto["nome"] == "Mouse sem fio"
        and produto["preco"] == 159.90
        and produto["quantidade"] == 20,
    )

    status, produto = requisicao(
        "PATCH", f"/produtos/{produto_id}", {"quantidade": 15}
    )
    verificar("PATCH /produtos/:id", "Status 200 OK", status == 200)
    verificar(
        "PATCH /produtos/:id",
        "Altera somente o campo enviado",
        produto["nome"] == "Mouse sem fio" and produto["quantidade"] == 15,
    )

    status, corpo = requisicao("DELETE", f"/produtos/{produto_id}")
    verificar("DELETE /produtos/:id", "Status 204 No Content", status == 204)
    verificar("DELETE /produtos/:id", "Resposta não contém corpo", corpo is None)

    status, _ = requisicao("GET", f"/produtos/{produto_id}")
    verificar("GET /produtos/:id", "Excluído retorna 404 Not Found", status == 404)

    status, _ = requisicao(
        "POST",
        "/produtos",
        {"nome": "Produto inválido", "preco": -10, "quantidade": -1},
    )
    verificar("POST /produtos", "Dados inválidos retornam 400", status == 400)


def main() -> int:
    erro_ocorrido: Exception | None = None

    try:
        executar_testes()
    except (FalhaNoTeste, KeyError, TypeError) as erro:
        erro_ocorrido = erro

    imprimir_tabela()
    reprovados = TOTAL - APROVADOS
    print(
        f"\nRESUMO: {APROVADOS} aprovados | "
        f"{reprovados} reprovados | {TOTAL} testes realizados"
    )

    if erro_ocorrido is not None:
        print(f"Motivo da interrupção: {erro_ocorrido}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
