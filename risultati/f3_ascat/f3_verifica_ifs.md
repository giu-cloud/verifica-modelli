# Novità di uno: arch/verifica, aree CSA, ION, LEO, LIG, SAR, SIC, TC, TN, TS, anni 2024,2026, novità di ifs

Modelli: ifs (1586 corse), aifs (1586 corse), gfs (1586 corse), gefs (1586 corse). Finestre ASCAT con almeno 8 celle nelle aree: 81954.

| analisi | modello | novità di una famiglia / di uno | di famiglia | condivise | casi di controllo |
|---|---|---|---|---|---|
| per famiglie | ifs | 64391 | — | 67844 | 45125 |
| per famiglie | gfs | 0 | — | 0 | 0 |
| a quattro modelli | ifs | 53286 | 25705 | 72275 | 45125 |
| a quattro modelli | aifs | 0 | 0 | 0 | 0 |
| a quattro modelli | gfs | 0 | 0 | 0 | 0 |
| a quattro modelli | gefs | 0 | 0 | 0 | 0 |

## Vero: ASCAT

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | di una famiglia | 7306 | 92 | 53 % [52; 55] | 59 % | -6 [-7; -4] | 0.45 |
| ifs | condivisa | 8225 | 92 | 57 % [56; 58] | 59 % | -2 [-3; -1] | 0.84 |

F3;ascat;ifs;solo-controllo;blocco1;-5.65;-6.91;-4.33;p=53.17 [51.58;54.84];pc=58.82;n=7306;sett=92
F3;ascat;ifs;condivisa-controllo;blocco1;-2.05;-3.15;-0.88;p=56.76 [55.62;58.00];pc=58.82;n=8225;sett=92
F3;ascat;ifs;solo-condivisa;blocco1;-3.60;-5.08;-2.23
F3;ascat;ifs;solo-controllo;blocco4;-5.65;-7.16;-4.01;p=53.17 [51.13;55.35];pc=58.82;n=7306;sett=24
F3;ascat;ifs;condivisa-controllo;blocco4;-2.05;-3.24;-0.79;p=56.76 [55.45;58.18];pc=58.82;n=8225;sett=24
F3;ascat;ifs;solo-condivisa;blocco4;-3.60;-5.15;-1.78

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | uno | 5673 | 92 | 53 % [51; 55] | 58 % | -5 [-6; -4] | 0.39 |
| ifs | famiglia | 315 | 71 | 49 % [43; 57] | 58 % | -8 [-15; -1] | 0.73 |
| ifs | condivisa | 9462 | 92 | 55 % [54; 56] | 58 % | -3 [-4; -2] | 0.80 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| ifs | cala | 501 | 40 % | — |
| ifs | entra | 694 | 58 % | — |


## Vero: ERA5 (tetto per ECMWF; per AIFS solo da mostrare)

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | di una famiglia | 24397 | 93 | 53 % [52; 54] | 61 % | -8 [-9; -7] | 0.46 |
| ifs | condivisa | 25927 | 93 | 59 % [58; 60] | 61 % | -2 [-3; -2] | 0.81 |

F3;era5;ifs;solo-controllo;blocco1;-8.09;-8.87;-7.32;p=53.19 [52.28;54.17];pc=61.28;n=24397;sett=93
F3;era5;ifs;condivisa-controllo;blocco1;-2.29;-2.96;-1.65;p=58.99 [58.13;59.79];pc=61.28;n=25927;sett=93
F3;era5;ifs;solo-condivisa;blocco1;-5.79;-6.55;-5.07
F3;era5;ifs;solo-controllo;blocco4;-8.09;-8.88;-7.34;p=53.19 [52.06;54.43];pc=61.28;n=24397;sett=25
F3;era5;ifs;condivisa-controllo;blocco4;-2.29;-3.05;-1.46;p=58.99 [58.03;60.02];pc=61.28;n=25927;sett=25
F3;era5;ifs;solo-condivisa;blocco4;-5.79;-6.54;-5.10

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | uno | 19503 | 93 | 48 % [46; 49] | 53 % | -6 [-7; -5] | 0.36 |
| ifs | famiglia | 7779 | 81 | 48 % [46; 49] | 53 % | -6 [-8; -4] | 0.69 |
| ifs | condivisa | 28069 | 93 | 50 % [49; 51] | 53 % | -4 [-4; -3] | 0.77 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| ifs | cala | 2345 | 49 % | 2.5 |
| ifs | entra | 3026 | 53 % | — |

