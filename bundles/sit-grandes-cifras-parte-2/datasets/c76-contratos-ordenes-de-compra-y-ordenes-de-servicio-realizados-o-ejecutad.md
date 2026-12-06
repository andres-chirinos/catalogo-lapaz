---
type: Dataset
title: CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO REALIZADOS O EJECUTADOS SEGÚN ÁREA Y TIPO DE
  CONTRATACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTRATOS, ÓRDENES DE COMPRA Y ORDENES DE SERVICIO
  REALIZADOS O EJECUTADOS SEGÚN ÁREA Y TIPO DE CONTRATACIÓN, 2010 - 2021 (p) ((En número y en bolivianos)).
  Fuente: Secretaría Ejecutiva Municipal - Dirección de Licitaciones y Contrataciones.'
resource: /nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/datapackage.yaml
  title: Contrato Frictionless Data Package de CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO REALIZADOS
    O EJECUTADOS SEGÚN ÁREA Y TIPO DE CONTRATACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=76&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=76
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/datapackage.yaml
    sha256: 1b78f8daccefd38a12eaa8f0750a66dd46b53ba178ca1d3e968ca52abf2dae17
  distributions:
  - path: /nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/data.csv
    sha256: b26a2aa929e3ee25ae4f2f215f07b6e8824c30ec0936acbd0fc5c5da5df5b9c5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONTRATOS, ÓRDENES DE COMPRA Y ÓRDENES DE SERVICIO REALIZADOS O EJECUTADOS SEGÚN ÁREA Y TIPO DE CONTRATACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTRATOS, ÓRDENES DE COMPRA Y ORDENES DE SERVICIO REALIZADOS O EJECUTADOS SEGÚN ÁREA Y TIPO DE CONTRATACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `76` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Licitaciones y Contrataciones
- **Unidad de medida:** (En número y en bolivianos)
- **Última actualización SIT:** `2026-10-14T23:11:42.995Z`
- **Registros extraídos:** 560 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/datapackage.yaml) y [`data.csv`](../nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En las gestiones 2011 - 2012 los datos están actualizados de acuerdo a modificaciones en la clasificación. Es importante mencionar que los Hospitales Municipales se encuentran dentro de la categoría de Varias Secretaría (Ex Oficialías) por su relación de dependencia con la Secretaría Municipal de Salud Integral y Deportes
- Nota 2: La información reflejada en este cuadro es de completa responsabilidad de los funcionarios de las unidades organizacionales encargados de su registro
- Nota 3: A partir del 2015, el Concejo Municipal tiene Unidad Administrativa independiente del Ejecutivo Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c76-contratos-ordenes-de-compra-y-ordenes-de-servicio-realizados-o-ejecutad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=76&o=c`, API `GET cuadro/76`).
