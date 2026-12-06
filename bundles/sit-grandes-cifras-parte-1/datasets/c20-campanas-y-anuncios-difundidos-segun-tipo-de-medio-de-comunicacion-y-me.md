---
type: Dataset
title: CAMPAÑAS Y ANUNCIOS DIFUNDIDOS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN Y MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPAÑAS Y ANUNCIOS DIFUNDIDOS POR AÑO, SEGÚN TIPO
  DE MEDIO DE COMUNICACIÓN, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección
  de Comunicación.'
resource: /nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPAÑAS Y ANUNCIOS DIFUNDIDOS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN
    Y MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=20&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=20
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/datapackage.yaml
    sha256: fc4afb76461ad774df7dd415acefea31cdedca7f91a66b36ade40721c811358d
  distributions:
  - path: /nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/data.csv
    sha256: 85219674de006a6e838459782db2fb3a2cd837e63c2996e4ef0deaf845945f74
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMPAÑAS Y ANUNCIOS DIFUNDIDOS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN Y MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPAÑAS Y ANUNCIOS DIFUNDIDOS POR AÑO, SEGÚN TIPO DE MEDIO DE COMUNICACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `20` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T22:16:24.235Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/datapackage.yaml) y [`data.csv`](../nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2012 se implementó el microprograma "Buenas Noticias para La Paz" en radio, posteriormente en la gestión 2014 se denomina Cosas Claras para La Paz en Tv y Radio

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c20-campanas-y-anuncios-difundidos-segun-tipo-de-medio-de-comunicacion-y-me/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=20&o=c`, API `GET cuadro/20`).
