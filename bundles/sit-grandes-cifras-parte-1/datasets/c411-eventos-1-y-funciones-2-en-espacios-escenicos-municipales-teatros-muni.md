---
type: Dataset
title: EVENTOS (1) Y FUNCIONES (2) EN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS MUNICIPALES Y SALAS DE EXHIBICION
  AUDIOVISUAL Y ESCENICA) POR TIPO DE EVENTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EVENTOS (1) Y FUNCIONES (2) EN TEATROS MUNICIPALES
  POR TIPO DE EVENTO, 2010 - 2022 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección
  de Espacios Culturales y Formación Cultural.'
resource: /nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/datapackage.yaml
  title: Contrato Frictionless Data Package de EVENTOS (1) Y FUNCIONES (2) EN ESPACIOS ESCÉNICOS MUNICIPALES
    (TEATROS MUNICIPALES Y SALAS DE EXHIBICION AUDIOVISUAL Y ESCENICA) POR TIPO DE EVENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=411&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=411
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/datapackage.yaml
    sha256: c8f1e2e57d1b2b8fcc88b2c1ccb5bbbafd20bf1582cfe274df252fed5bfd54ee
  distributions:
  - path: /nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/data.csv
    sha256: 3647810cec12e8f5372d98e379a9fd92465b75016dc1ea8dc91092029d481a86
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2022-12-31'
---

# EVENTOS (1) Y FUNCIONES (2) EN ESPACIOS ESCÉNICOS MUNICIPALES (TEATROS MUNICIPALES Y SALAS DE EXHIBICION AUDIOVISUAL Y ESCENICA) POR TIPO DE EVENTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EVENTOS (1) Y FUNCIONES (2) EN TEATROS MUNICIPALES POR TIPO DE EVENTO, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `411` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T20:21:46.207Z`
- **Registros extraídos:** 81 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/datapackage.yaml) y [`data.csv`](../nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Eventos: Son el número de presentaciones/eventos/espectáculos de grupos musicales, asociaciones de danza o ballet, actores de teatro u otras actividades culturales
- (2) Funciones: Son el número de veces/funciones que tiene cada presentación/evento/espectáculos de cada grupo musical, asociación de danza o ballet, actores de teatro u otra actividad cultural
- (3) Desde la gestión 2022 se generaliza el tipo de danza sin la especificación género
- (4) Desde la gestión 2022 se modifica el término CINE por PROYECCION AUDIOVISUAL
- (5) La Información solo hace referencia a las actividades culturales gestionadas directamente por usuarios externos
- (6) Desde la gestión 2023 se considera "OTROS" a los acontecimientos realizados en un Espacio Escénico Municipal, organizado por el Usuario titular de la autorización para su uso, que congrega personas para un determinado fin. También se considerará evento a las filmaciones de videos efectuadas en los Espacios Escénicos Municipales, que no sean consideradas como "Producción fílmica"
- (7) Desde la gestión 2025 se añade TEATRO MUSICAL

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c411-eventos-1-y-funciones-2-en-espacios-escenicos-municipales-teatros-muni/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=411&o=c`, API `GET cuadro/411`).
