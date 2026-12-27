---
type: Dataset
title: PUENTES VEHICULARES CONSTRUIDOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUENTES VEHICULARES CONSTRUIDOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número de puentes e infraestructuras especiales)). Fuente: Secretaría Municipal
  de Infraestructura Pública.'
resource: /nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PUENTES VEHICULARES CONSTRUIDOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=190&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=190
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/datapackage.yaml
    sha256: fd937c980315a477ba331228fed364fbe8e01ae4c526491ff2d9efe2b28cc14c
  distributions:
  - path: /nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/data.csv
    sha256: e7f3aa0e41ac5c58078da8883e44789d5737a8dbbd3b8bb39f07b91d6458ef6c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PUENTES VEHICULARES CONSTRUIDOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUENTES VEHICULARES CONSTRUIDOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `190` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número de puentes e infraestructuras especiales)
- **Última actualización SIT:** `2026-09-22T14:49:15.380Z`
- **Registros extraídos:** 130 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se procedió a la firma de las actas definitivas de los proyectos: Viaducto plaza San Martin y Viaductos y parqueos subterráneos plaza Tejada Sorzano
- (5) Se procedió a la firma del acta definitiva del proyecto del proyecto Construcción puente Playón Verde y accesos (macrodistrito Periférica-distrito 13 y macrodistrito San Antonio-distrito 14)
- (3) El proyecto Puente Victor Paz se encuentra en ejecución
- (4) El proyecto Puente Comunidad Tirma se encuentra en ejecución

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c190-puentes-vehiculares-construidos-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=190&o=c`, API `GET cuadro/190`).
