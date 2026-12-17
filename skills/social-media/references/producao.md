# Fichas de produção

Copie apenas o formato escolhido para R. Substitua instruções pelo texto literal, planos e fontes do trabalho em curso. Se faltar informação crítica, registre a pendência e entregue como rascunho.

## Reel

Fixe duração, cenário, objeto ou tela, pessoa responsável, captação e área segura conferida em prévia. Exemplo de montagem de 20 s, ajustável à leitura. Produza três tomadas de 0–3 s com o mesmo ponto de corte. A mostra o resultado, B formula a dúvida real, C aponta um erro observável. Se testar apenas a fala, mantenha a imagem e atualize apenas a legenda equivalente.

| Intervalo | Função e plano | Registro obrigatório |
|---|---|---|
| 0–3 s | A, B ou C, primeiro plano | fala literal, texto, ação e promessa |
| 3–7 s | contexto comum | objeto, obstáculo e transição |
| 7–14 s | demonstração contínua | sequência de ações, fonte, som e equivalentes textuais |
| 14–18 s | resultado verificável | detalhe para conferir e limite |
| 18–20 s | recompensa ou ação | frase final, destino e tempo para ler |

Cronometre a leitura real em voz alta. Se não couber, corte uma ideia ou estenda o plano. Documente cada timecode final, legendas revisadas, descrição de evidência visual, capa, direitos e arquivo exportado.

## Carrossel

Uma linha por slide com número | pergunta respondida | título e texto finais | prova | elemento dominante | continuidade | descrição alternativa. Sequência inicial ajustável. 1 apresenta a situação e o benefício. 2 mostra o erro ou obstáculo. 3 explica o critério de escolha. 4 aplica o critério a um exemplo. 5 entrega uma referência reutilizável ou a ação. Elimine duplicação e confira se o último slide cumpre a capa. Revise a ordem no arquivo e na prévia.

## Stories

Tela 1 contextualiza com uma pergunta curta. Tela 2 demonstra a resposta. Tela 3 oferece o próximo passo. Para cada tela registre hora, duração, fundo, fala, texto literal, controle interativo se disponível, destino, resposta esperada, responsável e coleta. Se a enquete for a ação prioritária, encerre nela e reserve o link para outra sequência.

## Estático

Briefing com objetivo, uma mensagem, título exato, prova legível, imagem e autorização, foco, contraste, margens, assinatura, texto alternativo e arquivo. Teste em miniatura e no feed. Se houver dois argumentos independentes, escolha um ou migre para carrossel.

## Legenda e busca

Registre consulta literal anonimizada e origem, intenção, termo principal, variante natural, primeira frase, resposta curta, limite da prova, CTA quando útil, destino e rastreamento. Alinhe título, fala, texto visível e legenda com a consulta sem repetição artificial. Descreva a função da imagem no texto alternativo. Registre consulta, idioma, data e superfície da conferência. Uma busca personalizada isolada não prova posição geral.

## Adaptação da mesma ideia

| Destino | Reconstrução nativa | Conferência |
|---|---|---|
| Instagram | Reel para demonstrar, carrossel para consulta, Stories para retorno, estático para uma ideia | capa, cortes na prévia, ação e resposta |
| TikTok | abra com a ação ou pergunta de busca, demonstre no ritmo da tarefa | leitura sem áudio e termos usados pelo público |
| LinkedIn | explicite a decisão profissional, efeito, restrição e prova em texto ou documento | primeira linha, contexto e legibilidade das páginas |
| Shorts | resultado visual inicial, demonstração e conclusão autônoma | título pesquisável, encerramento e continuidade |
| X | tese e evidência numa publicação, fio apenas se cada parte acrescentar prova | leitura isolada de cada parte e URL de origem |

Fixe tese e prova. Registre por destino o que mudou em abertura, duração, enquadramento, CTA e indicador. Confirme limites técnicos e disponibilidade na conta antes de exportar.

## Conferência de execução por formato

**Vídeo.** Ao lado de cada trecho da tabela inicial registre voz literal, ação em cena, texto de apoio, som ambiente ou pausa, ritmo, prova, pergunta que mantém atenção e equivalente acessível. A legenda sincronizada acompanha a fala. O texto de apoio pode identificar uma unidade, objeto ou condição. Para adaptação curta preserve a duração solicitada e confira se o primeiro quadro cumpre a mesma função em cada formato.

Estime segundos de fala = palavras pronunciadas × 60 / palavras por minuto medidas na ficha V. Escreva números e abreviações por extenso como serão ditos. Some só pausas e cenas sem fala que ocupem tempo adicional. Em sobreposição, use a maior duração simultânea e cronometre o corte real. Sem velocidade medida, registre o tempo observado em leitura de ensaio. Em peça muda, meça as cenas e peça leitura em velocidade normal sem pausar. A duração sozinha não comprova compreensão.

Com [ritmo.py](../scripts/ritmo.py), uma linha por fala. Em linhas próprias use [pausa 1] ou [cena 2,5] para intervalos silenciosos. Exemplo de ensaio com velocidade ilustrativa.

    python3 scripts/ritmo.py --ppm 150 --alvo 20 < roteiro.txt

Compare os tempos estimados e o excesso com a gravação. Revise trechos que excedem a janela ou ocultam a prova. Para tempo fixo, retire informação secundária antes de acelerar a fala.

**Carrossel.** Acrescente por slide “o que mudou para o leitor?” e “por que avançar?”. Leia o segundo card isolado e corrija referências soltas. Se a tarefa exigir consulta, reúna o procedimento em um quadro recuperável. Marque progresso quando ajudar. Confira miniatura, cortes, arquivo por slide, ordem e descrição de cada imagem.

**Stories.** Escolha o controle pela informação necessária. Enquete discrimina alternativas, caixa coleta formulações livres, quiz testa uma distinção, escala capta intensidade subjetiva, link leva à tarefa externa e resposta direta acolhe caso individual. Confirme disponibilidade. Registre pergunta, opções, decisão que cada resposta altera e responsável pela devolutiva. Se faltar controle, use pergunta aberta e declare a mudança de método. Para continuidade use 6.

**Legenda.** Transfira a função e a primeira linha definidas em copy para a prévia real, registre o corte em R e confira se a ação ainda é visível e realizável.
