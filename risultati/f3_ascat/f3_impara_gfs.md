# Novità di uno: arch/impara, aree CSA, ION, LEO, LIG, SAR, SIC, TC, TN, TS, anni 2023,2025, novità di gfs

Modelli: ifs (1646 corse), aifs (1646 corse), gfs (1646 corse), gefs (1646 corse). Finestre ASCAT con almeno 8 celle nelle aree: 99861.

| analisi | modello | novità di una famiglia / di uno | di famiglia | condivise | casi di controllo |
|---|---|---|---|---|---|
| per famiglie | ifs | 0 | — | 0 | 0 |
| per famiglie | gfs | 71419 | — | 77477 | 49409 |
| a quattro modelli | ifs | 0 | 0 | 0 | 0 |
| a quattro modelli | aifs | 0 | 0 | 0 | 0 |
| a quattro modelli | gfs | 62698 | 36236 | 79093 | 49409 |
| a quattro modelli | gefs | 0 | 0 | 0 | 0 |

## Vero: ASCAT

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | di una famiglia | 11338 | 103 | 38 % [37; 40] | 43 % | -5 [-6; -4] | 0.35 |
| gfs | condivisa | 13306 | 103 | 44 % [43; 45] | 43 % | +1 [-0; +2] | 0.90 |

F3;ascat;gfs;solo-controllo;blocco1;-4.66;-5.65;-3.68;p=38.41 [37.20;39.59];pc=43.07;n=11338;sett=103
F3;ascat;gfs;condivisa-controllo;blocco1;+0.77;-0.24;+1.78;p=43.84 [42.79;44.89];pc=43.07;n=13306;sett=103
F3;ascat;gfs;solo-condivisa;blocco1;-5.43;-6.66;-4.32
F3;ascat;gfs;solo-controllo;blocco4;-4.66;-5.43;-3.89;p=38.41 [37.16;39.60];pc=43.07;n=11338;sett=28
F3;ascat;gfs;condivisa-controllo;blocco4;+0.77;-0.20;+1.72;p=43.84 [42.70;45.00];pc=43.07;n=13306;sett=28
F3;ascat;gfs;solo-condivisa;blocco4;-5.43;-6.24;-4.54

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | uno | 9129 | 103 | 37 % [36; 39] | 41 % | -3 [-5; -2] | 0.33 |
| gfs | famiglia | 3602 | 103 | 33 % [32; 35] | 41 % | -7 [-9; -6] | 0.42 |
| gfs | condivisa | 13416 | 103 | 47 % [46; 48] | 41 % | +6 [+5; +7] | 0.89 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| gfs | cala | 1055 | 34 % | — |
| gfs | entra | 1249 | 57 % | — |


## Vero: ERA5 (tetto per ECMWF; per AIFS solo da mostrare)

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | di una famiglia | 31373 | 103 | 32 % [31; 33] | 36 % | -4 [-5; -3] | 0.32 |
| gfs | condivisa | 34413 | 103 | 40 % [39; 41] | 36 % | +4 [+3; +4] | 0.89 |

F3;era5;gfs;solo-controllo;blocco1;-4.04;-4.69;-3.33;p=32.38 [31.41;33.31];pc=36.42;n=31373;sett=103
F3;era5;gfs;condivisa-controllo;blocco1;+3.51;+2.90;+4.15;p=39.93 [39.12;40.68];pc=36.42;n=34413;sett=103
F3;era5;gfs;solo-condivisa;blocco1;-7.55;-8.11;-6.91
F3;era5;gfs;solo-controllo;blocco4;-4.04;-4.72;-3.36;p=32.38 [31.12;33.72];pc=36.42;n=31373;sett=28
F3;era5;gfs;condivisa-controllo;blocco4;+3.51;+2.97;+4.05;p=39.93 [38.91;40.94];pc=36.42;n=34413;sett=28
F3;era5;gfs;solo-condivisa;blocco4;-7.55;-8.10;-6.97

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | uno | 26983 | 103 | 31 % [30; 32] | 34 % | -3 [-4; -2] | 0.28 |
| gfs | famiglia | 13854 | 103 | 27 % [26; 28] | 34 % | -7 [-8; -6] | 0.37 |
| gfs | condivisa | 35215 | 103 | 44 % [43; 44] | 34 % | +9 [+9; +10] | 0.87 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| gfs | cala | 3926 | 38 % | 2.0 |
| gfs | entra | 4874 | 48 % | — |

