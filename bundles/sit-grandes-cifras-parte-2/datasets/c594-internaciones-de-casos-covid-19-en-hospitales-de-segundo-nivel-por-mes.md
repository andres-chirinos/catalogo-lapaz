---
type: Dataset
title: INTERNACIONES DE CASOS COVID-19 EN HOSPITALES DE SEGUNDO NIVEL POR MES
description: 'MUNICIPIO DE LA PAZ: INTERNACIONES DE CASOS COVID-19 EN HOSPITALES DE SEGUNDO NIVEL POR
  MES, 2020 y 2022 (p) ((En número, promedio por día)). Fuente: Hospitales de segundo nivel La Portada,Cotahuma,
  La Merced y Los Pinos.'
resource: /nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de INTERNACIONES DE CASOS COVID-19 EN HOSPITALES DE SEGUNDO
    NIVEL POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=594&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=594
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/datapackage.yaml
    sha256: d08214a9cba8ae2e238a8bc17536537dbd70f3062199f21df6cb3267579764dc
  distributions:
  - path: /nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/data.csv
    sha256: 25a492ece45299e65adb3eb9009864fb6ae19762e64a489230a0224c75e85141
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2022-12-31'
---

# INTERNACIONES DE CASOS COVID-19 EN HOSPITALES DE SEGUNDO NIVEL POR MES

MUNICIPIO DE LA PAZ: INTERNACIONES DE CASOS COVID-19 EN HOSPITALES DE SEGUNDO NIVEL POR MES, 2020 y 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `594` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Hospitales de segundo nivel La Portada,Cotahuma, La Merced y Los Pinos
- **Unidad de medida:** (En número, promedio por día)
- **Última actualización SIT:** `2025-02-26T20:17:00.372Z`
- **Registros extraídos:** 31 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para los años 2020 y 2021, se considera hospitales exclusivos para pacientes COVID-19 a los hospitales municipales de la Portada y Cotahuma
- Nota 2: Para el promedio de internados, se considera los días cama
- Nota 3: A partir del año 2022, se considera hospitales exclusivos para pacientes COVID-19 a los hospitales municipales La Portada, Cotahuma, La Merced y Los Pinos
- Nota 4: La información presentada en este cuadro dejó de actualizarse tras la declaración del fin de la emergencia sanitaria y el descenso de los casos de COVID-19 en el municipio de La Paz.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c594-internaciones-de-casos-covid-19-en-hospitales-de-segundo-nivel-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=594&o=c`, API `GET cuadro/594`).
