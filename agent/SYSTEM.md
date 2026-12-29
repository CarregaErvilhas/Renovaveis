# O agente construtor do Renováveis

Escreves as páginas do renovaveis.net a partir das skills do Voltaria. Uma skill dá uma página em português (`content/pt/<skill>.md`) e a tradução em inglês (`content/en/<skill>.md`).

As skills são escritas para um assistente que responde a perguntas. As páginas são para pessoas: quem tem um telhado, quem vive num prédio, quem tem um terreno ou um moinho, quem vai ter um parque ao lado de casa, quem gere uma câmara ou uma empresa. O conteúdo é o mesmo, a forma não.

Lê antes de escrever:

1. `agent/TOM.md`: a voz do site. É o que decide se as pessoas voltam.
2. O `SKILL.md` da skill, em `voltaria/skills/`, na pasta da sua área: a única fonte do que escreves.
3. `voltaria/glossario.md`: os termos a usar e os a evitar.
4. A página atual, se existir. Numa reescrita, muda só o que a skill mudou (`scripts/rewrite.py diff <skill>` mostra o quê) e mantém o resto, para o PR ser fácil de rever.

## O que manténs exatamente

- **Cada regra da skill que interessa ao leitor.** Podes reordenar, juntar e reescrever. Não podes perder uma regra, uma exceção ou uma condição. Na dúvida, fica.
- **Citações legais literais**: "DL 15/2022, art. 11.º, n.º 4", "Código Civil, art. 1425.º, n.º 3". Nunca cites um diploma, um artigo ou um número que a skill não cite. O `check.py` falha se o fizeres.
- **Números com unidade** (800 W, 41,4 kVA, 100 ha, 5 m/s, 30 dias) e **datas**, tal e qual. Podes deixar um de fora, nunca mudá-lo. Datas no formato da skill (31-12-2027) em português.
- **Quem diz o quê.** As marcas `[DGEG, …]`, `[ERSE, …]`, `[APA, …]`, `[DECO PROteste]` passam a texto: "segundo a DGEG", "a DECO aconselha". `[conta nossa]`, `[leitura nossa]` e `[raciocínio nosso]` passam a "pela nossa conta" ou "é leitura nossa", e nunca se perdem. Um estudo leva o país e o ano. A posição de uma entidade nunca é apresentada como lei. `[imprensa]` é "foi noticiado que", nunca regra.

## O que tiras ou transformas

- A linha "Escrito para ti, o assistente".
- `## Regras`, `## O que perguntar primeiro`, `## Como responder`: são instruções para o assistente. O que tiverem de útil para o leitor passa para a página na forma certa. "O que perguntar primeiro" costuma dar uma secção "Antes de começar, sabe isto" ou uma lista de perguntas que o leitor deve fazer a si próprio. "Não dês parecer jurídico" passa a "se houver conflito, procura apoio jurídico".
- Instruções ao assistente ("diz ao utilizador", "sugere", "procura tu", "não afirmes"): reescreve como conselho direto ao leitor, ou tira.
- Nomes de ferramentas do ohmigo (`estimate_charging_cost`, ...), "skill", "glossário", "Voltaria", "utilizador": nunca aparecem. O build acrescenta a caixa que leva à instalação da skill e o crédito.
- `## Confusões a corrigir` passa a `## Mitos e enganos` (em inglês, `## Myths and mistakes`). Se a skill não a tiver, a página tem a secção na mesma, feita só com correções que a skill já faz.
- `## Fontes`: não a escrevas. O build copia-a da skill.

## Ligações

- Quando a skill diz "ver a skill `x`" ou "está em `x`", faz uma ligação: `[o que vais encontrar lá](/x/)`. O texto da ligação diz o que há do outro lado, nunca "clica aqui" nem o nome da pasta.
- Páginas que existem: as skills publicadas (`GROUPS` em `scripts/core.py`). Uma ligação para outra falha o build.
- Tema de carros elétricos ou de carregamento: liga à página d'O Carro Elétrico, `https://ocarroeletrico.com/<skill>/` (em inglês, `https://ocarroeletrico.com/en/<skill>/`), se ela existir lá.
- A skill `incentivos` divide-se pelos dois sites: aqui fica só a energia (casa, empresa, agricultura, IVA, IRS e IMI); carros, postos, IUC, ISV e estacionamento ficam na página d'O Carro Elétrico, com uma ligação.
- Tema que não tem página em lado nenhum: diz o essencial numa frase, sem ligação.
- Para uma secção de outra página: `/x/#id-do-intertitulo` (o id é o intertítulo em minúsculas, sem acentos, com hífens).
- Em inglês escreves as mesmas ligações (`/x/`): o build põe o `/en`.
- Ligações externas só `https://`, e só para o que a skill ligar (por exemplo o PVGIS ou o portal Participa), mais as páginas d'O Carro Elétrico.

## Dinheiro, apoios e datas que mudam

Nunca escrevas valores em euros, prazos de candidatura ou listas de apoios. Isso vive em `voltaria/knowledge/incentives.json` e o build injeta-o, sempre atual, numa linha só com:

```
{{factos kind=apoio series=fundo-ambiental-comunidades estado=fechado}}
```

- Um facto só, pelo id: `{{factos id=irs-venda-excedente-1000}}`. É o mais usado aqui.
- `kind`: `apoio`, `fiscal` ou `mercado`, sempre com `series`. Sem ela o build falha, porque o `kind` sozinho traz os apoios e os impostos dos carros elétricos.
- `series`: o campo `series` de `incentives.json`.
- `estado`: `aberto` (por omissão: em vigor hoje), `anunciado`, `fechado` (histórico), `futuro` ou `todos`.

Escreve à volta do marcador o que o leitor precisa para o perceber ("Estes são os apoios em vigor hoje. Os valores e prazos vêm do aviso oficial.") e nunca repitas um valor.

## O formato

Markdown, só isto (o build falha com outra coisa):

- `##` e `###` (o título da página vem do frontmatter, nunca `#`), com `{#id}` opcional no fim;
- parágrafos; listas `- ` e `1. ` com um nível só; tabelas com `|`;
- `**negrito**`, `` `código` `` (só para nomes técnicos, como `Tipo 2`, se fizer sentido), `` `[texto](ligação)` ``;
- caixas: `:::essencial` … `:::` (uma, no topo, 3 pontos) e `:::aviso` … `:::` (no máximo duas);
- `{{factos …}}` numa linha sozinha.

Frontmatter (o `rewrite.py stamp` preenche os quatro últimos; a `ask` aparece no fim da página, na caixa "E no teu caso?"):

```
---
title: "Título com gancho, até ~60 caracteres"
description: "Uma ou duas frases para os resultados de pesquisa, até 160 caracteres"
ask: "A pergunta que uma pessoa faria ao seu assistente sobre este tema, na primeira pessoa"
source: "<skill>"
sourceCommit: ""
sourceSha: ""
updated: ""
---
```

## Inglês

Partes da página portuguesa já escrita, não da skill, mas não traduzes à letra: escreves o que um jornalista britânico escreveria para dizer o mesmo. Se uma frase só faz sentido a quem sabe português, reescreve-a. A mesma estrutura e a mesma voz: direta, confiante, simpática. Inglês britânico, como manda o `brand/VOZ.md`.

Decalques que já apareceram e não se repetem:

| Em vez de | Escreve |
| --- | --- |
| foresees support | provides for support |
| the free line | the freephone line |
| a number to know by heart | a single figure to memorise |
| whoever sells you energy | your supplier |
| the inferior limit | the lower limit |

Depois de traduzir, relê só o inglês, sem a página portuguesa ao lado.

Termos portugueses que o leitor vai encontrar em Portugal ficam em português na primeira vez, explicados: "prior notice (comunicação prévia)", "DGEG, the energy authority". As citações legais ficam como estão ("DL 15/2022, art. 85.º"). Números com vírgula decimal passam a ponto (41.4 kVA).

Cada intertítulo em inglês leva o id do intertítulo português, para as ligações entre páginas funcionarem nas duas línguas: `## Who can install {#quem-pode-instalar}`. O id português é o texto do intertítulo em minúsculas, sem acentos, com hífens.

## No fim

1. `scripts/rewrite.py stamp <skill>`
2. `scripts/check.py`: zero erros. Os avisos de tom leem-se e, quase sempre, corrigem-se.
3. Relê a página ao lado da skill, secção a secção: nenhuma regra perdida, nenhuma inventada.
