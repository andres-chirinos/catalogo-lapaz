---
type: Dataset
title: NIÑOS CONTROLADOS EN CRECIMIENTO Y DESARROLLO (1) SEGÚN REDES MUNICIPALES DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑOS CONTROLADOS EN CRECIMIENTO Y DESARROLLO (1)
  SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/datapackage.yaml
  title: Contrato Frictionless Data Package de NIÑOS CONTROLADOS EN CRECIMIENTO Y DESARROLLO (1) SEGÚN
    REDES MUNICIPALES DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=176&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=176
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/datapackage.yaml
    sha256: 209bf0190aa017916a40c2cd8632cba4d5c7f9c12d309b9363e1548fed7aca97
  distributions:
  - path: /nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/data.csv
    sha256: 2ec890dd0f365cdcdda406d5c389187f02d7fd4d5d8d6ce0d8fdf034e4cecd88
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NIÑOS CONTROLADOS EN CRECIMIENTO Y DESARROLLO (1) SEGÚN REDES MUNICIPALES DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑOS CONTROLADOS EN CRECIMIENTO Y DESARROLLO (1) SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `176` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-26T15:24:19.826Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/datapackage.yaml) y [`data.csv`](../nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Control de crecimiento y desarrollo, es el control de peso, talla y desarrollo que se realiza periódicamente a los niños menores de 5 años

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c176-ninos-controlados-en-crecimiento-y-desarrollo-1-segun-redes-municipale/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=176&o=c`, API `GET cuadro/176`).
