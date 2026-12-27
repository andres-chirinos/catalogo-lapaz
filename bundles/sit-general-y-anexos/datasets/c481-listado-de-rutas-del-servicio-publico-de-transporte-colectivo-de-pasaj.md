---
type: Dataset
title: LISTADO DE RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE COLECTIVO DE PASAJEROS SEGÚN TIPO DE RUTA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE
  COLECTIVO DE PASAJEROS SEGÚN TIPO DE RUTA, 2021 (p) ((Rutas del Servicio Público de Transporte Colectivo
  de Pasajeros)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación
  y Regulación de la Movilidad.'
resource: /nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE COLECTIVO
    DE PASAJEROS SEGÚN TIPO DE RUTA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=481&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=481
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/datapackage.yaml
    sha256: 9e0db6100fc0f38093f793a588265caccb8e246b5bbf9d891893aeb2da184c4f
  distributions:
  - path: /nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/data.csv
    sha256: 58d4b0883cc4c2c43dce8812e660ab32723941bfca62279e7ee56a7c2e6ae9e2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE COLECTIVO DE PASAJEROS SEGÚN TIPO DE RUTA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE COLECTIVO DE PASAJEROS SEGÚN TIPO DE RUTA, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `481` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** (Rutas del Servicio Público de Transporte Colectivo de Pasajeros)
- **Última actualización SIT:** `2026-09-11T20:59:14.611Z`
- **Registros extraídos:** 2977 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/datapackage.yaml) y [`data.csv`](../nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- TRUFI: Taxi de Ruta Fija

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c481-listado-de-rutas-del-servicio-publico-de-transporte-colectivo-de-pasaj/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=481&o=c`, API `GET cuadro/481`).
