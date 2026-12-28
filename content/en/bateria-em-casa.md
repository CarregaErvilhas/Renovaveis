---
title: "A home battery: how many kWh, and what for"
description: "How to size a home battery in Portugal by night-time use, what it takes to have power in a blackout, guarantees, registration, VAT and grants."
ask: "I have solar panels in Portugal and want power when the grid fails. What battery and inverter do I need for the fridge, router and lights?"
source: "bateria-em-casa"
sourceCommit: "aa1080cdc22ca2846b533a04831b4f816621cdce"
sourceSha: "76141bca928592dd7de1b06b09c2106bdbb53f3124af6de06a4fdd8d1f3a3d15"
updated: "2026-12-27"
---

A battery does one of two jobs: it saves the day's sun for the night, or it holds up the house when the grid fails. It can do both, but the sums and the equipment differ. Decide first which one you want, because neither comes free with the other.

:::essencial
- **Usable capacity isn't what's on the box.** A 10 kWh battery may give you 6.48 kWh in a night, after losses and the reserve.
- **Panels plus a battery isn't enough for power in a blackout.** You need a backup output, with the right circuits wired to it.
- **Storing saves you from buying dear, but wears the battery.** Selling doesn't wear it, only the surplus is worth far less than the kWh you buy.
:::

## Before you buy, know this {#antes-de-comprar}

1. **Do you already have panels?** It changes the type of battery, the registration and what can charge it.
2. **How much do you use at night?** The ideal is 12 months of 15-minute data from E-REDES, the grid operator.
3. **Which circuits do you want alive in a blackout**, and how much do they draw at once?
4. **What tariff are you on:** flat, two-period or three-period? And what contracted power?
5. **Where will it go?** Temperature, humidity, ventilation and access all count.

## How many kWh {#dimensionamento}

The battery can only shift what you use at night, and it only fills with what's left over by day. In winter little is left over; in summer, a lot.

1. Separate out your night-time consumption.
2. Work out the panels' surplus on a winter day and on a summer day.
3. Take off the depth of discharge, the losses and the blackout reserve.
4. Look at the peak of the loads you want to back up, motors starting included.
5. Add the car, if you charge at home: it can dominate the whole night.

A worked example, just the arithmetic: 10 kWh on the datasheet, 90% depth of discharge, 90% efficiency and a 20% reserve give 6.48 kWh in a night.

**Store off-peak to use at peak?** It only pays if the final peak price, after losses, is higher than the final off-peak price plus the wear on the battery. Compare the final prices on your bill, not just the grid access tariffs. And you can only charge from the grid if the inverter allows it and it fits the authorised capacity (DL 15/2022, art. 79.º, n.os 3 e 4).

**[The hours change in 2027](/tarifas-de-eletricidade/#horas-de-2027).** On the mainland, each two-period or three-period meter switches on its own date, between 1 July and 31 December 2027, with 30 days' notice from the supplier (Diretiva ERSE n.º 3/2026). You'll have to reprogram the charging hours.

## Power in a blackout {#apagao}

When the grid fails, an inverter connected to it has to shut down. It's what protects the people repairing the line. So with panels alone, the house goes dark, even in full sun.

To have power you need three things:

- **An inverter that can run on its own**, with a backup output (many datasheets call it EPS).
- **A critical loads panel**, with the circuits you chose. The backup output isn't meant to feed the whole house.
- **Enough power, not just energy.** Starting a fridge, a pump or an air conditioner takes several times the normal power. A big battery with a small inverter can't start the pump.

By day, the panels only recharge the battery during a blackout if the system is built for it. A panel inverter connected on the grid side shuts down along with the grid.

Switching over takes anything from milliseconds to seconds, depending on the equipment. A router may not notice 10 to 20 ms. For some medical equipment that isn't good enough: talk to the supplier. If your home is three-phase, check the backup power per phase: the output may serve only one.

## Reading the datasheet {#ler-a-ficha}

- **Chemistry.** LFP is today's reference for homes: steadier in the heat and with more typical cycles. NMC is more compact but less tolerant. Sodium exists, but in 2026 there's little on offer for homes.
- **Rated and usable capacity.** Many manufacturers advertise only one. Ask for the other.
- **Continuous and peak power.** Peak lasts seconds.
- **Efficiency.** Measured in use, it's lower than the catalogue's, above all at low load.
- **Guarantee.** Read the years, the cycles or MWh, the minimum capacity at the end and the "whichever comes first" rule. A 15-year guarantee can run out of energy allowance sooner.
- **Heat.** It ages the battery even when idle, and the temperature of the location is a condition of the guarantee.

Catalogue figures come from the manufacturer. What counts is the written guarantee for that model.

## Adding a battery to panels you already have {#juntar-a-paineis}

- **Is the inverter already hybrid?** You add a compatible battery from the manufacturer's list.
- **Grid-only?** You swap it for a hybrid, or add a battery with its own inverter (AC coupling). The second loses more, but can be simpler and cheaper.
- **Microinverters?** The natural route is a battery with its own inverter.

Before you sign, get the compatibility in writing, along with the backup output, the state of the consumer unit, the earthing and the residual current devices, and whether the panels are registered.

## Registration: a battery changes the procedure {#registo}

- **What counts is the inverters' kW, not the kWh.** And the battery's power can push you up a band.
- **The battery follows the panels' procedure** (DL 15/2022, art. 79.º, n.º 1), with one difference: Despacho n.º 12991-A/2026 asks for prior registration up to 1 MW when there's storage alongside. The panels' [prior notice](/licenciamento-de-paineis/) may not be enough. Ask DGEG, the energy authority, before you buy.
- **A battery without panels, behind the meter:** the law doesn't expressly settle it. Check with DGEG. See [the cases the law leaves open](/licenciamento-de-baterias/#casos-por-resolver).
- **Who installs it:** above 800 W, a licensed company or a responsible technician (art. 84.º, n.º 1). The exception is certified equipment that needs no installation, below 1.5 kW.
- **Liability insurance:** mandatory for anything that isn't exempt (art. 98.º, n.º 1).

## Where to put it {#onde-a-por}

The usual place is a garage or a utility room, away from water, heat and knocks. A hot attic or a small cupboard tends to be a bad idea. The manufacturer's manual rules on temperature, clearances and ventilation. A British guide, which isn't law here, advises against bedrooms, escape routes, attics and basements with no way out.

:::aviso
**Above 1,000 VAh, about 1 kWh, there's a fire rule** for batteries that, read literally, applies inside homes too. That's our reading, and there's no official position. Check with the fire safety authority before you install. See [what the rule asks for](/seguranca-de-baterias/#onde-a-por).
:::

## VAT, income tax and grants {#iva-irs-e-apoios}

There's no longer a reduced VAT rate for batteries or panels, and we found no income tax deduction for buying them. Don't accept a quote at 6% without a written justification.

{{factos id=iva-equipamentos-renovaveis}}

As for grants, on 24 December 2026 we found no national one open to new applicants for a home battery. What exists is this:

{{factos id=fa-vale-eficiencia-2023-simplificado}}

{{factos id=emprestimo-eficiencia-residencial}}

Of a "photovoltaic E-Lar" we only know statements by the Government in the press. Don't count on it.

## Myths and mistakes {#mitos-e-enganos}

- **"I have panels and a battery, so I have power in a blackout."** Only with a backup output and the right circuits wired to it.
- **"A 10 kWh battery is 10 kWh I can use."** That's the rated figure. You get less, and the reserve takes more.
- **"The more kWh, the better the backup."** Power counts too, continuous and peak.
- **"Up to 30 kW I don't need to do anything."** Only up to 800 W with no export do panels need no procedure. With a battery, even that isn't clear.
- **"The battery pays for itself on the gap between off-peak and peak."** Often the sum only works if you put a value on the backup. Sometimes it doesn't work at all.
- **"A hybrid inverter is always the best choice."** With panels already up, a battery with its own inverter can be simpler and cheaper.
- **"A 10-year guarantee covers everything."** It covers what the document says.
