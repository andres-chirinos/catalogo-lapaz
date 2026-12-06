---
type: Dataset
title: ESPECTÁCULOS INTERNACIONALES SEGÚN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS MUNICIPALES Y SALAS
  DE EXHIBICIÓN AUDIOVISUAL Y ESCÉNICA) (2)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESPECTÁCULOS INTERNACIONALES SEGÚN TEATROS MUNICIPALES,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Espacios Culturales
  y Formación Cultural.'
resource: /nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/datapackage.yaml
  title: Contrato Frictionless Data Package de ESPECTÁCULOS INTERNACIONALES SEGÚN ESPACIOS ESCÉNICOS MUNICIPALES
    (TEATROS MUNICIPALES Y SALAS DE EXHIBICIÓN AUDIOVISUAL Y ESCÉNICA) (2)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=412&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=412
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/datapackage.yaml
    sha256: 85712a52a92a01348a146560b15556bae692cbf8dcd361861de3557a48c7905c
  distributions:
  - path: /nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/data.csv
    sha256: fd1836d54b16dc5ae2451e7c28b2b4de1dcc1c7016a56f7ede49ca739feee3e6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESPECTÁCULOS INTERNACIONALES SEGÚN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS MUNICIPALES Y SALAS DE EXHIBICIÓN AUDIOVISUAL Y ESCÉNICA) (2)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESPECTÁCULOS INTERNACIONALES SEGÚN TEATROS MUNICIPALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `412` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-07T13:43:57.321Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/datapackage.yaml) y [`data.csv`](../nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El Teatro Municipal al Aire Libre 'Jaime Laredo Unzueta' pasó a administración de la Dirección de Espacios Culturales Municipales (DECM) a partir del 20 de julio de 2010
- (2) La Información solo hace referencia a las actividades culturales gestionadas directamente por usuarios externos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c412-espectaculos-internacionales-segun-espacios-escenicos-municipales-teat/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=412&o=c`, API `GET cuadro/412`).
