---
type: Dataset
title: TIEMPO DE CONTACTO O LLEGADA AL LUGAR DE LA SOLICITUD (1) SEMA 165
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TIEMPO DE CONTACTO O LLEGADA AL LUGAR DE LA SOLICITUD
  (1) SEMA 165, 2010 - 2021 (p) ((En número y porcentaje)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/datapackage.yaml
  title: Contrato Frictionless Data Package de TIEMPO DE CONTACTO O LLEGADA AL LUGAR DE LA SOLICITUD (1)
    SEMA 165
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=173&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=173
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/datapackage.yaml
    sha256: 420da805c1cea408b00279531ef223307edd02d794e5703890b83d3eda2d419a
  distributions:
  - path: /nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/data.csv
    sha256: 1c91c5ca87d913a0f08135716115d5ad4d717162737c49d7c36ba6581480cafc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TIEMPO DE CONTACTO O LLEGADA AL LUGAR DE LA SOLICITUD (1) SEMA 165

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TIEMPO DE CONTACTO O LLEGADA AL LUGAR DE LA SOLICITUD (1) SEMA 165, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `173` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-05-26T15:20:33.112Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/datapackage.yaml) y [`data.csv`](../nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El tiempo de llegada al lugar de la solicitud se refiere al tiempo que transcurre desde que se activa la Unidad hasta que llega el equipo al lugar de la solicitud, el parámetro aceptable es igual o inferior a 10 minutos en Zonas Urbanas, en Zonas fuera de mancha urbana o rurales próximas es igual o inferior a 20 minutos, se espera que mínimamente el 95% de las llegadas o contactos estén dentro de estos parámetros

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c173-tiempo-de-contacto-o-llegada-al-lugar-de-la-solicitud-1-sema-165/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=173&o=c`, API `GET cuadro/173`).
