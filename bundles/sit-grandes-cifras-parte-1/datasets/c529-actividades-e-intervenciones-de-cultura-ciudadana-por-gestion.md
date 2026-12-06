---
type: Dataset
title: ACTIVIDADES E INTERVENCIONES DE CULTURA CIUDADANA POR GESTIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES E INTERVENCIONES DE CULTURA CIUDADANA
  POR GESTIÓN, 2011 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas y Turismo - Dirección
  de Formación Cultural y Fomento a la Ciudadanía, Secretaría Municipal de Movilidad y Seguridad Ciudadana
  - Dirección de Seguridad Ciudadana con Comunidad..'
resource: /nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES E INTERVENCIONES DE CULTURA CIUDADANA POR GESTIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=529&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=529
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/datapackage.yaml
    sha256: 67128f36a6f5ac5a7b46bd255355d94485da7d13c53cd2bfab9bd4747c68de87
  distributions:
  - path: /nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/data.csv
    sha256: 42fde4c70682dafc85cdb64d1e02ec17760af09c13fbfbd489be920b9035656b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES E INTERVENCIONES DE CULTURA CIUDADANA POR GESTIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES E INTERVENCIONES DE CULTURA CIUDADANA POR GESTIÓN, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `529` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas y Turismo - Dirección de Formación Cultural y Fomento a la Ciudadanía, Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana con Comunidad.
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-16T21:11:20.117Z`
- **Registros extraídos:** 120 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/datapackage.yaml) y [`data.csv`](../nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Las actividades en el GAMLP incluyen talleres municipales y talleres de arranque
- (1) Las intervenciones en espacios de encuentro lo definimos como "intervenciones en calles" son intervenciones de la gestión 2022 con jóvenes Educadores Urbanos en las diferentes calles y avenidas del municipio. El total de beneficiados es un indicador que no se puede determinar, pero si estamos tomando en cuenta las veces que intervinieron los jóvenes cebras educadores urbanos
- (2): En la gestión 2025, la tuición de todo lo concerniente con Cultura Ciudadana pasó a dependencias de la la Secretaria Municipal de Movilidad y Seguridad Ciudadana (SMMSC), acorde al DM 14/2025.
- GAMLP: Gobierno Autónomo Municipal de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c529-actividades-e-intervenciones-de-cultura-ciudadana-por-gestion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=529&o=c`, API `GET cuadro/529`).
