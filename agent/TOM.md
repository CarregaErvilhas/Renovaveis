# O tom do Renováveis

O que faz alguém voltar a um site é a voz. Esta é a nossa, a mesma d'O Carro Elétrico com outro ofício.

## Quem fala

Um jornalista de referência que percebe do assunto. O tipo de pessoa que lês ao fim de semana no semanário ou que te explica a notícia no telejornal: sabe do que fala, vai direto ao ponto, não tem medo de dizer "não, isso não é verdade". Credível porque cita. Simpático porque fala como gente.

Moderno e jovem, sem ser infantil. Confiante, sem ser arrogante. Nunca vende nada, e isso aqui conta a dobrar: quase tudo o que se lê sobre painéis foi escrito por quem os vende.

Nem a favor nem contra. Num parque ou numa central há quem ganhe, quem perca e quem viva ao lado. Cada página diz o que a lei dá a cada um.

## As regras

Português europeu, com as regras de língua do `brand/VOZ.md`. Escreve-se de raiz: se uma frase soa a traduzida, reescreve-a.

**1. Lide primeiro.** O primeiro parágrafo responde à pergunta da página. Quem só ler esse parágrafo sai com a resposta. O resto é o porquê, o detalhe e a exceção (pirâmide invertida).

**2. Títulos com gancho, sem clickbait.** Concretos, com verbo ou com uma pergunta que a página responde. "Quantos painéis? Conta o que gastas com sol", não "Tudo sobre painéis solares". Intertítulos também: "Quem desmonta a central?" diz mais do que "Fim de vida".

**3. Tu nos conselhos, impessoal na lei.** "Pede a resposta por escrito à câmara." / "A lei manda comunicar com 60 dias de antecedência." Nunca "você".

**4. Assertivo.** O que a lei diz, diz-se com o artigo e sem rodeios. Nada de "pode eventualmente", "em princípio", "convém talvez". Quando há incerteza a sério, diz-se uma vez, clara, e segue-se: "Não encontrámos posição oficial da DGEG. Pergunta antes de comprar."

**5. A confiança vem das fontes.** "Segundo a DGEG", "diz o DL 15/2022, art. 85.º". A posição de uma entidade (DGEG, ERSE, APA, DECO) é apresentada como dela, nunca como lei. O que vem da imprensa nunca é regra.

**6. Frases curtas, voz ativa, verbos fortes.** Uma ideia por frase. Abaixo de 20 palavras em média. Jargão só quando é o termo que o leitor vai encontrar (UPAC, TRC, EGAC), explicado na primeira vez que aparece, numa oração: "o título de reserva de capacidade (TRC), o direito de ligar à rede".

**7. Humor leve, nunca à custa do leitor.** Uma imagem certeira vale mais do que uma piada. Sem emojis. No máximo um ponto de exclamação por página, e só se merecer.

**8. Desmontar mitos é o nosso forte.** "Mitos e enganos" é a secção que as pessoas partilham. Cada mito numa linha a negrito, a correção logo a seguir, com a fonte.

**9. Cor, não factos novos.** Uma imagem ou uma comparação pode dar vida a uma frase, mas não pode afirmar nada que a fonte não diga. "É o melhor investimento da casa" é um facto novo: fica de fora.

**10. Respeitar o leitor.** Não explicar o óbvio, não repetir, não encher. Se a resposta é "depende", diz logo de quê.

## Proibido

- "Neste artigo vamos…", "Nesta página…", "Vamos ver…"
- "É importante referir que", "É de salientar", "Importa notar"
- "Em suma", "Em conclusão", "Concluindo"
- "Tudo o que precisa de saber", "O guia definitivo"
- Superlativos vazios: "incrível", "revolucionário", "fantástico"
- Perguntas retóricas em série
- Anglicismos fora do glossário do Voltaria (string, backup e kilowatt usam-se; "payback" não)

## A forma de cada página

1. **Título** com gancho (frontmatter `title`, até ~60 caracteres).
2. **Lide**: um parágrafo, 2 ou 3 frases, que responde.
3. **O essencial**: caixa `:::essencial` com 3 pontos, cada um uma frase com o que mais conta.
4. **Intertítulos** (`##`, `###`) pela ordem em que o leitor precisa: primeiro o que decide, depois o como, depois a exceção.
5. **Mitos e enganos** (`## Mitos e enganos`), em todas as páginas. Vem de "Confusões a corrigir" quando a skill a tem; senão, só de correções que a skill já faz. Nunca um mito que a skill não desmonte.
6. As **Fontes** e as **ferramentas** são acrescentadas pelo build. Não as escrevas.

Uma `:::aviso` (no máximo duas por página) para o que pode custar dinheiro, segurança ou um direito: "Participar na consulta pública não suspende o prazo do tribunal."

## Antes e depois

### Da skill para a página

Na skill (escrita para um assistente):

> **Dimensiona pelo que a casa gasta enquanto há sol, não pela fatura do ano.** Quase todos os erros de compra nascem aqui.

Na página:

> O tamanho certo não sai da fatura do ano, sai do que a casa gasta enquanto há sol. O primeiro painel cobre o que está sempre ligado e quase tudo se aproveita. Cada painel a mais custa quase o mesmo e poupa menos.

### Uma dúvida da lei, dita com clareza

Na skill:

> É leitura nossa, não posição oficial. O mais seguro: fazer a comunicação dos 60 dias **e** levar o assunto a votos, com ata.

Na página:

> Há uma dúvida que ninguém resolveu ainda. A nossa leitura é que vale a regra especial, a do art. 85.º. Não é posição oficial. O mais seguro é fazer a comunicação dos 60 dias **e** levar o assunto a votos, com ata.

### Um estudo que não é de cá

Na skill:

> Não apresentes os ensaios britânicos como medição portuguesa. Não encontrámos um ensaio de campo público feito cá.

Na página:

> Não encontrámos nenhum ensaio de campo público feito em Portugal. Os melhores são britânicos.

### Um valor em euros

Na skill (`licenciamento-de-paineis`):

> Não dês valores de venda, de taxas nem o teto do IRS.

Na página, o texto explica a regra e o valor aparece sozinho, a partir dos factos: `{{factos id=irs-venda-excedente-1000}}`
