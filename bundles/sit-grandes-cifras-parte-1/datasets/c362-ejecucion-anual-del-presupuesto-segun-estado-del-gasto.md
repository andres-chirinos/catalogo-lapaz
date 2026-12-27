---
type: Dataset
title: EJECUCIÓN ANUAL DEL PRESUPUESTO SEGÚN ESTADO DEL GASTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN ANUAL DEL PRESUPUESTO SEGÚN ESTADO DEL
  GASTO, 2010 - 2021 ((En bolivianos y porcentaje)). Fuente: Secretaría Ejecutiva Municipal de Gestión
  Eficiente - Dirección de Finanzas.'
resource: /nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/datapackage.yaml
  title: Contrato Frictionless Data Package de EJECUCIÓN ANUAL DEL PRESUPUESTO SEGÚN ESTADO DEL GASTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=362&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=362
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/datapackage.yaml
    sha256: 1d8ffdca844e119256f4886536be7636dbdb9da1d9466bfc4aacfb1a9a29f22d
  distributions:
  - path: /nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/data.csv
    sha256: 9b85b9b0d17f3963dfc2685006c6475ac4497aaf1e0919d4adfb21e3cdfb84a0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EJECUCIÓN ANUAL DEL PRESUPUESTO SEGÚN ESTADO DEL GASTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN ANUAL DEL PRESUPUESTO SEGÚN ESTADO DEL GASTO, 2010 - 2021.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `362` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas
- **Unidad de medida:** (En bolivianos y porcentaje)
- **Última actualización SIT:** `2026-09-15T15:04:30.144Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/datapackage.yaml) y [`data.csv`](../nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La información fue extraída del Sistema de Gestión Pública (SIGEP)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c362-ejecucion-anual-del-presupuesto-segun-estado-del-gasto/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=362&o=c`, API `GET cuadro/362`).
