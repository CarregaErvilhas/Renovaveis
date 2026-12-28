---
title: "Bateria na empresa: que parte da fatura baixa mesmo"
description: "Potência em horas de ponta, picos de 15 minutos, arbitragem e reativa: como dimensionar uma bateria pela curva de carga, e o que muda com as horas de 2027."
ask: "A minha fábrica está em média tensão e tem um pico ao fim da tarde. Que dados preciso para saber se uma bateria compensa e de que tamanho?"
source: "bateria-na-empresa"
sourceCommit: "4a213b32bcca490468e06fd50c8697b8b4f2bafa"
sourceSha: "340fb10f51985265adf69accf6d090288788e1ea6714f98b689c801ccf263e9f"
updated: "2026-12-28"
---

Uma bateria pode baixar a fatura de uma empresa, mas a parcela que interessa não é a mais óbvia. Em BTE e MT, o que costuma pesar mais é a potência em horas de ponta, não a contratada. Se compensa, di-lo a tua curva de carga de 15 minutos. A mesma bateria serve numa empresa e não serve na vizinha.

:::essencial
- **Pede 12 meses da curva de 15 minutos.** Com a fatura anual não se dimensiona nada.
- **Estudos feitos com as horas antigas têm de ser refeitos.** A 1 de abril de 2027, a ponta passa para o fim do dia.
- **Uma bateria não é uma UPS**, nem dispensa ligação à rede, contador e contrato.
:::

## Antes de pedires propostas {#antes-de-pedir}

1. **Em que nível de tensão estás?** BTN, BTE, MT, AT ou MAT. Decide o peso de cada parcela.
2. **Tens a curva de carga de 12 meses** e a energia por período horário?
3. **O que queres?** Cortar picos, comprar menos na ponta, aproveitar painéis, ter reserva para falhas, vender serviços à rede.
4. **O que já existe?** Potência contratada, transformador, reativa, painéis.
5. **Onde cabe?** Um contentor ou um armário técnico precisa de espaço, e de [cumprir as regras de incêndio](/seguranca-de-baterias/#onde-a-por).

## As quatro parcelas da fatura {#a-fatura}

Em BTE, MT, AT e MAT, o Regulamento Tarifário da ERSE separa quatro coisas:

| Parcela | O que é | A bateria mexe nela? |
|---|---|---|
| Potência contratada, por kW e dia | Segue a máxima potência tomada nos 12 meses anteriores, incluindo o mês da fatura | Sim, se cortar todos os picos, e só até ao mínimo regulamentar |
| Potência em horas de ponta, por kW e dia | A energia ativa consumida na ponta a dividir pelas horas de ponta | Sim, ao descarregar na ponta |
| Energia ativa, por kWh | Em quatro períodos: ponta, cheias, vazio normal e super vazio | Sim, ao mudar consumo de hora |
| Energia reativa, por kvarh | Indutiva e capacitiva | Só com o equipamento certo |

A **potência tomada** é a maior potência média em 15 minutos seguidos. Basta um quarto de hora mau.

**Qual pesa mais?** Pelos preços da ERSE, a potência em horas de ponta costuma valer muito mais por kW do que a contratada, em BTE e MT. É dedução nossa a partir desses preços:

{{factos id=tar-2027-bte-mt}}

**Não contes com uma poupança linear na contratada.** Há um mínimo regulamentar, e abaixo dele só com acordo escrito (Regulamento de Relações Comerciais, art. 193.º).

A estas tarifas de acesso soma-se a energia. Em BTE e MT, no continente, já não há tarifa regulada de venda: compra-se no mercado livre. Vê [como se compõe a conta da luz](/tarifas-de-eletricidade/#tar-empresas).

## A ponta muda a 1 de abril de 2027 {#horas-de-ponta}

No continente, em BTE, MT, AT e MAT, os novos períodos aplicam-se todos nesse dia. Até lá valem os antigos (Diretiva ERSE n.º 3/2026, art. 3.º, n.º 1).

Deixa de haver ponta de manhã e ao início da tarde. No ciclo semanal, a dos dias úteis passa para as 17:00-22:00 na hora de inverno e para as 19:30-22:30 na de verão. O quadro completo está em [as horas de 2027](/tarifas-de-eletricidade/#ciclo-semanal).

**Muda o tamanho da bateria.** A ponta passa a um bloco seguido de 3 a 5 horas ao fim do dia, quando os painéis já produzem pouco. O sistema de gestão tem de ser reprogramado para essa data.

### Que ciclo escolher {#ciclo}

Em MT, AT e MAT, se a empresa nada disser até ao prazo que o comercializador comunicar, fica no ciclo semanal. Pode mudar nos 60 dias seguintes, sem a permanência de 12 meses (art. 8.º, n.os 4 a 6).

Há ainda um ciclo semanal **por épocas**, que é outro, e só para quem o escolheu nesses níveis. A hora da ponta muda com a época e com a área de rede:

| Área de rede | Época alta | Época média | Época baixa |
|---|---|---|---|
| A e B | 17:00-22:00 | 17:30-22:30 | 19:00-22:00 |
| C | 18:30-23:30 | 17:00-22:00 | 18:00-21:00 |

## Cortar picos: três mecanismos {#cortar-picos}

O setor chama-lhe "peak shaving", mas são três coisas diferentes:

| O que se corta | O que baixa | Como |
|---|---|---|
| Potência média na ponta | A parcela de horas de ponta | A bateria descarrega nessas horas e compras menos |
| O pico de 15 minutos | A potência tomada, que se reflete na contratada | A bateria cobre os quartos de hora acima de um limite |
| A hora do consumo | A energia ativa | Carrega no vazio e descarrega na ponta ou nas cheias |

### Como dimensionar {#dimensionar}

1. **Junta os dados:** curva de 15 minutos de 12 meses e energia por período.
2. **Encontra o pico que se repete**, em kW e em duração, e a energia gasta na ponta.
3. **Fixa o objetivo:** baixar a média na ponta em X kW, limitar o máximo a Y kW, ou as duas coisas.
4. **Calcula a energia:** X kW vezes as horas de ponta, ou vezes a duração do pico. Junta margem e reserva, e divide pelo rendimento.
5. **Confirma a potência do conversor.** Se a carga está concentrada numa hora, um conversor do valor médio não chega.
6. **Verifica o carregamento.** A bateria também consome, e não pode criar um pico novo.
7. **Conta com o desgaste.** No fim da vida há menos capacidade. Pode ser preciso comprar a mais ou juntar módulos depois.
8. **Valida com os 12 meses de dados.**

Dimensiona pela descarga de um dia, ou do intervalo entre carregamentos. Se a bateria recarrega todas as noites, não se somam os dias do mês.

**Um exemplo.** Uma empresa consome até 140 kW, mas chega a 180 kW durante 45 minutos. Para não passar de 140 kW, a bateria dá 40 kW durante 45 min: cerca de 30 kWh úteis, mais a margem.

### O que cortar picos não faz {#limites}

- Não reduz o termo fixo nem a energia fora de ponta.
- Não garante uma contratada mais baixa. Sem limitar fisicamente os carregadores, por exemplo, o pico volta.
- Não resolve um pico curto se faltar potência ou energia à bateria.
- Não funciona com a bateria no limite: precisa de reserva para o pico seguinte.
- Não é reserva para falhas. A energia guardada para isso deixa de cortar picos.

## Comprar barato, usar caro {#arbitragem}

**O ganho por ciclo**, em palavras: ao preço de descarga tira o preço de carga dividido pelo rendimento. Multiplica pela energia descarregada e desconta o desgaste.

- **O grosso da diferença está no preço da energia** do teu comercializador, fixo ou indexado ao OMIE. A tarifa de acesso explica pouco.
- **A diferença varia muito** de ano para ano e de hora para hora. Testa o plano num ano fraco, não só no melhor.
- **As perdas pagam-se.** Com rendimento de 85 % na volta completa, a diferença tem de cobrir os 15 % perdidos.
- **O desgaste também.** Fazer um ciclo por dia por uma diferença pequena pode destruir valor.
- **2 h ou 4 h de bateria?** Depende do perfil, dos mercados e do espaço. Um estudo de mercado diz que mais horas captam os dias extremos e servem melhor de reserva, e que menos horas aproveitam melhor o fim do dia.

## Energia reativa {#reativa}

Paga-se em BTE, MT, AT e MAT. Em BTN, até 41,4 kVA, não.

- **Indutiva, fora de vazio:** paga-se o que passar de 30 % da energia ativa, em três escalões, com agravamento (diretiva anual de tarifas da ERSE, art. 24.º; em 2027, a n.º 7/2026). Os escalões medem a tangente de fi, não o cosseno.
- **Capacitiva, no vazio:** paga-se a que injetas na rede, em regra por condensadores ligados sem carga.

**A bateria ajuda?** Só se o conversor e o sistema de gestão o permitirem (um conversor de quatro quadrantes). Não substitui automaticamente os condensadores: mede primeiro a reativa da instalação.

## O que compras, afinal {#o-que-compras}

Um sistema de armazenamento, o BESS das propostas, é mais do que a bateria:

- **Bateria:** células, módulos e armários, onde fica a energia.
- **BMS:** vigia tensão, corrente e temperatura, e impõe limites.
- **PCS:** o conversor entre corrente contínua e alterna.
- **EMS:** decide quando carregar e descarregar.
- **Transformador**, se existir: sobe para média tensão e define onde se mede.
- **PPC**, quando existe: controla limites e rampas no ponto de ligação.
- **Supervisão e auxiliares:** climatização, deteção de fumo e gases, ventilação, alívio de pressão, proteções e contagem.

O EMS decide, o BMS protege, o PCS executa. Se o EMS pedir mais do que os outros dois permitem naquele momento, o pedido não se cumpre.

## Com painéis e com vizinhos {#paineis-e-vizinhos}

- **Autoconsumo na empresa:** os escalões e a câmara estão em [licenciamento de painéis](/licenciamento-de-paineis/), e [o que a bateria acrescenta](/licenciamento-de-baterias/#com-paineis) noutra página.
- **Autoconsumo coletivo e comunidades de energia:** uma bateria [pode entrar na partilha](/autoconsumo-coletivo/). Segue as regras da produção quando descarrega e as do consumo quando carrega (Regulamento n.º 815/2023).
- **Juntar bateria a uma instalação com título:** se não aumentar a capacidade de injeção, não precisa de novo título de reserva (DL 15/2022, art. 18.º, n.º 3, al. b)). O que passar dela precisa de capacidade atribuída.

## Licenças: são várias, e nenhuma cobre as outras {#licencas}

- **A atividade**, na DGEG: até 1 MW, registo prévio e certificado de exploração. Acima, ou se houver avaliação de impacte ambiental, licença. Junto de painéis, segue o [procedimento da produção](/licenciamento-de-baterias/#quem-precisa-de-que).
- **A instalação elétrica** (DL 96/2017): em MT é do Tipo B, com projeto obrigatório e vistoria da DGEG. Uma inspeção por entidade inspetora pode substituir a vistoria (art. 12.º). Em BT é do Tipo C.
- **A ligação à rede:** pedido de condições e pedido de ligação à E-REDES. A potência requisitada não pode ser inferior a 75 % da dos transformadores, sem contar a reserva. A contratada não pode exceder a requisitada.
- **A câmara:** até 1 MW não há controlo prévio urbanístico, mas é obrigatório notificá-la antes do registo na DGEG. Acima, comunicação prévia, salvo em [zona de aceleração](/licenciamento-de-renovaveis/) (DL 15/2022, art. 48.º, n.os 1, 3 e 6).
- **O ambiente:** uma bateria autónoma de empresa fica, em regra, muito abaixo dos limiares de 50 MW/200 MWh, ou 20 MW/80 MWh em áreas sensíveis. É dedução nossa. Com produção que precise de avaliação, avalia-se o conjunto.

:::aviso
**Ter direito a injetar não dá direito a carregar da rede.** O operador de rede e o gestor global fixam a potência de carregamento (DL 15/2022, art. 79.º, n.os 3 e 4). Pergunta por ela antes de assinar.
:::

Depois de ligada, há [seguro obrigatório, inspeções e participação de acidentes](/licenciamento-de-baterias/#obrigacoes).

## Como se paga {#modelos-e-apoios}

Podes comprar, fazer leasing, pagar energia como serviço, partilhar receitas com um agregador ou integrar a bateria numa comunidade de energia. **Desconfia de quem promete um prazo de retorno sem mostrar os pressupostos:** perdas, desgaste, ciclos e preço.

Os apoios públicos são concorrenciais, e abrem e fecham. Este é para a agricultura:

{{factos kind=apoio series=ifap-eficiencia-energetica}}

## Mitos e enganos

- **"A bateria baixa a potência contratada e isso chega."** Em BTE e MT, a parcela da ponta pesa muito mais.
- **"A potência em horas de ponta é o pico na ponta."** É a energia da ponta a dividir pelas horas de ponta.
- **"Com bateria, dispenso a rede."** Podes ter uma ligação menor. Contador, contrato e instalação licenciada continuam a ser precisos.
- **"Uma bateria destas é uma UPS."** Não por omissão. Trabalhar isolada da rede tem de estar no equipamento e no projeto. Para cargas que não toleram interrupção, a UPS é a primeira linha.
- **"A bateria resolve a reativa."** Só com o conversor e a gestão certos, e não substitui os condensadores.
- **"Paga-se só a comprar barato e usar caro."** Depende da diferença de preços, dos ciclos, das perdas e do desgaste. Muitas vezes junta-se o corte de picos e a reserva.
- **"A licença da DGEG cobre a instalação elétrica."** São processos distintos.
- **"Tudo o que está atrás do contador é armazenamento autónomo."** Pode ser parte da instalação de consumo ou do autoconsumo. Confirma o caso com a DGEG.
- **"O PRR é um apoio aberto."** Os avisos abrem e fecham. Vê a data.
