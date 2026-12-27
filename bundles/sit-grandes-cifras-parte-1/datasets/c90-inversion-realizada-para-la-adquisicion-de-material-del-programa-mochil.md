---
type: Dataset
title: INVERSIÓN REALIZADA PARA LA ADQUISICIÓN DE MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR"
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN REALIZADA PARA LA ADQUISICIÓN DE MATERIAL
  DEL PROGRAMA "MOCHILA ESCOLAR", 2015 - 2021 (p) ((En número y bolivianos)). Fuente: Secretaría Municipal
  de Desarrollo Humano - Dirección de Educación.'
resource: /nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN REALIZADA PARA LA ADQUISICIÓN DE MATERIAL DEL
    PROGRAMA "MOCHILA ESCOLAR"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=90&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=90
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/datapackage.yaml
    sha256: 1dbab5b74c3e69341c67b3e7396fa83949ebd9817ae82e8ef9ad5fd73d7d4645
  distributions:
  - path: /nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/data.csv
    sha256: d44f0525fceef1fa33ff4d52c6339b5b89c286b22e1d991ff9eb07fa187e74a6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2021-12-31'
---

# INVERSIÓN REALIZADA PARA LA ADQUISICIÓN DE MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR"

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN REALIZADA PARA LA ADQUISICIÓN DE MATERIAL DEL PROGRAMA "MOCHILA ESCOLAR", 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `90` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En número y bolivianos)
- **Última actualización SIT:** `2026-10-28T18:50:24.963Z`
- **Registros extraídos:** 121 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/datapackage.yaml) y [`data.csv`](../nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para la gestiones 2021 y 2022 debido al recorte presupuestario, no se conto con la adquisición de ningún material

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c90-inversion-realizada-para-la-adquisicion-de-material-del-programa-mochil/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=90&o=c`, API `GET cuadro/90`).
