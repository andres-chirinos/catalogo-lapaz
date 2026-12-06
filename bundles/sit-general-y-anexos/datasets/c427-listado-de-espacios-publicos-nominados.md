---
type: Dataset
title: LISTADO DE ESPACIOS PÚBLICOS NOMINADOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE ESPACIOS PÚBLICOS NOMINADOS, 2013 - 2020
  ((Espacios públicos nominados)). Fuente: Secretaría Municipal de Culturas - Dirección de Promoción de
  la Diversidad Cultural y Patrimonio Inmaterial.'
resource: /nodes/c427-listado-de-espacios-publicos-nominados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c427-listado-de-espacios-publicos-nominados/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE ESPACIOS PÚBLICOS NOMINADOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=427&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=427
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c427-listado-de-espacios-publicos-nominados/datapackage.yaml
    sha256: 4582637f8a5c890b5341a7f387db6bffbca98b2f2ae22693100238237f2214ca
  distributions:
  - path: /nodes/c427-listado-de-espacios-publicos-nominados/data.csv
    sha256: bc1c5abc44e5e55b3c915fcc9aa2bae93e48563107b7939c7f2ba6f13259f7fa
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2013-01-01'
      end: '2020-12-31'
---

# LISTADO DE ESPACIOS PÚBLICOS NOMINADOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE ESPACIOS PÚBLICOS NOMINADOS, 2013 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `427` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (Espacios públicos nominados)
- **Última actualización SIT:** `2026-10-06T19:21:56.730Z`
- **Registros extraídos:** 454 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c427-listado-de-espacios-publicos-nominados/datapackage.yaml) y [`data.csv`](../nodes/c427-listado-de-espacios-publicos-nominados/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: No se han registrado Espacios Públicos Nominados en la gestión 2023

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c427-listado-de-espacios-publicos-nominados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=427&o=c`, API `GET cuadro/427`).
