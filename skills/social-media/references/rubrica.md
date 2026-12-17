# Rubrica pré-publicação

Pesos e corte provisórios. Avalie a versão exata sem conhecer resultados posteriores. Bloqueie publicação se houver exposição pessoal, direito incerto, alegação sem prova, desvio de restrição obrigatória, link essencial quebrado, informação decisiva inacessível ou prévia decisiva ausente. Um exercício fictício só pode circular como simulação. Registre evidência, dono e correção de cada bloqueio.

Em cada linha dê 0 quando nenhum dos dois testes se cumpre, 1 quando um se cumpre e 2 quando ambos se cumprem. Cite trecho ou quadro para cada teste. Ausência de evidência vale teste não atendido.

| Critério | Peso | Teste A | Teste B | Revisão |
|---|---:|---|---|---|
| Gancho | 15 | público reconhece a situação na abertura | corpo entrega o anunciado | mostrar tarefa e remover exagero |
| Especificidade | 20 | há exemplo ou detalhe observável | origem e limite da prova conferem | trocar generalidade por demonstração |
| Consciência | 15 | termos correspondem à dúvida registrada | esforço pedido cabe na etapa | explicar pré-requisito ou reduzir pedido |
| Salvar ou enviar | 10 | uso futuro ou destinatário identificado | há material reutilizável ou decisão compartilhável | inserir referência útil ou remover pedido |
| Formato | 15 | leitura sem auxílio na prévia | ordem e tempo preservam sentido | cortar, reordenar ou alongar |
| Marca | 15 | texto respeita voz e léxico | promessa sustenta posicionamento | aplicar exemplo aprovado |
| Risco de desempenho | 10 | prova chega antes de uma digressão | próxima ação é inequívoca ou o encerramento resolve a pergunta | antecipar prova e cortar distração |

Apenas a quarta linha admite N/A quando o contrato e a copy dispensam ambas as ações. Nota = 100 × soma(peso × nível) / (2 × soma dos pesos aplicáveis). Use precisão integral no corte. Aprovar editorialmente com nota ≥ 80, nenhum zero aplicável e nenhum bloqueio. Caso contrário devolver ao dono do maior déficit ponderado, com prioridade para bloqueios e empate pela ordem da tabela.

**Ficha A** — ID e versão | testes A/B por linha e localização | níveis | N/A e motivo | bloqueios | nota | parecer | revisão e responsável. Como controle anti-slop, substitua a marca por outra e retire adjetivos. Se nada verificável distinguir a promessa, reprove o teste de posicionamento. Se a frase apenas anunciar que vem uma dica, reprove o primeiro teste do gancho.

## Naturalidade e primeira exposição

Para cada trecho suspeito registre linha ou tempo | problema | efeito no leitor | alternativa mínima | traço de voz preservado. Leia em voz alta e procure preâmbulo, exagero, suspense sem entrega, convite genérico, repetição sintática, frase impronunciável e detalhe sem prova. Respeite termos técnicos, citações autorizadas e grafia intencional. Compare original e sugestão, conferindo números, negações, nomes, URLs e promessa. Só desconte no critério já existente que falhou.

Use opcionalmente [revisao_textual.py](../scripts/revisao_textual.py) para localizar indícios, com --evitar repetível conforme V.

    python3 scripts/revisao_textual.py --evitar "imperdível" < texto.txt

A ferramenta sinaliza expressões e alguns caracteres invisíveis, preserva o original e não determina autoria. Sem ferramenta, sublinhe os trechos que poderiam ser usados por qualquer marca e aplique a mesma revisão. Registre falsos positivos.

Mostre a capa ou o primeiro trecho sem introdução, na duração prevista e sem revelar a hipótese. Retire a peça e pergunte “Qual é o assunto?”, “Para quem serve?”, “O que você ganharia?” e “O que faria você continuar?”. Antes, registre respostas aceitáveis e erro crítico. Codifique acerto, parcial ou erro por pergunta, preserve apenas dados anônimos e registre n. Se houver confusão crítica, revise e repita com novos leitores. Sem leitores, identifique revisão técnica e deixe compreensão [NÃO VERIFICADO].
