# Água Fácil — MVP

MVP web mobile-first para gerenciamento de produtos, clientes, pedidos e estoque, implementado com Python, Flask, HTML e CSS; JavaScript puro é usado apenas para as janelas de confirmação do navegador.

A aplicação segue a linha de base **Água Fácil — Documento de Requisitos do Sistema, versão 2.0 final, de 03/12/2026**. O armazenamento local usa SQLite, conforme a diretriz técnica apresentada na seção 7.2 do documento.

## 1. O que está implementado

| Requisito | Implementação no MVP |
|---|---|
| RF01–RF03 | Cadastro, consulta e edição de produtos; preço, estoque e estoque mínimo. |
| RF02 | Sinalização automática: “Necessita reposição” quando estoque ≤ mínimo; caso contrário, “Estoque suficiente”. |
| RF04–RF06 | Cadastro, consulta, busca por nome/telefone e edição de clientes; identificação de cadastros inativos. |
| RF07 | Lista de pedidos com identificador, cliente, data, total calculado pelos itens e status. |
| RF08–RF13 | Pedido com cliente ativo, um ou mais produtos, quantidades inteiras, conferência de preço/subtotal/total antes da confirmação, validação de estoque e preço histórico por item. |
| RF14 | Atualização do status na tela de pedidos; pedidos entregues podem ser corrigidos para outro status não cancelado. |
| RF15 | Cancelamento sem apagar o pedido; devolução de estoque feita uma única vez. |
| RF16 | Desativação de clientes e produtos, sem exclusão definitiva nem perda do histórico. |
| RNF01–RNF02 | Fluxos curtos e layout responsivo, com regras para telas a partir de 320 px. |
| RNF03 | Listagens paginadas (30 produtos/clientes e 25 pedidos por página), índices nos principais campos de busca/relacionamento e ausência de bibliotecas externas na interface. A meta de 2 s em 4G ainda precisa ser medida em ambiente real. |
| RNF04 | Persistência local em SQLite. |
| RNF05 | Sem login; registro leve de requisições em `acessos` para rastreabilidade. |
| RNF06 | Janelas de confirmação do navegador antes de criar, editar, desativar ou alterar/cancelar registros. |
| RNF07 | Pedido, itens e baixa do estoque dentro da mesma transação SQLite; falhas causam rollback. |
| RNF08 | Tipografia base de 16 px, controles de pelo menos 44 px, foco visível e paleta com contraste elevado. A conformidade WCAG 2.2 AA precisa de auditoria formal. |
| RNF09 | HTML/CSS/JavaScript sem dependências de interface; testar nas versões estáveis exigidas antes da publicação. |
| RNF10 | Sem imagens, fontes ou bibliotecas externas; interface enxuta. Medição real em aparelho de 2 GB ainda é necessária. |

### Regras históricas e transacionais

- O pedido guarda uma fotografia do nome e telefone do cliente no momento da venda.
- Cada item guarda uma fotografia do nome do produto, preço unitário e subtotal no momento da venda.
- A edição futura do cadastro não reescreve pedidos anteriores.
- As quantidades de linhas repetidas do mesmo produto são somadas para validar o estoque.
- A confirmação revalida cliente, produto, preço e estoque. Se o preço mudar depois da conferência, o sistema apresenta os valores atualizados e exige uma nova confirmação.
- O pedido, seus itens e a baixa do estoque são gravados na mesma transação (`BEGIN IMMEDIATE` / `COMMIT` / `ROLLBACK`).
- O cancelamento e a devolução de estoque são feitos na mesma transação. O status terminal “Cancelado” impede uma segunda devolução.
- Produtos e clientes são desativados, nunca excluídos fisicamente pela interface.

## 2. Requisitos para executar

- Python 3.10 ou superior.
- `pip`.
- Navegador moderno (Chrome recomendado).

## 3. Instalação

No terminal, entre na pasta do projeto:

```bash
cd agua-facil-mvp
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
# Bash / Zsh
source .venv/bin/activate

# Fish
source .venv/bin/activate.fish
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie a aplicação:

```bash
python run.py
```

Abra no navegador do computador ou celular:

```text
http://127.0.0.1:5000
```

Para acessar pelo celular na mesma rede Wi-Fi, inicie a aplicação no computador e abra `http://IP-LOCAL-DO-COMPUTADOR:5000` no celular. O endereço IP local deve ser consultado no próprio computador. Não exponha o servidor de desenvolvimento diretamente à internet.

## 4. Banco de dados

Na primeira inicialização, o banco é criado automaticamente em:

```text
instance/agua_facil.sqlite3
```

Para começar uma demonstração do zero, pare o servidor e remova esse arquivo. **Isso apaga os dados da demonstração.**

## 5. Testes automatizados

Com o ambiente virtual ativo:

```bash
pytest -q
```

Os testes cobrem criação de pedido, baixa de estoque, soma de linhas repetidas, quantidades inválidas, cancelamento idempotente, irreversibilidade do cancelamento, correção de status após entrega, preservação de histórico, pesquisa de clientes, registro de acessos, alteração de preço entre conferência e confirmação, rollback simulado, desativação e adição/remoção de linhas pelo servidor.

## 6. Estrutura

```text
agua-facil-mvp/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── routes.py
│   ├── services.py
│   ├── static/
│   │   ├── app.css
│   │   └── app.js
│   └── templates/
│       ├── base.html
│       ├── inicio.html
│       ├── clientes/
│       ├── pedidos/
│       └── produtos/
├── instance/
├── tests/
│   └── test_app.py
├── config.py
├── docs/
│   └── RASTREABILIDADE_REQUISITOS.md
├── requirements.txt
└── run.py
```

## 7. Limites e validações pendentes

Este é um MVP local de primeira versão, sem autenticação, conforme o requisito. Não é um serviço pronto para exposição pública na internet. Antes de considerar a primeira versão homologada, ainda é necessário:

1. Executar os testes automatizados em um ambiente com as dependências instaladas.
2. Validar os fluxos em 320, 360, 390, 768 e 1366 px e nos navegadores especificados pelo documento.
3. Fazer auditoria de acessibilidade WCAG 2.2 AA, inclusive teclado, leitor de tela e contraste medido.
4. Medir os tempos de resposta com 500 produtos, 1.000 clientes e 5.000 pedidos em Wi-Fi e 4G.
5. Medir o tamanho transferido e testar em smartphone de entrada com 2 GB de RAM.
6. Homologar a média de até cinco etapas por operação com o usuário final.

O servidor `run.py` usa o servidor de desenvolvimento do Flask, com modo de depuração desligado por padrão. Para habilitar depuração apenas durante desenvolvimento local, defina `AGUA_FACIL_DEBUG=1`. Uma implantação real deve usar servidor WSGI adequado e configuração de produção, sem alterar os comportamentos de negócio definidos nos requisitos.
