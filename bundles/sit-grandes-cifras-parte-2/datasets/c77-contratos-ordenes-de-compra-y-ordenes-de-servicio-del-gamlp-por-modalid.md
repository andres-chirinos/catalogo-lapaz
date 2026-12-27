---
type: Dataset
title: CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO DEL GAMLP POR MODALIDAD DE CONTRATACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTRATOS, ÓRDENES DE COMPRA Y ORDENES DE SERVICIO
  DEL GAMLP POR MODALIDAD DE CONTRATACIÓN, 2011 - 2021 (p) ((En número y en bolivianos)). Fuente: Secretaría
  Ejecutiva Municipal - Dirección de Licitaciones y Contrataciones.'
resource: /nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/datapackage.yaml
  title: Contrato Frictionless Data Package de CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO DEL
    GAMLP POR MODALIDAD DE CONTRATACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=77&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=77
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/datapackage.yaml
    sha256: b8b5541126735ee552b23112693720ba2efff6d1bf40ccd2c6a107fe4a3acf46
  distributions:
  - path: /nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/data.csv
    sha256: f7ab4f2fec5220bc51e93b2ac5fecd0facf0be886d8f73f3adee4fff6e71ab1f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO DEL GAMLP POR MODALIDAD DE CONTRATACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTRATOS, ÓRDENES DE COMPRA Y ORDENES DE SERVICIO DEL GAMLP POR MODALIDAD DE CONTRATACIÓN, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `77` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Licitaciones y Contrataciones
- **Unidad de medida:** (En número y en bolivianos)
- **Última actualización SIT:** `2026-10-14T21:07:51.782Z`
- **Registros extraídos:** 360 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/datapackage.yaml) y [`data.csv`](../nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información reflejada en este cuadro es de completa responsabilidad de los funcionarios de las unidades organizacionales encargados de su registro en los sistemas de contrataciones del GAMLP
- Nota 2: Se utiliza como referencia para la Modalidad de las contrataciones la registrada en el Programa Anual de Contrataciones del GAMLP
- Nota 3: A partir de la gestión 2024 se añaden las modalidades de contratación Compra Nacional Directa y Compra Nacional por Convocatoria en atención al Decreto Supremo Nº 4505 (Compro Hecho en Bolivia)
- ANPE: Apoyo Nacional a la Producción y Empleo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c77-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-modalid/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=77&o=c`, API `GET cuadro/77`).
