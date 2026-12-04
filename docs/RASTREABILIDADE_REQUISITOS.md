# Rastreabilidade — Água Fácil MVP

Referência: Documento de Requisitos do Sistema Água Fácil, versão 2.0 final, 03/12/2026.

## Requisitos funcionais

| Requisito | Evidência no MVP |
|---|---|
| RF01 — Cadastro de Produtos | `app/routes.py` (`novo_produto`), `app/templates/produtos/formulario.html`; nome, preço, estoque e estoque mínimo obrigatórios. |
| RF02 — Consulta de Produtos | `listar_produtos`; mostra preço, estoque, mínimo e a situação calculada por `estoque <= estoque_minimo`. |
| RF03 — Edição de Produtos | `editar_produto`; histórico de preço preservado em `itens_pedido.preco_unitario_centavos`. |
| RF04 — Cadastro de Clientes | `novo_cliente`; nome e telefone obrigatórios. |
| RF05 — Consulta de Clientes | `listar_clientes`; exibe ativos/inativos e busca por nome ou telefone. |
| RF06 — Edição de Clientes | `editar_cliente`; pedidos guardam nome e telefone em campos de fotografia histórica. |
| RF07 — Consulta de Pedidos | `listar_pedidos`; identificador, cliente, data, total derivado dos itens e status. Listagem paginada. |
| RF08 — Cadastro de Pedidos | `novo_pedido`, `confirmar_pedido`, `prepare_order`, `persist_order`; fluxo de seleção, adição/remoção de linhas no servidor, conferência e confirmação. |
| RF09 — Validação do Cliente no Pedido | `prepare_order` e nova validação dentro da transação; exige cliente ativo. |
| RF10 — Validação dos Produtos no Pedido | `prepare_order` e nova validação dentro da transação; exige produtos ativos. |
| RF11 — Validação de Quantidade e Estoque | `read_order_lines`, `prepare_order` e `persist_order`; inteiros positivos, soma de linhas repetidas e baixa condicional. |
| RF12 — Cálculo Automático dos Valores | `prepare_order`; subtotal por item e total apresentados em `pedidos/revisar.html` antes da confirmação. |
| RF13 — Armazenamento do Preço Praticado | `itens_pedido.preco_unitario_centavos` registra o preço da venda, sem depender do preço atual do produto. |
| RF14 — Atualização do Status do Pedido | `atualizar_status_pedido` e `change_order_status`; permite corrigir pedidos entregues, com confirmação no formulário. |
| RF15 — Cancelamento e Preservação do Histórico | `change_order_status`; cancelamento e devolução agrupada por produto na mesma transação; status Cancelado é terminal. |
| RF16 — Preservação dos Cadastros Utilizados | Interface oferece desativação, sem exclusão física; chaves estrangeiras usam `ON DELETE RESTRICT`. |

## Requisitos não funcionais

| Requisito | Atendimento previsto e situação de validação |
|---|---|
| RNF01 — Usabilidade | Formulários concentrados e fluxo de pedido em seleção → conferência → confirmação. A média de até cinco etapas precisa de homologação prática com o usuário final. |
| RNF02 — Responsividade | CSS adaptável com pontos de quebra em 820, 600 e 360 px; layout projetado para 320 px ou mais. A verificação visual nos cinco viewports definidos ainda precisa ser feita em navegador. |
| RNF03 — Desempenho | Listagens paginadas, índices em relacionamentos/ordenação e consultas SQL parametrizadas. A meta de 95% em até 2 s com a massa definida e em 4G ainda precisa de benchmark real. |
| RNF04 — Persistência | SQLite em `instance/agua_facil.sqlite3`, criado automaticamente na primeira inicialização. |
| RNF05 — Acesso e Rastreabilidade | Sem login; `before_request` registra requisições não estáticas na tabela `acessos`. |
| RNF06 — Proteção Contra Ações Acidentais | Formulários de criação, edição, desativação, confirmação de pedido e atualização/cancelamento de status usam `window.confirm()` com mensagem iniciada por “Tem certeza?”. |
| RNF07 — Confiabilidade | Pedido, itens e baixa de estoque na mesma conexão e transação (`BEGIN IMMEDIATE`, `COMMIT`, `ROLLBACK`); há teste automatizado que simula falha após início da gravação. |
| RNF08 — Acessibilidade e Legibilidade | CSS define texto comum a partir de 14 px, campos/botões com pelo menos 44 px, contraste alto e indicador de foco. Auditoria WCAG 2.2 AA com teclado/leitor de tela ainda pendente. |
| RNF09 — Compatibilidade | Interface sem framework ou recursos experimentais; Chrome, Brave, Safari e Firefox nas versões exigidas ainda precisam de teste prático. |
| RNF10 — Eficiência de Recursos | Sem fontes, imagens, bibliotecas ou chamadas externas; CSS e JavaScript locais e pequenos. Teste no smartphone de 2 GB e medição formal de transferência ainda pendentes. |

## Regras de negócio

| Regra | Como é aplicada |
|---|---|
| RN01 | `prepare_order` exige cliente existente e ativo. |
| RN02 | Cada produto é consultado como ativo na prévia e novamente dentro da transação. |
| RN03 | A quantidade é convertida em inteiro e precisa ser maior que zero. |
| RN04 | `prepare_order` soma as quantidades de todas as linhas por produto; `persist_order` repete a validação dentro da transação. |
| RN05 | O preço em centavos é copiado para o item do pedido no registro da venda. |
| RN06 | Subtotal é `quantidade * preco_unitario_centavos`. |
| RN07 | Total é a soma dos subtotais dos itens. |
| RN08 | `db.now_iso()` atribui data e hora automaticamente no fuso `America/Belem`. |
| RN09 | O pedido é criado com status `Em aberto`. |
| RN10 | Cancelar muda o status sem apagar pedido ou itens. |
| RN11 | Não há rota de exclusão definitiva; cadastros podem ser desativados. |
| RN12 | Baixa e devolução acontecem em transações; a devolução só ocorre quando a transição para Cancelado é realizada pela primeira vez. |

## Testes automatizados incluídos

`tests/test_app.py` cobre: pedido válido e baixa de estoque; preço histórico; soma de linhas repetidas; quantidades inválidas; cancelamento e devolução única; bloqueio de retorno de pedido cancelado; correção de status após Entregue; preservação de dados históricos após edições; busca de clientes; log de acessos; alteração de preço após conferência; bloqueio de cliente inativo; rollback simulado durante a gravação de itens; preservação dos registros desativados.

**Limitação desta entrega:** a sintaxe Python, a sintaxe Jinja e a sintaxe JavaScript foram verificadas no ambiente de geração. A suíte `pytest` não foi executada porque Flask não estava instalado no ambiente e não havia conectividade de rede para instalar as dependências. Execute `pip install -r requirements.txt` e `pytest -q` no ambiente local.
