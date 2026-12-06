---
type: Dataset
title: OPERATIVOS (1) REALIZADOS POR LA UNIDAD DE COMERCIO EN VÍAS PÚBLICAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS (1) REALIZADOS POR LA UNIDAD DE COMERCIO
  EN VÍAS PÚBLICAS SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal
  - Dirección Municipal de Gobernabilidad.'
resource: /nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/datapackage.yaml
  title: Contrato Frictionless Data Package de OPERATIVOS (1) REALIZADOS POR LA UNIDAD DE COMERCIO EN
    VÍAS PÚBLICAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=386&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=386
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/datapackage.yaml
    sha256: e3ab1ebcacf0240cd0ad9f9494f8caab2a8ea3e28e6067e0ac9ae0302adeb373
  distributions:
  - path: /nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/data.csv
    sha256: 79e1506460582ee42d552ef48e0c666b5f50c9a3dc39c76fd03e1695e9253dc4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# OPERATIVOS (1) REALIZADOS POR LA UNIDAD DE COMERCIO EN VÍAS PÚBLICAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS (1) REALIZADOS POR LA UNIDAD DE COMERCIO EN VÍAS PÚBLICAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `386` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T21:52:46.375Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/datapackage.yaml) y [`data.csv`](../nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Operativos en coordinación con la Guardia Municipal, Policía Nacional y Junta de Vecinos
- (2) Debido a que en el Macrodistrito Mallasa no se efectúan regularmente este tipo de actividades, los 4 operativos realizados en la gestión 2022 fueron considerando dentro del Macrodistrito Sur

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c386-operativos-1-realizados-por-la-unidad-de-comercio-en-vias-publicas-seg/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=386&o=c`, API `GET cuadro/386`).
