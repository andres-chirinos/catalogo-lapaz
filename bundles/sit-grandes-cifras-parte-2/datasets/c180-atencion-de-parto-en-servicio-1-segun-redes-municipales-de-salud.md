---
type: Dataset
title: ATENCIÓN DE PARTO EN SERVICIO (1) SEGÚN REDES MUNICIPALES DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN DE PARTO EN SERVICIO (1) SEGÚN REDES MUNICIPALES
  DE SALUD, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/datapackage.yaml
  title: Contrato Frictionless Data Package de ATENCIÓN DE PARTO EN SERVICIO (1) SEGÚN REDES MUNICIPALES
    DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=180&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=180
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/datapackage.yaml
    sha256: 1188d0cc22d576698d9842b3639a353f1e7582bf26b0a253286e903c8b511eb3
  distributions:
  - path: /nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/data.csv
    sha256: 76fd6b27258f29aadc4da6eabde248d3f7c5f85e07fbab28561e8215c425ee3a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ATENCIÓN DE PARTO EN SERVICIO (1) SEGÚN REDES MUNICIPALES DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN DE PARTO EN SERVICIO (1) SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `180` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-26T15:37:14.110Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/datapackage.yaml) y [`data.csv`](../nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Parto en Servicio: Atención de parto en un establecimiento de salud sea este Centro Materno Infantil u Hospital por personal de salud
- (2) El dato de tercer nivel se refiere a la atención brindada en el complejo hospitalario

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c180-atencion-de-parto-en-servicio-1-segun-redes-municipales-de-salud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=180&o=c`, API `GET cuadro/180`).
