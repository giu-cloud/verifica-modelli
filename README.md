# verifica-modelli

Verifica dei modelli meteo globali su nove aree fisse al largo del Mediterraneo centrale e occidentale, tutti i giorni: la "novità di uno" del banco di prova di Shift. Quando un modello porta una novità (una rotazione, un salto di forza, un buco di vento) e gli altri no, chi ha ragione?

Qui ci sono **solo dati aperti** e i programmi per scaricarli e analizzarli. Niente codice di Shift, niente dati privati.

## Che cosa c'è
- `novita/aree.json`: le nove aree, le 98 scatole di 0,75° e i 771 punti al largo (oltre 15 miglia dalle terre grandi, 5 dalle isole piccole). Carta: `novita/aree_novita_di_uno.png`.
- `novita/scarica.py`: scarica e riduce ai 771 punti:
  - le corse dei modelli;
  - ERA5;
  - le passate di ASCAT.
- `novita/analisi_novita.py`: novità, casi, controllo e misure.
- `novita/inventario.py`: che cosa c'è negli archivi aperti, mese per mese.
- `richieste/scarica.txt`: la coda dei lavori di scarico (una riga per lavoro).
- **Release `dati-AAAA-MM`:** i dati ridotti di ogni mese:
  - `mod_<modello>_<mese>.npz`;
  - `era5_<mese>.npz`;
  - `ascat_<mese>.npz`.

## Fonti e licenze
| fonte | che cosa | licenza |
|---|---|---|
| ECMWF open data (IFS, AIFS), copie su Google Cloud e Amazon | vento a 10 m, corse 00, 06, 12, 18 | CC BY 4.0, © ECMWF |
| NOAA GFS e GEFS (Amazon, NOAA Open Data Dissemination) | vento a 10 m | dati pubblici NOAA |
| ERA5 (ECMWF / Copernicus Climate Change Service), archivio NSF NCAR d633000 | vento a 10 m orario | licenza Copernicus; contiene dati modificati del Copernicus Climate Change Service |
| ASCAT costiero, Metop-B e Metop-C (EUMETSAT OSI SAF, prodotto KNMI), da NASA PO.DAAC o KNMI Data Platform | vento misurato dal satellite | CC BY 4.0, © EUMETSAT |

## Segreti
Nessuno è necessario. Facoltativi: `EARTHDATA_USER` e `EARTHDATA_PASS` (account NASA Earthdata gratuito). Rendono veloce lo scarico di ASCAT da PO.DAAC; senza, si usa la chiave anonima pubblica della KNMI Data Platform, più lenta.

## Costi
Deposito pubblico: i minuti di GitHub Actions sono gratuiti.
