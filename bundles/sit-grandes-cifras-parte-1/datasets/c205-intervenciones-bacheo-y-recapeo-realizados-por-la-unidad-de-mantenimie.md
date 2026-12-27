---
type: Dataset
title: INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA
  UNIDAD DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITOS, 2014 - 2021 (p) ((Por metros cuadrados)). Fuente:
  Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento.'
resource: /nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/datapackage.yaml
  title: Contrato Frictionless Data Package de INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD
    DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=205&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=205
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/datapackage.yaml
    sha256: c39f6e2d2611287a9da31f98f03de22db17c72fe075815f0ea7f7600f7d4822c
  distributions:
  - path: /nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/data.csv
    sha256: 10d36b1a45eeb10bbe33f7bf0ac4885e479eb745ebd66d84dc2edf568482e362
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2014-01-01'
      end: '2025-12-31'
---

# INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITOS, 2014 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `205` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (Por metros cuadrados)
- **Última actualización SIT:** `2026-10-30T13:11:04.585Z`
- **Registros extraídos:** 252 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/datapackage.yaml) y [`data.csv`](../nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En las gestiones 2024 y 2025 se tuvo una reducción en la asignación presupuestaria que provocó disminución en las superficies intervenidas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c205-intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimie/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=205&o=c`, API `GET cuadro/205`).
