---
type: Dataset
title: CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE RESIDUOS SÓLIDOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN
  EN GESTIÓN DE RESIDUOS SÓLIDOS, 2010 - 2021 (p) ((En número)). Fuente: Sistema de Regulación y Supervisión
  Municipal.'
resource: /nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE
    RESIDUOS SÓLIDOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=504&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=504
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/datapackage.yaml
    sha256: 56c7e9c3d70383f486ca0bf90319273d06df85dbe8e77924f92772cdc70f2d82
  distributions:
  - path: /nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/data.csv
    sha256: ea6bfd8b31be14c963d82e87cf098f42ddd3004560a45aae16389fa22a931c90
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE RESIDUOS SÓLIDOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE CAMPAÑAS DE INFORMACIÓN Y CONCIENTIZACIÓN EN GESTIÓN DE RESIDUOS SÓLIDOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `504` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-14T21:47:06.236Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/datapackage.yaml) y [`data.csv`](../nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Debido a la Declaratoria de Emergencia Sanitaria por COVID-19, no se llevaron a cabo actividades de capacitación, sin embargo se realizaron campañas de información
- (1) Campañas ejecutadas por las empresas concesionarias TERSA S.A. y la Asociación Accidental "La Paz Limpia"
- (2) Hasta la gestión 2016 se tenían como empresas concesionarias a SABENPE S.A. y TERSA S.A. - En noviembre de 2016 finalizó el contrato con la empresa SABENPE S.A.
- (3) Desde noviembre de la gestión 2016 las empresas concesionarias son la ASOCIACIÓN ACCIDENTAL LA PAZ LIMPIA y TERSA S.A.
- TERSA: Tratamiento Especializado de Residuos Sólidos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c504-campanas-de-informacion-y-concientizacion-en-gestion-de-residuos-solid/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=504&o=c`, API `GET cuadro/504`).
