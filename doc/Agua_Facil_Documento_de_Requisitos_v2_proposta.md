# Água Fácil --- Documento de Requisitos do Sistema

**Versão:** 2.0 --- proposta para revisão\
**Data:** 01/12/2026\
**Tipo de documento:** Especificação de Requisitos de Software\
**Projeto:** Água Fácil

> **Situação deste documento:** proposta de reestruturação. Os valores
> identificados com `[DEFINIR/VALIDAR]` são parâmetros sugeridos e
> precisam de aprovação antes de serem considerados requisitos
> acordados.

------------------------------------------------------------------------

## 1. Apresentação do projeto

O Água Fácil é um sistema de gerenciamento de vendas destinado a
pequenos comerciantes que trabalham com a revenda de garrafões de água.

O sistema tem como finalidade apoiar o controle de produtos, clientes,
estoque e pedidos, permitindo organizar as atividades comerciais do
negócio.

### 1.1. Objetivo geral

Disponibilizar ao comerciante recursos para cadastrar e gerenciar
produtos e clientes, registrar pedidos, acompanhar seus status e
controlar a disponibilidade dos produtos em estoque.

### 1.2. Público-alvo

Pequenos comerciantes e revendedores de água que precisam organizar suas
vendas e acompanhar seus pedidos.

### 1.3. Escopo da primeira versão

A primeira versão do sistema contemplará:

-   Cadastro, consulta e edição de produtos.
-   Cadastro, consulta e edição de clientes.
-   Consulta da disponibilidade de estoque.
-   Sinalização de produtos que precisam de reposição.
-   Cadastro de pedidos vinculados a clientes.
-   Seleção de um ou mais produtos e suas respectivas quantidades.
-   Apresentação dos preços unitários, subtotais e valor total antes da
    confirmação do pedido.
-   Consulta dos pedidos cadastrados.
-   Acompanhamento e atualização do status dos pedidos.
-   Cancelamento de pedidos com tratamento da disponibilidade do
    estoque.
-   Preservação do histórico de pedidos, produtos e clientes
    relacionados.

### 1.4. Fora do escopo da primeira versão

Não fazem parte da primeira versão:

-   Integração com WhatsApp.
-   Emissão de notas fiscais.
-   Integração com sistemas de pagamento.
-   Gestão financeira completa.
-   Relatórios avançados e dashboards.
-   Controle de múltiplos estabelecimentos.
-   Aplicativo nativo para Android ou iOS.

Essas funcionalidades poderão ser avaliadas em versões futuras.

------------------------------------------------------------------------

## 2. Requisitos funcionais (RF)

Os requisitos funcionais descrevem os serviços e comportamentos que o
sistema deverá oferecer ao usuário.

### RF01 --- Cadastro de produtos

O sistema deverá permitir o cadastro de produtos com as seguintes
informações:

-   Nome do produto.
-   Preço de venda.
-   Quantidade disponível em estoque.
-   Quantidade mínima de estoque.

**Critério de aceitação:** após o cadastro, o produto deverá aparecer na
consulta de produtos e ficar disponível para seleção no cadastro de
pedidos, desde que esteja ativo.

### RF02 --- Consulta de produtos

O sistema deverá apresentar uma listagem de produtos contendo, no
mínimo:

-   Nome.
-   Preço de venda.
-   Quantidade disponível em estoque.
-   Quantidade mínima de estoque.
-   Situação de reposição.

**Critério de aceitação:** para cada produto, o sistema deverá comparar
a quantidade disponível em estoque com a quantidade mínima cadastrada.
Quando a quantidade disponível for menor ou igual à quantidade mínima,
deverá exibir a indicação **"Necessita reposição"**. Quando for maior,
deverá exibir **"Estoque suficiente"**.

### RF03 --- Edição de produtos

O sistema deverá permitir a alteração das informações de um produto
cadastrado.

**Critério de aceitação:** após a confirmação da edição, a consulta de
produtos deverá apresentar os dados atualizados. A alteração do preço de
venda não deverá modificar os preços registrados em pedidos anteriores.

### RF04 --- Cadastro de clientes

O sistema deverá permitir o cadastro de clientes com as seguintes
informações:

-   Nome.
-   Telefone.

**Critério de aceitação:** após o cadastro, o cliente deverá aparecer na
consulta de clientes e ficar disponível para seleção durante a criação
de pedidos, desde que esteja ativo.

### RF05 --- Consulta de clientes

O sistema deverá apresentar uma listagem dos clientes cadastrados,
contendo, no mínimo:

-   Nome.
-   Telefone.
-   Situação do cadastro.

**Critério de aceitação:** todo cliente cadastrado e não excluído do
histórico deverá poder ser localizado na listagem por seu nome ou
telefone. Clientes desativados deverão permanecer identificáveis e
apresentar a indicação **"Inativo"**, sem ficar disponíveis para novos
pedidos.

### RF06 --- Edição de clientes

O sistema deverá permitir a alteração das informações de clientes
cadastrados.

**Critério de aceitação:** após a confirmação da edição, a consulta de
clientes deverá apresentar os dados atualizados. A alteração dos dados
cadastrais não deverá modificar a identificação nem os dados históricos
dos pedidos já registrados.

### RF07 --- Consulta de pedidos

O sistema deverá permitir a consulta dos pedidos registrados.

A listagem deverá apresentar, no mínimo:

-   Número ou identificador do pedido.
-   Nome do cliente.
-   Data do pedido.
-   Valor total.
-   Status atual.

**Critério de aceitação:** cada pedido deverá aparecer na listagem com
os cinco dados especificados. O valor total apresentado deverá
corresponder à soma dos subtotais dos itens registrados no pedido.

### RF08 --- Cadastro de pedidos

O sistema deverá permitir o registro de um pedido associado a um cliente
previamente cadastrado e disponível.

O processo deverá permitir:

1.  Selecionar um cliente.
2.  Selecionar um ou mais produtos disponíveis.
3.  Informar a quantidade desejada de cada produto.
4.  Visualizar o preço unitário de cada produto.
5.  Visualizar o subtotal de cada item.
6.  Visualizar o valor total do pedido.
7.  Conferir as informações antes da confirmação.
8.  Confirmar o cadastro do pedido.

**Critério de aceitação:** após a confirmação, o pedido deverá
permanecer registrado com o cliente, a data, o status inicial, os
produtos, as quantidades e os preços unitários praticados no momento da
venda. Se o registro não puder ser concluído, o sistema não deverá
apresentar um pedido parcialmente cadastrado nem alterar parcialmente a
disponibilidade do estoque.

### RF09 --- Validação do cliente no pedido

O sistema deverá verificar se o cliente selecionado existe e está
disponível para a realização de novos pedidos.

Caso o cliente não esteja cadastrado ou esteja indisponível, o sistema
deverá informar que é necessário selecionar um cliente válido.

**Critério de aceitação:** o sistema não deverá permitir a confirmação
de um pedido sem um cliente existente e ativo.

### RF10 --- Validação dos produtos no pedido

O sistema deverá verificar se cada produto selecionado existe e está
disponível para a realização de novos pedidos.

**Critério de aceitação:** o sistema não deverá permitir a confirmação
de um pedido que contenha produto inexistente ou inativo. O usuário
deverá ser informado sobre o produto indisponível.

### RF11 --- Validação de quantidade e estoque

O sistema deverá verificar se as quantidades informadas são válidas e se
existe estoque suficiente para atender ao pedido.

Regras:

-   A quantidade deverá ser um número inteiro maior que zero.
-   A quantidade solicitada de cada produto, considerada a soma de suas
    ocorrências no mesmo pedido, não poderá ultrapassar a quantidade
    disponível.
-   O sistema deverá informar quando o estoque for insuficiente.
-   O estoque deverá ser atualizado após a confirmação bem-sucedida do
    pedido.

**Critério de aceitação:** o sistema não deverá confirmar pedidos com
quantidade igual a zero, negativa, não inteira ou superior ao estoque
disponível. Quando houver mais de uma linha para o mesmo produto, deverá
considerar a soma das quantidades dessas linhas. Após a confirmação, a
disponibilidade deverá ser reduzida pelas quantidades registradas.

### RF12 --- Cálculo automático dos valores

O sistema deverá calcular automaticamente os valores dos produtos
selecionados.

**Fórmulas:**

-   Subtotal do item = quantidade × preço unitário.
-   Valor total do pedido = soma dos subtotais dos itens.

**Critério de aceitação:** antes da confirmação, o usuário deverá
visualizar o preço unitário e o subtotal de cada item, além do valor
total do pedido. Os valores apresentados deverão corresponder às
fórmulas especificadas e aos preços praticados no momento da
confirmação.

### RF13 --- Armazenamento do preço praticado

O sistema deverá preservar o preço unitário de cada produto no momento
da realização do pedido.

**Critério de aceitação:** após a alteração do preço atual de um
produto, os pedidos registrados anteriormente deverão continuar
apresentando o preço unitário e os valores correspondentes à data de
cada venda.

### RF14 --- Atualização do status do pedido

O sistema deverá permitir que o usuário consulte e atualize o status de
cada pedido.

Os estados previstos para a primeira versão são:

-   Pendente.
-   Em preparação.
-   Saiu para entrega.
-   Entregue.
-   Cancelado.

**Critério de aceitação:** o usuário deverá conseguir selecionar um dos
estados previstos para um pedido não cancelado. Após a confirmação da
alteração, o novo status deverá aparecer na consulta de pedidos. Um
pedido cancelado deverá permanecer identificado como cancelado e não
poderá voltar a um estado anterior por meio da atualização comum de
status. **\[DEFINIR/VALIDAR\]** se serão permitidas outras transições
entre os estados não cancelados.

### RF15 --- Cancelamento e preservação do histórico

O sistema deverá permitir o cancelamento de pedidos sem remover seus
registros históricos.

Quando um pedido for cancelado, as quantidades anteriormente descontadas
do estoque deverão ser devolvidas à disponibilidade, respeitando a regra
de que a devolução ocorra uma única vez para cada pedido.

**Critério de aceitação:** após o cancelamento, o pedido deverá
continuar disponível para consulta com o status **"Cancelado"**. O
estoque deverá ser acrescido das quantidades dos itens do pedido uma
única vez. Uma nova tentativa de cancelar o mesmo pedido não deverá
devolver o estoque novamente.

### RF16 --- Preservação dos cadastros utilizados em pedidos

O sistema deverá impedir a exclusão definitiva de produtos e clientes
que estejam vinculados a pedidos registrados.

Quando necessário, deverá permitir a desativação desses cadastros.

**Critério de aceitação:** a desativação de um produto ou cliente não
deverá remover nem alterar os dados históricos dos pedidos relacionados.
Cadastros inativos não deverão ficar disponíveis para novos pedidos, mas
deverão continuar identificáveis na consulta do histórico.

------------------------------------------------------------------------

## 3. Requisitos não funcionais (RNF)

Os requisitos não funcionais definem atributos de qualidade e condições
de operação do sistema. Os valores propostos abaixo deverão ser
validados com o responsável pelo projeto antes da aprovação definitiva.

### RNF01 --- Usabilidade

O sistema deverá permitir que o usuário conclua as operações principais
sem depender de instruções externas.

**Critério de aceitação:** um usuário que conheça os dados necessários
deverá conseguir: - cadastrar um produto em até 5 etapas de interação; -
cadastrar um cliente em até 4 etapas de interação; - registrar um pedido
com um cliente e até 3 produtos em até 8 etapas de interação,
desconsiderando o tempo de digitação dos dados.

**Limites propostos:** `[DEFINIR/VALIDAR]` --- confirmar se a contagem
de etapas atende ao fluxo real da interface.

### RNF02 --- Responsividade

O sistema deverá permitir a utilização em smartphones e computadores,
sem perda de conteúdo ou de funcionalidades essenciais.

**Critério de aceitação:** as telas de cadastro, consulta e pedidos
deverão permanecer utilizáveis em larguras de viewport a partir de 320
pixels, sem rolagem horizontal da página. Em larguras de 320, 360, 390,
768 e 1366 pixels, os campos e controles principais deverão permanecer
visíveis e operáveis.

**Limite proposto:** 320 pixels como largura mínima de viewport.
`[DEFINIR/VALIDAR]`

### RNF03 --- Desempenho

O sistema deverá responder às operações usuais dentro de limites de
tempo definidos.

**Critério de aceitação:** em condições normais de operação, com até 500
produtos, 1.000 clientes e 5.000 pedidos registrados, 95% das consultas
e operações de cadastro, edição e atualização deverão apresentar
resposta em até 2 segundos. A abertura de uma listagem deverá apresentar
os primeiros resultados em até 2 segundos.

**Condições propostas:** `[DEFINIR/VALIDAR]` --- especificar ambiente de
execução, conexão de rede e dispositivo de referência para que a medição
seja reproduzível.

### RNF04 --- Persistência das informações

As informações confirmadas pelo usuário deverão permanecer disponíveis
após o encerramento e a reabertura do sistema.

**Critério de aceitação:** após cadastrar ou alterar um produto, cliente
ou pedido e encerrar normalmente a aplicação, os dados confirmados
deverão continuar disponíveis na próxima abertura. Uma operação não
confirmada não deverá ser apresentada como concluída.

### RNF05 --- Confidencialidade das informações

As informações comerciais e os dados pessoais dos clientes deverão ser
apresentados somente a pessoas autorizadas a utilizar o sistema.

**Critério de aceitação:** `[DEFINIR/VALIDAR]` --- definir se a primeira
versão terá autenticação individual, senha de acesso ou outro mecanismo
de restrição. Após a definição, o sistema deverá impedir o acesso às
informações por pessoas não autorizadas.

### RNF06 --- Proteção durante a utilização

O sistema deverá oferecer proteção adequada contra acesso acidental ou
uso indevido das operações disponíveis.

**Critério de aceitação:** ações que alterem ou cancelem registros
deverão exigir uma confirmação explícita do usuário antes de serem
efetivadas. Mensagens de erro não deverão apresentar senhas, credenciais
ou detalhes técnicos internos.

**Limite proposto:** confirmação explícita em 100% das operações de
cancelamento de pedidos e desativação de produtos ou clientes.
`[DEFINIR/VALIDAR]`

### RNF07 --- Confiabilidade das operações

O sistema deverá apresentar ao usuário resultados coerentes com o estado
efetivo das operações realizadas.

**Critério de aceitação:** em caso de falha durante o registro de um
pedido, o sistema deverá informar que o pedido não foi concluído. Não
deverá existir pedido incompleto apresentado como confirmado, nem
alteração parcial da disponibilidade de estoque decorrente dessa
tentativa.

### RNF08 --- Acessibilidade e legibilidade

As informações e os controles deverão ser legíveis e operáveis em telas
pequenas, inclusive por usuários com limitações de visão ou precisão de
toque.

**Critério de aceitação:** textos comuns deverão possuir tamanho mínimo
de 14 pixels; textos essenciais de formulários e botões, mínimo de 16
pixels; controles interativos deverão possuir área de toque mínima de 44
× 44 pixels; textos e controles deverão manter contraste mínimo de
4,5:1, exceto elementos aos quais a referência de acessibilidade
aplicável permita outro limite.

**Referência proposta:** WCAG 2.2 nível AA para contraste e princípios
aplicáveis de acessibilidade. `[DEFINIR/VALIDAR]`

### RNF09 --- Compatibilidade

O sistema deverá funcionar nas versões de navegadores definidas para a
primeira versão.

**Critério de aceitação:** as operações principais deverão funcionar nas
duas versões estáveis mais recentes, na data de publicação de cada
versão do sistema, dos seguintes navegadores: - Google Chrome para
Android; - Safari para iOS; - Google Chrome para desktop; - Mozilla
Firefox para desktop.

**Condição proposta:** `[DEFINIR/VALIDAR]` --- confirmar se todos os
navegadores listados serão efetivamente suportados e se haverá
necessidade de incluir outros.

### RNF10 --- Eficiência no uso de recursos

O sistema deverá manter o uso de recursos compatível com dispositivos
móveis de entrada e conexões de internet comuns.

**Critério de aceitação:** em um dispositivo de referência com 2 GB de
memória RAM, a interface deverá permitir a realização dos fluxos
principais sem encerramentos inesperados. A transferência inicial da
interface, desconsiderados conteúdos variáveis e imagens externas,
deverá ser de até 1 MB.

**Condições propostas:** `[DEFINIR/VALIDAR]` --- definir dispositivo de
referência, condições de rede e método de medição do tamanho
transferido.

------------------------------------------------------------------------

## 4. Regras de negócio (RN)

As regras de negócio definem condições que deverão ser respeitadas
independentemente da forma como o sistema for implementado.

  -----------------------------------------------------------------------
  Código                              Regra
  ----------------------------------- -----------------------------------
  RN01                                Todo pedido deverá estar associado
                                      a um cliente cadastrado e ativo.

  RN02                                Todo item de pedido deverá estar
                                      associado a um produto cadastrado e
                                      ativo no momento da confirmação do
                                      pedido.

  RN03                                A quantidade solicitada deverá ser
                                      um número inteiro maior que zero.

  RN04                                A quantidade total solicitada de um
                                      produto em um pedido não poderá
                                      ultrapassar sua disponibilidade em
                                      estoque.

  RN05                                O preço unitário registrado no
                                      pedido deverá corresponder ao preço
                                      praticado no momento da venda.

  RN06                                O subtotal de cada item deverá
                                      corresponder à multiplicação da
                                      quantidade pelo preço unitário.

  RN07                                O valor total do pedido deverá
                                      corresponder à soma dos subtotais
                                      de seus itens.

  RN08                                O pedido deverá receber
                                      automaticamente a data de seu
                                      registro.

  RN09                                O pedido deverá receber
                                      automaticamente o status inicial
                                      definido para o sistema:
                                      **Pendente**.

  RN10                                Pedidos cancelados deverão
                                      preservar seus registros e
                                      informações históricas.

  RN11                                Produtos e clientes vinculados a
                                      pedidos anteriores não deverão ser
                                      excluídos definitivamente.

  RN12                                O estoque deverá ser atualizado de
                                      maneira consistente após a
                                      confirmação ou o cancelamento de um
                                      pedido. A devolução decorrente de
                                      um cancelamento deverá ocorrer uma
                                      única vez.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 5. Fluxo principal de utilização

O fluxo esperado para a utilização do Água Fácil será:

1.  O usuário acessa o sistema.
2.  Cadastra os produtos comercializados.
3.  Cadastra os clientes.
4.  Consulta ou edita informações de produtos e clientes.
5.  Consulta a disponibilidade dos produtos e identifica aqueles que
    precisam de reposição.
6.  Acessa a seção de pedidos.
7.  Consulta os pedidos existentes e seus respectivos status.
8.  Inicia o cadastro de um novo pedido.
9.  Seleciona um cliente ativo.
10. Seleciona um ou mais produtos ativos.
11. Informa as quantidades desejadas.
12. O sistema verifica a disponibilidade do estoque.
13. O sistema apresenta os preços unitários, os subtotais e o valor
    total.
14. O usuário confere as informações.
15. O usuário confirma o cadastro do pedido.
16. O sistema registra o pedido e atualiza a disponibilidade do estoque.
17. O usuário consulta e atualiza o status do pedido até sua conclusão,
    ou realiza seu cancelamento quando necessário.

------------------------------------------------------------------------

## 6. Critérios gerais de aceite da primeira versão

A primeira versão do Água Fácil será considerada aceita quando:

-   [ ] For possível cadastrar, consultar e editar produtos.
-   [ ] A consulta de produtos apresentar nome, preço, estoque, estoque
    mínimo e situação de reposição.
-   [ ] Produtos com estoque menor ou igual ao mínimo forem sinalizados
    como **"Necessita reposição"**.
-   [ ] For possível cadastrar, consultar e editar clientes.
-   [ ] A consulta de clientes apresentar nome, telefone e situação do
    cadastro.
-   [ ] For possível visualizar pedidos com número, cliente, data, valor
    total e status.
-   [ ] For possível selecionar um cliente e um ou mais produtos para um
    pedido.
-   [ ] O sistema impedir pedidos sem cliente válido ou com produtos
    indisponíveis.
-   [ ] O sistema impedir quantidades inválidas ou superiores ao estoque
    disponível.
-   [ ] O sistema apresentar preços unitários, subtotais e total antes
    da confirmação.
-   [ ] O sistema preservar os preços praticados nos pedidos anteriores.
-   [ ] O pedido, seus itens e a atualização do estoque serem concluídos
    de forma consistente.
-   [ ] O usuário conseguir consultar e atualizar o status dos pedidos.
-   [ ] O cancelamento preservar o histórico e devolver o estoque uma
    única vez.
-   [ ] Produtos e clientes relacionados a pedidos anteriores poderem
    ser desativados sem perda do histórico.
-   [ ] Os critérios de aceitação dos RNFs aprovados serem atendidos.

------------------------------------------------------------------------

## 7. Itens movidos para o futuro Documento de Desenho/Arquitetura

Os itens abaixo foram retirados desta especificação por descreverem
decisões de solução, estrutura interna ou tecnologia, e não necessidades
observáveis do usuário. Devem ser preservados para análise na etapa de
desenho técnico.

### 7.1. Modelo de dados previsto

A versão anterior descrevia quatro entidades:

-   **Produtos:** identificador, nome, preço, quantidade em estoque,
    quantidade mínima e situação de atividade.
-   **Clientes:** identificador, nome, telefone e situação de atividade.
-   **Pedidos:** identificador, referência ao cliente, data, status e
    situação de atividade.
-   **Itens do pedido:** identificador, referência ao pedido, referência
    ao produto, quantidade e preço unitário praticado.

Relacionamentos previstos:

-   Um cliente poderá possuir vários pedidos.
-   Cada pedido pertencerá a um único cliente.
-   Um pedido poderá possuir vários itens.
-   Um produto poderá aparecer em vários itens de pedidos.
-   Cada item pertencerá a um pedido e fará referência a um produto.

### 7.2. Tecnologia de armazenamento

A versão anterior previa o uso de **SQLite** para persistência das
informações na primeira versão.

### 7.3. Organização interna da aplicação

A versão anterior previa a separação do código em responsabilidades de:

-   rotas e tratamento das requisições;
-   acesso e operações sobre os dados;
-   apresentação das páginas.

Essa organização deverá ser avaliada no documento de
desenho/arquitetura, sem constituir requisito funcional do usuário.

### 7.4. Integridade e segurança na implementação

A versão anterior mencionava:

-   integridade referencial entre produtos, clientes, pedidos e itens;
-   consultas parametrizadas;
-   prevenção de injeção de SQL;
-   validação de dados recebidos dos formulários;
-   mecanismos transacionais de confirmação e reversão de operações.

Esses mecanismos não são especificados aqui como solução técnica
obrigatória. O comportamento esperado para o usuário permanece descrito
nos RF08, RF09, RF10, RF11, RF15 e nas regras de negócio
correspondentes: não confirmar pedidos inválidos ou incompletos,
preservar o histórico e manter o estoque consistente.

### 7.5. Observações para a etapa de desenho

A etapa de desenho/arquitetura deverá avaliar como atender aos
requisitos aprovados, incluindo persistência, relacionamentos,
preservação histórica, atualização de estoque, segurança e organização
interna. As escolhas técnicas deverão respeitar o escopo enxuto da
primeira versão.

------------------------------------------------------------------------

## 8. Histórico e controle de revisão

  -----------------------------------------------------------------------
  Versão                  Data                    Descrição
  ----------------------- ----------------------- -----------------------
  1.0                     23/11/2026              Documento original de
                                                  requisitos.

  2.0 --- proposta        01/12/2026              Reestruturação para
                                                  concentrar a
                                                  especificação no
                                                  comportamento do
                                                  produto, separar
                                                  requisitos funcionais e
                                                  atributos de qualidade,
                                                  explicitar critérios de
                                                  aceitação e transferir
                                                  detalhes técnicos para
                                                  o futuro documento de
                                                  desenho/arquitetura.
  -----------------------------------------------------------------------

**Observação:** esta versão 2.0 é uma proposta para revisão humana. Os
itens marcados com `[DEFINIR/VALIDAR]` e as decisões de transição de
status precisam ser discutidos antes da aprovação como linha de base dos
requisitos.
