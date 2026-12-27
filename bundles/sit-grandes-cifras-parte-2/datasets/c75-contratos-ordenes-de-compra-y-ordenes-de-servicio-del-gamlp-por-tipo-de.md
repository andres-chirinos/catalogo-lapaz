---
type: Dataset
title: CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO DEL GAMLP POR TIPO DE CONTRATACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTRATOS, ÓRDENES DE COMPRA Y ORDENES DE SERVICIO
  DEL GAMLP POR TIPO DE CONTRATACIÓN, 2010 - 2021 (p) ((En número y en bolivianos)). Fuente: Secretaría
  Ejecutiva Municipal- Dirección de Licitaciones y Contrataciones.'
resource: /nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/datapackage.yaml
  title: Contrato Frictionless Data Package de CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO DEL
    GAMLP POR TIPO DE CONTRATACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=75&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=75
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/datapackage.yaml
    sha256: 2308b5c1de2b01a07d0fbc24ba85dbf1741744565332b2d12a2eea1c2b29bf06
  distributions:
  - path: /nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/data.csv
    sha256: 6217550774dada5e069c5c021ae49abbb1c272218cce237fa0a0fe052e189dea
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO DEL GAMLP POR TIPO DE CONTRATACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTRATOS, ÓRDENES DE COMPRA Y ORDENES DE SERVICIO DEL GAMLP POR TIPO DE CONTRATACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `75` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal- Dirección de Licitaciones y Contrataciones
- **Unidad de medida:** (En número y en bolivianos)
- **Última actualización SIT:** `2026-10-14T21:04:55.640Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/datapackage.yaml) y [`data.csv`](../nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En las gestiones 2011 - 2012 los datos han sido actualizados de acuerdo a modificaciones en la clasificación
- Nota 2: La información reflejada en este cuadro es de completa responsabilidad de los funcionarios de las unidades organizacionales encargados de su registro

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c75-contratos-ordenes-de-compra-y-ordenes-de-servicio-del-gamlp-por-tipo-de/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=75&o=c`, API `GET cuadro/75`).
