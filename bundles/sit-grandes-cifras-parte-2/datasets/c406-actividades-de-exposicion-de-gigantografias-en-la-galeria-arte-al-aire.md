---
type: Dataset
title: ACTIVIDADES DE EXPOSICIÓN DE GIGANTOGRAFÍAS EN LA GALERÍA ARTE AL AIRE LIBRE DE BAJO SEGUENCOMA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE EXPOSICIÓN DE GIGANTOGRAFÍAS EN LA
  GALERÍA ARTE AL AIRE LIBRE DE BAJO SEGUENCOMA, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal
  de Culturas.'
resource: /nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES DE EXPOSICIÓN DE GIGANTOGRAFÍAS EN LA GALERÍA
    ARTE AL AIRE LIBRE DE BAJO SEGUENCOMA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=406&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=406
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/datapackage.yaml
    sha256: eb41ca10972c178646f7b0aab7962731376951e0970756dcc82e3e1e387fe90e
  distributions:
  - path: /nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/data.csv
    sha256: b9416707c4ac48af24ebe7e16bdc63b52a91291c070e8bb6318aa122b503c440
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES DE EXPOSICIÓN DE GIGANTOGRAFÍAS EN LA GALERÍA ARTE AL AIRE LIBRE DE BAJO SEGUENCOMA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE EXPOSICIÓN DE GIGANTOGRAFÍAS EN LA GALERÍA ARTE AL AIRE LIBRE DE BAJO SEGUENCOMA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `406` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:26:21.222Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/datapackage.yaml) y [`data.csv`](../nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En las gestiones 2020 y 2021 debido al recorte presupuestario por la emergencia sanitaria no se pudo instalar una nueva muestra en la Galería
- (2) Desde el 2022 se reinician las muestras itinerantes en la Galería de Arte Al Aire Libre
- (3) Para la gestión 2023 no se registran exposiciones
- (4) Para la gestión 2024 no se registraron exposiciones
- (5) Durante la gestión 2025, se efectuó la reparación de estructuras por lo que no hubo exposiciones y se presentaron problemas en el mantenimiento del muro de contención

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c406-actividades-de-exposicion-de-gigantografias-en-la-galeria-arte-al-aire/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=406&o=c`, API `GET cuadro/406`).
