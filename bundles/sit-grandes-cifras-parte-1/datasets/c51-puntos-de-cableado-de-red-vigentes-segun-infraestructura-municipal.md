---
type: Dataset
title: PUNTOS DE CABLEADO DE RED VIGENTES SEGÚN INFRAESTRUCTURA MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUNTOS DE CABLEADO DE RED VIGENTES SEGÚN INFRAESTRUCTURA
  MUNICIPAL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Ejecutiva Municipal de Gestión Eficiente
  - Dirección de Tecnologías.'
resource: /nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/datapackage.yaml
  title: Contrato Frictionless Data Package de PUNTOS DE CABLEADO DE RED VIGENTES SEGÚN INFRAESTRUCTURA
    MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=51&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=51
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/datapackage.yaml
    sha256: d34fb0522a7ec5cde18592bec8759816f3aea09d4220982349efdae3a8c53712
  distributions:
  - path: /nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/data.csv
    sha256: a8937e414881521efe38146c6fb28411bfa994499eeb5b9a221f93d22651bdf7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PUNTOS DE CABLEADO DE RED VIGENTES SEGÚN INFRAESTRUCTURA MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUNTOS DE CABLEADO DE RED VIGENTES SEGÚN INFRAESTRUCTURA MUNICIPAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `51` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Tecnologías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T12:21:28.975Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/datapackage.yaml) y [`data.csv`](../nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El personal del Edifico Dante fue reubicado en el Edificio 10 , Edificio Espra y Edificio Avenida (Finalizó el contrato de alquiler con el Edificio Dante)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c51-puntos-de-cableado-de-red-vigentes-segun-infraestructura-municipal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=51&o=c`, API `GET cuadro/51`).
