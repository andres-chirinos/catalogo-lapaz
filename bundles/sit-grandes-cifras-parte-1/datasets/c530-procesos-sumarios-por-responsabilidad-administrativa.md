---
type: Dataset
title: PROCESOS SUMARIOS POR RESPONSABILIDAD ADMINISTRATIVA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS SUMARIOS POR RESPONSABILIDAD ADMINISTRATIVA,
  2010 - 2022(p) ((En número de procesos)). Fuente: Despacho Alcalde Municipal - Unidad Sumariante.'
resource: /nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS SUMARIOS POR RESPONSABILIDAD ADMINISTRATIVA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=530&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=530
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/datapackage.yaml
    sha256: 735ab7594807d8f358a72de109480cd399756412f21d7d637d63c25c0018379f
  distributions:
  - path: /nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/data.csv
    sha256: 6c47fcea67270230eb33427a8d5110e73332726144659c06e47de39cd326c0ca
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS SUMARIOS POR RESPONSABILIDAD ADMINISTRATIVA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS SUMARIOS POR RESPONSABILIDAD ADMINISTRATIVA, 2010 - 2022(p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `530` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Unidad Sumariante
- **Unidad de medida:** (En número de procesos)
- **Última actualización SIT:** `2026-10-26T22:07:13.687Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/datapackage.yaml) y [`data.csv`](../nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las actuaciones procesales comprenden: autos, providencias, decretos, audiencias, correspondencia recepcionada y enviada
- (2) La información de la gestión 2025, se encuentra en un proceso de relevamiento, sistematización y estructuración de una base de datos de procesos, ante la falta de antecedentes y registros consolidados por gestiones anteriores

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c530-procesos-sumarios-por-responsabilidad-administrativa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=530&o=c`, API `GET cuadro/530`).
