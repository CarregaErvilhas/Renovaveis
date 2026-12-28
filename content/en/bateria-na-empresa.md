---
title: "A battery for your business: which part of the bill falls"
description: "Peak-hour power, 15-minute peaks, arbitrage and reactive energy: how to size a battery from your load curve, and what Portugal's new peak hours change."
ask: "My factory in Portugal is on medium voltage with a late-afternoon peak. What data do I need to know if a battery pays, and what size?"
source: "bateria-na-empresa"
sourceCommit: "4a213b32bcca490468e06fd50c8697b8b4f2bafa"
sourceSha: "340fb10f51985265adf69accf6d090288788e1ea6714f98b689c801ccf263e9f"
updated: "2026-12-28"
---

A battery can lower a business's bill, but the part that matters isn't the obvious one. On BTE and MT (special low voltage and medium voltage), what usually weighs most is power in peak hours, not contracted power. Whether it pays is something your 15-minute load curve will tell you. The same battery can suit one company and not the one next door.

:::essencial
- **Ask for 12 months of the 15-minute curve.** You can't size anything from the annual bill.
- **Studies done with the old hours have to be redone.** On 1 April 2027, peak moves to the end of the day.
- **A battery isn't a UPS**, and doesn't spare you the grid connection, the meter or the contract.
:::

## Before you ask for proposals {#antes-de-pedir}

1. **What voltage level are you on?** BTN, BTE, MT, AT or MAT. It decides how much each part weighs.
2. **Do you have the 12-month load curve** and the energy per time period?
3. **What do you want?** To trim peaks, buy less at peak, use your solar panels, have a reserve for outages, sell services to the grid.
4. **What's already there?** Contracted power, transformer, reactive energy, solar panels.
5. **Where will it fit?** A container or technical cabinet needs space, and has to [meet the fire rules](/seguranca-de-baterias/#onde-a-por).

## The four parts of the bill {#a-fatura}

On BTE, MT, AT and MAT, the tariff regulation of ERSE, the energy regulator, separates four things:

| Part | What it is | Does the battery touch it? |
|---|---|---|
| Contracted power, per kW and day | Follows the highest power drawn in the previous 12 months, including the month billed | Yes, if it trims every peak, and only down to the regulatory minimum |
| Power in peak hours, per kW and day | Active energy used at peak divided by the number of peak hours | Yes, by discharging at peak |
| Active energy, per kWh | In four periods: peak, mid-peak, off-peak and super off-peak | Yes, by shifting consumption |
| Reactive energy, per kvarh | Inductive and capacitive | Only with the right equipment |

The **power drawn** (potência tomada) is the highest average power over 15 minutes in a row. One bad quarter of an hour is enough.

**Which weighs more?** Going by ERSE's prices, power in peak hours is usually worth far more per kW than contracted power, on BTE and MT. That's our deduction from these prices:

{{factos id=tar-2027-bte-mt}}

**Don't count on savings in a straight line for contracted power.** There's a regulatory minimum, and you only go below it with a written agreement (Regulamento de Relações Comerciais, art. 193.º).

Energy comes on top of these access tariffs. On BTE and MT, on the mainland, there's no regulated sales tariff any more: you buy on the open market. See [how an electricity bill is put together](/tarifas-de-eletricidade/#tar-empresas).

## Peak changes on 1 April 2027 {#horas-de-ponta}

On the mainland, on BTE, MT, AT and MAT, the new periods all start that day. Until then the old ones apply (Diretiva ERSE n.º 3/2026, art. 3.º, n.º 1).

There's no longer a peak in the morning or early afternoon. On the weekly cycle, the working-day peak moves to 17:00-22:00 in winter time and 19:30-22:30 in summer time. The full table is in [the new hours](/tarifas-de-eletricidade/#ciclo-semanal).

**It changes the battery's size.** Peak becomes one block of 3 to 5 hours at the end of the day, when solar panels are producing little. The energy management system has to be reprogrammed for that date.

### Which cycle to choose {#ciclo}

On MT, AT and MAT, if the business says nothing by the deadline its supplier gives, it goes onto the weekly cycle by default. It can switch in the following 60 days, without the 12-month minimum stay (art. 8.º, n.os 4 a 6).

There's also a weekly cycle **by season**, which is a different one, only for those on these levels who chose it. The peak hour changes with the season and the grid area:

| Grid area | High season | Mid season | Low season |
|---|---|---|---|
| A and B | 17:00-22:00 | 17:30-22:30 | 19:00-22:00 |
| C | 18:30-23:30 | 17:00-22:00 | 18:00-21:00 |

## Trimming peaks: three mechanisms {#cortar-picos}

The industry calls it peak shaving, but it's three different things:

| What's trimmed | What falls | How |
|---|---|---|
| Average power at peak | The peak-hours part | The battery discharges in those hours and you buy less |
| The 15-minute peak | The power drawn, which feeds into contracted power | The battery covers the quarter-hours above a limit |
| The time of use | Active energy | It charges off-peak and discharges at peak or mid-peak |

### How to size it {#dimensionar}

1. **Gather the data:** 12 months of the 15-minute curve and energy per period.
2. **Find the peak that keeps coming back**, in kW and in duration, and the energy used at peak.
3. **Set the goal:** cut the peak average by X kW, cap the maximum at Y kW, or both.
4. **Work out the energy:** X kW times the peak hours, or times the length of the spike. Add margin and reserve, and divide by the efficiency.
5. **Check the converter's power.** If the load is concentrated in one hour, a converter of the average size won't do.
6. **Check the charging.** The battery consumes too, and mustn't create a new peak.
7. **Allow for wear.** At the end of its life there's less capacity. You may need to buy extra or add modules later.
8. **Validate it with the 12 months of data.**

Size it on one day's discharge, or the interval between charges. If the battery recharges every night, you don't add up the days of the month.

**An example.** A business uses up to 140 kW, but reaches 180 kW for 45 minutes. To stay within 140 kW, the battery supplies 40 kW for 45 min: about 30 usable kWh, plus the margin.

### What trimming peaks doesn't do {#limites}

- It doesn't reduce the fixed charge or energy outside peak.
- It doesn't guarantee lower contracted power. Unless you physically limit the chargers, for example, the peak comes back.
- It doesn't fix a short spike if the battery lacks power or energy.
- It doesn't work with the battery at its limit: it needs a reserve for the next peak.
- It isn't back-up. Energy held for that no longer trims peaks.

## Buy cheap, use dear {#arbitragem}

**The gain per cycle**, in words: from the discharge price, take the charging price divided by the efficiency. Multiply by the energy discharged and take off the wear.

- **Most of the gap is in your supplier's energy price**, fixed or indexed to OMIE, the Iberian market. The access tariff explains little of it.
- **The gap varies a lot** from year to year and hour to hour. Test the plan on a weak year, not just the best one.
- **Losses cost money.** At 85% efficiency for the round trip, the gap has to cover the 15% lost.
- **So does wear.** Cycling every day for a small gap can destroy value.
- **A 2 h or 4 h battery?** It depends on your profile, the markets and the space. One market study says more hours capture extreme days and serve better as a reserve, and fewer hours make better use of the end of the day.

## Reactive energy {#reativa}

You pay for it on BTE, MT, AT and MAT. On BTN, up to 41.4 kVA, you don't.

- **Inductive, outside off-peak:** you pay for whatever goes over 30% of the active energy, in three bands, with surcharges (ERSE's annual tariff directive, art. 24.º; for 2027, n.º 7/2026). The bands measure the tangent of phi, not the cosine.
- **Capacitive, off-peak:** you pay for what you feed into the grid, as a rule from capacitors left connected with no load.

**Does the battery help?** Only if the converter and the management system allow it (a four-quadrant converter). It doesn't automatically replace the capacitors: measure the site's reactive energy first.

## What you're actually buying {#o-que-compras}

A storage system, the BESS in the proposals, is more than the battery:

- **Battery:** cells, modules and racks, where the energy sits.
- **BMS:** watches voltage, current and temperature, and imposes limits.
- **PCS:** the converter between direct and alternating current.
- **EMS:** decides when to charge and discharge.
- **Transformer**, if there is one: steps up to medium voltage and defines where metering happens.
- **PPC**, when there is one: controls limits and ramps at the connection point.
- **Supervision and auxiliaries:** climate control, smoke and gas detection, ventilation, pressure relief, protections and metering.

The EMS decides, the BMS protects, the PCS carries out. If the EMS asks for more than the other two allow at that moment, the request isn't met.

## With solar panels and with neighbours {#paineis-e-vizinhos}

- **Self-consumption in a business:** the bands and the council are in [licensing solar panels](/licenciamento-de-paineis/), and [what the battery adds](/licenciamento-de-baterias/#com-paineis) is on another page.
- **Collective self-consumption and energy communities:** a battery [can join the sharing](/autoconsumo-coletivo/). It follows the generation rules when it discharges and the consumption rules when it charges (Regulamento n.º 815/2023).
- **Adding a battery to a system with a permit:** if it doesn't raise the export capacity, it needs no new capacity reserve title (DL 15/2022, art. 18.º, n.º 3, al. b)). Anything beyond that needs capacity to be allocated.

## Permits: there are several, and none covers the others {#licencas}

- **The activity**, at DGEG, the energy authority: up to 1 MW, prior registration and an operating certificate. Above that, or if there's an environmental impact assessment, a licence. Next to solar panels, it follows the [generation procedure](/licenciamento-de-baterias/#quem-precisa-de-que).
- **The electrical installation** (DL 96/2017): on MT it's Type B, with a mandatory design and a DGEG inspection. An inspection by an accredited body can replace it (art. 12.º). On low voltage it's Type C.
- **The grid connection:** a request for conditions and a connection request to E-REDES, the grid operator. The power requested can't be less than 75% of the transformers' power, not counting reserves. Contracted power can't exceed the power requested.
- **The council:** up to 1 MW there's no prior planning control, but you must notify it before registering with DGEG. Above that, prior notice, except in an [acceleration zone](/licenciamento-de-renovaveis/) (DL 15/2022, art. 48.º, n.os 1, 3 e 6).
- **The environment:** a business's standalone battery is, as a rule, far below the thresholds of 50 MW/200 MWh, or 20 MW/80 MWh in sensitive areas. That's our deduction. With generation that needs an assessment, the whole is assessed.

:::aviso
**The right to export isn't a right to charge from the grid.** The grid operator and the system manager set the charging power (DL 15/2022, art. 79.º, n.os 3 e 4). Ask for it before you sign.
:::

Once connected, there's [mandatory insurance, inspections and accident reporting](/licenciamento-de-baterias/#obrigacoes).

## How it gets paid for {#modelos-e-apoios}

You can buy, lease, pay for energy as a service, share revenue with an aggregator or put the battery into an energy community. **Be wary of anyone who promises a payback period without showing the assumptions:** losses, wear, cycles and price.

Public grants are competitive, and they open and close. This one is for farming:

{{factos kind=apoio series=ifap-eficiencia-energetica}}

## Myths and mistakes {#mitos-e-enganos}

- **"The battery lowers contracted power, and that's enough."** On BTE and MT, the peak-hours part weighs far more.
- **"Power in peak hours is the spike at peak."** It's the peak energy divided by the number of peak hours.
- **"With a battery I can drop the grid."** You may get by with a smaller connection. You still need a meter, a contract and a licensed installation.
- **"A battery like this is a UPS."** Not by default. Running cut off from the grid has to be in the equipment and the design. For loads that can't stand an interruption, the UPS is the first line.
- **"The battery takes care of reactive energy."** Only with the right converter and management, and it doesn't replace the capacitors.
- **"It pays for itself just by buying cheap and using dear."** That depends on the price gap, cycles, losses and wear. Often it's combined with trimming peaks and a reserve.
- **"The DGEG licence covers the electrical installation."** They're separate processes.
- **"Everything behind the meter is standalone storage."** It may be part of the site's own installation or of self-consumption. Check the case with DGEG.
- **"The PRR recovery plan is an open grant."** Its calls open and close. Check the date.
