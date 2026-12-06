---
type: Dataset
title: VACUNACIÓN TERCERA DOSIS PENTAVALENTE (1) SEGÚN REDES MUNICIPALES DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VACUNACIÓN TERCERA DOSIS PENTAVALENTE (1) SEGÚN REDES
  MUNICIPALES DE SALUD, 2010 - 2021 (p) ((En número de niños)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/datapackage.yaml
  title: Contrato Frictionless Data Package de VACUNACIÓN TERCERA DOSIS PENTAVALENTE (1) SEGÚN REDES MUNICIPALES
    DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=175&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=175
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/datapackage.yaml
    sha256: a90373e8d2de7de99099b6c5e11bee02976b054579910de9fec7dd2ab9f4ab08
  distributions:
  - path: /nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/data.csv
    sha256: e4b8819db8a5a268119f168c016b55909ecb82ac6d3df5b44ea1d21edc665a97
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VACUNACIÓN TERCERA DOSIS PENTAVALENTE (1) SEGÚN REDES MUNICIPALES DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VACUNACIÓN TERCERA DOSIS PENTAVALENTE (1) SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `175` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de niños)
- **Última actualización SIT:** `2026-05-26T15:22:50.505Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/datapackage.yaml) y [`data.csv`](../nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La vacuna pentavalente protege contra cinco enfermedades: Parotiditis, Rubeola, Hepatitis B, Difteria y Coqueluche. Se aplica a niños menores de 1 año

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c175-vacunacion-tercera-dosis-pentavalente-1-segun-redes-municipales-de-sal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=175&o=c`, API `GET cuadro/175`).
