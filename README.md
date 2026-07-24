# API REST de Produtos com NestJS e HTTPie

Projeto acadêmico que implementa uma API REST de produtos utilizando NestJS. As
requisições são testadas automaticamente com o HTTPie, incluindo os métodos
`POST`, `GET`, `PUT`, `PATCH` e `DELETE` e seus respectivos códigos de status HTTP.

## Funcionalidades

- Cadastro de produtos;
- listagem de todos os produtos;
- consulta de um produto por ID;
- substituição completa de um produto com `PUT`;
- atualização parcial de um produto com `PATCH`;
- exclusão de um produto;
- validação dos dados recebidos;
- respostas de erro com códigos `400` e `404`;
- testes de integração automatizados com HTTPie;
- relatório dos testes apresentado em uma tabela no terminal.

## Tecnologias utilizadas

- [Node.js](https://nodejs.org/);
- [NestJS](https://nestjs.com/);
- [TypeScript](https://www.typescriptlang.org/);
- [Python](https://www.python.org/);
- [HTTPie](https://httpie.io/cli);
- ambiente virtual Python (`venv`);
- Bash para os scripts de automação.

## Pré-requisitos

Antes de começar, verifique se o computador possui:

- Node.js 20 ou superior;
- npm;
- Python 3;
- suporte à criação de ambientes virtuais com `venv`;
- WSL/Ubuntu, Linux ou macOS para executar os scripts Bash.

Confira as versões no terminal:

```bash
node --version
npm --version
python3 --version
```

O projeto não instala NestJS nem HTTPie globalmente. As dependências do NestJS
ficam em `node_modules`, e o HTTPie é instalado dentro da pasta `.venv`.

> No Windows, recomenda-se executar o projeto pelo WSL/Ubuntu. Os scripts `.sh`
> não foram desenvolvidos para o Prompt de Comando ou PowerShell.

## Obtendo o projeto

### Opção 1: clonar o repositório

Substitua o endereço abaixo pelo endereço real do repositório no GitHub:

```bash
git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
cd NOME_DO_REPOSITORIO
```

### Opção 2: baixar pelo GitHub

1. Na página do repositório, clique em **Code**;
2. selecione **Download ZIP**;
3. descompacte o arquivo;
4. abra o terminal dentro da pasta descompactada.

## Abrindo com VS Code e WSL

No WSL/Ubuntu, entre na pasta do projeto e execute:

```bash
code .
```

No canto inferior esquerdo do VS Code deve aparecer `WSL: Ubuntu`. Depois, abra
o terminal integrado em **Terminal > New Terminal**.

Também é possível pressionar `F1` no VS Code, selecionar **WSL: Connect to WSL**
e abrir a pasta do projeto.

## Preparação do ambiente

Este procedimento é necessário somente na primeira execução ou depois de apagar
as pastas `node_modules` ou `.venv`.

### 1. Autorize a execução dos scripts

```bash
chmod +x scripts/preparar.sh scripts/executar-testes.sh
```

### 2. Prepare as dependências

```bash
./scripts/preparar.sh
```

O script realiza automaticamente as seguintes operações:

1. verifica se Node.js e Python estão disponíveis;
2. verifica se o Node.js possui uma versão compatível;
3. executa `npm install` para instalar as dependências locais do NestJS;
4. cria o ambiente virtual `.venv`;
5. instala o HTTPie dentro da `.venv`.

Ao final, deverá aparecer:

```text
Preparação concluída. Execute: ./scripts/executar-testes.sh
```

## Executando os testes automáticos

Depois de preparar o ambiente, execute:

```bash
./scripts/executar-testes.sh
```

Não é necessário ativar a `.venv` manualmente para executar esse script.

O processo automático:

1. compila o código TypeScript;
2. inicia a API NestJS na porta `3100`;
3. aguarda o servidor ficar disponível;
4. envia as requisições usando o HTTPie;
5. verifica os códigos de status e os corpos JSON;
6. apresenta os resultados em uma tabela;
7. encerra o servidor automaticamente.

Saída esperada:

```text
RELATÓRIO DOS TESTES AUTOMATIZADOS
Cliente: HTTPie | API: http://localhost:3100/api

┌────┬──────────────────────┬────────────────────────────────┬────────────┐
│ Nº │ Requisição           │ Verificação realizada          │ Resultado  │
├────┼──────────────────────┼────────────────────────────────┼────────────┤
│ 1  │ POST /produtos       │ Status 201 Created             │ ✓ APROVADO │
│ 2  │ POST /produtos       │ Corpo contém o produto criado  │ ✓ APROVADO │
│ 3  │ GET /produtos        │ Status 200 OK                  │ ✓ APROVADO │
│ 4  │ GET /produtos        │ Lista contém o produto criado  │ ✓ APROVADO │
│ 5  │ GET /produtos/:id    │ Status 200 OK                  │ ✓ APROVADO │
│ 6  │ GET /produtos/:id    │ Retorna o produto correto      │ ✓ APROVADO │
│ 7  │ PUT /produtos/:id    │ Status 200 OK                  │ ✓ APROVADO │
│ 8  │ PUT /produtos/:id    │ Substitui todos os dados       │ ✓ APROVADO │
│ 9  │ PATCH /produtos/:id  │ Status 200 OK                  │ ✓ APROVADO │
│ 10 │ PATCH /produtos/:id  │ Altera somente o campo enviado │ ✓ APROVADO │
│ 11 │ DELETE /produtos/:id │ Status 204 No Content          │ ✓ APROVADO │
│ 12 │ DELETE /produtos/:id │ Resposta não contém corpo      │ ✓ APROVADO │
│ 13 │ GET /produtos/:id    │ Excluído retorna 404 Not Found │ ✓ APROVADO │
│ 14 │ POST /produtos       │ Dados inválidos retornam 400   │ ✓ APROVADO │
└────┴──────────────────────┴────────────────────────────────┴────────────┘

RESUMO: 14 aprovados | 0 reprovados | 14 testes realizados
```

Se um teste falhar, a tabela mostrará `✗ REPROVADO`, o script será encerrado com
código de erro e o motivo será apresentado no terminal.

## Executando e testando manualmente

Os testes automáticos são a forma recomendada. Entretanto, também é possível
iniciar a API e enviar cada requisição manualmente.

### 1. Inicie o servidor

No primeiro terminal:

```bash
npm run start:dev
```

A API ficará disponível em:

```text
http://localhost:3000/api
```

### 2. Ative o ambiente virtual

Abra um segundo terminal na pasta do projeto:

```bash
source .venv/bin/activate
```

### 3. Envie as requisições com HTTPie

Cadastrar um produto:

```bash
http POST :3000/api/produtos \
  nome="Teclado mecânico" \
  preco:=249.90 \
  quantidade:=10
```

Listar os produtos:

```bash
http GET :3000/api/produtos
```

Consultar o produto de ID 1:

```bash
http GET :3000/api/produtos/1
```

Substituir todos os dados do produto:

```bash
http PUT :3000/api/produtos/1 \
  nome="Mouse sem fio" \
  preco:=159.90 \
  quantidade:=20
```

Alterar somente a quantidade:

```bash
http PATCH :3000/api/produtos/1 quantidade:=15
```

Excluir o produto:

```bash
http DELETE :3000/api/produtos/1
```

Quando terminar os testes manuais, pressione `Ctrl + C` no primeiro terminal
para encerrar o servidor. Para sair da `.venv`, execute:

```bash
deactivate
```

## Endpoints e códigos de status

| Método | Endpoint | Descrição | Status de sucesso |
| --- | --- | --- | --- |
| `POST` | `/api/produtos` | Cadastra um produto | `201 Created` |
| `GET` | `/api/produtos` | Lista todos os produtos | `200 OK` |
| `GET` | `/api/produtos/:id` | Consulta um produto por ID | `200 OK` |
| `PUT` | `/api/produtos/:id` | Substitui todos os dados | `200 OK` |
| `PATCH` | `/api/produtos/:id` | Altera somente os campos enviados | `200 OK` |
| `DELETE` | `/api/produtos/:id` | Exclui um produto | `204 No Content` |

Outras respostas possíveis:

| Status | Situação |
| --- | --- |
| `400 Bad Request` | Dados inválidos, campos desconhecidos ou ID em formato inválido |
| `404 Not Found` | Produto não encontrado |

## Formato do produto

Exemplo de produto retornado pela API:

```json
{
  "id": 1,
  "nome": "Teclado mecânico",
  "preco": 249.9,
  "quantidade": 10
}
```

Regras de validação:

- `nome`: texto obrigatório e não vazio;
- `preco`: número maior ou igual a `0.01`, com no máximo duas casas decimais;
- `quantidade`: número inteiro maior ou igual a zero;
- campos não definidos pela API são rejeitados.

## Estrutura do projeto

```text
atividade-nestjs-httpie/
├── scripts/
│   ├── executar-testes.sh
│   └── preparar.sh
├── src/
│   ├── produtos/
│   │   ├── dto/
│   │   │   ├── alterar-produto.dto.ts
│   │   │   ├── criar-produto.dto.ts
│   │   │   └── substituir-produto.dto.ts
│   │   ├── produto.interface.ts
│   │   ├── produtos.controller.ts
│   │   ├── produtos.module.ts
│   │   └── produtos.service.ts
│   ├── app.module.ts
│   └── main.ts
├── testes/
│   ├── requirements.txt
│   └── testar_api.py
├── .gitignore
├── nest-cli.json
├── package-lock.json
├── package.json
├── README.md
├── tsconfig.build.json
└── tsconfig.json
```

## Solução de problemas

### `Permission denied` ao executar um script

```bash
chmod +x scripts/preparar.sh scripts/executar-testes.sh
```

### Erro ao criar a `.venv` no Ubuntu/WSL

```bash
sudo apt update
sudo apt install python3-venv
```

Depois, execute novamente:

```bash
./scripts/preparar.sh
```

### Versão do Node.js incompatível

Confira a versão:

```bash
node --version
```

O projeto requer Node.js 20 ou superior. Depois de atualizar o Node.js, execute
novamente `./scripts/preparar.sh`.

### Ambiente ainda não preparado

Se aparecer a mensagem abaixo:

```text
Ambiente não preparado. Execute primeiro: ./scripts/preparar.sh
```

Execute:

```bash
./scripts/preparar.sh
```

### Porta 3100 ocupada

Feche qualquer outro programa que esteja utilizando a porta `3100` e execute
novamente `./scripts/executar-testes.sh`.

### Os testes não conseguem acessar o servidor

Consulte o arquivo `servidor-testes.log` na raiz do projeto. Ele contém as
mensagens geradas pelo NestJS durante a inicialização dos testes.