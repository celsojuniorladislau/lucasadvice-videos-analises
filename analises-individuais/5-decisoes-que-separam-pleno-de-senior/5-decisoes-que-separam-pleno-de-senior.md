# Documentação Completa: 5 Decisões que Separam um Dev Pleno de um Sênior

> **Fonte documentada:** Vídeo *"5 decisões que separam um dev pleno de um sênior"* — **Lucas Albuquerque** (Devs Mafia)  
> **Link do vídeo:** [https://youtu.be/xmQDaBI4X-s](https://youtu.be/xmQDaBI4X-s)  
> **Publicado em:** 08/12/2026 | **Duração:** 09m27s (`567s`)  
> **Formato original:** Apresentação em slides minimalistas em modo escuro com diagramas de fluxo, cards comparativos e simulações de perguntas de entrevista técnica.

---

## Sumário

1. [Visão Geral e Tese Central](#1-visão-geral-e-tese-central)
2. [Decisão 01: Arquitetura Síncrona vs. Assíncrona (`00:00 – 01:09`)](#2-decisão-01-arquitetura-síncrona-vs-assíncrona-0000--0109)
3. [Decisão 02: SQL vs. NoSQL (`01:09 – 02:51`)](#3-decisão-02-sql-vs-nosql-0109--0251)
4. [Decisão 03: Monolito vs. Microsserviços (`02:51 – 05:14`)](#4-decisão-03-monolito-vs-microsserviços-0251--0514)
5. [Decisão 04: Quando Adicionar Cache e Qual Estratégia Usar (`05:14 – 06:47`)](#5-decisão-04-quando-adicionar-cache-e-qual-estratégia-usar-0514--0647)
6. [Decisão 05: Quando Usar IA vs. Código Determinístico (`06:47 – 08:55`)](#6-decisão-05-quando-usar-ia-vs-código-determinístico-0647--0855)
7. [Direcionamento de Carreira e Conclusão (`08:55 – 09:27`)](#7-direcionamento-de-carreira-e-conclusão-0855--0927)
8. [Checklist Prático de Decisão Arquitetural](#8-checklist-prático-de-decisão-arquitetural)
9. [Análise Crítica Equilibrada](#9-análise-crítica-equilibrada)
10. [Referências e Links Citados](#10-referências-e-links-citados)

---

## 1. Visão Geral e Tese Central

O vídeo apresenta **cinco decisões técnicas de arquitetura** que todo desenvolvedor sênior precisa saber tomar — e principalmente **defender em entrevistas e em produção** — explicando não apenas quando escolher cada abordagem, mas **qual o custo real (trade-off)** de cada escolha.

**Tese central:** *Não existe arquitetura gratuita.* Toda decisão técnica resolve um conjunto de problemas e, inevitavelmente, **introduz novos problemas e custos operacionais**. A diferença entre um desenvolvedor pleno e um sênior está em:

1. **Entender o problema real e o domínio** antes de escolher uma tecnologia;
2. **Identificar o caminho crítico** versus o que pode ser adiado ou isolado;
3. **Considerar o contexto do negócio** (tamanho do time, orçamento, estágio da empresa);
4. **Conhecer e assumir conscientemente os trade-offs** da escolha feita, em vez de repetir respostas rasas ou seguir *hype*.

| # | Decisão | Erro típico (visão rasa) | Postura sênior | Custo / Trade-off da solução avançada |
| :--- | :--- | :--- | :--- | :--- |
| **01** | **Síncrono vs. Assíncrono** | Colocar tudo dentro do endpoint de checkout. | Separar caminho crítico (durável) de workers assíncronos (*transactional outbox*). | Retries, mensagens duplicadas, idempotência, monitoramento e consistência eventual. |
| **02** | **SQL vs. NoSQL** | Responder *"NoSQL porque escala mais"* sem saber explicar o quê. | Avaliar domínio, relacionamentos, padrões de acesso e consistência; usar um banco por problema. | Cada tecnologia adicional aumenta a complexidade operacional. |
| **03** | **Monolito vs. Microsserviços** | Começar startup pequena (3 devs, 50 clientes) já com microsserviços. | Iniciar com **monolito modular** e só extrair serviços por necessidade real de escala/deploy. | Microsserviços trazem rede, falha distribuída, contratos, observabilidade e múltiplas pipelines. |
| **04** | **Quando usar Cache** | Instalar Redis imediatamente ao ver um endpoint lento. | Diagnosticar o gargalo antes; avaliar tolerância a dados desatualizados e invalidação. | Complexidade de invalidação, indisponibilidade do cache e *cache stampede*. |
| **05** | **IA vs. Código Determinístico** | Transformar tudo em agente de IA, até regras de `if`. | Combinar componentes probabilísticos (IA interpreta/propõe) e determinísticos (código valida/executa). | Custo, latência, imprevisibilidade, observabilidade, qualidade e fallback. |

---

## 2. Decisão 01: Arquitetura Síncrona vs. Assíncrona ([`00:00 – 01:09`](https://youtu.be/xmQDaBI4X-s?t=0))

### O Cenário: Fluxo de Compra (Checkout)
Um usuário acabou de realizar uma compra na aplicação. Quatro ações precisam ocorrer:
1. Registrar o pedido;
2. Enviar um e-mail de confirmação;
3. Atualizar o CRM;
4. Gerar um relatório.

### A Abordagem Ingênua (Tudo Síncrono no Endpoint)
Um desenvolvedor menos experiente coloca todas as quatro operações dentro do endpoint de checkout.
- **Funciona?** Sim, no caminho feliz.
- **Onde quebra?**
  - E se o serviço de e-mail estiver indisponível?
  - E se o CRM demorar **10 segundos** para responder?
  - *Por que o cliente precisa esperar uma operação que não é necessária para confirmar a compra?*

### A Abordagem Sênior: Caminho Crítico + Processamento Assíncrono
1. **Identificar o caminho crítico:** separar o que é indispensável para confirmar a requisição do que pode acontecer posteriormente.
2. **Persistência durável:** registrar o pedido e o evento correspondente de maneira durável — possivelmente utilizando o padrão **Transactional Outbox**.
3. **Processamento secundário:** **workers** processam as operações secundárias (e-mail, CRM, relatório) de forma assíncrona.

### O Custo / Trade-off da Escolha
> *"Não existe arquitetura gratuita. Toda decisão resolve determinados problemas e introduz outros."*

Ao adotar arquitetura assíncrona, você resolve latência e acoplamento no checkout, mas introduz cinco novos desafios de engenharia:
- **Retries** (retentativas em caso de falha);
- **Mensagens duplicadas**;
- **Idempotência** (garantir que reprocessar uma mensagem não gere efeitos duplicados);
- **Monitoramento** (visibilidade de filas, falhas e atrasos);
- **Consistência eventual** (os sistemas secundários não refletem a mudança instantaneamente).

---

## 3. Decisão 02: SQL vs. NoSQL ([`01:09 – 02:51`](https://youtu.be/xmQDaBI4X-s?t=69))

### A Pior Resposta de Entrevista
Lucas destaca que uma das piores respostas possíveis em uma entrevista de arquitetura é dizer:
> *"Vou usar NoSQL porque ele escala mais."*

Quando o entrevistador aprofunda em um cenário como uma **plataforma de pagamentos** e pergunta: **"Escala o quê?"** — *escrita, leitura, volume de dados ou número de conexões?* — quem deu essa resposta geralmente não sabe responder, pois apenas repetiu uma ideia rasa sem entender o problema.

### Critérios Reais de Decisão
Antes de escolher um banco de dados, é necessário compreender quatro fatores:
1. **Domínio do produto**;
2. **Relacionamentos entre os dados**;
3. **Padrões de acesso**;
4. **Garantias de consistência necessárias**.

### Exemplos Práticos e Stack Real (Cada Caso, um Banco)
- **Sistema financeiro / pagamentos:** o autor começaria com **PostgreSQL**, por exigir **transações**, **integridade referencial** e **garantias sobre operações**.
- **Volume massivo de eventos:** em sistemas com volume enorme de dados/eventos, padrões de acesso previsíveis e requisitos específicos de distribuição, tecnologias NoSQL ou especializadas podem fazer mais sentido.
- **Arquitetura políglota (stack citada da Hubble, startup onde Lucas é CTO):**
  - **PostgreSQL** → dados transacionais;
  - **Redis** → cache;
  - **ClickHouse** → analytics.

### O Custo / Trade-off da Escolha
- **Cada tecnologia adicionada aumenta a complexidade operacional** (infraestrutura, backup, monitoramento, conhecimento do time).
- **Regra de ouro:** não escolha banco de dados pela quantidade de estrelas no GitHub ou por recomendação genérica, mas pelo **problema real que ele resolve**.

---

## 4. Decisão 03: Monolito vs. Microsserviços ([`02:51 – 05:14`](https://youtu.be/xmQDaBI4X-s?t=171))

### O Cenário: Founding Engineer em Startup
Imagine entrar como *founding engineer* em uma startup com **3 desenvolvedores** e **50 clientes**. Faz sentido começar construindo uma arquitetura de microsserviços?

**Resposta direta:** Não — a menos que exista um caso muito específico.

### Os Problemas que Microsserviços Introduzem Prematuramente
Ao fatiar o sistema em microsserviços cedo demais, você passa a lidar com problemas que não tinha:
- **Comunicação via rede** (latência e serialização no lugar de chamadas em memória);
- **Falha distribuída**;
- **Contratos entre serviços** (versionamento e quebra de compatibilidade);
- **Observabilidade distribuída** (tracing entre múltiplos serviços);
- **Múltiplas pipelines de deployment**.

### Caso Real Citado: Hubble (US$ 4 Milhões Captados)
Lucas relata que na **Hubble**, mesmo após captar **US$ 4 milhões** e alcançar tração relevante, a empresa continua operando com um **monolito modular** — e ele afirma nem saber se em algum momento fará sentido migrar para microsserviços. Se tivessem adotado microsserviços cedo, teriam introduzido complexidade que talvez impedisse a empresa de avançar naquele estágio.

### Estratégia Recomendada: Monolito Modular Primeiro
1. Começar com um **monolito modular**, com **fronteiras/estabilidade bem definidas** e **baixo acoplamento entre módulos** (cita **NestJS** como um favorito da comunidade para essa estruturação).
2. Conforme o sistema cresce, identificar componentes que realmente precisem:
   - **Escalar independentemente**, ou
   - Ter **requisitos diferentes de disponibilidade e deployment**.
3. Somente a partir desse momento considerar **extrair um serviço**.

### Contexto Organizacional e Overengineering
A arquitetura não considera apenas o código, mas também:
- **Tamanho do time**;
- **Orçamento**;
- **Momento da empresa**.

Sobre *overengineering* (exibido nos slides como *"Saiba diferenciar: É incompetência técnica vs. Mostra o que você sabe"*):
- Construir uma arquitetura sofisticada para um problema simples **não faz de você um engenheiro melhor**.
- Na era do *AI Engineering*, pode fazer sentido explorar tecnologias mais complexas em projetos pessoais para **mostrar conhecimento no currículo**, mas sabendo diferenciar o que é vitrine de currículo do que deve ir para produção.

---

## 5. Decisão 04: Quando Adicionar Cache e Qual Estratégia Usar ([`05:14 – 06:47`](https://youtu.be/xmQDaBI4X-s?t=314))

O autor destaca esta como uma das perguntas historicamente mais difíceis de responder bem. O erro clássico diante de um endpoint lento é **instalar o Redis imediatamente** sem investigar a causa raiz.

### Passo 1 — Diagnosticar o Gargalo Antes de Adicionar Infraestrutura
Antes de criar uma nova camada de cache, pergunte: **por que o endpoint está lento?**
1. **Problema de indexação?**
2. **Query fazendo *full table scan*?**
3. **Problema de N+1** (múltiplas queries em loop)?
4. **Chamada externa lenta?**

### Passo 2 — Avaliar Tolerância a Dados Desatualizados (*Staleness*)
Se realmente houver benefício em adicionar cache, é preciso responder **por quanto tempo os dados podem ficar desatualizados**. Cada domínio tem requisitos completamente diferentes:
- **Preço de um produto**;
- **Saldo de uma conta bancária**;
- **Lista de artigos de um blog**;
- **Requisitos específicos do seu negócio**.

### Passo 3 — Desafios de Operação e O Custo do Cache
> *"Adicionar cache é fácil; manter um sistema com cache funcionando corretamente é outra história."*

Três problemas críticos que precisam de resposta:
1. **Estratégia de invalidação:** como e quando invalidar ou atualizar o dado em cache?
2. **Indisponibilidade do cache:** o que acontece com a aplicação se o Redis/cache ficar indisponível?
3. **Cache Stampede:** como evitar que milhares de requisições simultâneas consultem o banco de dados ao mesmo tempo no instante em que o cache expira?

---

## 6. Decisão 05: Quando Usar IA vs. Código Determinístico ([`06:47 – 08:55`](https://youtu.be/xmQDaBI4X-s?t=407))

### O Modismo: "Tudo Vira AI"
Existe hoje uma tendência de transformar absolutamente tudo em IA — incluindo regras triviais que um simples `if` resolveria dentro de um agente.

### Onde Cada Um Ganha
- **Código Determinístico vence:** calcular a **comissão de um vendedor**.
  - Possui regras determinísticas claras;
  - Usar um LLM aqui adiciona **custo**, **latência** e **imprevisibilidade** a algo resolvido com poucas linhas de código.
- **Inteligência Artificial vence:** analisar **milhares de documentos não estruturados** e identificar informações relevantes.
  - Seria extremamente complexo (ou inviável) resolver apenas com regras tradicionais.

### A Arquitetura Ideal: Híbrida (Probabilístico + Determinístico)
As melhores arquiteturas de IA combinam os dois mundos:
- **IA (componente probabilístico):** interpreta informações, identifica intenções e propõe ações.
- **Software tradicional (componente determinístico):** valida, controla permissões e executa operações críticas.

> **Nota sobre entrevistas e *code challenges*:** Lucas comenta que em desafios técnicos recentes (como um *code challenge* que fez para uma empresa de São Francisco), os avaliadores inserem **de propósito** cenários mistos ("parte pro código, parte pro agente") justamente para testar se o candidato sabe separar o que deve ir para a camada determinística do que deve chamar o agente.

### O Custo de Usar IA em Produção
Se decidir usar IA, o engenheiro precisa projetar cinco aspectos obrigatórios:
1. **Observabilidade**;
2. **Qualidade**;
3. **Latência**;
4. **Custo**;
5. **Mecanismo de fallback**.

> *"Um software engineer precisa saber onde termina a inteligência artificial e onde começa a engenharia de software tradicional."*

---

## 7. Direcionamento de Carreira e Conclusão ([`08:55 – 09:27`](https://youtu.be/xmQDaBI4X-s?t=535))

Lucas encerra com um conselho direto dividido por momento de carreira ("Pra quem está onde"):
- **Para quem está começando hoje:** estude os fundamentos do zero até chegar em **AI Engineer**, pois é onde se concentra a maior demanda de vagas.
- **Para quem já é engenheiro de software e está preocupado com o mercado:** atualize-se e aprenda **AI Engineering** para ampliar significativamente a procura por recrutadores.

---

## 8. Checklist Prático de Decisão Arquitetural

Use este checklist ao projetar novas funcionalidades, revisar PRs ou se preparar para entrevistas de *System Design*:

- [ ] **1. Separei o caminho crítico?** Identifiquei o que precisa responder ao usuário agora vs. o que pode ir para workers assíncronos.
- [ ] **2. Tratei os custos do assíncrono?** Se usei filas/eventos, defini *transactional outbox*, retries, idempotência e monitoramento.
- [ ] **3. Justifiquei o banco pelo domínio?** Escolhi SQL/NoSQL com base em relacionamentos, padrões de acesso e consistência — não por *"escala mais"*.
- [ ] **4. Calculei o custo operacional de múltiplos bancos?** Avaliei se o ganho de adicionar Redis/ClickHouse/etc. compensa a complexidade extra.
- [ ] **5. Comecei pelo monolito modular?** Mantive fronteiras claras e baixo acoplamento antes de extrair microsserviços sem necessidade real.
- [ ] **6. Alinhei a arquitetura ao estágio da empresa?** Considerei tamanho do time, orçamento e momento do produto antes de adotar sistemas distribuídos.
- [ ] **7. Investiguei a causa raiz antes de cachear?** Verifiquei índices, *full table scan*, N+1 e chamadas externas antes de subir um Redis.
- [ ] **8. Defini política de cache completa?** Documentei tolerância a dado desatualizado, invalidação, fallback de indisponibilidade e proteção contra *cache stampede*.
- [ ] **9. Separei IA de código determinístico?** Mantive cálculos, validações, permissões e operações críticas em código determinístico; IA apenas onde há ambiguidade/dados não estruturados.
- [ ] **10. Garanti os 5 pilares da IA em produção?** Para fluxos com LLM/agentes, previ observabilidade, qualidade, latência, custo e fallback.

---

## 9. Análise Crítica Equilibrada

### Pontos Fortes
- **Clareza na distinção Pleno vs. Sênior:** foca menos em sintaxe/ferramentas e mais em **critério de decisão e consciência de trade-offs**, que é exatamente o que entrevistas de *System Design* avaliam.
- **Exemplos concretos e realistas:** o checkout síncrono vs. assíncrono, a pergunta *"escala o quê?"* em pagamentos, o caso da Hubble (US$ 4M em monolito modular) e a comissão de vendedor vs. documentos não estruturados tornam conceitos abstratos imediatamente compreensíveis.
- **Anti-hype saudável:** combate tanto o uso cego de NoSQL/microsserviços/Redis quanto a onda atual de colocar agentes de IA para resolver problemas triviais de `if`.
- **Visão pragmática de negócio:** conecta decisões técnicas a tamanho de time, orçamento e velocidade de entrega.

### Lacunas, Viés e Trade-offs
- **Profundidade técnica resumida:** em ~9 minutos, conceitos densos como *transactional outbox*, *cache stampede*, estratégias de invalidação (*write-through*, *cache-aside*, TTL) e padrões de fallback em LLMs são apenas nomeados, exigindo estudo complementar para implementação.
- **Viés de contexto startup/early-stage:** o argumento forte pró-monolito reflete bem a realidade de startups pequenas/médias (como a Hubble), mas organizações grandes com dezenas de squads independentes enfrentam problemas reais de coordenação e deploy que justificam microsserviços mais cedo.
- **Viés comercial no fechamento:** há inserções recorrentes promovendo a mentoria paga (`devsmafia.com/mentoria`) e uma afirmação categórica no final (*"só tem vaga disso [AI Engineer]"*), que exagera a realidade geral do mercado fora do recorte de startups AI-native.

### Veredito
Excelente guia mental e roteiro de preparação para entrevistas de arquitetura e tomada de decisão no dia a dia. Funciona muito bem como **mapa de critérios** — cabendo ao engenheiro aprofundar cada padrão citado (outbox, idempotência, indexação, cache stampede, evals e observabilidade de IA) em referências técnicas dedicadas.

---

## 10. Referências e Links Citados

- **Vídeo original (YouTube):** [5 decisões que separam um dev pleno de um sênior — Lucas Albuquerque](https://youtu.be/xmQDaBI4X-s)
- **Mentoria citada pelo autor:** [devsmafia.com/mentoria](https://www.devsmafia.com/mentoria?utm_source=youtube&utm_medium=organic&utm_campaign=youtube-videos&utm_content=xmQDaBI4X-s)
- **Instagram do autor:** [@lucasadvice](https://www.instagram.com/lucasadvice/)
- **Conceitos e tecnologias citados no vídeo:** PostgreSQL, Redis, ClickHouse, NestJS, Transactional Outbox, Cache Stampede, Query N+1, Full Table Scan, Monolito Modular, Arquitetura Híbrida (IA + Software Determinístico).
