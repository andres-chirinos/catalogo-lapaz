---
type: Dataset
title: ACTIVIDADES DESARROLLADAS Y POBLACIÓN BENEFICIADA SEGÚN ACTIVIDAD, DENTRO EL PROGRAMA ACTIVIDAD
  FÍSICA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ACTIVIDADES DESARROLLADAS Y POBLACIÓN BENEFICIADA
  SEGÚN ACTIVIDAD, DENTRO EL PROGRAMA ACTIVIDAD FÍSICA, 2016 - 2021 (p) ((En número de actividades y personas)).
  Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES DESARROLLADAS Y POBLACIÓN BENEFICIADA SEGÚN
    ACTIVIDAD, DENTRO EL PROGRAMA ACTIVIDAD FÍSICA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=155&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=155
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/datapackage.yaml
    sha256: a7a0f3270b948db79f21a2a6b193b0982a103e6fae573bbab65abfd1d6c50dfc
  distributions:
  - path: /nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/data.csv
    sha256: 45bbf64b58e1229825d404e8e1c0a99a9b21e1992ddba106b210e3f8b46207a6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES DESARROLLADAS Y POBLACIÓN BENEFICIADA SEGÚN ACTIVIDAD, DENTRO EL PROGRAMA ACTIVIDAD FÍSICA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ACTIVIDADES DESARROLLADAS Y POBLACIÓN BENEFICIADA SEGÚN ACTIVIDAD, DENTRO EL PROGRAMA ACTIVIDAD FÍSICA, 2016 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `155` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de actividades y personas)
- **Última actualización SIT:** `2026-05-21T16:48:46.897Z`
- **Registros extraídos:** 420 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/datapackage.yaml) y [`data.csv`](../nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1): Actividades incorporadas en la gestión 2016 se implementaron en diferentes actividades en todos los macrodistritos del municipio de La Paz
- (2): Actividades retomadas en la gestión 2019 en el municipio de La Paz
- (3): Actividades incorporadas en el municipio de La Paz 2019
- n.r.: No se realizo (por emergencia sanitaria COVID-2019)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c155-actividades-desarrolladas-y-poblacion-beneficiada-segun-actividad-dent/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=155&o=c`, API `GET cuadro/155`).
