---
type: Dataset
title: EXPOSICIONES Y VISITANTES SEGÚN SALA CULTURAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EXPOSICIONES Y VISITANTES SEGÚN SALA CULTURAL, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Espacios Culturales
  y Formación Cultural.'
resource: /nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/datapackage.yaml
  title: Contrato Frictionless Data Package de EXPOSICIONES Y VISITANTES SEGÚN SALA CULTURAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=417&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=417
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/datapackage.yaml
    sha256: 1c62f7eac387cbc99f7e29bc8e56f7ab0ed5970ebd2bcdbec2668dd216ed6662
  distributions:
  - path: /nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/data.csv
    sha256: 456a35358186b2d2fe597ab1f14a8127c65beb3305738ff0825a0eb9c749ce82
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EXPOSICIONES Y VISITANTES SEGÚN SALA CULTURAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EXPOSICIONES Y VISITANTES SEGÚN SALA CULTURAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `417` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T19:55:27.107Z`
- **Registros extraídos:** 256 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/datapackage.yaml) y [`data.csv`](../nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El Complejo de Museos Calle Jaén comprende: Casa de Murillo, Litoral Boliviano, Metales Preciosos Precolombinos y Costumbrista 'Juan de Vargas'
- (2) En cuanto los Museos Municipales como ser complejo de Museos Calle Jaén, Tambo Quirquincho y Museo de la Revolución Nacional, desde la gestión 2023, sólo se hará mención al número de exposiciones temporales.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c417-exposiciones-y-visitantes-segun-sala-cultural/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=417&o=c`, API `GET cuadro/417`).
