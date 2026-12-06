---
type: Dataset
title: PERSONAS QUE ASISTIERON A ESPECTÁCULOS CULTURALES SEGÚN ESPACIO ESCÉNICO MUNICIPAL (TEATROS MUNICIPALES
  Y SALAS DE EXHIBICION AUDIOVISUAL Y ESCENICA)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE ASISTIERON A ESPECTÁCULOS CULTURALES
  SEGÚN TEATRO MUNICIPAL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección
  de Espacios Culturales y Formación Cultural.'
resource: /nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE ASISTIERON A ESPECTÁCULOS CULTURALES SEGÚN
    ESPACIO ESCÉNICO MUNICIPAL (TEATROS MUNICIPALES Y SALAS DE EXHIBICION AUDIOVISUAL Y ESCENICA)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=410&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=410
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/datapackage.yaml
    sha256: 48bff3f0f03906f0b6dab0cb54bdaaad568b92fbf3a86ec3a8ff1529939200b8
  distributions:
  - path: /nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/data.csv
    sha256: 7ed2756dbbc22f76694b7478260c9f7038e7128660cce327d2fdb428e90be9bb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS QUE ASISTIERON A ESPECTÁCULOS CULTURALES SEGÚN ESPACIO ESCÉNICO MUNICIPAL (TEATROS MUNICIPALES Y SALAS DE EXHIBICION AUDIOVISUAL Y ESCENICA)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE ASISTIERON A ESPECTÁCULOS CULTURALES SEGÚN TEATRO MUNICIPAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `410` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T20:21:28.226Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/datapackage.yaml) y [`data.csv`](../nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La Información solo hace referencia a las actividades culturales gestionadas directamente por usuarios externos.
- (1) El Teatro Municipal al Aire Libre 'Jaime Laredo Unzueta', pasa a la administración de la Dirección de Espacios Culturales Municipales a partir del 20 de julio de 2010
- (2) En la gestión 2020 las funciones digitales no permiten saber la cantidad de espectadores que vieron el espectáculo con una sola entrada

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c410-personas-que-asistieron-a-espectaculos-culturales-segun-espacio-esceni/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=410&o=c`, API `GET cuadro/410`).
