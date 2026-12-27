---
type: Dataset
title: MAQUINARIA UTILIZADA POR EMAVIAS SEGÚN TIPOLOGÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MAQUINARIA UTILIZADA POR EMAVIAS SEGÚN TIPOLOGÍA,
  2009 - 2021 (p) ((En número de maquinaria, equipo)). Fuente: Empresa Municipal de Asfaltos y Vías.'
resource: /nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/datapackage.yaml
  title: Contrato Frictionless Data Package de MAQUINARIA UTILIZADA POR EMAVIAS SEGÚN TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=567&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=567
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/datapackage.yaml
    sha256: 7fd656a7d34f0fb3c26b5df1e545e55b2ec5caf2ec7ab080aab516d27377f53e
  distributions:
  - path: /nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/data.csv
    sha256: a35cd7ce0722c397001b10b1756d178c65e0c3270c0c648ed022bca62be8bf84
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2009-01-01'
      end: '2025-12-31'
---

# MAQUINARIA UTILIZADA POR EMAVIAS SEGÚN TIPOLOGÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MAQUINARIA UTILIZADA POR EMAVIAS SEGÚN TIPOLOGÍA, 2009 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `567` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Asfaltos y Vías
- **Unidad de medida:** (En número de maquinaria, equipo)
- **Última actualización SIT:** `2026-09-03T19:14:10.101Z`
- **Registros extraídos:** 85 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/datapackage.yaml) y [`data.csv`](../nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información fue proporcionada por la Unidad Administrativa
- Nota 2: El presente cuadro de reporte considera a todos los bienes sin considerar el estado (bueno, regular y malo)
- Nota 3: La información actualizada corresponde a la gestión 2025, considerando que en las anteriores gestiones se reportó información similar con la aprobación de las autoridades competentes
- EMAVIAS: Empresa Municipal de Asfaltos y Vías

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c567-maquinaria-utilizada-por-emavias-segun-tipologia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=567&o=c`, API `GET cuadro/567`).
