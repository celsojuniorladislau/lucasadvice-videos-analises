# Documentação Completa: System Design — Escalando uma Arquitetura do Zero a Um Milhão de Usuários

> **Fonte documentada:** Vídeo *"System Design: Escalando uma Arquitetura do Zero a Um Milhão de Usuários"* — **Lucas Albuquerque** (Devs Mafia)  
> **Link do vídeo:** [https://youtu.be/o0AleUZImRo](https://youtu.be/o0AleUZImRo)  
> **Publicado em:** 16/11/2026 | **Duração:** 08m02s (482s)  
> **Formato visual:** Diagramas arquiteturais evolutivos em tela clara (nós e fluxos entre navegador, servidor/back-end, PostgreSQL, Load Balancer, Redis, Amazon S3 + CDN, Fila + Workers, Réplicas de Leitura e Monitoramento), bloco de síntese em tela escura (*Cadastrados ≠ ativos*) e encerramento com o autor.

---

## Sumário

1. [Visão Geral e Tese Central](#1-visão-geral-e-tese-central)
2. [A Pergunta: 1 Milhão de Usuários (`00:00 – 00:20`)](#2-a-pergunta-1-milhão-de-usuários-0000--0020)
3. [Do Zero: Um Servidor (`00:20 – 00:49`)](#3-do-zero-um-servidor-0020--0049)
4. [Banco de Dados: Postgres (`00:49 – 01:11`)](#4-banco-de-dados-postgres-0049--0111)
5. [1.000 Usuários: Medir Antes de Mudar (`01:11 – 01:37`)](#5-1000-usuários-medir-antes-de-mudar-0111--0137)
6. [Índice no Banco (`01:37 – 01:55`)](#6-índice-no-banco-0137--0155)
7. [10 Mil Usuários: Escala Vertical x Horizontal (`01:55 – 02:35`)](#7-10-mil-usuários-escala-vertical-x-horizontal-0155--0235)
8. [Load Balancer (`02:35 – 03:04`)](#8-load-balancer-0235--0304)
9. [100 Mil Usuários: Cache com Redis (`03:04 – 03:55`)](#9-100-mil-usuários-cache-com-redis-0304--0355)
10. [Imagens: S3 + CDN (`03:55 – 04:24`)](#10-imagens-s3--cdn-0355--0424)
11. [500 Mil Usuários: Fila e Workers (`04:24 – 05:23`)](#11-500-mil-usuários-fila-e-workers-0424--0523)
12. [1 Milhão: O Gargalo no Banco (`05:23 – 05:51`)](#12-1-milhão-o-gargalo-no-banco-0523--0551)
13. [Réplicas de Leitura (`05:51 – 06:16`)](#13-réplicas-de-leitura-0551--0616)
14. [Escalar e Observar (`06:16 – 06:51`)](#14-escalar-e-observar-0616--0651)
15. [Cadastrados ≠ Ativos (`06:51 – 07:10`)](#15-cadastrados--ativos-0651--0710)
16. [O Que System Design É de Verdade (`07:10 – 07:20`)](#16-o-que-system-design-é-de-verdade-0710--0720)
17. [Mentoria: Vaga em Dólar (`07:20 – 08:02`)](#17-mentoria-vaga-em-dólar-0720--0802)
18. [Checklist Prático de Estudo e Entrevista de System Design](#18-checklist-prático-de-estudo-e-entrevista-de-system-design)
19. [Análise Crítica (Pontos Fortes, Lacunas e Trade-offs)](#19-análise-crítica-pontos-fortes-lacunas-e-trade-offs)
20. [Referências e Links Citados](#20-referências-e-links-citados)
21. [Diagramas e Capturas Visuais do Vídeo](#21-diagramas-e-capturas-visuais-do-vídeo)

---

## 1. Visão Geral e Tese Central

O vídeo apresenta uma resposta estruturada para uma das perguntas mais clássicas de entrevistas de **System Design**: *"Como você construiria um sistema capaz de suportar 1 milhão de usuários?"*. Em vez de iniciar com over-engineering (Kubernetes, microsserviços ou dezenas de servidores), o autor usa o exemplo prático de uma **loja online** e evolui a arquitetura **estágio por estágio** (`0 → 1.000 → 10.000 → 100.000 → 500.000 → 1.000.000` de usuários).

**Tese central:** Escalabilidade não é empilhar tecnologias da moda desde o dia zero. Em cada patamar de crescimento surge um **gargalo específico** — e boa engenharia consiste em **medir primeiro, resolver apenas o gargalo real daquele momento e aceitar os novos trade-offs** introduzidos pela solução.

> *"System Design não é escolher as tecnologias mais famosas, é entender como o seu sistema funciona, descobrir onde estão os gargalos e evoluir a arquitetura conforme a necessidade."*

### Mapa Resumido da Evolução Arquitetural

| Marco | Gargalo Principal | Solução Introduzida | Novo Trade-off / Cuidado |
| :--- | :--- | :--- | :--- |
| **0 (Início)** | Receber requisições e persistir dados | 1 Servidor + PostgreSQL | Ponto único de falha; capacidade limitada |
| **1.000** | Consulta lenta (`3s`) por scan completo na tabela | Medição + Índice no banco | Custo extra de escrita/armazenamento no índice |
| **10.000** | Servidor único saturado no pico (centenas simultâneos) | Escala horizontal (3 instâncias) + Load Balancer | Aplicação precisa ser **stateless** (nada só em memória) |
| **100.000** | Leituras repetidas no Postgres + entrega de imagens | Cache (**Redis**) + **Amazon S3** + **CDN** | Invalidação de cache (preço desatualizado) |
| **500.000** | Checkout lento travado por tarefas secundárias (e-mail, frete) | Separação síncrono/assíncrono + **Fila** + **Workers** | Consistência eventual; retries e tratamento de falhas |
| **1.000.000** | Postgres saturado (milhares de queries/s) + operação | Otimização de queries/conexões + **Réplicas de Leitura** + Auto-scaling/Alertas/Load Test | **Replication lag** (atraso entre escrita no primário e leitura na réplica) |

### Diagrama de Evolução de Arquitetura (`0 → 1M` Usuários)

```mermaid
flowchart LR
    S0["0: 1 Servidor + Postgres"] --> S1["1k: Medir + Índice no Postgres"]
    S1 --> S2["10k: Load Balancer + 3x Back-end Stateless"]
    S2 --> S3["100k: Redis Cache-Aside + S3 + CDN"]
    S3 --> S4["500k: Fila + Workers Assíncronos"]
    S4 --> S5["1M: Read Replicas + Auto-scaling + Observabilidade"]
```

---

## 2. A Pergunta: 1 Milhão de Usuários ([`00:00 – 00:20`](https://youtu.be/o0AleUZImRo?t=0))

O vídeo abre com a pergunta padrão de entrevistas técnicas:

> *"Como você construiria um sistema capaz de suportar 1 milhão de usuários?"*

Logo na abertura, o autor desmonta o erro mais comum de candidatos júniores e plenos: achar que a resposta certa começa citando **Kubernetes**, **microsserviços** ou **20 servidores**. A proposta do vídeo é construir o sistema **literalmente do zero**, adicionando complexidade apenas quando houver justificativa técnica.

---

## 3. Do Zero: Um Servidor ([`00:20 – 00:49`](https://youtu.be/o0AleUZImRo?t=20))

- **Cenário base:** Uma **loja online** simples — o usuário entra no site, procura um produto e realiza uma compra.
- **Primeiro componente:** Um único **servidor** (um computador disponível para receber pedidos de outros computadores pela internet).
- **Fluxo de requisição e resposta:**
  1. O navegador do usuário envia uma requisição ao abrir a página de um produto.
  2. O servidor recebe, processa o pedido e devolve a resposta.

```
[ Navegador ] ──── requisição ────▶ [ Servidor ]
[ Navegador ] ◀─── resposta   ──── [ Servidor ]
```

---

## 4. Banco de Dados: Postgres ([`00:49 – 01:11`](https://youtu.be/o0AleUZImRo?t=49))

A aplicação precisa persistir dados estruturados: **produtos, preços, usuários e pedidos**. Para isso, entra o primeiro banco de dados: **PostgreSQL**.

- **Fluxo completo da Versão 1:**
  1. O navegador faz a requisição ao servidor.
  2. O servidor consulta o PostgreSQL (ex.: *"Qual é o preço desse produto?"*).
  3. O Postgres devolve a informação ao servidor.
  4. O servidor monta e envia a resposta para o navegador.

```
[ Navegador ] ◀── HTTP ──▶ [ Servidor ] ◀── SQL ──▶ [ PostgreSQL ]
                                                       (produtos, preços,
                                                        usuários, pedidos)
```

- **Decisão técnica:** Para começar, **1 servidor + 1 banco de dados** é perfeitamente suficiente. Não há necessidade de infraestrutura distribuída nesse estágio.

![Versão 1: Navegador, Servidor único e Postgres (00:58)](frames/01-versao-1-postgres.png)
*Captura real do vídeo ([`00:58`](https://youtu.be/o0AleUZImRo?t=58)) — Versão 1: Navegador, Servidor único e Postgres.*

---

## 5. 1.000 Usuários: Medir Antes de Mudar ([`01:11 – 01:37`](https://youtu.be/o0AleUZImRo?t=71))

A loja cresce para **1.000 usuários cadastrados**. A pergunta natural é: *precisamos mudar a arquitetura?*

- **Resposta:** **Não necessariamente.**
- **Distinção fundamental:** `1.000 usuários cadastrados` **não significa** `1.000 pessoas acessando ao mesmo tempo`. Na prática, talvez apenas **~10 usuários** estejam navegando simultaneamente naquele momento.
- **Métricas que realmente importam:**
  1. **Volume de requisições** recebidas pelo sistema;
  2. **Quanto trabalho** cada requisição exige;
  3. **Tempo de resposta (latência)** percebido pelo usuário.
- **Regra de ouro:** **Medir o desempenho antes de comprar mais servidores.**

---

## 6. Índice no Banco ([`01:37 – 01:55`](https://youtu.be/o0AleUZImRo?t=97))

Ao medir o sistema com 1.000 usuários, surge o primeiro problema real:

- **Sintoma:** Abrir a página de um produto está demorando **3 segundos**.
- **Diagnóstico:** O PostgreSQL está percorrendo milhares de registros de produtos (*full table scan*) para localizar apenas um item.
- **Solução:** Criar um **índice** no banco de dados.
  - *Analogia do livro:* Em vez de folhear página por página até achar o assunto, você vai direto ao índice e encontra a página exata.
- **Resultado:** A latência cai drasticamente e o gargalo é resolvido **sem adicionar nenhum servidor novo**.

```
Antes:  Query ──▶ [ Varre milhares de linhas (3s) ] ──▶ 1 produto
Depois: Query ──▶ [ Índice no Postgres ] ──▶ Acesso direto ao produto
```

---

## 7. 10 Mil Usuários: Escala Vertical x Horizontal ([`01:55 – 02:35`](https://youtu.be/o0AleUZImRo?t=115))

A loja atinge **10.000 usuários**. Em horário de pico, **centenas de pessoas** acessam o site simultaneamente e o único servidor fica sobrecarregado: requisições demoram mais, algumas começam a falhar e a experiência do usuário degrada.

O vídeo contrasta as duas abordagens clássicas de escala computacional:

| Estratégia | Como funciona | Características e Limites |
| :--- | :--- | :--- |
| **Escalabilidade Vertical** (*Scale Up*) | Aumentar a capacidade da mesma máquina (**mais CPU, mais memória RAM**) | Simples de aplicar no início, mas possui teto físico/financeiro e mantém ponto único de falha. |
| **Escalabilidade Horizontal** (*Scale Out*) | Adicionar **mais servidores** trabalhando em conjunto (ex.: passar de 1 para **3 instâncias** do back-end) | Maior capacidade agregada e tolerância a falhas, mas exige distribuição de tráfego e aplicação preparada. |

---

## 8. Load Balancer ([`02:35 – 03:04`](https://youtu.be/o0AleUZImRo?t=155))

Ao adotar **3 instâncias** do back-end, surge imediatamente uma nova questão: *quando um usuário acessa o site, para qual dos servidores a requisição deve ir?*

- **Solução:** Introduzir um **Load Balancer** (balanceador de carga) na frente das instâncias.
- **Funções do Load Balancer:**
  1. Receber as requisições dos navegadores e distribuí-las entre os servidores disponíveis;
  2. Detectar se um servidor ficou indisponível e **parar de enviar tráfego para ele**.

```
                  ┌──▶ [ Back-end 1 ] ──┐
[ Navegador ] ──▶ [ Load Balancer ] ──┼──▶ [ Back-end 2 ] ──┼──▶ [ PostgreSQL ]
                  └──▶ [ Back-end 3 ] ──┘
```

- **Requisito arquitetural crítico (Aplicação *Stateless*):**
  Os servidores **não devem depender de informações guardadas apenas na memória local de uma instância** (como sessão em memória), porque a próxima requisição do mesmo usuário pode ser roteada pelo Load Balancer para outra instância. A aplicação precisa estar preparada para rodar de forma independente em múltiplas instâncias.

![10 mil usuários: Load Balancer e múltiplas instâncias backend (02:32)](frames/02-10k-load-balancer.png)
*Captura real do vídeo ([`02:32`](https://youtu.be/o0AleUZImRo?t=152)) — 10 mil usuários: transição para múltiplas instâncias de back-end e Load Balancer.*

---

## 9. 100 Mil Usuários: Cache com Redis ([`03:04 – 03:55`](https://youtu.be/o0AleUZImRo?t=184))

A loja chega a **100.000 usuários cadastrados**. Milhares de pessoas consultam os **mesmos produtos** todos os dias (ex.: nome, descrição e preço de um tênis).

- **Gargalo:** O back-end consulta repetidamente as mesmas informações no PostgreSQL o tempo inteiro.
- **Solução:** Introduzir uma camada de **Cache** em memória usando **Redis** (padrão *Cache-Aside*).
- **Fluxo do Cache com Redis:**
  1. O **1º usuário** pede um produto → o back-end procura no Redis (*cache miss*).
  2. Como não encontrou, consulta o **Postgres**, devolve os dados ao usuário e **salva uma cópia no Redis**.
  3. Quando o **próximo usuário** pedir o mesmo produto → o back-end responde diretamente usando o **Redis**, poupando trabalho repetido no banco.

```
                  ┌── (1) Busca ──▶ [ Redis (Cache) ]
[ Back-end ] ─────┤
                  └── (2) Se miss ──▶ [ PostgreSQL ] ──▶ grava cópia no Redis
```

- **Trade-off crítico — Invalidação de Cache:**
  Se o preço de um produto mudar no banco, é obrigatório **atualizar ou invalidar** a entrada correspondente no Redis. Caso contrário, o sistema continuará exibindo um **preço antigo** aos clientes.

![100 mil usuários: Cache-aside com Redis (03:32)](frames/03-100k-cache-redis.png)
*Captura real do vídeo ([`03:32`](https://youtu.be/o0AleUZImRo?t=212)) — 100 mil usuários: Cache-aside com Redis.*

---

## 10. Imagens: S3 + CDN ([`03:55 – 04:24`](https://youtu.be/o0AleUZImRo?t=235))

Ainda na faixa de **100.000 usuários**, o vídeo aponta outro desperdício de recursos: obrigar o back-end da aplicação a servir todas as **imagens dos produtos** a cada acesso.

- **Solução:**
  1. Armazenar imagens e arquivos estáticos em um serviço de *object storage* como o **Amazon S3**;
  2. Distribuir esses arquivos por meio de uma **CDN** (*Content Delivery Network* — rede de servidores distribuídos geograficamente).
- **Benefício:** Imagens e ativos estáticos são entregues a partir de pontos mais próximos do usuário final, com menor latência e **sem passar pelo back-end** em todas as solicitações.

```
[ Navegador ] ──▶ [ CDN ] ──▶ (miss) ──▶ [ Amazon S3 ]
   (arquivos estáticos e imagens não passam pelo Back-end)
```

![100 mil usuários: Imagens e estáticos no S3 + CDN (04:06)](frames/04-100k-s3-cdn.png)
*Captura real do vídeo ([`04:06`](https://youtu.be/o0AleUZImRo?t=246)) — 100 mil usuários: Imagens e estáticos no S3 + CDN.*

---

## 11. 500 Mil Usuários: Fila e Workers ([`04:24 – 05:23`](https://youtu.be/o0AleUZImRo?t=264))

Com **500.000 usuários**, o gargalo aparece no fluxo de **finalização de compra (checkout)**. Ao concluir um pedido, o sistema precisa executar várias etapas:

1. Registrar o pedido;
2. Confirmar o pagamento;
3. Enviar um e-mail de confirmação;
4. Iniciar integração com a transportadora.

- **Pergunta-chave:** *O cliente precisa ficar esperando tudo isso terminar para receber a confirmação da compra?* **Não.**
- **Separação entre processamento imediato e segundo plano** *(exibido no diagrama como `agora: 1 e 2 / depois: 3 e 4`)*:
  - **Síncrono (agora):** Registrar o pedido e confirmar o pagamento (etapas essenciais).
  - **Assíncrono (depois, em segundo plano):** Enviar e-mail de confirmação e integrar com a transportadora.
- **Solução:** Introduzir **Filas** e **Workers**.
  - A **Fila** funciona como uma lista de tarefas aguardando processamento. O back-end apenas registra na fila que um e-mail precisa ser enviado e responde rápido ao cliente.
  - O **Worker** é um processo separado que retira tarefas da fila e executa o trabalho em segundo plano.

```
[ Back-end ] ──▶ [ Fila de Tarefas ] ──▶ [ Workers ] ──▶ [ Serviço de E-mail ]
  (responde                                           └─▶ [ Transportadora ]
   rápido)
```

- **Resiliência e picos de tráfego:**
  - Se **1.000 compras** acontecerem quase ao mesmo tempo, os workers absorvem e processam os e-mails gradualmente sem travar o checkout dos clientes.
  - Se o serviço de e-mail ficar temporariamente indisponível, é possível configurar **tentativas de reprocessamento (*retries*)**, evitando perder tarefas por falhas momentâneas.

![500 mil usuários: Fila e Workers assíncronos (05:06)](frames/05-500k-fila-workers.png)
*Captura real do vídeo ([`05:06`](https://youtu.be/o0AleUZImRo?t=306)) — 500 mil usuários: Fila e Workers assíncronos.*

### Fluxo de Leitura/Escrita com Cache-Aside (Redis) + Invalidação + Fila Assíncrona

```mermaid
sequenceDiagram
    autonumber
    actor U as Navegador
    participant API as Back-end Stateless
    participant R as Redis Cache
    participant DB as Postgres Principal
    participant Q as Fila
    participant W as Workers
    participant E as Servico de Email e Frete

    Note over U,DB: 1. Leitura de Produto - Cache-Aside
    U->>API: GET /produto/tenis
    API->>R: GET produto_tenis
    alt Cache Hit
        R-->>API: Retorna dados em memoria
    else Cache Miss
        R-->>API: Miss
        API->>DB: SELECT produto com indice
        DB-->>API: Dados do produto
        API->>R: SET produto_tenis com TTL
    end
    API-->>U: 200 OK - exibe produto

    Note over U,R: 2. Escrita e Invalidacao de Cache
    API->>DB: UPDATE produtos SET preco = novo_preco
    DB-->>API: Commit confirmado
    API->>R: DEL ou UPDATE produto_tenis para evitar preco antigo

    Note over U,E: 3. Checkout - Sincrono + Fila Assincrona
    U->>API: POST /checkout
    API->>DB: 1. Registra pedido + 2. Confirma pagamento
    DB-->>API: Pedido confirmado
    API->>Q: Enfileira 3. email + 4. transportadora
    API-->>U: 201 Created - resposta imediata
    Q->>W: Worker consome tarefa em segundo plano
    W->>E: Envia email e integra frete com retries
```

---

## 12. 1 Milhão: O Gargalo no Banco ([`05:23 – 05:51`](https://youtu.be/o0AleUZImRo?t=323))

A loja atinge **1 milhão de usuários cadastrados**. A arquitetura já conta com múltiplas instâncias de back-end, Load Balancer, Redis, S3 + CDN, Fila e Workers.

- **Novo gargalo:** O **PostgreSQL** continua sendo o núcleo central de dados e, sob **milhares de consultas por segundo**, passa a ser o principal ponto de saturação.
- **Antes de adicionar mais infraestrutura, otimize o existente:**
  1. Descobrir quais consultas (*queries*) consomem mais recursos;
  2. **Melhorar índices**;
  3. **Otimizar queries**;
  4. **Controlar quantas conexões** os servidores abrem simultaneamente com o banco (*connection pooling* / limite de conexões).

---

## 13. Réplicas de Leitura ([`05:51 – 06:16`](https://youtu.be/o0AleUZImRo?t=351))

Se, mesmo após otimizar índices, queries e conexões, o volume de **leituras** continuar sobrecarregando o banco, entra a próxima camada de escala: **Réplicas de Leitura (*Read Replicas*)**.

- **Como funciona:**
  - O **banco principal (Primário)** continua recebendo todas as **escritas** (`INSERT`, `UPDATE`, `DELETE`).
  - As **Réplicas de Leitura** mantêm cópias sincronizadas dos dados e absorvem parte das **consultas de leitura** (`SELECT`).

```
                  ┌── escritas ──▶ [ Postgres Principal ]
[ Back-end ] ─────┤                       │ (replicação)
                  └── leituras ──▶ [ Réplica 1 ] / [ Réplica 2 ]
```

- **Trade-off crítico — Atraso de Replicação (*Replication Lag*):**
  Uma réplica pode levar algum tempo para receber uma alteração recém-gravada no banco principal. Operações que precisam enxergar imediatamente o dado atualizado devem considerar esse comportamento (não ler cegamente de uma réplica logo após escrever).

![1 milhão de usuários: Réplicas de leitura no Postgres (05:52)](frames/06-1m-replicas-leitura.png)
*Captura real do vídeo ([`05:52`](https://youtu.be/o0AleUZImRo?t=352)) — 1 milhão de usuários: transição do Postgres central para Réplicas de leitura.*

---

## 14. Escalar e Observar ([`06:16 – 06:51`](https://youtu.be/o0AleUZImRo?t=376))

Para sustentar crescimento contínuo além do marco de 1 milhão, o vídeo destaca três práticas operacionais essenciais:

1. **Auto-scaling:** Aumentar (e reduzir) a quantidade de instâncias automaticamente conforme a demanda real;
2. **Observabilidade e Alertas:** Monitorar erros, métricas e configurar alertas proativos;
3. **Testes de Carga:** Simular alto volume de acessos simultâneos no sistema para descobrir onde ele começa a quebrar *antes* que aconteça com usuários reais.

### Arquitetura Completa ao Final da Evolução

```
                                  ┌──▶ [ S3 ] ◀── [ CDN ] ◀──┐
                                  │                          │
[ Navegador ] ────────────────────┴──▶ [ Load Balancer ]     │ (estáticos)
                                             │               │
                        ┌────────────────────┼───────────────┤
                        ▼                    ▼               ▼
                  [ Back-end 1 ]       [ Back-end 2 ]  [ Back-end 3 ]
                        │                    │               │
          ┌─────────────┼────────────────────┴───────────────┤
          ▼             ▼                                    ▼
      [ Redis ]    [ Fila ] ──▶ [ Workers ]          [ Monitorar / Alertas ]
      (Cache)         │         (E-mail/Frete)
                      ▼
             [ Postgres Principal ] ──▶ [ Réplica 1 ] / [ Réplica 2 ]
                 (Escritas)                 (Leituras)
```

```mermaid
flowchart TD
    Browser["Navegador do Usuário"]
    CDN["CDN - Rede Distribuída"]
    S3["Amazon S3 - Imagens e Estáticos"]
    LB["Load Balancer"]

    subgraph API["APIs Stateless (Auto-scaling)"]
        BE1["Back-end Instância 1"]
        BE2["Back-end Instância 2"]
        BE3["Back-end Instância 3"]
    end

    Redis["Redis - Cache-Aside"]
    Queue["Fila de Tarefas"]
    Workers["Workers Assíncronos"]
    Email["Serviço de E-mail e Frete"]
    PGPrimary[("Postgres Primary - Escritas")]
    PGRep1[("Read Replica 1")]
    PGRep2[("Read Replica 2")]
    Obs["Observabilidade - Logs, Métricas, Alertas"]

    Browser -->|"Estáticos e imagens"| CDN
    CDN -->|"Cache miss"| S3
    Browser -->|"Requisições HTTP"| LB
    LB --> BE1
    LB --> BE2
    LB --> BE3

    BE1 <-->|"Leitura e gravação"| Redis
    BE2 <-->|"Leitura e gravação"| Redis
    BE3 <-->|"Leitura e gravação"| Redis

    BE1 -->|"Escritas"| PGPrimary
    BE2 -->|"Escritas"| PGPrimary
    BE3 -->|"Escritas"| PGPrimary

    BE1 -->|"Leituras"| PGRep1
    BE2 -->|"Leituras"| PGRep2
    BE3 -->|"Leituras"| PGRep1

    PGPrimary -->|"Replicação"| PGRep1
    PGPrimary -->|"Replicação"| PGRep2

    BE1 -->|"Publica job"| Queue
    BE2 -->|"Publica job"| Queue
    BE3 -->|"Publica job"| Queue

    Queue --> Workers
    Workers -->|"Retries"| Email

    API -.->|"Métricas e erros"| Obs
    PGPrimary -.->|"Saúde e carga"| Obs
```

![Arquitetura final completa com Observabilidade (06:32)](frames/07-1m-arquitetura-completa.png)
*Captura real do vídeo ([`06:32`](https://youtu.be/o0AleUZImRo?t=392)) — Arquitetura final completa com Observabilidade.*

---

## 15. Cadastrados ≠ Ativos ([`06:51 – 07:10`](https://youtu.be/o0AleUZImRo?t=411))

Aqui está a advertência mais importante do vídeo para entrevistas e projetos reais:

- **1 milhão de usuários cadastrados** ≠ necessidade automática de toda essa infraestrutura.
- **Comparação direta:**
  - Uma aplicação com **1 milhão de usuários cadastrados** e **poucos acessos por dia** pode rodar tranquilamente em uma **arquitetura muito simples**.
  - Um sistema com **100 mil usuários extremamente ativos** (alta concorrência e muitas requisições/s) pode exigir **muito mais infraestrutura**.

> O que dimensiona a arquitetura é o **tráfego concorrente e o padrão de carga** (RPS, leitura vs. escrita, payload), não o número absoluto de linhas na tabela `users`.

---

## 16. O Que System Design É de Verdade ([`07:10 – 07:20`](https://youtu.be/o0AleUZImRo?t=430))

Síntese final do autor sobre a disciplina:

> *"System Design não é escolher as tecnologias mais famosas, é entender como o seu sistema funciona, descobrir onde estão os gargalos e evoluir a arquitetura conforme a necessidade."*

---

## 17. Mentoria: Vaga em Dólar ([`07:20 – 08:02`](https://youtu.be/o0AleUZImRo?t=440))

Nos 42 segundos finais, Lucas apresenta a mentoria individual da **Devs Mafia** (para desenvolvedores buscando vagas internacionais pagando entre US$ 6 mil e US$ 10 mil, salários maiores no Brasil ou o primeiro emprego) e menciona o material gratuito na descrição (*System Design em um fim de semana*).

---

## 18. Checklist Prático de Estudo e Entrevista de System Design

Use esta lista como roteiro ao responder perguntas de System Design ou planejar a evolução de um produto real:

- [ ] **Começar simples:** Iniciar com 1 servidor + 1 banco relacional (ex.: PostgreSQL) antes de propor sistemas distribuídos.
- [ ] **Separar cadastrados de ativos:** Perguntar na entrevista qual é o tráfego concorrente (DAU/MAU, RPS de leitura e escrita), não apenas o total de cadastros.
- [ ] **Medir antes de escalar:** Identificar latência e gargalos reais (ex.: *full table scan*) e resolver com índices/queries antes de adicionar máquinas.
- [ ] **Preparar o back-end para ser Stateless:** Garantir que nada crítico (como sessão) fique preso na memória local de uma instância antes de colocar múltiplas réplicas atrás de um Load Balancer.
- [ ] **Aplicar Cache com plano de invalidação:** Usar Redis para leituras repetidas (*Cache-Aside*), definindo TTL ou invalidação explícita quando dados críticos (como preços) mudarem.
- [ ] **Tirar estáticos do caminho do back-end:** Mover imagens e arquivos para Object Storage (S3) + CDN.
- [ ] **Desacoplar tarefas lentas do caminho crítico:** Separar operações síncronas essenciais (pedido + pagamento) das assíncronas (e-mail, transportadora) com Fila + Workers + política de *retries*.
- [ ] **Proteger o banco antes de replicar:** Otimizar queries, revisar índices e controlar o pool de conexões; só então adicionar Réplicas de Leitura considerando o *replication lag*.
- [ ] **Fechar com observabilidade e validação:** Prever auto-scaling, logs/alertas e testes de carga para validar limites antes da produção.

---

## 19. Análise Crítica (Pontos Fortes, Lacunas e Trade-offs)

### Pontos Fortes
- **Didática progressiva exemplar:** Em apenas 8 minutos, conduz o espectador de 1 servidor até uma arquitetura distribuída completa sem saltos mágicos — cada componente entra exatamente para resolver um gargalo concreto.
- **Mentalidade pragmática de engenharia:** Combate o *resume-driven development* (começar com Kubernetes e microsserviços sem necessidade) e reforça a regra de ouro de **medir antes de mudar**.
- **Visibilidade clara de trade-offs:** Não vende soluções como mágica; aponta explicitamente estado em memória no Load Balancer, invalidação de cache no Redis, retries em filas e atraso de replicação em Read Replicas.
- **Distinção crucial `Cadastrados ≠ Ativos`:** Ponto que frequentemente diferencia candidatos sêniores de júniores em entrevistas de System Design.

### Lacunas, Simplificações e Pontos de Atenção
- **Escala de escrita no banco (*Write Scaling*):** O vídeo resolve bem o gargalo de leitura com índices, Redis e réplicas de leitura, mas não aborda o próximo passo caso as **escritas** saturem o Postgres primário (ex.: particionamento, *sharding* ou bancos especializados).
- **Consistência e concorrência no e-commerce:** Em uma loja online real sob alta carga, há desafios críticos não detalhados no vídeo, como **controle de estoque concorrente** (evitar vender o último item duas vezes), **idempotência no pagamento** e **Dead Letter Queues (DLQ)** para workers que falham após N retries.
- **Load Balancer como SPOF e SSL/DNS:** O diagrama mostra um único nó de Load Balancer sem mencionar redundância (Active-Passive / DNS / Anycast) ou *connection pooler* explícito (como PgBouncer) ao falar de limite de conexões no Postgres.
- **Bloco final comercial:** Os últimos 42 segundos são dedicados à venda da mentoria (esperado no formato YouTube, mas sem conteúdo técnico adicional).

### Veredito
Um dos melhores materiais introdutórios curtos em português para estruturar o raciocínio de **evolução arquitetural** em entrevistas de System Design. Serve perfeitamente como espinha dorsal mental para responder *"como escalar do zero a 1M"*, devendo ser complementado em estudos avançados com **idempotência, controle de concorrência em estoque, sharding de escrita e DLQs**.

---

## 20. Referências e Links Citados

- **Vídeo original (YouTube):** [System Design: Escalando uma Arquitetura do Zero a Um Milhão de Usuários — Lucas Albuquerque](https://youtu.be/o0AleUZImRo)
- **Material gratuito citado na descrição:** [System Design em um fim de semana (Devs Mafia)](https://www.devsmafia.com/m/system-design?utm_source=youtube&utm_medium=organic&utm_campaign=youtube-videos&utm_content=o0AleUZImRo)
- **Mentoria citada no vídeo:** [Mentoria Devs Mafia](https://www.devsmafia.com/mentoria?utm_source=youtube&utm_medium=organic&utm_campaign=youtube-videos&utm_content=o0AleUZImRo)
- **Instagram do autor:** [@lucasadvice](https://www.instagram.com/lucasadvice)

---

## 21. Diagramas e Capturas Visuais do Vídeo

Índice consolidado dos diagramas Mermaid e das 7 capturas reais extraídas do vídeo ([`frames/`](frames/)):

- **Diagramas Mermaid adicionados neste documento:**
  1. [Diagrama de Evolução de Arquitetura (`0 → 1M` Usuários)](#diagrama-de-evolução-de-arquitetura-0--1m-usuários) (Seção 1)
  2. [Fluxo de Leitura/Escrita com Cache-Aside (Redis) + Invalidação + Fila Assíncrona](#fluxo-de-leituraescrita-com-cache-aside-redis--invalidação--fila-assíncrona) (Seção 11)
  3. [Arquitetura Completa ao Final da Evolução](#arquitetura-completa-ao-final-da-evolução) (Seção 14)

### Índice de Frames Reais do Vídeo

| Frame | Timestamp | Marco | Descrição | Seção |
| :--- | :--- | :--- | :--- | :--- |
| [`01-versao-1-postgres.png`](frames/01-versao-1-postgres.png) | [`00:58`](https://youtu.be/o0AleUZImRo?t=58) | **0 / Versão 1** | Navegador, Servidor único e Postgres | [Seção 4](#4-banco-de-dados-postgres-0049--0111) |
| [`02-10k-load-balancer.png`](frames/02-10k-load-balancer.png) | [`02:32`](https://youtu.be/o0AleUZImRo?t=152) | **10 mil** | Load Balancer e múltiplas instâncias backend | [Seção 8](#8-load-balancer-0235--0304) |
| [`03-100k-cache-redis.png`](frames/03-100k-cache-redis.png) | [`03:32`](https://youtu.be/o0AleUZImRo?t=212) | **100 mil** | Cache-aside com Redis | [Seção 9](#9-100-mil-usuários-cache-com-redis-0304--0355) |
| [`04-100k-s3-cdn.png`](frames/04-100k-s3-cdn.png) | [`04:06`](https://youtu.be/o0AleUZImRo?t=246) | **100 mil** | Imagens e estáticos no S3 + CDN | [Seção 10](#10-imagens-s3--cdn-0355--0424) |
| [`05-500k-fila-workers.png`](frames/05-500k-fila-workers.png) | [`05:06`](https://youtu.be/o0AleUZImRo?t=306) | **500 mil** | Fila e Workers assíncronos | [Seção 11](#11-500-mil-usuários-fila-e-workers-0424--0523) |
| [`06-1m-replicas-leitura.png`](frames/06-1m-replicas-leitura.png) | [`05:52`](https://youtu.be/o0AleUZImRo?t=352) | **1 milhão** | Réplicas de leitura no Postgres | [Seção 13](#13-réplicas-de-leitura-0551--0616) |
| [`07-1m-arquitetura-completa.png`](frames/07-1m-arquitetura-completa.png) | [`06:32`](https://youtu.be/o0AleUZImRo?t=392) | **1 milhão** | Arquitetura final completa com Observabilidade | [Seção 14](#14-escalar-e-observar-0616--0651) |
