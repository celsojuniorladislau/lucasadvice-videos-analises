import json

json_path = "/home/celso/projetos/trabalhando-agora/portifolio/analise-de-videos-do-canal/data/analyses/batch_1_analysis.json"
md_path = "/home/celso/projetos/trabalhando-agora/portifolio/analise-de-videos-do-canal/data/analyses/batch_1_analysis.md"

with open(json_path, "r", encoding="utf-8") as f:
    videos = json.load(f)

lines = []
lines.append("# Análise Detalhada de Vídeos do Canal - Lote 1")
lines.append("")
lines.append("> **Resumo do Lote:** Análise aprofundada dos 11 primeiros vídeos do canal do Lucas (@lucasadv), cobrindo mentalidade profissional, superação do 'marketing do terror', ascensão não convencional a CTO e salários de R$ 30k+, arquitetura na era de IA e estratégias práticas de vendas e posicionamento.")
lines.append("")
lines.append("---")
lines.append("")
lines.append("## Sumário Executivo do Lote 1")
lines.append("")
lines.append("| # | ID | Título | Duração | Visualizações | Tema Central |")
lines.append("|---|---|---|---|---|---|")
for idx, v in enumerate(videos, 1):
    duration_min = f"{v['duration_seconds'] // 60}m {v['duration_seconds'] % 60}s"
    lines.append(f"| {idx} | `{v['id']}` | [{v['title']}]({v['url']}) | {duration_min} | {v['view_count']:,} | {v['tema_central'][:60]}... |")

lines.append("")
lines.append("---")
lines.append("")
lines.append("## Análise Individual dos Vídeos")
lines.append("")

for idx, v in enumerate(videos, 1):
    duration_min = f"{v['duration_seconds'] // 60}m {v['duration_seconds'] % 60}s"
    lines.append(f"### {idx}. {v['title']}")
    lines.append("")
    lines.append(f"- **ID:** `{v['id']}`")
    lines.append(f"- **URL:** [{v['url']}]({v['url']})")
    lines.append(f"- **Duração:** {duration_min} ({v['duration_seconds']} segundos)")
    lines.append(f"- **Visualizações:** {v['view_count']:,}")
    lines.append("")
    lines.append("#### 1. Tema Central e Dor/Problema Abordado")
    lines.append(f"**Tema Central:** {v['tema_central']}")
    lines.append("")
    lines.append(f"**Dor/Problema:** {v['dor_problema']}")
    lines.append("")
    lines.append("#### 2. Principais Ensinamentos e Princípios")
    for ens in v['principais_ensinamentos']:
        lines.append(f"- {ens}")
    lines.append("")
    lines.append("#### 3. Conselhos Práticos e Ações Recomendadas")
    for act in v['conselhos_praticos']:
        lines.append(f"- {act}")
    lines.append("")
    lines.append("#### 4. Insights Marcantes e Frases de Efeito")
    for quote in v['insights_frases_marcantes']:
        lines.append(f"> *\"{quote}\"*")
        lines.append(">")
    lines.append("---")
    lines.append("")

lines.append("## Síntese de Padrões e Princípios Transversais do Lote 1")
lines.append("")
lines.append("Ao analisar o conjunto dos 11 vídeos, emergem cinco macro-pilares estruturais que regem a visão de carreira do Lucas:")
lines.append("")
lines.append("### 1. O Triângulo do 'Dev Completo' (Técnica + Negócio + Vendas)")
lines.append("Lucas rejeita categoricamente a figura do 'pedreiro de código'. O desenvolvedor mais bem remunerado e resiliente a crises domina:")
lines.append("1. **Fundamentos Técnicos Sólidos:** Algoritmos, concorrência, bancos de dados escaláveis e engenharia de IA profunda (não apenas vibe coding).")
lines.append("2. **Métricas e Visão de Negócio:** Conhecimento prático de MRR, CAC, Churn, LTV e capacidade de propor produtos que aumentem a receita da empresa.")
lines.append("3. **Habilidade de Vendas e Negociação:** Capacidade de prospectar tomadores de decisão, negociar salários, influenciar stakeholders e se posicionar com autoridade.")
lines.append("")
lines.append("### 2. Caminho Convencional vs. Não Convencional")
lines.append("- **Caminho Convencional (BigTechs):** Funciona como um concurso público técnico. Exige treino massivo em LeetCode/Big-O, System Design e comunicação estruturada (Framework Contexto-Problema-Solução), além de cuidado extremo nas entrevistas comportamentais de cultura.")
lines.append("- **Caminho Não Convencional (Startups / Dólar):** Equaliza pessoas que vieram de baixo. Foca em prospecção ativa de decisores (CEOs/Founders) no LinkedIn, contratos internacionais em dólar (US$ 6k+), posicionamento de autoridade, ausência de sinais de fraqueza e coragem para dar passos arriscados ('Dev Vida Louca').")
lines.append("")
lines.append("### 3. A Imunidade ao Medo e à Rejeição")
lines.append("- O medo de errar paralisa a carreira. O profissional deve ter postura arrojada: pegar tasks difíceis, voluntariar-se em incidentes de produção e mandar mensagens para decisores sem medo do 'não'.")
lines.append("- O 'Marketing do Terror' praticado por vendedores de cursos e CEOs de IA busca explorar a vulnerabilidade dos devs para lucrar. A defesa contra o pânico é a verificação direta dos fatos nas vagas de startups americanas.")
lines.append("")
lines.append("### 4. Pragmatismo com a Imagem Profissional (Zero Vitimização)")
lines.append("- O mercado corporativo é frio e indiferente a dores particulares (doenças, crises, problemas familiares).")
lines.append("- O desenvolvedor deve manter um perfil público inabalável: nunca usar selos de desemprego ('Open to Work'), jamais justificar hiatos com problemas emocionais e transformar experiências de freelance em marcas empresariais/consultorias.")
lines.append("")
lines.append("### 5. AI Engineering como a Nova Onda Tecnológica")
lines.append("- A programação não acabou: mudou de patamar. Escrever código básico virou commodity.")
lines.append("- A nova fronteira exige Context Engineering, Harness Engineering, criação de agentes especializados no repositório e sustentação de escala de dados e IA em produção.")

with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Markdown saved successfully at {md_path}")
