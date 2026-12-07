# Novità di uno: arch/verifica, aree CSA, ION, LEO, LIG, SAR, SIC, TC, TN, TS, anni 2024,2026, novità di gfs

Modelli: ifs (1586 corse), aifs (1586 corse), gfs (1586 corse), gefs (1586 corse). Finestre ASCAT con almeno 8 celle nelle aree: 81954.

| analisi | modello | novità di una famiglia / di uno | di famiglia | condivise | casi di controllo |
|---|---|---|---|---|---|
| per famiglie | ifs | 0 | — | 0 | 0 |
| per famiglie | gfs | 71646 | — | 78991 | 45186 |
| a quattro modelli | ifs | 0 | 0 | 0 | 0 |
| a quattro modelli | aifs | 0 | 0 | 0 | 0 |
| a quattro modelli | gfs | 62009 | 35333 | 81626 | 45186 |
| a quattro modelli | gefs | 0 | 0 | 0 | 0 |

## Vero: ASCAT

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | di una famiglia | 9412 | 92 | 38 % [37; 39] | 42 % | -4 [-5; -3] | 0.35 |
| gfs | condivisa | 11223 | 93 | 43 % [42; 45] | 42 % | +1 [-0; +2] | 0.89 |

F3;ascat;gfs;solo-controllo;blocco1;-4.18;-5.32;-3.03;p=38.07 [36.79;39.33];pc=42.24;n=9412;sett=92
F3;ascat;gfs;condivisa-controllo;blocco1;+1.15;-0.01;+2.30;p=43.40 [42.18;44.60];pc=42.24;n=11223;sett=93
F3;ascat;gfs;solo-condivisa;blocco1;-5.33;-6.72;-3.94
F3;ascat;gfs;solo-controllo;blocco4;-4.18;-5.34;-3.14;p=38.07 [36.53;39.58];pc=42.24;n=9412;sett=24
F3;ascat;gfs;condivisa-controllo;blocco4;+1.15;-0.19;+2.38;p=43.40 [41.78;44.86];pc=42.24;n=11223;sett=25
F3;ascat;gfs;solo-condivisa;blocco4;-5.33;-6.73;-3.77

**a quattro modelli (contro il consenso, un voto per famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | uno | 7469 | 92 | 37 % [35; 38] | 40 % | -3 [-5; -2] | 0.33 |
| gfs | famiglia | 3025 | 92 | 32 % [31; 34] | 40 % | -8 [-9; -6] | 0.40 |
| gfs | condivisa | 11346 | 93 | 46 % [45; 47] | 40 % | +6 [+5; +7] | 0.89 |

**Buchi di vento, per famiglie, novità di una famiglia, anticipo 12-96 ore**

| modello | tipo | casi | il vero sta dalla parte della nuova | durata mediana del buco nel vero (ore, ERA5) |
|---|---|---|---|---|
| gfs | cala | 859 | 34 % | — |
| gfs | entra | 1047 | 54 % | — |


## Vero: ERA5 (tetto per ECMWF; per AIFS solo da mostrare)

**per famiglie (contro il voto dell'altra famiglia)**, anticipo 12-48 ore, tutti i tipi

| modello | categoria | casi | settimane | p con novità [95 %] | p di controllo | differenza [95 %] | a |
|---|---|---|---|---|---|---|---|
| gfs | di una famiglia | 28664 | 93 | 30 % [30; 31] | 34 % | -4 [-5; -3] | 0.30 |
| gfs | condivisa | 32004 | 93 | 38 % [38; 39] | 34 % | +4 [+3; +5] | 0.91 |

F3;era5;gfs;solo-controllo;blocco1;-4.07;-4.81;-3.37;p=30.40 [29.57;31.29];pc=34.47;n=28664;sett=93
F3;era5;gfs;condivisa-controllo;blocco1;+4.01;+3.45;+4.59;p=38.48 [37.67;39.29];pc=34.47;n=32004;sett=93
F3;era5;gfs;solo-condivisa;blocco1;-8.08;-8.80;-7.43
F3;era5;gfs;solo-controllo;blocco4;-4.07;-4.63;-3.48;p=30.40 [29.50;31.24];pc=34.47;n=28664;sett=25
F3;era5;gfs;condivisa-controllo;blocco4;+4.01;+3.46;+4.58;p=38.48 [37.65;39.25];pc=34.47;n=32004;sett=25
