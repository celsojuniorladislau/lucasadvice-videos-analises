# Documentação Completa: System Design — O Problema Mais Difícil de Resolver (Estilo Ticketmaster)

> **Fonte documentada:** Vídeo *"System Design: O Problema Mais Difícil de Resolver"* — **Lucas Albuquerque** (Devs Mafia)  
> **Link do vídeo:** [https://youtu.be/SOp3yEOQDN4](https://youtu.be/SOp3yEOQDN4)  
> **Publicado em:** 25/11/2026 | **Duração:** 32m29s  
> **Formato original:** Apresentação técnica com diagramas de arquitetura evolutivos desenhados passo a passo (estilo Excalidraw/whiteboard minimalista), acompanhando o fluxo completo de compra e escalando de 3 componentes para uma arquitetura resiliente a 100.000 usuários simultâneos.

---

## Sumário

1. [Visão Geral e Tese Central](#1-visão-geral-e-tese-central)
2. [O Problema, Requisitos e a Regra de Ouro (`00:00 – 02:11`)](#2-o-problema-requisitos-e-a-regra-de-ouro-0000--0211)
3. [Versão 1: A Arquitetura Mínima de 3 Peças (`02:11 – 03:32`)](#3-versão-1-a-arquitetura-mínima-de-3-peças-0211--0332)
4. [Concorrência e Race Condition: Atualização Atômica no Banco (`03:32 – 05:48`)](#4-concorrência-e-race-condition-atualização-atômica-no-banco-0332--0548)
5. [Reservas Temporárias (Hold de 5 Minutos) e Expiração Segura (`05:48 – 07:59`)](#5-reservas-temporárias-hold-de-5-minutos-e-expiração-segura-0548--0759)
6. [Múltiplos Assentos, Transações Curtas e Prevenção de Deadlock (`07:59 – 09:47`)](#6-múltiplos-assentos-transações-curtas-e-prevenção-de-deadlock-0759--0947)
7. [Pagamentos: Autorização vs. Captura e Pagamentos Atrasados (`09:47 – 12:44`)](#7-pagamentos-autorização-vs-captura-e-pagamentos-atrasados-0947--1244)
8. [Falhas de Rede, Idempotência, Transactional Outbox e Reconciliação (`12:44 – 17:02`)](#8-falhas-de-rede-idempotência-transactional-outbox-e-reconciliação-1244--1702)
9. [Emissão Idempotente de Ingressos (`17:02 – 18:13`)](#9-emissão-idempotente-de-ingressos-1702--1813)
10. [Escalabilidade para 100.000 Pessoas: Cache, Load Balancer e Sala de Espera (`18:53 – 24:32`)](#10-escalabilidade-para-100000-pessoas-cache-load-balancer-e-sala-de-espera-1853--2432)
11. [Hotspots, Particionamento por Evento e Contenção no Banco (`24:32 – 26:39`)](#11-hotspots-particionamento-por-evento-e-contenção-no-banco-2432--2639)
12. [Resiliência a Falhas e Failover Consistente (`26:39 – 27:53`)](#12-resiliência-a-falhas-e-failover-consistente-2639--2753)
13. [Observabilidade, Investigação de Incidentes e Métricas (`27:53 – 29:30`)](#13-observabilidade-investigação-de-incidentes-e-métricas-2753--2930)
14. [Síntese Evolutiva e Lição para Entrevistas de System Design (`29:30 – 32:29`)](#14-síntese-evolutiva-e-lição-para-entrevistas-de-system-design-2930--3229)
15. [Checklist Prático de Estudo e Entrevista](#15-checklist-prático-de-estudo-e-entrevista)
16. [Análise Crítica (Pontos Fortes, Lacunas e Trade-offs)](#16-análise-crítica-pontos-fortes-lacunas-e-trade-offs)
17. [Referências e Conceitos-Chave](#17-referências-e-conceitos-chave)
18. [Diagramas e Capturas Visuais do Vídeo](#18-diagramas-e-capturas-visuais-do-vídeo)

---

## 1. Visão Geral e Tese Central

O vídeo aborda um dos problemas mais clássicos e exigentes de entrevistas de **System Design**: projetar um sistema de venda de ingressos estilo **Ticketmaster** capaz de suportar **100.000 pessoas tentando comprar ao mesmo tempo** sem jamais vender a mesma cadeira duas vezes.

**Tese central:** Um bom projeto de System Design não nasce com 15 componentes decorados (Redis, Kafka, Kubernetes, múltiplos bancos). Ele começa com a **arquitetura mínima que funciona para 1 usuário**, identifica cada falha real de concorrência, rede, pagamento e escala, e **justifica cada novo componente adicionado** pela necessidade exata que ele resolve.

> *"Não basta fazer um sistema que funcione quando uma pessoa está comprando. Ele precisa continuar correto quando milhares de pessoas tentam fazer a mesma coisa ao mesmo tempo."*

---

## 2. O Problema, Requisitos e a Regra de Ouro ([`00:00 – 02:11`](https://youtu.be/SOp3yEOQDN4?t=0))

### O Cenário Inicial
Falta apenas **1 ingresso** para um show: a cadeira **A12**. **Ana** e **Bruno** abrem o site, veem a cadeira disponível e clicam em *Reservar* praticamente no mesmo segundo. Quem fica com o ingresso e como garantir que o sistema não venda a `A12` para ambos?

### As 4 Funcionalidades do Escopo ([`01:08`](https://youtu.be/SOp3yEOQDN4?t=68))
1. **Buscar evento:** permitir que o usuário encontre um show/evento.
2. **Visualizar mapa de assentos:** mostrar quais cadeiras estão disponíveis (modelo de assentos marcados de estádio).
3. **Reservar temporariamente:** segurar 1 ou vários assentos por alguns minutos durante o checkout.
4. **Pagar e emitir:** processar o pagamento e gerar os ingressos válidos.

### A Regra de Ouro e a Distinção Fundamental
- **Invariante absoluta:** *uma cadeira só pode ser vendida uma única vez para aquele evento.*
- **Leitura vs. Escrita:**
  - **Mostrar disponibilidade (leitura):** aceitar uma informação desatualizada por alguns segundos é aceitável para a experiência do usuário.
  - **Confirmar reserva/venda (escrita):** vender uma mesma cadeira para duas pessoas diferentes é **inaceitável**.

Essa assimetria entre *visualizar* e *garantir posse* orienta toda a separação de camadas da arquitetura.

---

## 3. Versão 1: A Arquitetura Mínima de 3 Peças ([`02:11 – 03:32`](https://youtu.be/SOp3yEOQDN4?t=131))

A arquitetura inicial tem apenas **3 componentes**:

```text
[ Front-end (Web/App) ]  --->  [ API (Regras de Negócio) ]  --->  [ PostgreSQL (Eventos, Assentos, Reservas, Pedidos) ]
```

- **Front-end:** site ou aplicativo onde o usuário navega e seleciona cadeiras.
- **API:** porta de entrada que recebe requisições, aplica regras e devolve respostas.
- **PostgreSQL:** banco relacional que garante persistência durável mesmo se a aplicação reiniciar.

### Fluxo da Versão 1
1. Ana abre o site → Front-end chama `API` → `API` consulta eventos no `PostgreSQL`.
2. Ana seleciona o show → Front-end pede o mapa de assentos → `API` retorna cada cadeira com seu estado: **`disponível`**, **`reservada`** ou **`vendida`**.

![Versão 1: Front-end, API e Postgres — O problema e a regra 1 cadeira = 1 venda](frames/01-versao-1-tres-pecas.png)
*Captura do vídeo ([`02:06`](https://youtu.be/SOp3yEOQDN4?t=126)): Definição da regra de ouro (`1 cadeira = 1 venda`) na transição para a arquitetura mínima de 3 peças (Front-end, API e PostgreSQL).*

---

## 4. Concorrência e Race Condition: Atualização Atômica no Banco ([`03:32 – 05:48`](https://youtu.be/SOp3yEOQDN4?t=212))

### O Bug do *Check-Then-Act* (Race Condition)
Se a API fizer duas operações separadas — primeiro `SELECT` para checar se `A12` está livre e depois `UPDATE` para reservar:

```text
t1: Requisição da Ana   -> SELECT status FROM seats WHERE id='A12'  --> 'disponível'
t2: Requisição do Bruno -> SELECT status FROM seats WHERE id='A12'  --> 'disponível' (Ana ainda não atualizou!)
t3: Requisição da Ana   -> UPDATE seats SET status='reservada'
t4: Requisição do Bruno -> UPDATE seats SET status='reservada'      --> AMBOS ACHAM QUE RESERVARAM!
```

Isso é uma **race condition (condição de corrida)**: duas requisições competem pelo mesmo recurso e ambas avançam para o pagamento.

### Solução: Atualização Condicional Atômica
Transferir a decisão para o próprio PostgreSQL em **uma única operação indivisível (atômica)**: *"reserve a cadeira A12 somente se ela ainda estiver disponível"*.

```sql
UPDATE seats
SET status = 'reservada',
    reservation_id = :new_reservation_id,
    reserved_until = NOW() + INTERVAL '5 minutes'
WHERE event_id = :event_id
  AND seat_id = 'A12'
  AND (status = 'disponível' OR (status = 'reservada' AND reserved_until < NOW()));
```

- **Linhas afetadas = 1:** a tentativa venceu a corrida e reservou a cadeira.
- **Linhas afetadas = 0:** outro usuário já reservou primeiro; retorna conflito/indisponível.

> **Decisão arquitetural:** nunca confiar em uma leitura prévia feita instantes antes; deixar o banco de dados ser o árbitro único da disputa.

![Concorrência: Atualização condicional atômica — o banco decide](frames/02-concorrencia-banco-decide.png)
*Captura do vídeo ([`04:50`](https://youtu.be/SOp3yEOQDN4?t=290)): Atualização condicional atômica enviada pela API ao PostgreSQL (`UPDATE assento SET estado = 'reservada' WHERE id = 'A12' AND estado = 'livre'`).*

---

## 5. Reservas Temporárias (Hold de 5 Minutos) e Expiração Segura ([`05:48 – 07:59`](https://youtu.be/SOp3yEOQDN4?t=348))

Quando Ana clica em reservar, ela ainda não pagou (pode estar digitando o cartão ou abandonar a página).

- **TTL da reserva:** **5 minutos**. Durante esse período, a cadeira fica bloqueada (`reservada`) para Ana.
- **Máquina de estados do assento:** `disponível` → `reservada` (com `reserved_until`) → `vendida` (ou volta a ficar elegível após expiração).

### O Perigo de Confiar Apenas em Jobs de Limpeza
Um *background job* periódico que varre reservas expiradas e as marca como `disponível` ajuda, **mas pode atrasar** (ex.: 30 segundos de atraso). Se o sistema depender só dele, uma cadeira já vencida continua bloqueada no banco.

**Solução dupla:**
1. Manter o job periódico de limpeza para manter os dados higienizados e atualizar visualizações.
2. **Na própria operação atômica de reserva no PostgreSQL**, checar se a reserva anterior já expirou (`reserved_until < NOW()`).
3. Ao assumir uma cadeira expirada, **sempre gerar e gravar um novo `reservation_id`** (fundamental para invalidar pagamentos atrasados da reserva anterior).

![Reservas temporárias com expiração de 5 minutos](frames/03-reserva-temporaria-5min.png)
*Captura do vídeo ([`06:45`](https://youtu.be/SOp3yEOQDN4?t=405)): Criação do registro de `reserva` com identificador único, vínculo à Ana, TTL de 5 minutos e transição de `A12` para `reservada`.*

---

## 6. Múltiplos Assentos, Transações Curtas e Prevenção de Deadlock ([`07:59 – 09:47`](https://youtu.be/SOp3yEOQDN4?t=479))

Ana quer comprar **4 cadeiras juntas** (`A12, A13, A14, A15`). Se conseguir reservar 3 e Bruno pegar a `A15` antes, Ana não pode ficar com uma reserva parcial.

### Transação *Tudo ou Nada* + Ordem Fixa
- Agrupar a reserva dos 4 assentos em uma **transação única** no PostgreSQL: ou todas são reservadas, ou fazemos `ROLLBACK` de todas.
- **Travas de linha (*row-level locks*):** travar os registros das cadeiras concorrentes.
- **Prevenção de Deadlock:** sempre travar múltiplos assentos em uma **ordem determinística fixa** (ex.: do menor `seat_id` para o maior). Se Ana quer `[A12, A15]` e Bruno quer `[A15, A12]`, ordenar ambos para `[A12, A15]` impede que uma transação segure `A12` esperando `A15` enquanto a outra segura `A15` esperando `A12`.

### Regra de Ouro das Transações: Curta Duração
Enquanto uma transação segura travas nas linhas, outras operações naquelas cadeiras precisam esperar. Portanto:
- **NUNCA** fazer chamadas HTTP externas (ex.: Stripe) ou esperar pagamento **dentro** da transação do banco.
- A transação deve apenas validar, atualizar linhas e encerrar rapidamente.

---

## 7. Pagamentos: Autorização vs. Captura e Pagamentos Atrasados ([`09:47 – 12:44`](https://youtu.be/SOp3yEOQDN4?t=587))

PostgreSQL e o provedor de pagamentos (ex.: Stripe) são sistemas independentes — não existe transação atômica única entre os dois.

### O Cenário Catastrófico do Pagamento Atrasado
```text
1. Ana reserva A12 (válida por 5 min, reservation_id = R1) e clica em Pagar.
2. Provedor demora para responder (latência/fila).
3. Reserva R1 de Ana EXPIRA aos 5 minutos.
4. Bruno entra, reserva A12 com novo reservation_id = R2.
5. Resposta de pagamento de Ana chega atrasada ("pago!").
   ❌ ERRO FATAL: Se o sistema buscar apenas por seat_id='A12', marca a cadeira do Bruno (R2) como vendida para Ana!
```

### Solução 1: Vincular Pagamento ao `reservation_id`
Nunca processar retorno de pagamento olhando apenas para o `seat_id`. Toda tentativa de pagamento é vinculada a uma **`reservation_id` específica**.

### Solução 2: Fluxo em 2 Etapas (Autorização + Captura) com Worker
1. **Registro na API (Server-side):** API valida a reserva, **calcula o valor no servidor** (nunca confiar no preço enviado pelo front-end) e cria um registro de tentativa de pagamento (`reservation_id`, valor, moeda, chave única).
2. **Autorização via Worker:** um **Worker** em segundo plano (fora da transação do banco) pede ao provedor a **Autorização** (reserva o limite no cartão, sem efetivar a cobrança definitiva).
3. **Revalidação pré-captura:** antes de efetivar a cobrança (**Captura**), uma transação curta no Postgres confirma se `R1` ainda pertence à Ana, não expirou e os assentos seguem vinculados a `R1`.
   - Se **R1 expirou** e Bruno assumiu `A12` (`R2`), a autorização de Ana é **cancelada/estornada** sem tocar na reserva do Bruno.

![Pagamento: Autorizar e capturar com segurança](frames/04-pagamento-autorizar-capturar.png)
*Captura do vídeo ([`11:15`](https://youtu.be/SOp3yEOQDN4?t=675)): Fluxo em duas etapas integrando a API com o provedor Stripe enquanto os assentos `A12–A15` permanecem em hold temporário no Postgres.*

---

## 8. Falhas de Rede, Idempotência, Transactional Outbox e Reconciliação ([`12:44 – 17:02`](https://youtu.be/SOp3yEOQDN4?t=764))

### 1. Timeout e Idempotência (`Idempotency-Key`)
- **Timeout não significa falha:** significa apenas que paramos de esperar a resposta; o provedor pode ter autorizado normalmente.
- **Idempotência no Provedor:** enviar uma chave única (`Idempotency-Key`) por tentativa de pagamento. Em caso de *retry*, usar exatamente a **mesma chave e os mesmos parâmetros** — o provedor reconhece que já processou e devolve o resultado original sem cobrar duas vezes.
- **Idempotência na nossa API:** protege contra duplo clique de Ana ou *retry* automático do navegador:
  - Mesma chave + mesmos dados → retorna o resultado da reserva já criada.
  - Mesma chave + dados diferentes → retorna erro de conflito (`409 Conflict`).

### 2. Confirmação Segura + *Transactional Outbox*
Ao confirmar que a reserva continua válida após a autorização, uma transação curta no Postgres faz **duas ações atomicamente**:
1. Marca o pedido como **`aguardando captura`** e protege os assentos contra novas reservas.
2. Insere uma **tarefa de captura** na tabela **`outbox`** dentro da **mesma transação**.

```text
[ Transação Curta no PostgreSQL ]
  ├── UPDATE orders SET status = 'awaiting_capture'
  ├── UPDATE seats  SET status = 'locked_for_capture'
  └── INSERT INTO outbox (task = 'capture_payment', payload = ...)
         │
         ▼ (Commit atômico: ou salva tudo, ou nada)
[ Worker ] lê a Outbox ──► chama Provedor (Capture) ──► marca pedido como 'pago'
```

**Por que usar Outbox?** Se a tarefa ficasse apenas em memória e o servidor reiniciasse logo após o commit do pedido, o pedido ficaria travado em `aguardando captura` para sempre. Com a Outbox no Postgres, outro worker recupera a tarefa de forma durável.

### 3. Reconciliação
E se a resposta da **captura** nunca chegar (queda de rede após enviar ao provedor)?
- **Nunca liberar a cadeira por suposição** — o dinheiro pode ter sido capturado.
- Manter o pedido como pendente e executar um processo de **reconciliação**: consultar ativamente o provedor para descobrir o estado real daquela cobrança.
  - Capturado → conclui o pedido e emite ingresso.
  - Falhou definitivamente / revertido → libera os assentos.

![Transactional Outbox + Worker + Idempotência](frames/05-transactional-outbox-worker.png)
*Captura do vídeo ([`15:02`](https://youtu.be/SOp3yEOQDN4?t=902)): Transação curta pré-cobrança no PostgreSQL (`reserva ainda é da Ana`, `prazo válido`, `assentos da reserva`, pedido em `aguardando captura`) delegando execução para o `worker` em 2º plano com a Stripe.*

### Diagrama de Sequência: Reserva Atômica e Pagamento Seguro

```mermaid
sequenceDiagram
    autonumber
    participant U as Ana - Front-end
    participant API as API Stateless
    participant DB as PostgreSQL
    participant OUT as Tabela Outbox
    participant W as Worker 2o Plano
    participant PGW as Stripe / Gateway

    U->>API: POST /reservas (A12, Idempotency-Key)
    API->>DB: UPDATE seats SET status='reservada', reservation_id=R1, reserved_until=NOW+5m WHERE livre ou expirada
    alt Linhas afetadas = 0
        DB-->>API: Conflito - cadeira ocupada
        API-->>U: 409 Conflict
    else Linhas afetadas = 1
        DB-->>API: Hold R1 ativo por 5 min
        API-->>U: 201 Reserva R1 criada
    end

    U->>API: POST /pagamentos (R1, Idempotency-Key)
    API->>DB: Valida R1 e calcula preco no servidor
    API->>W: Enfileira autorizacao vinculada a R1
    W->>PGW: Authorize (R1, Idempotency-Key)
    PGW-->>W: Autorizado

    W->>DB: Transacao curta - revalida R1 valido e nao expirado
    alt R1 expirou ou pertence a R2
        DB-->>W: R1 invalido
        W->>PGW: Cancelar ou estornar autorizacao de R1
    else R1 ainda valido
        Note over DB,OUT: Commit atomico na mesma transacao
        DB->>DB: Pedido = aguardando_captura / Assentos bloqueados
        DB->>OUT: INSERT outbox (task = capture_payment, R1)
        W->>OUT: Le tarefa capture_payment
        W->>PGW: Capture (R1, Idempotency-Key)
        alt Resposta OK - Capturado
            PGW-->>W: Pago
            W->>DB: Pedido = pago + INSERT outbox (issue_ticket)
        else Timeout de rede na captura
            W->>DB: Mantem pedido pendente para reconciliacao
            W->>PGW: Reconciliacao consulta status real da cobranca
        end
    end
```

---

## 9. Emissão Idempotente de Ingressos ([`17:02 – 18:13`](https://youtu.be/SOp3yEOQDN4?t=1022))

Quando o pagamento é confirmado como `pago`, não devemos emitir o ingresso apenas "em memória" na sequência, pois se o servidor cair entre confirmar o pagamento e gerar o ingresso, o cliente pagou e não recebeu a entrada.

- **Outbox para Emissão:** na mesma transação que marca o pedido como `pago`, gravar uma tarefa `issue_ticket` na tabela **Outbox**.
- **Emissão Idempotente (Unique Constraint):** se o worker executar a tarefa duas vezes (ex.: *at-least-once delivery*), não pode gerar dois ingressos válidos para a mesma cadeira.
  - Solução: criar uma **restrição de unicidade (`UNIQUE`)** no banco associando `(order_id, seat_id)`. Se o worker tentar inserir novamente, recupera o ingresso já emitido.

---

## 10. Escalabilidade para 100.000 Pessoas: Cache, Load Balancer e Sala de Espera ([`18:53 – 24:32`](https://youtu.be/SOp3yEOQDN4?t=1133))

*(Nota: entre `18:13` e `18:53` há um intervalo comercial sobre a mentoria do autor; o conteúdo técnico retoma em `18:53`.)*

### Dimensionamento do Pico
- Estádio: **40.000 lugares**.
- Demanda: **100.000 pessoas** entrando em **10 segundos** ao meio-dia → **~10.000 chegadas/segundo** (+ polling/navegação).

### Estratégia 1: Separar Navegação (Leitura) de Reserva (Escrita) com Redis
- **Cache (Redis):** armazena metadados do evento (artista, data, preços) e versões recentes do mapa de assentos, evitando 10.000+ consultas repetidas ao Postgres.
- **Regra crítica:** o Redis **pode ficar desatualizado por 1–2 segundos** (aceitável para exibir o mapa). Porém, **o Redis NÃO é a fonte da verdade** para confirmar venda/reserva; na hora do clique em *Reservar*, a decisão final continua sendo atômica no PostgreSQL.

![Escala: Cache Redis apenas para navegação](frames/06-escala-cache-redis.png)
*Captura do vídeo ([`20:06`](https://youtu.be/SOp3yEOQDN4?t=1206)): Separação entre leitura rápida em cache (`Redis` para navegação) e escrita consistente no `PostgreSQL` para decisão de reserva.*

### Estratégia 2: Escalabilidade Horizontal (Load Balancer + Múltiplas APIs)
```text
[ Usuários ] ──► [ Load Balancer ] ──┬──► [ API #1 ] ──┐
                                     ├──► [ API #2 ] ──┼──► [ PostgreSQL ]
                                     └──► [ API #N ] ──┘
```
- O **Load Balancer** distribui tráfego entre instâncias saudáveis e permite escalar horizontalmente.
- **Alerta importante:** adicionar instâncias de API **não resolve concorrência**! Ana pode cair na `API #1` e Bruno na `API #3` disputando a mesma `A12`. Portanto, **nenhum estado de reserva deve ficar na memória da API**; todas consultam e travam no mesmo inventário (PostgreSQL).

### Estratégia 3: Sala de Espera / Fila Virtual (*Waiting Room*)
Mesmo com Redis e 20 servidores de API, deixar 100.000 pessoas atingirem o checkout simultaneamente derruba o PostgreSQL e o gateway de pagamento.

- **Objetivo:** controlar a vazão de entrada no checkout com base na **capacidade real** do sistema (reservas/s que o banco suporta, tempo médio no checkout, limite de pagamento).
- **Funcionamento:** a sala de espera emite uma **autorização temporária (token)** vinculada à **sessão e ao evento**.
- **Validação no Back-end:** a API de reserva precisa validar esse token no servidor (se fosse só no front-end, qualquer script/bot chamaria a API direto para furar a fila).
- **Defesa em profundidade:** a fila virtual **não substitui** as travas transacionais do PostgreSQL. Também devem existir **limites por conta/sessão** para evitar que um único usuário ou bot bloqueie dezenas de assentos e abandone.

![Escala: Sala de espera (Waiting Room) e múltiplas APIs](frames/07-escala-sala-de-espera.png)
*Captura do vídeo ([`23:06`](https://youtu.be/SOp3yEOQDN4?t=1386)): Load Balancer distribuindo carga entre múltiplas instâncias stateless da API antes de adicionar a admissão controlada pela Sala de Espera.*

---

## 11. Hotspots, Particionamento por Evento e Contenção no Banco ([`24:32 – 26:39`](https://youtu.be/SOp3yEOQDN4?t=1472))

Mesmo após aliviar leituras e filtrar com a fila virtual, o PostgreSQL pode virar gargalo devido a **hotspots (pontos quentes)**: um mega-show concentra milhares de tentativas/s enquanto shows menores recebem poucas por minuto.

### Como Escalar o Inventário
1. **Particionamento (Sharding) por Evento:** isolar eventos em diferentes partições ou clusters de infraestrutura para que um lançamento massivo não derrube outros eventos da plataforma.
2. **Granularidade por Assento (Paralelismo Natural):** dentro de um mesmo show popular, cada cadeira tem sua própria linha. Pessoas reservando `A12` e `B40` avançam em paralelo sem bloquear uma à outra.
3. **Evitar Contenção Artificial:** **nunca atualizar um contador global** (ex.: `total_ingressos_restantes`) dentro da transação de reserva de cada assento — isso serializaria todas as compras em uma única linha! Calcular/atualizar esse contador de forma assíncrona/aproximada, mantendo a disponibilidade real nos assentos.
4. **Autoridade Única:** se o inventário for distribuído entre bancos, cada conjunto de assentos deve ter **um único líder/responsável pelas escritas** (nunca dois bancos independentes vendendo a mesma cadeira).

![Escala: Particionamento por evento contra hotspot](frames/08-escala-particionar-evento.png)
*Captura do vídeo ([`25:06`](https://youtu.be/SOp3yEOQDN4?t=1506)): Sala de Espera emitindo token para o Load Balancer e PostgreSQL particionado por evento para isolar hotspots de mega-shows.*

---

## 12. Resiliência a Falhas e Failover Consistente ([`26:39 – 27:53`](https://youtu.be/SOp3yEOQDN4?t=1599))

- **Queda de uma instância de API:** impacto mínimo, pois reservas/pedidos estão no PostgreSQL e tarefas na Outbox; outra instância assume e workers retomam.
- **Perda de região / queda do banco primário:** risco crítico de **split-brain / dados desatualizados**. Se promovermos uma réplica que ainda não recebeu a reserva da `A12` feita por Ana (*replication lag*), Bruno pode conseguir reservar a mesma cadeira na réplica promovida.
- **Decisão (Teorema CAP):** priorizar **Consistência (CP)** do inventário. Em caso de falha severa no banco principal, **pausar temporariamente novas reservas** até garantir que o novo primário tenha estado confiável e autoridade única de escrita.

> *"É melhor deixar as pessoas esperando por alguns instantes do que vender o mesmo ingresso duas vezes."*

---

## 13. Observabilidade, Investigação de Incidentes e Métricas ([`27:53 – 29:30`](https://youtu.be/SOp3yEOQDN4?t=1673))

### Como Investigar "Cartão Autorizado, Mas Não Recebi o Ingresso"
Rastrear toda a jornada ponta a ponta usando **logs estruturados** e **identificadores de correlação (`correlation_id`)**:
1. `order_id` → 2. `reservation_id` → 3. `seat_ids` envolvidos → 4. `payment_attempt` (autorização e captura no provedor) → 5. status final do pedido → 6. tarefa na `outbox` e registro de emissão.

### As 6 Métricas Essenciais Monitoradas
1. **Latência da operação de reserva** (quanto tempo leva para processar).
2. **Taxa de expiração de reservas** (quantas expiram antes de alguém pagar).
3. **Falhas por conflito de assento** (tentativas rejeitadas porque a cadeira já foi reservada).
4. **Pagamentos pendentes de reconciliação** (indício de instabilidade de rede ou no provedor).
5. **Tempo de espera na sala virtual** (saúde da vazão do checkout).
6. **Taxa de sucesso ponta a ponta das compras** (desempenho real do negócio, não apenas HTTP 200 rápido).

---

## 14. Síntese Evolutiva e Lição para Entrevistas de System Design ([`29:30 – 32:29`](https://youtu.be/SOp3yEOQDN4?t=1770))

### Evolução Completa da Arquitetura

```text
[V1 Simples]       Front-end ─► API ─► PostgreSQL
                        │
[V2 Concorrência]       ├─► Update atômico condicional + Hold 5 min + Transação curta (ordem fixa)
                        │
[V3 Pagamentos]         ├─► Auth/Capture (2 etapas) + reservation_id + Idempotency-Key + Outbox/Workers + Reconciliação
                        │
[V4 Escala 100k]        ├─► Redis (leitura mapa) + Load Balancer + N APIs + Sala de Espera (token back-end)
                        │
[V5 Produção]           └─► Sharding por evento + Sem contador global + Failover consistente + Logs/Métricas
```

### Diagrama da Arquitetura Completa (Estilo Ticketmaster)

```mermaid
flowchart TD
    FE["Front-end (Web / App)"] -->|"Pico de acesso"| WR["Sala de Espera (Waiting Room)"]
    WR -->|"Token (sessao + evento)"| LB["Load Balancer"]
    LB -->|"Distribui HTTP + valida token"| API["Multiplas APIs Stateless (API #1..#N)"]

    API -->|"Leitura mapa e eventos (TTL 1-2s)"| REDIS["Redis Cache (Navegacao)"]
    API -->|"Escrita atomica / Locks / Pedido"| PG["PostgreSQL (Particionado por Evento)"]
    API -.->|"Logs estruturados + correlation_id"| OBS["Observabilidade (Logs e 6 Metricas)"]

    PG <-->|"Replicacao (Failover CP)"| REP["Replica Standby"]
    PG -->|"Mesma transacao"| OUT["Transactional Outbox (Tarefas)"]
    OUT -->|"Consome tarefas duraveis"| WRK["Workers em 2o Plano"]
    WRK <-->|"Authorize / Capture / Reconciliacao + Idempotency-Key"| PAY["Stripe / Provedor de Pagamento"]
    WRK -->|"UNIQUE(order_id, seat_id)"| TKT["Emissao Idempotente de Ingresso"]
```

![Arquitetura final consolidada do Ticketmaster](frames/09-arquitetura-final-completa.png)
*Captura do vídeo ([`30:06`](https://youtu.be/SOp3yEOQDN4?t=1806)): Visão final consolidada com Sala de Espera, Load Balancer, APIs stateless, Redis, PostgreSQL particionado por evento com réplica, Transactional Outbox, Workers, Stripe, emissão de ingresso e logs/métricas.*

### A Resposta Final à Pergunta do Início
Quem fica com a cadeira `A12` quando Ana e Bruno clicam ao mesmo tempo?
**Não importa quem clicou primeiro na tela** (latência de rede varia). Fica com o ingresso **a operação que conseguir confirmar primeiro a reserva de forma consistente no banco de dados**.

### Lição de Entrevista
Em entrevistas de System Design, não tente impressionar jogando 15 caixinhas no quadro logo no minuto 1. Comece simples, identifique o primeiro gargalo ou bug real, adicione o componente mínimo que resolve aquele problema e **justifique cada decisão**.

---

## 15. Checklist Prático de Estudo e Entrevista

- [ ] **Definir escopo e invariante:** distinguir claramente leitura eventual (mapa de assentos) de escrita fortemente consistente (reserva/venda única).
- [ ] **Eliminar *race conditions*:** usar `UPDATE` condicional atômico ou lock transacional no banco em vez de `SELECT` seguido de `UPDATE`.
- [ ] **Projetar TTL com segurança:** hold temporário (ex.: 5 min) validado na própria query atômica de reserva, gerando novo `reservation_id` a cada posse.
- [ ] **Evitar deadlocks e travas longas:** ordenar IDs de assentos ao reservar múltiplos lugares e manter transações curtas (zero chamadas externas dentro da transação).
- [ ] **Desacoplar pagamento em 2 etapas:** Autorização + Captura via workers, vinculadas ao `reservation_id`, revalidando expiração antes de capturar.
- [ ] **Garantir idempotência e durabilidade:** `Idempotency-Key` na API e no gateway, *Transactional Outbox* para captura/emissão, `UNIQUE(order_id, seat_id)` e job de reconciliação.
- [ ] **Controlar picos extremos:** Redis para leitura, Load Balancer + APIs stateless, *Waiting Room* validada no back-end e limites por sessão/conta.
- [ ] **Escalar sem contenção artificial:** particionar por evento, evitar contador global na transação de reserva e priorizar consistência em failover de banco.
- [ ] **Instrumentar observabilidade:** `correlation_id` em logs estruturados e monitoramento das 6 métricas de funil e reconciliação.

---

## 16. Análise Crítica (Pontos Fortes, Lacunas e Trade-offs)

### Pontos Fortes
- **Didática progressiva exemplar:** constrói a arquitetura por necessidade real, exatamente como avaliadores esperam em entrevistas sênior/staff de System Design.
- **Foco em edge cases reais de produção:** cobre cenários frequentemente ignorados em tutoriais rasos — pagamento atrasado pós-expiração, captura vs. autorização, *Transactional Outbox*, reconciliação e *replication lag* em failover.
- **Clareza na separação Leitura vs. Escrita:** explica por que Redis serve para o mapa de assentos, mas não deve ser a fonte de verdade para venda nesta arquitetura.

### Lacunas, Viés e Trade-offs
- **Modelo de fila virtual abstrato:** o vídeo explica o *porquê* e o *contrato* (token de sessão validado no back-end), mas não detalha a implementação interna da *Waiting Room* (ex.: Redis Sorted Sets/Streams, WebSockets/SSE ou edge workers na CDN).
- **Ausência de esquema de tabelas/SQL explícito:** conceitos como atualização condicional, Outbox e restrição `UNIQUE` são explicados conceitualmente, sem exibir o DDL completo ou índices compostos.
- **Eventos de entrada geral (Pista / Sem assento marcado):** o vídeo escolhe intencionalmente assentos marcados de estádio; para ingressos sem lugar marcado, o problema muda de *lock por linha* para *alocação de inventário em lotes/contadores particionados* (onde evitar contenção em um contador único exige técnicas como *sharded counters*).
- **Trade-off Postgres vs. Locks em Redis (Redlock):** o autor opta por centralizar a verdade no PostgreSQL particionado por evento; em escalas ainda mais extremas de contenção no mesmo evento, arquiteturas alternativas usam filas sequenciais por partição ou locks em memória distribuída com persistência assíncrona — cada qual com seus trade-offs de complexidade e durabilidade.

### Veredito
Excelente aula prática de System Design (32 min) que transforma um problema intimidador em uma sequência lógica, defensável e completa de engenharia distribuída, indo muito além de "colocar um cache e um load balancer".

---

## 17. Referências e Conceitos-Chave

- **Vídeo Original:** [System Design: O Problema Mais Difícil de Resolver — Lucas Albuquerque (YouTube)](https://youtu.be/SOp3yEOQDN4)
- **Padrões de Concorrência e Transações:** Atualização Condicional Atômica (*Compare-And-Set* em SQL), *Row-Level Locking*, Ordenação Canônica de Locks (prevenção de Deadlock).
- **Padrões de Confiabilidade e Pagamento:** *Authorize & Capture* (Two-Phase Payment), *Idempotency-Key*, *Transactional Outbox Pattern*, Reconciliação Assíncrona.
- **Escalabilidade e Resiliência:** *Read/Write Separation*, *Waiting Room* (controle de admissão), *Event-based Sharding*, Consistência em Failover (CAP Theorem).

---

## 18. Diagramas e Capturas Visuais do Vídeo

Esta seção consolida o índice completo dos **diagramas arquiteturais** e dos **9 frames reais** extraídos do vídeo original ([Lucas Albuquerque — System Design: O Problema Mais Difícil de Resolver](https://youtu.be/SOp3yEOQDN4)), facilitando a navegação entre a teoria e a evolução visual no quadro:

### Índice de Diagramas Mermaid
1. **Arquitetura Completa Estilo Ticketmaster:** veja o diagrama de fluxo ponta a ponta na [Seção 14](#14-síntese-evolutiva-e-lição-para-entrevistas-de-system-design-2930--3229) (Front-end → Sala de Espera → Load Balancer → APIs Stateless → Redis + PostgreSQL Particionado → Transactional Outbox → Workers → Stripe → Emissão de Ingresso).
2. **Sequência e Estados da Reserva + Pagamento Seguro:** veja o diagrama de sequência detalhado na [Seção 8](#8-falhas-de-rede-idempotência-transactional-outbox-e-reconciliação-1244--1702) (Atualização atômica no Postgres → Hold 5 min → Autorização → Revalidação + Captura via Outbox & `Idempotency-Key` → Reconciliação ou Expiração/Estorno).

### Catálogo de Capturas Reais do Vídeo (`frames/`)

| # | Frame | Timestamp | Momento no Vídeo | Seção Relacionada |
|---|-------|-----------|------------------|-------------------|
| 1 | [`01-versao-1-tres-pecas.png`](frames/01-versao-1-tres-pecas.png) | [`02:06`](https://youtu.be/SOp3yEOQDN4?t=126) | Regra `1 cadeira = 1 venda` e Versão 1 (Front-end, API e Postgres) | [Seção 3](#3-versão-1-a-arquitetura-mínima-de-3-peças-0211--0332) |
| 2 | [`02-concorrencia-banco-decide.png`](frames/02-concorrencia-banco-decide.png) | [`04:50`](https://youtu.be/SOp3yEOQDN4?t=290) | Concorrência: Atualização condicional atômica — o banco decide | [Seção 4](#4-concorrência-e-race-condition-atualização-atômica-no-banco-0332--0548) |
| 3 | [`03-reserva-temporaria-5min.png`](frames/03-reserva-temporaria-5min.png) | [`06:45`](https://youtu.be/SOp3yEOQDN4?t=405) | Reservas temporárias com expiração (TTL) de 5 minutos | [Seção 5](#5-reservas-temporárias-hold-de-5-minutos-e-expiração-segura-0548--0759) |
| 4 | [`04-pagamento-autorizar-capturar.png`](frames/04-pagamento-autorizar-capturar.png) | [`11:15`](https://youtu.be/SOp3yEOQDN4?t=675) | Pagamento: Autorizar e capturar com segurança (Stripe) | [Seção 7](#7-pagamentos-autorização-vs-captura-e-pagamentos-atrasados-0947--1244) |
| 5 | [`05-transactional-outbox-worker.png`](frames/05-transactional-outbox-worker.png) | [`15:02`](https://youtu.be/SOp3yEOQDN4?t=902) | Transactional Outbox + Worker em 2º plano + Idempotência | [Seção 8](#8-falhas-de-rede-idempotência-transactional-outbox-e-reconciliação-1244--1702) |
| 6 | [`06-escala-cache-redis.png`](frames/06-escala-cache-redis.png) | [`20:06`](https://youtu.be/SOp3yEOQDN4?t=1206) | Escala: Cache Redis apenas para navegação (leitura) | [Seção 10](#10-escalabilidade-para-100000-pessoas-cache-load-balancer-e-sala-de-espera-1853--2432) |
| 7 | [`07-escala-sala-de-espera.png`](frames/07-escala-sala-de-espera.png) | [`23:06`](https://youtu.be/SOp3yEOQDN4?t=1386) | Escala: Múltiplas APIs, Load Balancer e Sala de Espera | [Seção 10](#10-escalabilidade-para-100000-pessoas-cache-load-balancer-e-sala-de-espera-1853--2432) |
| 8 | [`08-escala-particionar-evento.png`](frames/08-escala-particionar-evento.png) | [`25:06`](https://youtu.be/SOp3yEOQDN4?t=1506) | Escala: Particionamento por evento contra hotspot | [Seção 11](#11-hotspots-particionamento-por-evento-e-contenção-no-banco-2432--2639) |
| 9 | [`09-arquitetura-final-completa.png`](frames/09-arquitetura-final-completa.png) | [`30:06`](https://youtu.be/SOp3yEOQDN4?t=1806) | Arquitetura final consolidada do Ticketmaster | [Seção 14](#14-síntese-evolutiva-e-lição-para-entrevistas-de-system-design-2930--3229) |
