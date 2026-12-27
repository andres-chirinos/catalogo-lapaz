---
type: Dataset
title: LISTADO DE CENTROS DE SALUD Y HOSPITALES POR MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE CENTROS DE SALUD Y HOSPITALES POR MACRODISTRITO
  Y DISTRITO, 2011 - 2022 (p) ((En porcentaje)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE CENTROS DE SALUD Y HOSPITALES POR MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=181&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=181
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/datapackage.yaml
    sha256: ee8dfe0052c1ccd3a1ab432c027f97e2044dc07ead7d390eaff6a9509adf5cb0
  distributions:
  - path: /nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/data.csv
    sha256: e4a28081a84417afe3b2b5bbd6cab9698ad2fe255ab07f0d49e76a1762fb9328
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# LISTADO DE CENTROS DE SALUD Y HOSPITALES POR MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE CENTROS DE SALUD Y HOSPITALES POR MACRODISTRITO Y DISTRITO, 2011 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `181` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-05-26T16:01:01.243Z`
- **Registros extraídos:** 1170 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- CS: Centro de Salud
- CSI: Centro de Salud Integral
- (1) Para el análisis de infraestructura en salud se utilizó la siguiente categorización: Muy bueno: 81% - 100% Bueno: 61%-80% Regular: 41% - 60% Malo: 21%- 40% Muy malo: 1%- 20%

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c181-listado-de-centros-de-salud-y-hospitales-por-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=181&o=c`, API `GET cuadro/181`).
