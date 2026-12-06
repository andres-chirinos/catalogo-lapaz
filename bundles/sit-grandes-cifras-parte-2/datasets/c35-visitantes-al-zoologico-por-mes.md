---
type: Dataset
title: VISITANTES AL ZOOLÓGICO POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VISITANTES AL ZOOLÓGICO POR MES, 2010 - 2021 (p)
  ((En número de visitas)). Fuente: Bioparque Municipal Vesty Pakos.'
resource: /nodes/c35-visitantes-al-zoologico-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c35-visitantes-al-zoologico-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de VISITANTES AL ZOOLÓGICO POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=35&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=35
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c35-visitantes-al-zoologico-por-mes/datapackage.yaml
    sha256: 351ecfa988f68b13d9f4d209cc89e3f644951c96f6d09a4806392e836437edbe
  distributions:
  - path: /nodes/c35-visitantes-al-zoologico-por-mes/data.csv
    sha256: cdfb22f7869dfa8d91a9cc0eced98265f0baf0fc9073fad4765c2eba60894a7f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VISITANTES AL ZOOLÓGICO POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VISITANTES AL ZOOLÓGICO POR MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `35` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Bioparque Municipal Vesty Pakos
- **Unidad de medida:** (En número de visitas)
- **Última actualización SIT:** `2026-09-03T20:32:02.026Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c35-visitantes-al-zoologico-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c35-visitantes-al-zoologico-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio de 2015, el Zoológico Municipal Vesty Pakos, pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: En el mes de marzo de 2020 el Ministerio de Medio Ambiente y Aguas otorga la Licencia de Funcionamiento como "Bioparque Municipal Vesty Pakos"
- Nota 3: Del 18 de marzo al 25 de septiembre de 2020 el Bioparque Municipal Vesty Pakos no atendió a visitantes por la emergencia sanitaria COVID-19
- Nota 4: En la gestión 2021, de acuerdo a datos oficiales y documentación física del BioParque Municipal de La Paz, se procedió al ajuste de los datos de la respectiva gestión
- Nota 5: En el mes de junio de 2022 el Bioparque Municipal Vesty Pakos no atendió a visitantes por el cambio de administración
- Nota 6: El Bioparque Municipal Vesty Pakos atiende a los visitantes y público en general de martes a domingo y feriados ininterrumpidamente durante todo el año

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c35-visitantes-al-zoologico-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=35&o=c`, API `GET cuadro/35`).
