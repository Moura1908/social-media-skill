# Social Media Skill

Planeje conteúdo para Instagram, prepare peças e investigue resultados com Claude Code ou Codex.

[Instalar e usar](#instalação-e-uso-rápido) · [Explorar exemplos](#exemplos-práticos)

Se você já instalou a skill, peça uma revisão de desempenho com métricas fictícias e compare a resposta com o [exemplo de auditoria](examples/auditoria-instagram.md).

## O que é e por que existe

A skill ajuda a decidir o que publicar e como avaliar o resultado. Cada decisão liga a evidência disponível a uma interpretação, uma explicação alternativa e um próximo teste. O agente consulta apenas os módulos da tarefa e pode adaptar o conteúdo para TikTok, LinkedIn, YouTube Shorts e X.

## Como funciona

```mermaid
flowchart TD
    A["Pedido e contexto da marca"] --> B["SKILL.md · escolhe a rota"]
    B --> C["Pesquisa · módulos 1 e 2"]
    B --> D["Diagnóstico · módulo 3"]
    B --> E["Criação · módulos 4 a 6"]
    B --> F["Auditoria · módulo 7"]
    C --> R["Registro de evidências e decisões"]
    D --> R
    E --> R
    F --> R
    B -.-> G["Referências sob demanda"]
    E -.-> H["Scripts opcionais"]
    F -.-> H
    R --> I["Entrega e próximo teste"]
    I --> A
```

## Estrutura do projeto

```text
social-media-skill/
├── README.md                     Guia de instalação e uso
├── LICENSE                       Licença MIT
├── THIRD_PARTY_NOTICES.md        Avisos de terceiros
├── CONTRIBUTING.md               Como propor alterações
├── CHANGELOG.md                  Histórico das versões
├── .gitignore                    Exclusões locais
├── examples/                     Aplicações a um caso público
│   ├── auditoria-instagram.md     Comparação de desempenho
│   └── reel-e-carrossel.md        Adaptação de formato
└── skills/                       Diretório de distribuição
    └── social-media/             Pasta que o agente lê
        ├── SKILL.md              Orquestrador e registro comum
        ├── modules/              Decisões por tarefa
        │   ├── 01-radar.md       Tendências
        │   ├── 02-voz.md         Concorrência e audiência
        │   ├── 03-diagnostico.md Desempenho
        │   ├── 04-ganchos.md     Aberturas
        │   ├── 05-estrategia.md  Pauta e calendário
        │   ├── 06-producao.md    Produção e atendimento
        │   └── 07-auditoria.md   Revisão e aprendizado
        ├── references/           Materiais sob demanda
        │   ├── copy.md           Redação
        │   ├── demonstracoes.md  Exercícios simulados
        │   ├── diagnostico.md    Árvore de investigação
        │   ├── ganchos.md        Mecanismos de abertura
        │   ├── perfil.md         Jornada do visitante
        │   ├── producao.md       Modelos por formato
        │   ├── reaproveitamento.md Extração de pautas
        │   ├── rubrica.md        Critérios de qualidade
        │   ├── sinais.md         Métricas e linha de base
        │   ├── swipe.md          Análise de referências
        │   ├── validacao.md      Protocolo de testes
        │   └── voz-marca.md      Identidade verbal
        └── scripts/              Ferramentas opcionais
            ├── legenda.py        Termos e chamadas para ação
            ├── revisao_textual.py Linguagem vaga
            └── ritmo.py          Duração estimada
```

## Instalação e uso rápido

Extraia o repositório. Em Linux, macOS ou WSL, abra o terminal na pasta que contém este README. Para uma primeira instalação pessoal, execute o bloco do seu agente. A cópia é interrompida se a pasta de destino já existir.

**Claude Code**

```bash
mkdir -p "$HOME/.claude/skills"
test ! -e "$HOME/.claude/skills/social-media" && cp -R skills/social-media "$HOME/.claude/skills/"
```

Abra uma nova sessão e use `/social-media` seguido do pedido.

**Codex**

```bash
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/social-media" && cp -R skills/social-media "$HOME/.agents/skills/"
```

Abra uma nova sessão e use `$social-media` seguido do pedido.

**Chat com texto colado**

Cole o [orquestrador](skills/social-media/SKILL.md) e o pedido. Peça ao agente os nomes dos arquivos da rota escolhida e cole esses módulos e referências. Por exemplo, para diagnóstico, inclua o [módulo 3](skills/social-media/modules/03-diagnostico.md), os [sinais](skills/social-media/references/sinais.md), a [árvore](skills/social-media/references/diagnostico.md) e o [módulo 7](skills/social-media/modules/07-auditoria.md). Use as instruções manuais quando o chat não executar scripts.

## Exemplos práticos

- “Meu vídeo teve dois cliques e o carrossel teve um. Qual recebe mais verba?” A resposta calcula custos, aponta confundidores e propõe um teste. [Exemplo de diagnóstico](examples/auditoria-instagram.md)
- “Adapte estes três cards para um vídeo mudo de seis segundos.” A entrega inclui ordem dos quadros, legenda e verificação de compreensão. [Exemplo de adaptação](examples/reel-e-carrossel.md)
- “Tenho quatro horas por semana para produzir conteúdo de uma escola de desenho. Monte uma grade de duas semanas para aumentar salvamentos.” A grade indica horas, prova, responsável e data de medição.

## Módulos e limites

| Módulo | Decisão que ajuda a tomar |
|---|---|
| Radar | A tendência ainda é útil para esta marca? |
| Benchmarking e voz do cliente | Qual dúvida permanece sem resposta? |
| Diagnóstico | Qual hipótese os dados permitem investigar? |
| Ganchos | Que abertura o corpo da peça consegue sustentar? |
| Estratégia | Que pauta cabe no calendário e serve ao objetivo? |
| Produção | Como executar a peça ou responder à comunidade? |
| Auditoria | O que corrigir antes de publicar e o que testar depois? |

A skill prepara instruções, textos e análises. Acesso a métricas privadas, edição final de mídia, publicação e envio dependem de ferramentas e permissões próprias. Os três scripts usam Python 3.9+ e a biblioteca padrão. Os pesos da rubrica são provisórios. A validação com leitores e a medição em campanhas reais cabem à equipe responsável.

## Créditos, contribuição e licença

O projeto [Instagram Agent Skill](https://github.com/Jakeschincariol/instagram-agent-skill), de Jake Schincariol, inspirou métodos de análise de perfil, voz, ganchos e revisão. Os exemplos estudam uma campanha pública da Iconosquare.

[Como contribuir](CONTRIBUTING.md) · [Licença MIT](LICENSE) · [Avisos de terceiros](THIRD_PARTY_NOTICES.md) · [Histórico](CHANGELOG.md)
