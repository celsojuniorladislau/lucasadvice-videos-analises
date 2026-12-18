import json
import os

analyses = [
    {
        "id": "kZ-Eomak8Vw",
        "titulo": "Se você é dev e acha que está atrasado, assista isso",
        "url": "https://www.youtube.com/watch?v=kZ-Eomak8Vw",
        "tema_central_e_problema": "A angústia e a sensação paralisante de estar atrasado na carreira de tecnologia, alimentada pela comparação tóxica nas redes sociais (como LinkedIn) com histórias de pessoas que começaram muito jovens (como o próprio Lucas, que começou aos 12 anos). O erro comum de tentar compensar essa ansiedade estudando 10 a 20 horas diárias sem método, ou pulando fundamentos direto para frameworks e ferramentas de IA sem base conceitual.",
        "principais_ensinamentos_e_principios": [
            "Começar cedo não significa que foi fácil: Lucas revela que durante o seu primeiro ano a um ano e meio sentia-se um completo idiota, sem entender a lógica, apenas copiando e colando código de cursos sem reter o conteúdo.",
            "Codar é um hábito biologicamente não-natural: O cérebro humano é naturalmente adaptado para funções vitais e rotineiras (comer, tomar banho, etc.), mas não para sentar diante de um computador e escrever lógica formal. É preciso respeitar a curva de adaptação neurológica.",
            "O cérebro precisa de descanso para consolidar conhecimento: Estudar 10 a 20 horas por dia no desespero não gera retenção. O cérebro exige pausas e sono para absorver conceitos abstratos.",
            "Analogia da Academia e Ramon Dino: Não adianta entrar na academia e esperar ficar com o porte do atleta Ramon Dino em dois ou três meses; o desenvolvimento de software exige maturação e consistência através de um caminho progressivo.",
            "A metáfora do piloto de Fórmula 1: Ter ferramentas avançadas ou agentes de IA de última geração é inútil se o profissional não souber pilotar o veículo; quem não domina lógica e arquitetura básica não passa em entrevistas técnicas nem resolve problemas reais.",
            "A grande virada: Em geral, o desenvolvedor não é desprovido de capacidade nem está atrasado cronologicamente; ele está simplesmente estudando na ordem errada."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Manter a calma e aceitar o tempo de maturação: Se estiver nos primeiros 1 a 3 anos de carreira e sentir que ainda não engrenou, diminuir a ansiedade e não tentar queimar etapas.",
            "2. Passo 1 de estudos - Algoritmos e Lógica de Programação: Fazer o curso gratuito de Algoritmos e Lógica de Programação do professor Gustavo Guanabara no YouTube para 'abrir a cabeça' e criar os alicerces do raciocínio lógico.",
            "3. Passo 2 - Escolha da primeira linguagem sólida: Iniciar em Python ou JavaScript (recomendando novamente a didática de Guanabara para Python).",
            "4. Passo 3 - Bancos de Dados: Compreender bancos de dados relacionais, modelagem e queries em SQL.",
            "5. Passo 4 - Segurança e Autorização: Aprender os princípios fundamentais de autenticação e autorização em sistemas web.",
            "6. Passo 5 - Desenvolvimento de APIs e HTTP: Estudar backend criando a primeira API REST e entendendo o ciclo de vida do protocolo HTTP.",
            "7. Passo 6 - Deploy e DevOps básico: Realizar o deploy real da primeira API em ambiente de produção em nuvem.",
            "8. Passo 7 - Especialização em AI Engineering: Com os fundamentos dominados, avançar para conceitos modernos de IA como RAG (Retrieval-Augmented Generation), Evals, Context Engineering e orquestração de AI Agents."
        ],
        "insights_e_frases_de_efeito": [
            "Provavelmente você não está atrasado não, você só está estudando errado.",
            "Se você é um piloto de Fórmula 1 e não sabe dirigir o carro, simplesmente não vai servir para nada aquele carro.",
            "É como se você tivesse indo para a academia e quisesse no segundo ou terceiro mês virar o Ramon Dino; tem todo um caminho.",
            "O Guanabara abre a sua cabeça e coloca o conteúdo lá dentro."
        ]
    },
    {
        "id": "siA2Ksj9v8U",
        "titulo": "O jeito que eu procuraria emprego como dev hoje",
        "url": "https://www.youtube.com/watch?v=siA2Ksj9v8U",
        "tema_central_e_problema": "Estratégias não-óbvias e atípicas para conquistar vagas de alto valor (especialmente internacionais em dólar/euro), superando a barreira da concorrência brutal de candidaturas genéricas e o esgotamento dos filtros automáticos de vagas convencionais.",
        "principais_ensinamentos_e_principios": [
            "O movimento dos Solo Founders e Startups em polos globais: Em centros como EUA, Reino Unido (Londres), Amsterdã, Tel Aviv e Abu Dhabi há milhares de fundadores iniciando negócios com pouco capital inicial, sem orçamento para contratar profissionais locais caríssimos ($15k-$20k/mês) e sem verba para recrutadores.",
            "Arbitragem cambial benéfica: Um salário de $5.000 a $6.000 dólares representa uma remuneração excelente para um sênior no Brasil (R$ 25k - R$ 30k+), enquanto para um fundador nesses polos é uma pechincha altamente viável para contratar um talento de primeira linha.",
            "Mentalidade de Empreendedor / Founding Member: Fundadores de alto calibre (muitos egressos de Stanford ou Berkeley) não querem 'pedreiros de código' que apenas recebem tickets fechados; eles se encantam por quem demonstra paixão por construir negócios do zero e compartilha a mentalidade de dono.",
            "O algoritmo viral do LinkedIn: A rede média de um dev é 70% devs, 20% recrutadores e 10% C-levels. Quando devs da sua rede curtem seus posts técnicos, o efeito em cascata expõe sua autoridade diretamente aos recrutadores das conexões deles.",
            "A morte do 'pedreiro de código': O mercado exige engenheiros que dominem ambiguidade, tenham senso de produto (ownership) e saibam comunicar o impacto financeiro e operacional de seu trabalho."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Prospecção Ativa Direta no LinkedIn com Founders/CEOs: Buscar no filtro de pessoas por 'Founder' ou 'CEO' localizados em polos chave (EUA, UK, Amsterdam, Tel Aviv). Evitar focar em CTOs, que costumam ser burocráticos e fechados. Adicionar 20 a 30 por dia.",
            "2. Abordagem Personalizada sem Automação de IA: Jamais usar bots de IA genéricos para enviar mensagens. Ao ser aceito, enviar uma mensagem genuína citando a startup do founder: 'Vi o que você está construindo e acho esse mercado incrível. Quero criar algo do zero e empreender junto. Vamos conversar?'.",
            "3. Negociação de Founding Team: Na call, levar projetos já construídos, mostrar paixão pelo setor e propor: 'Quero fazer parte do seu founding team, recebendo equity e um salário justo'. Nunca transparecer desespero financeiro ou que $5k-$6k é uma fortuna para você.",
            "4. Construção de Marca Pessoal no LinkedIn: Publicar artigos e visões técnicas regularmente. Não se importar exclusivamente com o número de curtidas imediatas, mas com as impressões e a percepção de autoridade ('Rockstar dev').",
            "5. Comunicação CPS nas Entrevistas (Contexto, Problema, Solução): Nunca assumir que o entrevistador leu seu currículo. Apresentar-se estruturando: setor e nicho da empresa, problema de negócio enfrentado, solução arquitetada com as tecnologias utilizadas e métrica final conquistada (faturamento, captação ou escala de usuários).",
            "6. Dominar o Wellfound (antigo AngelList): Preencher perfil completo e impecável. Ser um dos primeiros a se candidatar diariamente para 5 novas startups recém-criadas com pitches ultra-personalizados, fugindo de textos pré-fabricados de ChatGPT para não ser barrado no filtro."
        ],
        "insights_e_frases_de_efeito": [
            "O pedreiro de código acabou. Startups querem pessoas que consigam lidar com ambientes ambíguos e tenham ownership pelo produto.",
            "Nunca, de maneira nenhuma, jamais assuma que a pessoa leu o seu currículo detalhadamente.",
            "Não se apega tanto ao número de curtidas, olha para o número de impressões. O objetivo não é ser influencer, é ser lembrado.",
            "Se você despertar no founder a sensação de que ele está contratando um Rockstar pelo preço que ele pode pagar, é meio caminho andado."
        ]
    },
    {
        "id": "yGO7sIT_s7U",
        "titulo": "17 anos como dev me ensinaram uma coisa: tudo muda",
        "url": "https://www.youtube.com/watch?v=yGO7sIT_s7U",
        "tema_central_e_problema": "A instabilidade estrutural, constante e inevitável da área de tecnologia da informação ao longo das décadas, o desgaste que isso impõe à vida pessoal e o erro de acreditar em estabilidade permanente na carreira dev.",
        "principais_ensinamentos_e_principios": [
            "A ilusão da estabilidade em tecnologia: A carreira de tecnologia é guiada pela evolução contínua da humanidade; nenhuma tecnologia ou convenção permanece imutável por mais de poucos anos.",
            "A grande linha do tempo das disrupções na carreira do Lucas (17 anos):",
            "- Anos 90/2000 (Webdesigner/Webmaster para Analista de Sistemas): A era do Dreamweaver e ferramentas visuais de arrastar-e-soltar ruiu quando o mercado passou a exigir código de verdade; quem não se adaptou foi expulso do mercado para áreas periféricas.",
            "- Especialização Frontend vs Backend: A transição para layouts complexos, JavaScript dinâmico, CSS responsivo e mobile exigiu nova especialização técnica profunda; quem não teve paciência abandonou a área.",
            "- A ascensão do Software Engineer e foco em Produto: A internet deixou de ser vitrine de sites institucionais para virar plataformas e produtos SaaS resolvendo dores do mundo real, gerando disciplinas como UX/UI, Product Design e Product Engineering.",
            "- Revolução do Node.js: Popularizou o full-stack com JavaScript, reconfigurando completamente a velocidade de desenvolvimento e o ecossistema das empresas.",
            "- Arquitetura em ondas: A corrida para microserviços e bancos NoSQL, seguida anos depois pelo retorno crítico aos monólitos modulares.",
            "- A Era da Inteligência Artificial: Novo paradigma radical onde o desenvolvedor deixa de ser digitador de sintaxe para ser orquestrador de repositórios, desenhista de harness, definidor de regras de negócio e condutor de agentes autônomos.",
            "A pressão sobre a vida pessoal: O desenvolvedor precisa conciliar essa necessidade ininterrupta de atualização com casamento, filhos e vida social, sob pena de esgotamento caso não desenvolva resiliência e foco estratégico."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Adotar a mentalidade da adaptabilidade contínua: Parar de se apegar emocionalmente a stacks, linguagens ou títulos; encarar que tudo o que você domina hoje será transformado em 1 ou 2 anos.",
            "2. Migrar da sintaxe para a orquestração e negócio: Com a IA escrevendo código, dedicar o tempo de estudo a regras de negócio, modelagem de arquitetura e preparação de repositórios estruturados para agentes.",
            "3. Desenvolver equilíbrio emocional com os ciclos de mercado: Entender que demissões em massa e frenesis de recontratação fazem parte do comportamento corporativo instável; manter-se preparado tecnicamente para trocas rápidas de emprego.",
            "4. Aprender a 'jogar o jogo do mercado': Usar a alta remuneração da tecnologia a seu favor, capitalizando e investindo enquanto se mantém atualizado para os novos paradigmas sem reclamar da mudança."
        ],
        "insights_e_frases_de_efeito": [
            "O mercado de engenharia de software é instável, extremamente instável. Se você trabalha com isso, vai ter que lidar com instabilidade.",
            "Agora a gente não escreve mais código, a gente prepara o repositório para trabalhar bem com código, entende regras de negócio e faz o harness.",
            "No final paga muito bem se você aprender a jogar o jogo do mercado, mas você vai conviver com a instabilidade o tempo inteiro.",
            "A cada revolução muita gente fica pelo caminho porque não aguenta o ritmo de ter que estudar o tempo todo."
        ]
    },
    {
        "id": "BTIzQoQ7Xow",
        "titulo": "Ideias de Startup para criar em 2026 que o Vale do Silício quer Investir",
        "url": "https://www.youtube.com/watch?v=BTIzQoQ7Xow",
        "tema_central_e_problema": "Oportunidades concretas de criação de startups alinhadas às teses de investimento dos fundos de Venture Capital do Vale do Silício em 2026, com foco em problemas hiper-específicos e modelos de receita claros.",
        "principais_ensinamentos_e_principios": [
            "O que atrai o Vale do Silício: Fundos de venture capital deixam rastros públicos sobre onde alocam capital. Eles não buscam ideias mirabolantes, mas velocidade de execução, tração comprovada e resolução de dores latentes.",
            "O perigo da generalização: O maior erro de startups em IA é tentar resolver tudo para todo mundo; a hiper-segmentação radical é o único caminho para evitar alucinações de modelos e construir produtos de excelência.",
            "Público pagante vs Usuário final: Em mercados como educação infantil e cuidados de idosos, o cliente que desembolsa o dinheiro (pais, filhos, netos) possui renda consolidada, alta carga emocional e forte disposição para pagar por segurança e aprendizado.",
            "O poder das DevTools e modelo Bottom-up: Ferramentas focadas em desenvolvedores (como o case do Resend de Zeno Rocha) transformam o próprio engenheiro no canal de vendas ('prospector') dentro das empresas."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Startup de Tutor de IA Hiper-segmentado para Crianças: Em vez de um tutor genérico de todas as matérias, criar a melhor solução do mundo para um nicho específico (ex: matemática com dor comprovada ou programação infantil). Focar em experiência do usuário (UX) tão marcante que gere recomendação orgânica imediata entre pais.",
            "2. Startup de Cloud Simplificada (1-Click Hosting para Soluções No-Code/AI): Atender à explosão de criadores não-técnicos que geram MVPs via Cursor, Claude Code, Lovable e Replit, mas travam na hora de configurar infraestrutura, balanceamento, concorrência e backups em clouds complexas (AWS/GCP). Oferecer deploy e hospedagem em 3 cliques.",
            "3. Startup de IA para Cuidado e Monitoramento de Idosos: Criar sistemas inteligentes de detecção preditiva de quedas e acidentes com alarme automático para familiares (inspirado em caso real de fratura exposta isolada em sítio). Vender a solução diretamente para filhos e netos que já financiam cuidadores ou asilos.",
            "4. Startup de 'Prova de Humanidade' (Proof of Human): Desenvolver tecnologias e protocolos de validação para certificar se chamadas de vídeo, áudios, mensagens ou transações críticas são conduzidas por humanos reais ou agentes autônomos hiper-realistas, atendendo à paranoia crescente de bancos e empresas.",
            "5. Startup de Agente de Manutenção e Atualização de APIs (DevTools): Desenvolver um agente de IA que monitora documentações e changelogs de APIs críticas (ex: Stripe), analisa o repositório do cliente, identifica funcionalidades obsoletas ou gambiarras e abre Pull Requests automáticos adaptando o código às novas versões."
        ],
        "insights_e_frases_de_efeito": [
            "Quando pensar em tutor de IA para crianças, pensa em segmentar muito. Não tente ensinar tudo, porque no final você não vai ensinar nada com qualidade.",
            "Quem está prospectando para você dentro da empresa é o dev: ele pede para o CTO comprar sua ferramenta porque precisa dela para trabalhar.",
            "Nunca foi tão barato e tão rápido poder errar. É o melhor momento para empreender."
        ]
    },
    {
        "id": "1qi5qCD8mGM",
        "titulo": "A história da minha primeira empresa e como ela me fez ganhar 7x mais",
        "url": "https://www.youtube.com/watch?v=1qi5qCD8mGM",
        "tema_central_e_problema": "Como alavancar a renda em até 7 vezes através de uma empresa de prestação de serviços técnicos especializados, conquistando independência financeira inicial rápida sem a necessidade de levantar capital de risco em startups.",
        "principais_ensinamentos_e_principios": [
            "Serviço gera caixa imediato vs Startup gera valor a longo prazo: Startups exigem investimento, queima de caixa e anos de maturação. Empresas de serviço vendem entrega rápida, cobram imediatamente e colocam lucro direto no bolso.",
            "Identificação da Janela de Oportunidade: Aos 17-18 anos, como analista de sistemas insatisfeito com o salário, Lucas percebeu que agências de publicidade tinham designers excelentes criando layouts ousados, mas enfrentavam uma escassez crônica de desenvolvedores frontend capazes de entregar código 'Pixel Perfect'.",
            "A dor do dono de agência: O dono da agência fecha contratos caros, mas não tem como executar tudo sozinho. Ele precisa de fornecedores confiáveis que entreguem rápido e com qualidade para maximizar a margem de lucro e reduzir passivos trabalhistas CLT.",
            "A armadilha da centralização e esgotamento: Lucas chegou a atender 7 agências simultaneamente, trabalhando de segunda a segunda sem dormir (ficando até 3 dias acordado direto). O grande erro foi não contratar pessoas e estruturar processos para escalar o negócio.",
            "O aprendizado da precificação: Vender serviço exige conhecer o custo da hora de trabalho, a margem sobre o tempo de cada colaborador e a capacidade produtiva baseada em jornadas humanas normais (8 horas por dia)."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Construir Track Record e Portfólio de Alta Qualidade: Se não tem clientes, faça projetos de altíssimo nível visual e técnico para demonstrar competência incontestável; portfólio forte é o ímã de fechamento de contratos.",
            "2. Estratégia de Prospecção Invertida via Vagas Abertas: Identificar empresas e agências que estão postando vagas abertas em plataformas de emprego (como Trampos). Candidatar-se normalmente com currículo e portfólio para ser chamado para a entrevista.",
            "3. O Pitch B2B no Momento da Aprovação: Ao passar em todas as etapas e receber a proposta de emprego (offer letter), marcar uma conversa e fazer o pivô: 'Decidi que não atuarei como CLT; criei uma empresa para prestar esse serviço para agências. Posso cobrar uma taxa mensal fixa ou 20% do valor de cada projeto'.",
            "4. Venda baseada em Redução de Risco: Explicar ao contratante que uma empresa parceira tem mais comprometimento com o resultado do que um CLT, pois só ganha se o projeto for concluído com sucesso, além de desonerar a folha.",
            "5. Gestão e Planejamento de Escala: Manter planilhas ou sistemas de gestão detalhando entradas, valor/hora e gargalos de capacidade. Assim que a demanda futura ultrapassar a capacidade horária, contratar novos desenvolvedores com antecedência e gerenciar a margem de lucro de cada hora faturada."
        ],
        "insights_e_frases_de_efeito": [
            "Para ganhar dinheiro dentro de uma empresa, não necessariamente você precisa criar uma startup. Serviço é uma coisa que entrega dinheiro rápido.",
            "Assim como você, eu também sou empresa. Se esse projeto não sair, significa que eu também não estou ganhando dinheiro.",
            "Vendas é teste: se você não testar abordagens diferentes, nunca vai descobrir qual é o canal que realmente converte.",
            "O meu grande erro ali foi não escalar. Eu trabalhava 24 horas por dia, mas você não pode esperar que um funcionário faça isso; ele vai trabalhar oito."
        ]
    },
    {
        "id": "SEuzbxrfl0o",
        "titulo": "Do zero aos 20k por mês como dev, plano EXTREMAMENTE detalhado",
        "url": "https://www.youtube.com/watch?v=SEuzbxrfl0o",
        "tema_central_e_problema": "Roteiro prático, sem superficialidades de coaching, para desenvolvedores alcançarem salários a partir de R$ 20.000 por mês (ou equivalentes em moeda forte), superando a armadilha da estagnação técnica e da submissão a salários medianos.",
        "principais_ensinamentos_e_principios": [
            "A Carreira Dev é como a Carreira de Jogador de Futebol: Tecnologia é momento. Ter 15 anos de experiência não protege ninguém se os últimos 12 meses não demonstrarem domínio do que está no auge do mercado. Um profissional de 3 a 4 anos focado nas ferramentas certas pode estar muito mais valorizado ('no prime').",
            "Diagnóstico dos Últimos 12 Meses: Se o desenvolvedor não construiu nada envolvendo a stack moderna de AI Engineering (RAG, AI Agents, Multiagentes, Reranking, Tool Calling), ele está mal posicionado no mercado e precisa corrigir a rota imediatamente.",
            "Morte do 'Pedreiro de Código' e Ascensão do Product Engineer: Acabou a época em que bastava martelar código especificado por Product Managers. As empresas contratam e pagam R$ 20k+ para quem compreende o modelo de negócio, comunica impacto e resolve problemas ambíguos.",
            "O Poder do Efeito de Rede Multiplicador no LinkedIn: Quando desenvolvedores da sua rede interagem com seus projetos, o algoritmo expõe suas publicações aos 20% de recrutadores da rede deles, multiplicando os convites para entrevistas sem necessidade de candidatura manual."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Auditoria Pessoal de Carreira: Listar os projetos e stacks trabalhados no último ano; se não houver presença de ecossistemas de agentes de IA e engenharia de contexto, iniciar cursos e estudos dedicados imediatamente.",
            "2. Treinamento Rigoroso em System Design: Capacitar-se para projetar sistemas que escalem de 100 para 1 milhão de usuários simultâneos, dominando load balancers, concorrência em bancos de dados, mensageria/filas, caching e comunicação entre microserviços.",
            "3. Desenvolvimento de 3 Projetos Autorais de Alto Nível para o Portfólio:",
            "- Projeto 1 (AI Agent de Voz em Tempo Real): Construir um assistente para agendamento em clínica veterinária usando LiveKit e LLM Tool Calling, tratando concorrência de banco de dados para evitar conflitos de horários em escala.",
            "- Projeto 2 (E-commerce / Aplicação Transacional com IA): Criar uma aplicação com foco em conversão e vendas, permitindo justificar facilmente métricas de receita em entrevistas.",
            "- Projeto 3 (Solução 100% IA Hiper-focada): Desenvolver um produto altamente segmentado (ex: tutor de programação para crianças) para demonstrar controle de alucinação e domínio de engenharia de contexto.",
            "4. Domínio do Framework CPS na Entrevista Comportamental: Apresentar experiências sempre na ordem Contexto (setor de mercado da empresa), Problema (desafio de negócio/técnico) e Solução (arquitetura aplicada e resultado mensurável gerado).",
            "5. Estruturação do Currículo de Alta Conversão: Formato estrito de 1 coluna (máximo 2 páginas), limpo, preto e branco, foto profissional neutra, contatos clicáveis, sem designs carnavalescos.",
            "6. Otimização e Ativação do LinkedIn: Headline com fórmula assertiva ('Cargo | Stack | X anos resolvendo problemas para o mercado Y | Ex-Empresa de Peso'). Publicar no mínimo 3 vezes por semana sobre os projetos práticos desenvolvidos para acionar o efeito de rede dos recrutadores."
        ],
        "insights_e_frases_de_efeito": [
            "A carreira de um engenheiro de software lembra muito a carreira de um jogador de futebol: tecnologia é momento, você tem que estar no seu prime.",
            "Acabou aquela era do pedreiro de código que ficava o tempo inteiro só marretando código com o que o PM descia para ele; agora as empresas querem o Product Engineer.",
            "É mais fácil ensinar coisas técnicas para alguém do que ensinar ela a ter bom gosto e cuidado.",
            "Nunca assuma que o que você faz é óbvio para quem está te entrevistando."
        ]
    },
    {
        "id": "HmgzJFR4aLE",
        "titulo": "O que você realmente precisa para construir uma empresa hoje",
        "url": "https://www.youtube.com/watch?v=HmgzJFR4aLE",
        "tema_central_e_problema": "A revolução na criação de startups e empresas de tecnologia: como a inteligência artificial eliminou a necessidade de grandes quantias de capital inicial para contratar equipes multifuncionais, permitindo o surgimento do Solo Founder (empreendedor full-stack).",
        "principais_ensinamentos_e_principios": [
            "A ruptura com o modelo tradicional: Antigamente, lançar um produto exigia contratar desenvolvedores frontend e backend, designer de UI/UX, analista de SEO, redator e time de vendas, além de alto investimento em mídia. Hoje, uma única pessoa munida de ferramentas de IA executa todas essas funções.",
            "O conceito do 'Solo Founder' (Empreendedor Full-Stack): Uma pessoa com talento em vendas e produto consegue, através de ferramentas modernas de IA, gerar o MVP, colocar no ar, testar a tração e obter os primeiros clientes pagantes.",
            "Velocidade de iteração como chave do sucesso: Startups quase nunca acertam a proposta de valor na primeira tentativa; o que determina a sobrevivência é a capacidade de errar 5, 6 ou 7 vezes com custo quase zero e rapidez extrema até encontrar tração real.",
            "Onde realmente colocar o dinheiro: Substituir custos com folha de pagamento por assinaturas de softwares de IA de ponta e concentrar o capital restante na aquisição de clientes (marketing, prospecção e tráfego)."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Assinar o Claude (Anthropic): Utilizar os planos Pro ou Pro Max ($100-$200) para codificar o produto via Claude Code, estruturar o design de interface, desenhar banners e gerar copy comercial.",
            "2. Assinar o ChatGPT Plus: Criar materiais visuais, imagens conceituais de produtos e ilustrações de marketing de alta qualidade.",
            "3. Automatizar a Prospecção com Try Cherry: Configurar o Perfil de Cliente Ideal (ICP) para que a ferramenta realize conexões e prospecções ativas automáticas no LinkedIn.",
            "4. Organizar Agendamentos com Cal.com: Implementar a ferramenta gratuita para gestão de agenda, permitindo que leads qualificados agendem reuniões de demonstração/venda diretamente.",
            "5. Gravar e Refinar Calls com Granola: Utilizar o Granola para transcrever e resumir reuniões comerciais; em seguida, subir os dados no Claude para diagnosticar pontos fracos do pitch de vendas e objeções dos clientes.",
            "6. Estudar Fundamentos no YouTube antes de dar prompts: Não depender apenas da IA sem base conceitual; fazer cursos gratuitos de marketing e negócios para adquirir repertório suficiente para formular bons prompts.",
            "7. Executar Estratégias de Crescimento Modernas: Testar abordagens de Founder-Led Growth (conteúdo conduzido pelo fundador) combinado com prospecção ativa de LinkedIn e testes de tráfego pago segmentado."
        ],
        "insights_e_frases_de_efeito": [
            "Nunca foi tão barato e tão rápido poder errar. É o melhor momento da história para empreender.",
            "Se você não tiver um guia ou fizer cursos primeiro, você não vai ter conhecimento suficiente nem para fazer prompt.",
            "Hoje você consegue ser o empreendedor full-stack: o que antes no bairro era o gesseiro ou pedreiro que fazia tudo, hoje no digital é o solo founder."
        ]
    },
    {
        "id": "7eLp5YgT86Y",
        "titulo": "O que pessoas que ganham em dólar tem em comum",
        "url": "https://www.youtube.com/watch?v=7eLp5YgT86Y",
        "tema_central_e_problema": "O mapeamento dos traços comportamentais, atitudinais e técnicos que unem os profissionais brasileiros que conquistam posições remotas no exterior e ganham em dólar ou euro, num cenário pós-revolução da Inteligência Artificial.",
        "principais_ensinamentos_e_principios": [
            "A obsolescência das tarefas mastigadas: Há poucos anos, empresas de tecnologia (como a Solfácil, onde Lucas trabalhou) operavam com squads em que Product Managers mastigavam cada detalhe dos requisitos; o dev focava apenas em codar e mal sabia explicar o modelo de negócios da empresa. Esse perfil estritamente executor perdeu espaço.",
            "Código se tornou commodity rápida: Com agentes autônomos (Cursor, Claude Code, Windsurf), gerar código tornou-se trivial e veloz. O valor real migrou para quem consegue transformar código em produto que converta clientes e gere faturamento.",
            "Verdadeiro Ownership em Ambientes Ambíguos: Startups internacionais entregam problemas vagos ('precisamos de um bot de WhatsApp para processar compras') e esperam que o engenheiro converse com C-levels e clientes para desenhar a arquitetura e a regra de negócio completa.",
            "O padrão global de difusão de tendências: O que o Vale do Silício e as empresas americanas adotam hoje chega ao mercado brasileiro com 1 a 2 anos de atraso; antecipar-se a essas exigências garante empregabilidade e salários em moeda forte."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Adotar Atitude de Dono (Ownership Radical): Assumir responsabilidade por ponta a ponta do ciclo de vida das funcionalidades, buscando ativamente entender métricas financeiras, retenção de usuários e conversão.",
            "2. Desenvolver Capacidade de Diálogo com o Negócio: Treinar oratória e comunicação de negócios para interagir fluentemente com CEOs, diretores de marketing e clientes finais.",
            "3. Integrar IA Profundamente no Fluxo Diário de Trabalho:",
            "- Utilizar Granola para gravação e síntese automática de reuniões densas, liberando tempo cognitivo;",
            "- Construir automações com agentes de código e ferramentas no-code (ex: n8n, Claude Projects, Notion automatizado);",
            "- Dominar o uso de LLMs para geração e testes de documentação técnica.",
            "4. Aprender a Operar sob Ambiguidade: Em vez de paralisar esperando requisitos detalhados de um gestor, assumir a liderança propondo soluções estruturadas para problemas em aberto."
        ],
        "insights_e_frases_de_efeito": [
            "A palavra ownership foi banalizada no LinkedIn dizendo que é coisa de otário, mas hoje é exatamente o que as empresas de fora que pagam em dólar mais procuram.",
            "O desafio agora não é criar código; o desafio é entregar código que se transforma em produto e traz valor real para o usuário.",
            "Se você não sabe usar IA hoje para suas reuniões, documentos e automações básicas, você está muito, muito atrás."
        ]
    },
    {
        "id": "TTpacTHyk-4",
        "titulo": "O jeito certo de fazer Networking",
        "url": "https://www.youtube.com/watch?v=TTpacTHyk-4",
        "tema_central_e_problema": "A desmistificação do verdadeiro networking: separando o que é socialização superficial (sair para beber cerveja na sexta-feira ou colecionar cartões de visita) da construção autêntica de relacionamentos que se convertem em oportunidades reais de negócios e carreira.",
        "principais_ensinamentos_e_principios": [
            "Definição Prática de Networking: Networking só existe quando há conversão concreta em negócios, contratos de serviços ou indicações decisivas para contratação; qualquer outra interação sem essa substância é apenas socialização.",
            "Relacionamentos baseiam-se em Princípios Compartilhados: Não se constrói networking duradouro por mero interesse utilitário ou falso corporativismo. Relações sólidas nascem de valores morais e afinidades humanas genuínas (família, integridade, visão de trabalho).",
            "A Experiência com o CEO de Alphaville: Lucas, tímido e introvertido, chamou a atenção do diretor da empresa simplesmente por postar no LinkedIn. Ao sair, manteve contato honesto. Quando o diretor precisou de ajuda técnica para seu novo negócio, Lucas não pôde programar por estar em Abu Dhabi, mas indicou um profissional de extrema confiança e acompanhou o projeto de perto, consolidando uma parceria vitalícia.",
            "A Armadilha do 'Networking Entre Pares Sem Poder': Em conferências e eventos, gastar todo o tempo conversando apenas com outros analistas que não possuem poder de decisão não gera oportunidades de salto na carreira.",
            "Apostar no Sucesso dos Outros com Antecedência: Identificar pessoas talentosas e batalhadoras antes que elas atinjam o topo (como o amigo que dormiu na casa de Lucas quando moleque e hoje dirige uma gigante produtora de podcasts), apoiando-as desinteressadamente."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Doar Tempo de Qualidade e Atenção Genuína: Ouvir com dedicação e interesse real as paixões do outro (ex: se o interlocutor gosta de beisebol, guardar o celular e buscar aprender sobre o assunto com ele).",
            "2. Gerar Valor Antes de Pedir Favores: Ajudar pessoas, fazer conexões de confiança e resolver problemas alheios sem esperar retorno imediato.",
            "3. Manter Conexões Ativas com Leveza: Acompanhar o progresso de ex-colegas e líderes, comentando publicações e parabenizando conquistas sem forçar intimidade artificial.",
            "4. Buscar Aproximação Estratégica com Líderes e C-Levels: Superar a timidez em eventos para abordar tomadores de decisão com respeito, concisão e propostas de valor claras.",
            "5. Preservar Princípios Éticos Intransponíveis: Jamais frequentar ambientes escusos ou compactuar com condutas antiéticas para agradar gestores sob a desculpa de fazer networking."
        ],
        "insights_e_frases_de_efeito": [
            "Networking não é pegar cartãozinho de alguém ou sair para beber na sexta-feira com o pessoal do trabalho. Isso é socializar. Networking é quando converte em negócio.",
            "Ter o cartão de visita de um figurão não significa nada se você não tem relacionamento de verdade com ele.",
            "Para fazer networking de verdade, a coisa mais difícil e mais necessária é estar disposto a doar o seu tempo.",
            "Você só vai conseguir ter um relacionamento de verdade com alguém se os seus princípios baterem."
        ]
    },
    {
        "id": "xvIpQj9HsQQ",
        "titulo": "Trabalhar com gente foda vale mais que salário: 2 meses que me ensinaram mais que a faculdade ou MBA",
        "url": "https://www.youtube.com/watch?v=xvIpQj9HsQQ",
        "tema_central_e_problema": "O impacto transformador de trabalhar diretamente com profissionais e fundadores extraordinários no início da carreira, e por que a densidade de aprendizado e responsabilidade em uma boa startup supera diplomas acadêmicos, cursos caros e salários corporativos imediatos.",
        "principais_ensinamentos_e_principios": [
            "A dicotomia: Burocracia Corporativa vs Trincheira de Startup: O contraste vivenciado por Lucas trabalhando de dia na Cielo (processos lentos, corporativismo engessado e estagnação técnica) e à noite como freelancer durante 2 meses para dois fundadores de alto calibre (um ex-diretor do Burger King e outro empreendedor experiente).",
            "A densidade brutal de 2 meses de imersão: No projeto de antecipação de recebíveis, Lucas acompanhou e automatizou todo o fluxo que antes rodava em planilhas manuais, absorvendo como o produto faturava, como se cobravam inadimplentes, estratégias de marketing e cálculo de métricas vitais (ROI, MRR, ARR, Churn).",
            "A ineficácia relativa da academia tradicional: Cursos de pós-graduação e extensão em instituições de prestígio (como ESPM e FGV) ensinam teorias assépticas que não chegam aos pés do aprendizado prático e sob pressão da operação diária de uma startup.",
            "O passaporte para a liderança executiva: Passar 2 a 3 anos resolvendo problemas reais e carregando metas em startups de ponta capacita o profissional a assumir posições de Head of Engineering, Diretor ou VP em gigantes de tecnologia (QuintoAndar, iFood, Mercado Livre) muito mais rápido do que subindo degrau por degrau no corporativo lento.",
            "A transformação mental do desenvolvedor: O profissional deixa de ser o dev passivo que espera tickets no Jira para entrar no 'modo founder', inconformado com desperdícios e obcecado pelo impacto financeiro do software."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Priorizar a Densidade de Aprendizado sobre o Salário de Entrada: No começo ou transição de carreira, avaliar uma oportunidade pelo calibre e histórico dos fundadores e diretores com quem você terá contato diário.",
            "2. Investigar a Lógica do Negócio por Trás do Código: Entender os fluxos manuais da empresa, o custo de aquisição de clientes, a margem de contribuição e automatizar os processos mais custosos para a operação.",
            "3. Aceitar Responsabilidades Desafiadoras: Não fugir de cobranças e metas pesadas; a pressão bem administrada acelera a maturidade profissional em anos.",
            "4. Buscar Participação em Equity: Em startups em estágio inicial, negociar cotas de participação (equity) que podem se valorizar exponencialmente em rodadas de captação futuras.",
            "5. Usar a Bagagem para Acelerar a Carreira Executiva ou Empreender: Utilizar a mentalidade de dono e o repertório holístico de produto adquiridos na startup para buscar cargos executivos ou criar a própria empresa."
        ],
        "insights_e_frases_de_efeito": [
            "Trabalhar com gente foda é a escola que mais vai te ensinar na vida: 2 meses me ensinaram mais que faculdade ou MBA na ESPM e FGV.",
            "Startup te dá muita responsabilidade muito rápido, te coloca um peso gigante nas costas e você tem que aprender a lidar com ele. Se você sobrevive, você aprende demais.",
            "Quando você cria um produto, consegue ver ele dar resultado e passa a viver disso, é libertador.",
            "Não subestime trabalhar com gente foda: isso converte você em C-level ou founder muito mais rápido."
        ]
    },
    {
        "id": "g6wYe4Jp9v8",
        "titulo": "Como conseguir o primeiro emprego em 2026 com a IA tomando as vagas de júnior",
        "url": "https://www.youtube.com/watch?v=g6wYe4Jp9v8",
        "tema_central_e_problema": "O desafio crítico de ingressar no mercado de tecnologia em nível júnior em 2026 diante da redução de vagas de entrada provocada pelo aumento de produtividade gerado pela Inteligência Artificial nas empresas.",
        "principais_ensinamentos_e_principios": [
            "O refúgio estratégico nas Startups em Estágio Inicial (Stealth / Pre-Seed): Fundadores que receberam investimentos anjo modestos ou operam com recursos próprios não possuem capital para contratar seniores caros; eles necessitam desesperadamente de profissionais juniores dedicados, com energia inesgotável e disposição para provar valor.",
            "Ninguém faz caridade corporativa: Contratantes buscam solucionar problemas operacionais concretos por um custo acessível; apresentar-se como estudante inseguro é garantia de rejeição.",
            "Procurar Emprego é um Funil de Vendas: Conseguir um emprego requer prospecção massiva diária, qualificação de leads (founders) e condução de reuniões de demonstração; não se trata de conseguir aprovação unânime, mas de converter um ou dois contratos necessários.",
            "A criação artificial do Track Record inicial: Quem nunca teve um emprego formal precisa criar o próprio histórico de entregas desenvolvendo projetos reais para negócios locais, ONGs ou criando um estúdio/laboratório autoral."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Estruturar Perfil Impecável no LinkedIn: Alinhar foto sóbria, headline objetiva e histórico profissional claro para servir como cartão de visitas de alta conversão.",
            "2. Mapeamento Diário de Founders em Modo Stealth e Early-Stage: Utilizar a pesquisa do LinkedIn filtrando por 'Founder stealth' ou 'CEO startup' (começando pelo mercado brasileiro e expandindo para EUA e Europa). Adicionar 20 founders todos os dias e manter o controle em uma planilha no Claude ou Sheets.",
            "3. Abordagem Comercial Madura e Conectada: Assim que o fundador aceitar a conexão, enviar uma mensagem direta: 'Vi que você atua no setor X. Sou engenheiro de software em início de carreira com projetos práticos focados exatamente nessa área. Posso te mostrar meu trabalho em 10 minutos de call?'.",
            "4. Criar um Laboratório ou Agência Própria (Lab): Em vez de se rotular como estudante inexperiente, registrar um laboratório próprio com identidade visual profissional no GitHub para abrigar projetos de testes e soluções criadas para clientes reais.",
            "5. Executar Projetos Reais Gratuitamente no Início: Oferecer desenvolvimento de soluções pontuais gratuitas para pequenos comércios ou contatos do LinkedIn para consolidar cases reais de mercado no portfólio."
        ],
        "insights_e_frases_de_efeito": [
            "Ninguém faz caridade no mercado: você precisa ser a pessoa talentosa que resolve um problema de verdade por um preço que o founder pode pagar.",
            "Procurar emprego é vendas: você não precisa de todo mundo, você só precisa de um ou dois 'sins'.",
            "Crie o seu próprio lab, faça projetos de graça se for preciso, mas chegue na conversa mostrando que você sabe resolver problemas."
        ]
    },
    {
        "id": "leCJ5sfD3AI",
        "titulo": "Se eu precisasse conseguir um emprego hoje, faria isso",
        "url": "https://www.youtube.com/watch?v=leCJ5sfD3AI",
        "tema_central_e_problema": "Plano de ação emergencial e tático para quem precisa conquistar uma recolocação profissional imediata na área de tecnologia, superando os filtros automatizados de IA e o limbo das candidaturas descartadas em massa.",
        "principais_ensinamentos_e_principios": [
            "O Teste do Elevador de 5 Segundos no Currículo: Recrutadores e sistemas de ATS (Applicant Tracking Systems) avaliam o currículo em poucos segundos. Qualquer layout poluído, com duas colunas, fontes ruins ou falta de palavras-chave resulta em descarte imediato.",
            "A Armadilha do Easy Apply: Candidatar-se aleatoriamente pelo botão de candidatura simplificada coloca o profissional no fim de uma fila com centenas de concorrentes; as melhores oportunidades vêm do feed orgânico e de startups que não anunciam em quadros formais.",
            "Hackeando o Algoritmo do LinkedIn: Redes sociais operam por sinais de interesse. Curtir e comentar sistematicamente em publicações de vagas da sua stack educa o algoritmo a transformar seu feed em um mural personalizado de oportunidades postadas por Tech Recruiters.",
            "Treinamento Prático com Mock Interviews Reais: O melhor método para ser aprovado em entrevistas técnicas e comportamentais não é ler teorias, mas assistir a gravações de entrevistas simuladas de grandes empresas e mapear as próprias lacunas de conhecimento."
        ],
        "conselhos_praticos_e_acoes": [
            "1. Reformulação Estrita do Currículo em 1 Coluna:",
            "- Formatação limpa em 1 coluna, preto e branco, máximo de 2 páginas;",
            "- Topo com foto profissional neutra, nome completo, WhatsApp com link direto clicável, e-mail clicável, link para o perfil do LinkedIn e localização (cidade e país);",
            "- Seção 'Sobre' em no máximo 5 linhas destacando tempo de carreira, principais problemas solucionados e foco técnico principal;",
            "- Descrição de cada experiência utilizando a fórmula CPS (Contexto do negócio, Problema enfrentado, Tecnologias adotadas e Solução/Resultado mensurável entregue);",
            "- Rodapé objetivo com idiomas e formação acadêmica (sem poluição visual).",
            "2. Otimização do Perfil no LinkedIn: Espelhar com fidelidade os textos do currículo no perfil da plataforma. Usar foto limpa e capa neutra (ou a capa da empresa atual, que confere prestígio de empregabilidade).",
            "3. Ativação do Feed com Interações em Tech Recruiters: Seguir perfis de recrutadores de tecnologia ('Tech Recruiter', 'People Tech') e interagir ativamente (like e comentário 'Up') em publicações de vagas da sua especialidade para treinar o algoritmo a inundar seu feed com oportunidades orgânicas.",
            "4. Monitoramento Diário no Wellfound.com: Acessar a plataforma de startups internacionais e candidatar-se rapidamente às vagas recém-publicadas antes do acúmulo de concorrência.",
            "5. Preparação Ativa com Mock Interviews no YouTube: Buscar por 'mock interview system design', 'mock interview node', 'mock interview postgres' etc. Assistir com caderno ou bloco de notas aberto, pausando em cada pergunta não dominada para direcionar o cronograma de estudos."
        ],
        "insights_e_frases_de_efeito": [
            "O seu currículo precisa funcionar como um pitch de elevador: a pessoa precisa bater o olho e entender quem você é e o que você resolve em 5 segundos.",
            "No Easy Apply você é só mais um número em centenas na fila.",
            "Assista mock interviews no YouTube com papel e caneta; tudo o que você não entender é exatamente o seu plano de estudos para os próximos dias."
        ]
    }
]

out_dir = "/home/celso/projetos/trabalhando-agora/portifolio/analise-de-videos-do-canal/data/analyses"
os.makedirs(out_dir, exist_ok=True)

# Write JSON
json_path = os.path.join(out_dir, "batch_3_analysis.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(analyses, f, ensure_ascii=False, indent=2)

# Generate Markdown
md_content = """# Análise Detalhada dos Vídeos - Batch 3

Este documento apresenta a análise aprofundada dos vídeos que compõem o **Batch 3** do canal do **Lucas Montano / Lucas Albuquerque**, com foco em carreira de tecnologia, estratégias de contratação no Brasil e no exterior, desenvolvimento de software na era da inteligência artificial, empreendedorismo prático e networking de alto impacto.

---

"""

for i, video in enumerate(analyses, 1):
    md_content += f"""## {i}. {video['titulo']}

- **ID do Vídeo:** `{video['id']}`
- **URL no YouTube:** [{video['url']}]({video['url']})

### 🎯 Tema Central e Dor/Problema Abordado
{video['tema_central_e_problema']}

### 🧠 Principais Ensinamentos e Princípios
"""
    for ensinamento in video['principais_ensinamentos_e_principios']:
        md_content += f"- {ensinamento}\n"

    md_content += "\n### 🚀 Conselhos Práticos e Ações Recomendadas (Passo a Passo)\n"
    for conselho in video['conselhos_praticos_e_acoes']:
        md_content += f"- {conselho}\n"

    md_content += "\n### 💡 Insights Marcantes e Frases de Efeito\n"
    for insight in video['insights_e_frases_de_efeito']:
        md_content += f"> *\"{insight}\"*\n\n"

    md_content += "---\n\n"

md_path = os.path.join(out_dir, "batch_3_analysis.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"Arquivos gerados com sucesso:\n- {json_path} ({len(analyses)} vídeos)\n- {md_path}")
