# Água Fácil — Documento de Requisitos do Sistema

**Versão:** 2.0 (Final — Linha de Base Aprovada)  
**Data:** 03/12/2026  
**Tipo de documento:** Especificação de Requisitos de Software  
**Projeto:** Água Fácil  
**Situação do documento:** Versão consolidada com as definições de escopo, regras de negócio, critérios de aceitação e atributos de qualidade acordados para a primeira versão do sistema.

---

## 1. Apresentação e Escopo do Projeto

O Água Fácil é um sistema web de gerenciamento de vendas concebido para apoiar pequenos comerciantes que atuam na revenda de garrafões de água. A especificação a seguir concentra-se exclusivamente no comportamento observável do produto e nos atributos de qualidade esperados na operação diária, mantendo decisões de arquitetura, estrutura de dados e tecnologia isoladas para a etapa de desenho técnico.

### 1.1. Objetivo Geral

Disponibilizar ao comerciante recursos objetivos para cadastrar e gerenciar produtos e clientes, registrar pedidos, acompanhar e atualizar seus status e controlar a disponibilidade dos itens em estoque.

### 1.2. Público-Alvo

O sistema destina-se a pequenos comerciantes e revendedores de água que operam diretamente o atendimento e as entregas e necessitam organizar suas vendas e acompanhar pedidos pelo celular ou computador.

### 1.3. Escopo da Primeira Versão

A primeira versão do Água Fácil contempla as operações essenciais do ciclo de vendas e controle de estoque, garantindo a integridade do histórico comercial. Estão incluídas nesta entrega:

- Cadastro, consulta e edição de produtos.
- Cadastro, consulta e edição de clientes.
- Consulta da disponibilidade atual de estoque.
- Sinalização automática de produtos que necessitam de reposição.
- Cadastro de pedidos vinculados a clientes ativos.
- Seleção de um ou mais produtos disponíveis e suas respectivas quantidades.
- Apresentação dos preços unitários, subtotais por item e valor total antes da confirmação do pedido.
- Consulta dos pedidos registrados.
- Acompanhamento e atualização do status dos pedidos diretamente na tela de pedidos.
- Cancelamento de pedidos com devolução única das quantidades ao estoque.
- Preservação do histórico de pedidos, produtos e clientes relacionados.

### 1.4. Fora do Escopo da Primeira Versão

Para manter o projeto enxuto e adequado a uma entrega inicial controlada, as funcionalidades listadas abaixo não fazem parte da primeira versão, podendo ser avaliadas em ciclos futuros:

- Integração com WhatsApp.
- Emissão de notas fiscais.
- Integração com sistemas ou meios de pagamento.
- Gestão financeira completa.
- Relatórios avançados e painéis analíticos (dashboards).
- Controle de múltiplos estabelecimentos.
- Aplicativo nativo para Android ou iOS.

---

## 2. Requisitos Funcionais (RF)

Os requisitos funcionais estabelecem os serviços, validações e comportamentos que o sistema deve oferecer ao usuário durante a operação.

### RF01 — Cadastro de Produtos

O sistema deverá permitir o cadastro de produtos com as informações necessárias para controle comercial e de estoque. Os campos obrigatórios para o registro são:

- Nome do produto.
- Preço de venda.
- Quantidade disponível em estoque.
- Quantidade mínima de estoque.

**Critério de aceitação:** Após a confirmação do cadastro, o produto deverá aparecer na consulta de produtos e ficar disponível para seleção no cadastro de pedidos, desde que esteja ativo.

### RF02 — Consulta de Produtos

O sistema deverá apresentar uma listagem de produtos que permita ao comerciante visualizar rapidamente a disponibilidade e a necessidade de reposição. A listagem deverá conter, no mínimo:

- Nome.
- Preço de venda.
- Quantidade disponível em estoque.
- Quantidade mínima de estoque.
- Situação de reposição.

**Critério de aceitação:** Para cada produto, o sistema deverá comparar a quantidade disponível em estoque com a quantidade mínima cadastrada. Quando a quantidade disponível for menor ou igual à quantidade mínima, deverá exibir a indicação "Necessita reposição". Quando for maior, deverá exibir "Estoque suficiente".

### RF03 — Edição de Produtos

O sistema deverá permitir a alteração das informações de um produto cadastrado para refletir mudanças de nome, preço ou níveis de estoque.

**Critério de aceitação:** Após a confirmação da edição, a consulta de produtos deverá apresentar os dados atualizados. A alteração do preço de venda não deverá modificar os preços registrados em pedidos anteriores.

### RF04 — Cadastro de Clientes

O sistema deverá permitir o cadastro de clientes com os dados básicos de identificação e contato necessários para o atendimento. Os campos previstos são:

- Nome.
- Telefone.

**Critério de aceitação:** Após a confirmação do cadastro, o cliente deverá aparecer na consulta de clientes e ficar disponível para seleção durante a criação de pedidos, desde que esteja ativo.

### RF05 — Consulta de Clientes

O sistema deverá apresentar uma listagem dos clientes cadastrados para localização rápida durante o atendimento. A listagem deverá conter, no mínimo:

- Nome.
- Telefone.
- Situação do cadastro.

**Critério de aceitação:** Todo cliente cadastrado e não excluído do histórico deverá poder ser localizado na listagem por seu nome ou telefone. Clientes desativados deverão permanecer identificáveis e apresentar a indicação "Inativo", sem ficar disponíveis para novos pedidos.

### RF06 — Edição de Clientes

O sistema deverá permitir a alteração das informações de clientes cadastrados sempre que houver atualização de nome ou telefone.

**Critério de aceitação:** Após a confirmação da edição, a consulta de clientes deverá apresentar os dados atualizados. A alteração dos dados cadastrais não deverá modificar a identificação nem os dados históricos dos pedidos já registrados.

### RF07 — Consulta de Pedidos

O sistema deverá permitir a consulta dos pedidos registrados para acompanhamento operacional das vendas e entregas. A listagem deverá apresentar, no mínimo:

- Número ou identificador do pedido.
- Nome do cliente.
- Data do pedido.
- Valor total.
- Status atual.

**Critério de aceitação:** Cada pedido deverá aparecer na listagem com os cinco dados especificados. O valor total apresentado deverá corresponder à soma dos subtotais dos itens registrados no pedido.

### RF08 — Cadastro de Pedidos

O sistema deverá permitir o registro de um pedido associado a um cliente previamente cadastrado e disponível, conduzindo o usuário por etapas claras de conferência antes da efetivação. O processo deverá permitir:

1. Selecionar um cliente.
2. Selecionar um ou mais produtos disponíveis.
3. Informar a quantidade desejada de cada produto.
4. Visualizar o preço unitário de cada produto.
5. Visualizar o subtotal de cada item.
6. Visualizar o valor total do pedido.
7. Conferir as informações antes da confirmação.
8. Confirmar o cadastro do pedido.

**Critério de aceitação:** Após a confirmação, o pedido deverá permanecer registrado com o cliente, a data, o status inicial (Em aberto), os produtos, as quantidades e os preços unitários praticados no momento da venda. Se o registro não puder ser concluído, o sistema não deverá apresentar um pedido parcialmente cadastrado nem alterar parcialmente a disponibilidade do estoque.

### RF09 — Validação do Cliente no Pedido

O sistema deverá verificar se o cliente selecionado existe e está disponível para a realização de novos pedidos. Caso o cliente não esteja cadastrado ou esteja indisponível, o sistema deverá informar que é necessário selecionar um cliente válido.

**Critério de aceitação:** O sistema não deverá permitir a confirmação de um pedido sem um cliente existente e ativo.

### RF10 — Validação dos Produtos no Pedido

O sistema deverá verificar se cada produto selecionado existe e está disponível para a realização de novos pedidos.

**Critério de aceitação:** O sistema não deverá permitir a confirmação de um pedido que contenha produto inexistente ou inativo. O usuário deverá ser informado sobre qual produto está indisponível.

### RF11 — Validação de Quantidade e Estoque

O sistema deverá verificar se as quantidades informadas são válidas e se existe estoque suficiente para atender ao pedido, respeitando as seguintes condições:

- A quantidade deverá ser um número inteiro maior que zero.
- A quantidade solicitada de cada produto, considerada a soma de suas ocorrências no mesmo pedido, não poderá ultrapassar a quantidade disponível.
- O sistema deverá informar quando o estoque for insuficiente.
- O estoque deverá ser atualizado após a confirmação bem-sucedida do pedido.

**Critério de aceitação:** O sistema não deverá confirmar pedidos com quantidade igual a zero, negativa, não inteira ou superior ao estoque disponível. Quando houver mais de uma linha para o mesmo produto, deverá considerar a soma das quantidades dessas linhas. Após a confirmação, a disponibilidade deverá ser reduzida pelas quantidades registradas.

### RF12 — Cálculo Automático dos Valores

O sistema deverá calcular automaticamente os valores dos produtos selecionados com base nas seguintes fórmulas:

- Subtotal do item = quantidade × preço unitário.
- Valor total do pedido = soma dos subtotais dos itens.

**Critério de aceitação:** Antes da confirmação, o usuário deverá visualizar o preço unitário e o subtotal de cada item, além do valor total do pedido. Os valores apresentados deverão corresponder às fórmulas especificadas e aos preços praticados no momento da confirmação.

### RF13 — Armazenamento do Preço Praticado

O sistema deverá preservar o preço unitário de cada produto no momento da realização do pedido, garantindo a fidelidade financeira do histórico.

**Critério de aceitação:** Após a alteração do preço atual de um produto, os pedidos registrados anteriormente deverão continuar apresentando o preço unitário e os valores correspondentes à data de cada venda.

### RF14 — Atualização do Status do Pedido

O sistema deverá permitir que o usuário consulte e atualize o status de cada pedido diretamente na tela de pedidos. Os estados previstos para a primeira versão são:

- Em aberto (status inicial do pedido recém-registrado).
- Em preparação.
- Saiu para entrega.
- Entregue.
- Cancelado.

**Critério de aceitação:** O usuário deverá conseguir alterar o status de qualquer pedido não cancelado diretamente na tela de pedidos, inclusive corrigindo um pedido marcado como Entregue para outro estado não cancelado em caso de erro operacional. Toda alteração de status deverá exibir uma janela de confirmação explícita antes de ser efetivada. Após a confirmação, o novo status deverá aparecer imediatamente na consulta de pedidos. Um pedido Cancelado deverá permanecer identificado como cancelado e não poderá retornar a um estado anterior.

### RF15 — Cancelamento e Preservação do Histórico

O sistema deverá permitir o cancelamento de pedidos sem remover seus registros históricos. Quando um pedido for cancelado, as quantidades anteriormente descontadas do estoque deverão ser devolvidas à disponibilidade, respeitando a regra de que a devolução ocorra uma única vez para cada pedido.

**Critério de aceitação:** Após a confirmação do cancelamento, o pedido deverá continuar disponível para consulta com o status "Cancelado". O estoque deverá ser acrescido das quantidades dos itens do pedido uma única vez. Uma nova tentativa de cancelar o mesmo pedido não deverá devolver o estoque novamente.

### RF16 — Preservação dos Cadastros Utilizados em Pedidos

O sistema deverá impedir a exclusão definitiva de produtos e clientes que estejam vinculados a pedidos registrados. Quando necessário, deverá permitir a desativação desses cadastros.

**Critério de aceitação:** A desativação de um produto ou cliente não deverá remover nem alterar os dados históricos dos pedidos relacionados. Cadastros inativos não deverão ficar disponíveis para novos pedidos, mas deverão continuar identificáveis na consulta do histórico.

---

## 3. Requisitos Não Funcionais (RNF)

Os requisitos não funcionais definem os atributos de qualidade, desempenho, usabilidade, acessibilidade e condições operacionais acordados para a primeira versão.

### RNF01 — Usabilidade

O sistema deverá permitir que o usuário conclua as operações principais de forma ágil e sem depender de instruções externas.

**Critério de aceitação:** Um usuário que conheça os dados necessários deverá conseguir concluir cada operação principal — cadastro de produto, cadastro de cliente e registro de pedido — em uma média de até 5 etapas de interação por operação (desconsiderando o tempo de digitação dos dados), devendo o fluxo exato de passos ser mapeado e validado na prática com o usuário final durante a homologação.

### RNF02 — Responsividade

O sistema deverá adaptar-se a qualquer tipo de aparelho utilizado pelo comerciante, incluindo smartphones de telas pequenas, tablets e computadores, sem perda de conteúdo ou de funcionalidades essenciais.

**Critério de aceitação:** As telas de cadastro, consulta e pedidos deverão permanecer utilizáveis em larguras de viewport a partir de 320 pixels até telas de computador, sem rolagem horizontal da página. Em larguras de 320, 360, 390, 768 e 1366 pixels, todos os campos e controles principais deverão permanecer visíveis e operáveis.

### RNF03 — Desempenho

O sistema deverá responder às operações usuais dentro de limites de tempo compatíveis com a rotina de atendimento e entregas externas.

**Critério de aceitação:** Em condições normais de operação, com até 500 produtos, 1.000 clientes e 5.000 pedidos registrados, 95% das consultas e operações de cadastro, edição e atualização deverão apresentar resposta em até 2 segundos, incluindo a exibição dos primeiros resultados ao abrir uma listagem. O cumprimento desse limite deverá ser verificado tanto em rede Wi-Fi quanto, principalmente, em conexão móvel 4G em uso externo (rua).

### RNF04 — Persistência das Informações

As informações confirmadas pelo usuário deverão permanecer disponíveis após o encerramento e a reabertura do sistema.

**Critério de aceitação:** Após cadastrar ou alterar um produto, cliente ou pedido e encerrar normalmente a aplicação, os dados confirmados deverão continuar disponíveis na próxima abertura. Uma operação não confirmada não deverá ser apresentada como concluída.

### RNF05 — Acesso e Rastreabilidade

Na primeira versão, o sistema será utilizado exclusivamente pelo proprietário em seu próprio dispositivo móvel, dispensando tela de login ou senha de acesso, mas mantendo registro de rastreabilidade dos acessos realizados.

**Critério de aceitação:** O acesso às funcionalidades da primeira versão deverá ocorrer diretamente, sem exigência de autenticação por senha. O sistema deverá registrar o histórico de acessos para fins de rastreabilidade, desde que esse registro não introduza lentidão perceptível nem degrade o tempo de resposta definido no RNF03 durante o uso em dispositivos móveis.

### RNF06 — Proteção Contra Ações Acidentais

O sistema deverá oferecer proteção explícita contra alterações ou cancelamentos involuntários de registros comerciais durante o uso em telas móveis.

**Critério de aceitação:** 100% das operações que criem, alterem, desativem ou cancelem registros (produtos, clientes e pedidos, incluindo alterações de status) deverão exibir uma confirmação explícita ("Tem certeza?") antes de efetivar a mudança. Mensagens de erro apresentadas na interface não deverão expor credenciais ou detalhes técnicos internos.

### RNF07 — Confiabilidade das Operações

O sistema deverá apresentar ao usuário resultados coerentes com o estado efetivo das operações realizadas.

**Critério de aceitação:** Em caso de falha durante o registro de um pedido, o sistema deverá informar que o pedido não foi concluído. Não deverá existir pedido incompleto apresentado como confirmado, nem alteração parcial da disponibilidade de estoque decorrente dessa tentativa.

### RNF08 — Acessibilidade e Legibilidade

As informações e os controles deverão ser legíveis e operáveis em telas pequenas e em ambientes externos com alta luminosidade, inclusive por usuários com limitações de visão ou precisão de toque.

**Critério de aceitação:** Como requisito obrigatório da primeira versão, seguindo as diretrizes WCAG 2.2 nível AA aplicáveis: textos comuns deverão possuir tamanho mínimo de 14 pixels; textos essenciais de formulários e botões deverão possuir tamanho mínimo de 16 pixels; controles interativos deverão possuir área de toque mínima de 44 × 44 pixels; textos e controles deverão manter contraste mínimo de 4,5:1.

### RNF09 — Compatibilidade

O sistema deverá funcionar adequadamente nos principais navegadores utilizados em dispositivos móveis e computadores.

**Critério de aceitação:** As operações principais deverão funcionar nas duas versões estáveis mais recentes, na data de publicação de cada versão do sistema, dos seguintes navegadores:

- Google Chrome para Android e para desktop (prioridade principal).
- Brave para Android e para desktop.
- Safari para iOS.
- Mozilla Firefox para desktop.

### RNF10 — Eficiência no Uso de Recursos

O sistema deverá manter o consumo de memória e de dados compatível com dispositivos móveis de entrada e conexões móveis comuns.

**Critério de aceitação:** Em qualquer smartphone de entrada equipado com 2 GB de memória RAM, a interface deverá permitir a realização dos fluxos principais sem encerramentos inesperados ou travamentos. A transferência inicial da interface, desconsiderados conteúdos variáveis e imagens externas, deverá ser de até 1 MB, priorizando o funcionamento fluido em rede 4G.

---

## 4. Regras de Negócio (RN)

As regras de negócio estabelecem as restrições e cálculos invariantes do domínio do Água Fácil, que devem ser respeitados independentemente da solução técnica adotada.

| Código | Regra de Negócio |
| :--- | :--- |
| RN01 | Todo pedido deverá estar associado a um cliente cadastrado e ativo. |
| RN02 | Todo item de pedido deverá estar associado a um produto cadastrado e ativo no momento da confirmação do pedido. |
| RN03 | A quantidade solicitada deverá ser um número inteiro maior que zero. |
| RN04 | A quantidade total solicitada de um produto em um pedido não poderá ultrapassar sua disponibilidade em estoque. |
| RN05 | O preço unitário registrado no pedido deverá corresponder ao preço praticado no momento da venda. |
| RN06 | O subtotal de cada item deverá corresponder à multiplicação da quantidade pelo preço unitário. |
| RN07 | O valor total do pedido deverá corresponder à soma dos subtotais de seus itens. |
| RN08 | O pedido deverá receber automaticamente a data de seu registro. |
| RN09 | O pedido deverá receber automaticamente o status inicial definido para o sistema: Em aberto. |
| RN10 | Pedidos cancelados deverão preservar seus registros e informações históricas. |
| RN11 | Produtos e clientes vinculados a pedidos anteriores não deverão ser excluídos definitivamente. |
| RN12 | O estoque deverá ser atualizado de maneira consistente após a confirmação ou o cancelamento de um pedido. A devolução decorrente de um cancelamento deverá ocorrer uma única vez. |

---

## 5. Fluxo Principal de Utilização

A sequência abaixo descreve a jornada operacional esperada para o usuário no gerenciamento diário de produtos, clientes e pedidos dentro do sistema:

1. O usuário acessa o sistema diretamente pelo navegador do dispositivo.
2. Cadastra os produtos comercializados.
3. Cadastra os clientes.
4. Consulta ou edita informações de produtos e clientes (com confirmação explícita antes de efetivar alterações).
5. Consulta a disponibilidade dos produtos e identifica aqueles sinalizados como "Necessita reposição".
6. Acessa a seção de pedidos.
7. Consulta os pedidos existentes e seus respectivos status.
8. Inicia o cadastro de um novo pedido.
9. Seleciona um cliente ativo.
10. Seleciona um ou mais produtos ativos.
11. Informa as quantidades desejadas.
12. O sistema verifica a disponibilidade do estoque.
13. O sistema apresenta os preços unitários, os subtotais e o valor total.
14. O usuário confere as informações.
15. O usuário confirma o cadastro do pedido na janela de confirmação.
16. O sistema registra o pedido com o status Em aberto e atualiza a disponibilidade do estoque.
17. O usuário consulta e atualiza o status do pedido na tela de pedidos (com confirmação explícita) até sua conclusão, ou realiza seu cancelamento quando necessário.

---

## 6. Critérios Gerais de Aceite da Primeira Versão

A primeira versão do Água Fácil será considerada aceita quando todas as verificações funcionais e não funcionais listadas abaixo forem comprovadas em operação:

1. É possível cadastrar, consultar e editar produtos (com confirmação explícita ao criar ou alterar).
2. A consulta de produtos apresenta nome, preço, estoque, estoque mínimo e situação de reposição.
3. Produtos com estoque menor ou igual ao mínimo são sinalizados como "Necessita reposição".
4. É possível cadastrar, consultar e editar clientes (com confirmação explícita ao criar ou alterar).
5. A consulta de clientes apresenta nome, telefone e situação do cadastro.
6. É possível visualizar pedidos com número, cliente, data, valor total e status.
7. É possível selecionar um cliente e um ou mais produtos para um pedido.
8. O sistema impede pedidos sem cliente válido ou com produtos indisponíveis.
9. O sistema impede quantidades inválidas ou superiores ao estoque disponível.
10. O sistema apresenta preços unitários, subtotais e valor total antes da confirmação.
11. O sistema preserva os preços praticados nos pedidos anteriores após alterações no cadastro de produtos.
12. O pedido, seus itens e a atualização do estoque são concluídos de forma consistente.
13. O usuário consegue consultar e atualizar o status dos pedidos na tela de pedidos (inclusive corrigindo pedidos marcados como Entregue), sempre mediante confirmação explícita.
14. O cancelamento preserva o histórico e devolve o estoque uma única vez.
15. Produtos e clientes relacionados a pedidos anteriores podem ser desativados sem perda do histórico.
16. Todos os critérios de aceitação dos requisitos não funcionais (RNF01 a RNF10) são atendidos, incluindo desempenho em 4G, compatibilidade com Chrome (prioritário), Brave, Safari e Firefox, responsividade a partir de 320 pixels, acessibilidade WCAG 2.2 AA e registro leve de rastreabilidade de acesso.

---

## 7. Diretrizes Reservadas para o Documento de Desenho e Arquitetura

Os itens reunidos nesta seção foram retirados do corpo dos requisitos por descreverem decisões de solução técnica, estrutura interna ou mecanismos de implementação, e não necessidades observáveis do usuário. Eles devem orientar a elaboração do Documento de Desenho/Arquitetura.

### 7.1. Modelo de Dados Previsto

A concepção inicial prevê quatro entidades principais para o armazenamento dos dados:

- **Produtos:** identificador, nome, preço, quantidade em estoque, quantidade mínima e situação de atividade.
- **Clientes:** identificador, nome, telefone e situação de atividade.
- **Pedidos:** identificador, referência ao cliente, data, status e situação de atividade.
- **Itens do pedido:** identificador, referência ao pedido, referência ao produto, quantidade e preço unitário praticado.

Os relacionamentos previstos estabelecem que um cliente pode possuir vários pedidos, cada pedido pertence a um único cliente, um pedido pode possuir vários itens, um produto pode aparecer em vários itens de pedidos e cada item pertence a um pedido e faz referência a um produto.

### 7.2. Tecnologia de Armazenamento

A concepção inicial prevê o uso de SQLite para persistência das informações na primeira versão.

### 7.3. Organização Interna da Aplicação

A concepção inicial prevê a separação do código em responsabilidades distintas de rotas e tratamento de requisições, acesso e operações sobre os dados, e apresentação das páginas, a ser detalhada na arquitetura sem constituir requisito funcional do usuário.

### 7.4. Integridade, Segurança e Rastreabilidade Técnica

Para atender aos requisitos aprovados na fase de desenho técnico, deverão ser avaliados e especificados:

- Mecanismos de integridade referencial entre produtos, clientes, pedidos e itens.
- Consultas parametrizadas para prevenção de injeção de SQL e validação de dados recebidos dos formulários.
- Mecanismos transacionais de confirmação e reversão de operações.
- Registro de logs no servidor (RNF05): implementação de registro de acessos em log do servidor para rastreabilidade, garantindo impacto mínimo de latência para não comprometer o uso em dispositivos móveis via 4G.
- Mapeamento de operações de escrita (RNF06): mapeamento completo de todas as ações na interface que criam, alteram, desativam ou cancelam registros no armazenamento de dados para vincular caixas de diálogo de confirmação a 100% delas.

### 7.5. Observações para a Etapa de Desenho

A etapa de desenho e arquitetura deverá avaliar como atender aos requisitos aprovados, incluindo persistência, relacionamentos, preservação histórica, atualização de estoque, segurança, rastreabilidade e organização interna. As escolhas técnicas deverão respeitar o escopo enxuto da primeira versão.

---

## 8. Histórico e Controle de Revisão

A tabela abaixo registra a evolução formal desta especificação até a aprovação da linha de base atual.

| Versão | Data | Descrição |
| :--- | :--- | :--- |
| 1.0 | 23/11/2026 | Documento original de requisitos. |
| 2.0 — proposta | 01/12/2026 | Reestruturação para concentrar a especificação no comportamento do produto, separar requisitos funcionais e atributos de qualidade, explicitar critérios de aceitação e transferir detalhes técnicos para o futuro documento de desenho/arquitetura. |
| 2.0 — final | 03/12/2026 | Consolidação de todas as definições em aberto (RF14, RNF01–RNF03, RNF05–RNF06, RNF08–RNF10), alinhamento do status inicial para Em aberto, remoção de pendências e aprovação como linha de base da primeira versão. |