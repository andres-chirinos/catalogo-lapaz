---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA DE MERCADOS MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA
  DE MERCADOS MUNICIPALES, 2010 - 2021 (p) ((En bolivianos)). Fuente: SecretarÍa Municipal de Desarrollo
  Económico - Dirección de Actividades Económicas y Mercados.'
resource: /nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA DE
    MERCADOS MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=377&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=377
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/datapackage.yaml
    sha256: 12edebf5b29f936552c416ab55e9c5c336aa60fc7bde5c45c1507bbfc2457a83
  distributions:
  - path: /nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/data.csv
    sha256: 3086bbbf8c8d40847f0dcf80726094fb408dad19a05906fb5e7b05687e9ddfec
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA DE MERCADOS MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN INFRAESTRUCTURA DE MERCADOS MUNICIPALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `377` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** SecretarÍa Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-11T16:10:43.121Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/datapackage.yaml) y [`data.csv`](../nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En el 2020, la baja ejecución de presupuesto se debe a que la pandemia impidió la ejecución programada
- (2) s/d: sin dato disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c377-inversion-programada-y-ejecutada-en-infraestructura-de-mercados-munici/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=377&o=c`, API `GET cuadro/377`).
