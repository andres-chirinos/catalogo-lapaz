---
type: Dataset
title: TAREAS DE CONTROL DEL COMERCIO EN VIA PÚBLICA DE PARTE DE LA GUARDIA MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TAREAS DE CONTROL DEL COMERCIO EN VIA PÚBLICA DE
  PARTE DE LA GUARDIA MUNICIPAL, 2015 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Seguridad
  Ciudadana - Unidad de la Guardia Municipal.'
resource: /nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/datapackage.yaml
  title: Contrato Frictionless Data Package de TAREAS DE CONTROL DEL COMERCIO EN VIA PÚBLICA DE PARTE
    DE LA GUARDIA MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=472&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=472
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/datapackage.yaml
    sha256: 80416ad513af5e963934994743113d48c60c5dadb7779e2dd60b2ff70a8230c5
  distributions:
  - path: /nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/data.csv
    sha256: 7a3184d07254142f3924ccaec535617dcb015b22af38e757fc05f0be49e23b9b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# TAREAS DE CONTROL DEL COMERCIO EN VIA PÚBLICA DE PARTE DE LA GUARDIA MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TAREAS DE CONTROL DEL COMERCIO EN VIA PÚBLICA DE PARTE DE LA GUARDIA MUNICIPAL, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `472` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Seguridad Ciudadana - Unidad de la Guardia Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T20:25:33.603Z`
- **Registros extraídos:** 77 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/datapackage.yaml) y [`data.csv`](../nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El control de Comercio en Vía Pública es una actividad que realiza la Unidad de la Guardia Municipal de oficio o en coordinación con otras Unidades Organizacionales del GAMLP cuando éstas solicitan el apoyo respectivo a la Unidad de dicha instancia

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c472-tareas-de-control-del-comercio-en-via-publica-de-parte-de-la-guardia-m/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=472&o=c`, API `GET cuadro/472`).
