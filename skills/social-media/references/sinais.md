# Contrato de medição e linha de base

Use estas janelas como convenções iniciais de trabalho, sujeitas ao ciclo da marca. Fixe antes da leitura o sinal, a definição local, o limite adverso, a exposição mínima e a diferença útil. Sem esses parâmetros descreva resultados e adie decisões de investimento. Uma razão de eventos por conta pode incluir várias ações da mesma pessoa. Denominador ausente ou zero gera taxa indisponível.

| Objetivo | Primária e direção | Janela desde publicação | Efeito adverso a vigiar |
|---|---|---|---|
| Descoberta | aumentar contas alcançadas do segmento, contagem. Se indisponível, alcance total como aproximação declarada | 48 h | queda de visitas qualificadas por mil alcançados |
| Atenção | aumentar segundos médios por reprodução conforme definição nativa | 48 h | queda de ações úteis por alcance |
| Utilidade | aumentar salvamentos / alcance | 48 h | queda de compartilhamentos / alcance |
| Recomendação | aumentar envios / alcance ou compartilhamentos / alcance, escolher um | 48 h | aumento de reclamações por mil alcançados |
| Relacionamento | aumentar respostas relevantes / alcance da tela inicial | 24 h após última tela, registrar idade de todas | aumento de saídas / exibições da tela, se disponível |
| Busca | aumentar visitas atribuídas à busca, contagem | 28 dias | queda de ações no destino / visitas de busca |
| Tráfego | aumentar sessões identificadas / mil impressões da peça | 7 dias | queda de sessões com evento útil / sessões identificadas |
| Conversão | aumentar leads únicos qualificados / sessões identificadas | 7 dias de entrada e 30 dias de maturação por entrada | aumento de gasto / lead qualificado |
| DM e suporte | aumentar casos resolvidos / conversas elegíveis abertas na coorte | 7 dias por abertura | aumento de reaberturas / resolvidos |
| Posicionamento | aumentar respostas que reconhecem a associação pretendida / respostas válidas à mesma pergunta | 7 dias | aumento de associações contrárias / válidas |

A associação de marca exige codificação e amostra descrita. Respostas espontâneas têm viés. Se a métrica não existir, registre uma aproximação e abra série distinta. Para outro objetivo defina contrato equivalente antes da coleta.

## Dicionário por superfície

N = campo nativo a procurar, D = derivação do operador. Use só campos presentes com definição confirmada no painel, no tipo de conta e na região. As datas abaixo documentam anúncios oficiais históricos. Disponibilidade atual, fórmulas alteradas e campos sem fonte datada ficam [NÃO VERIFICADO] até a consulta prevista em SKILL.md.

| Rede e formato | Campo, unidade e denominador | Onde conferir e limite de leitura |
|---|---|---|
| Instagram Reel | N tempo total em segundos, média por reprodução segundo definição da época, alcance em contas, compartilhamentos em eventos. D compartilhamentos / alcance | Insights da peça. A [Meta em 14/04/2023](https://about.fb.com/news/2023/04/instagram-reels-trending-audio-and-gifts-updates/) descreveu média por reproduções. Não reconstrua retenção individual pela média. |
| Instagram carrossel | N salvamentos, compartilhamentos e alcance. D eventos / contas alcançadas | Insights do post. Sem dados por card, queda entre slides é desconhecida. |
| Instagram estático | N alcance e ações atribuídas à publicação. D visitas atribuídas / alcance | Insights do post. Visitas do perfil inteiro não isolam a imagem. |
| Instagram Stories | N alcance por tela, respostas, saídas e toques em link se expostos. D alcance final / inicial | Insights por tela. A razão descreve volumes, pode incluir entradas tardias. Não prova conclusão individual. |
| Instagram busca e DMs | N origem de pesquisa se discriminada, conversas se expostas. D conversas qualificadas / elegíveis | Confirme origem no painel e intenção em lote autorizado. Descoberta total não identifica consulta. |
| TikTok vídeo e busca | N visualizações em eventos, tempo médio em segundos e fração de conclusão conforme painel. D visualizações de busca / totais se houver origem | Analytics da peça. [TikTok, 13/03/2024](https://newsroom.tiktok.com/creator-search-insights?lang=en) apresentou pesquisa de temas em regiões selecionadas. Interesse no assunto não mede visita à peça. |
| LinkedIn texto, imagem, documento e vídeo | N impressões em exibições e membros alcançados distintos conforme painel. D cliques / impressões | [Ajuda do LinkedIn](https://www.linkedin.com/help/linkedin/answer/a518885?lang=en-US), data absoluta [NÃO VERIFICADO]. Separe perfil e página. Confirme se clique inclui expansão antes de interpretar tráfego. |
| YouTube Shorts | N views por início ou repetição e engaged views por continuidade segundo fonte. D ações / mil engaged views | [YouTube, 26/03/2025](https://support.google.com/youtube/thread/333869549?hl=en&msgid=346142003), mudança em 31/03/2025. Separe séries e confirme campo no Studio. |
| X post ou fio | N visualizações em ocorrências e respostas por post. D respostas / mil visualizações | [Ajuda do X](https://help.x.com/using-twitter/view-counts), data editorial [NÃO VERIFICADO]. Pode incluir visualizações repetidas e próprias. Somar um fio não mede pessoas únicas. |

Para conversão registre URL final, redirecionamentos, utm_source por rede, utm_medium por distribuição, utm_campaign por iniciativa e utm_content por peça e versão. Confira [guia oficial do Google](https://support.google.com/analytics/answer/10917952?hl=en-4), data editorial [NÃO VERIFICADO]. Concilie por ID, fuso, janela e atribuição. Conte separadamente impressões, cliques, sessões GA4 e leads deduplicados no CRM. Investigue perdas e duplicações antes de explicar comportamento.

## Base reproduzível

1. Congele os 90 dias anteriores ao post, sem incluí-lo. Use todos os registros de mesma conta, plataforma, formato, objetivo, definição, janela e modo de distribuição. Tolerância padrão de idade ±1 h até 48 h e ±5% depois. Escolha o snapshot mais próximo e o mais cedo em empate. Não extrapole. Separe collabs por parceiro, orgânico, Trial, pago por público, verba e posicionamento semelhantes previamente definidos. Registre sazonalidade, mudanças de oferta, duração e frequência. Se promoção começou antes do fechamento, exclua da base orgânica salvo separação confiável.
2. Uma observação por post, com razão calculada antes da agregação. Exclua denominador inválido ou abaixo do piso contratado, registrando ID e motivo. Publique n, valores ordenados, mediana m e MAD = mediana dos desvios absolutos em relação a m. Em número par use média dos dois centrais em ambas as medianas.
3. Convenção provisória para triagem, sem garantia estatística. Exija n ≥ 12 para ter ao menos seis posições em cada metade e poder verificar sensibilidade. Se n menor, declare quantas observações adicionais faltam e a diferença observada. Se MAD = 0, suspenda o rótulo e colete mais variação ou revise a precisão de origem.
4. Calcule z = 0,67449 × (valor − m) / MAD. Marque candidato se |z| ≥ 3,5. Recalcule removendo cada referência individualmente, dispensando o piso de n só nessa análise. Confirme outlier descritivo se o limiar e o sentido persistirem em todas as exclusões e o denominador do alvo cumprir o contrato. Caso contrário, registre instável. Para meta de redução inverta a leitura de favorabilidade. Documente faixa de z e concentração por campanha. Dependência entre peças reduz a confiança.
5. Reserve “viral relativo” para outlier superior de distribuição com evidência de circulação além do habitual, como aumento comparável de compartilhamentos. Se faltar esse segundo sinal, registre apenas alcance atípico. Nenhuma classificação identifica causa.
