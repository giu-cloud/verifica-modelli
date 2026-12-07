# Novità di uno: arch/impara, aree CSA, ION, LEO, LIG, SAR, SIC, TC, TN, TS, anni 2023,2025, novità di ifs

Modelli: ifs (1646 corse), aifs (1646 corse), gfs (1646 corse), gefs (1646 corse). Finestre ASCAT con almeno 8 celle nelle aree: 99861.

| analisi | modello | novità di una famiglia / di uno | di famiglia | condivise | casi di controllo |
|---|---|---|---|---|---|
| per famiglie | ifs | 60874 | — | 65086 | 48664 |
| per famiglie | gfs | 0 | — | 0 | 0 |
| a quattro modelli | ifs | 51882 | 14475 | 69354 | 48664 |
| a quattro modelli | aifs | 0 | 0 | 0 | 0 |
| a quattro modelli | gfs | 0 | 0 | 0 | 0 |
| a quattro modelli | gefs | 0 | 0 | 0 | 0 |

## Vero: ASCAT

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | di una famiglia | 8159 | 103 | 53 % [51; 54] | 58 % | -5 [-7; -4] | 0.47 |
| ifs | condivisa | 9384 | 103 | 56 % [55; 57] | 58 % | -2 [-3; -1] | 0.84 |

F3;ascat;ifs;solo-controllo;blocco1;-5.47;-6.91;-4.08;p=52.80 [51.27;54.33];pc=58.27;n=8159;sett=103
F3;ascat;ifs;condivisa-controllo;blocco1;-2.32;-3.50;-1.21;p=55.95 [54.88;57.01];pc=58.27;n=9384;sett=103
F3;ascat;ifs;solo-condivisa;blocco1;-3.14;-4.65;-1.58
F3;ascat;ifs;solo-controllo;blocco4;-5.47;-6.81;-4.02;p=52.80 [51.50;54.16];pc=58.27;n=8159;sett=28
F3;ascat;ifs;condivisa-controllo;blocco4;-2.32;-3.54;-1.12;p=55.95 [55.11;56.68];pc=58.27;n=9384;sett=28
F3;ascat;ifs;solo-condivisa;blocco4;-3.14;-4.57;-1.68

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | uno | 6458 | 102 | 52 % [51; 54] | 58 % | -5 [-7; -4] | 0.43 |
| ifs | famiglia | 230 | 49 | 44 % [38; 49] | 58 % | -14 [-20; -8] | 0.67 |
| ifs | condivisa | 10703 | 103 | 55 % [54; 56] | 58 % | -3 [-4; -2] | 0.80 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| ifs | cala | 615 | 38 % | — |
| ifs | entra | 753 | 65 % | — |


## Vero: ERA5 (tetto per ECMWF; per AIFS solo da mostrare)

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | di una famiglia | 25313 | 103 | 54 % [53; 55] | 62 % | -8 [-8; -7] | 0.48 |
| ifs | condivisa | 27225 | 103 | 59 % [58; 60] | 62 % | -3 [-4; -2] | 0.81 |

F3;era5;ifs;solo-controllo;blocco1;-7.66;-8.45;-6.92;p=54.26 [53.43;55.09];pc=61.92;n=25313;sett=103
F3;era5;ifs;condivisa-controllo;blocco1;-2.99;-3.74;-2.19;p=58.93 [58.16;59.75];pc=61.92;n=27225;sett=103
F3;era5;ifs;solo-condivisa;blocco1;-4.67;-5.39;-3.94
F3;era5;ifs;solo-controllo;blocco4;-7.66;-8.58;-6.79;p=54.26 [53.28;55.23];pc=61.92;n=25313;sett=28
F3;era5;ifs;condivisa-controllo;blocco4;-2.99;-3.96;-2.05;p=58.93 [58.10;59.86];pc=61.92;n=27225;sett=28
F3;era5;ifs;solo-condivisa;blocco4;-4.67;-5.34;-3.96

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| ifs | uno | 20823 | 103 | 52 % [50; 53] | 57 % | -6 [-7; -5] | 0.41 |
| ifs | famiglia | 5003 | 53 | 50 % [49; 52] | 57 % | -7 [-9; -6] | 0.72 |
| ifs | condivisa | 29504 | 103 | 53 % [52; 54] | 57 % | -5 [-5; -4] | 0.77 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| ifs | cala | 2499 | 47 % | 2.5 |
| ifs | entra | 3052 | 56 % | — |

