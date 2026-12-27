---
type: Dataset
title: DECLARATORIAS DE PATRIMONIO INMATERIAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECLARATORIAS DE PATRIMONIO INMATERIAL, 2010 - 2022
  (p) ((En número)). Fuente: Secretaría Municipal de Culturas y Turismo - Dirección de Fomento y Promoción
  de la Diversidad Cultural y Patrimonio.'
resource: /nodes/c432-declaratorias-de-patrimonio-inmaterial/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c432-declaratorias-de-patrimonio-inmaterial/datapackage.yaml
  title: Contrato Frictionless Data Package de DECLARATORIAS DE PATRIMONIO INMATERIAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=432&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=432
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c432-declaratorias-de-patrimonio-inmaterial/datapackage.yaml
    sha256: 7010dad315dc59b2dcdc9dea6c0234e9b797c9c1b7015d7158a0bedd1ccfc02e
  distributions:
  - path: /nodes/c432-declaratorias-de-patrimonio-inmaterial/data.csv
    sha256: 3e38d6187fd17df882abcee9f5178c009b4ca6493cc2cbe0a45640d57ff272c5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2022-12-31'
---

# DECLARATORIAS DE PATRIMONIO INMATERIAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECLARATORIAS DE PATRIMONIO INMATERIAL, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `432` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas y Turismo - Dirección de Fomento y Promoción de la Diversidad Cultural y Patrimonio
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T19:33:46.057Z`
- **Registros extraídos:** 40 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c432-declaratorias-de-patrimonio-inmaterial/datapackage.yaml) y [`data.csv`](../nodes/c432-declaratorias-de-patrimonio-inmaterial/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2020 no se realizó ninguna declaratoria debido a las limitaciones de trabajo y coordinación por las restricciones de la pandemia de COVID-19
- (2) Existen expedientes técnico en Concejo Municipal para aprobación
- (3) En la gestión 2023, no se han registrado Declaratorias de Patrimonio Inmaterial.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c432-declaratorias-de-patrimonio-inmaterial/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=432&o=c`, API `GET cuadro/432`).
