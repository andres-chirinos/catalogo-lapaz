---
type: Dataset
title: DECLARATORIAS, RECONOCIMIENTOS, DECLARATORIA DE HIJO PREDILECTO, DISTINCIONES Y CONDECORACIONES
  A CIUDADANOS NOTABLES O INSTITUCIONES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECLARATORIAS, RECONOCIMIENTOS, DECLARATORIA DE HIJO
  PREDILECTO, DISTINCIONES Y CONDECORACIONES A CIUDADANOS NOTABLES O INSTITUCIONES, 2010 - 2021 (p) ((En
  número)). Fuente: Despacho Alcalde Municipal - Unidad de Gabinete.'
resource: /nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/datapackage.yaml
  title: Contrato Frictionless Data Package de DECLARATORIAS, RECONOCIMIENTOS, DECLARATORIA DE HIJO PREDILECTO,
    DISTINCIONES Y CONDECORACIONES A CIUDADANOS NOTABLES O INSTITUCIONES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=3&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=3
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/datapackage.yaml
    sha256: ccbc9dca64e14a703ecaad041e02f742dd4e51ccaff1b24ce1f3ba6ff38ae222
  distributions:
  - path: /nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/data.csv
    sha256: 5987e5b49210393f5376c38c661d9f4cfb766884507dc838bbd31c44c125813c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DECLARATORIAS, RECONOCIMIENTOS, DECLARATORIA DE HIJO PREDILECTO, DISTINCIONES Y CONDECORACIONES A CIUDADANOS NOTABLES O INSTITUCIONES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECLARATORIAS, RECONOCIMIENTOS, DECLARATORIA DE HIJO PREDILECTO, DISTINCIONES Y CONDECORACIONES A CIUDADANOS NOTABLES O INSTITUCIONES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `3` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Unidad de Gabinete
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-26T21:56:45.667Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/datapackage.yaml) y [`data.csv`](../nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para la gestión 2021, se otorgó la Declaratoría de Hijo Acogido

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c3-declaratorias-reconocimientos-declaratoria-de-hijo-predilecto-distincion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=3&o=c`, API `GET cuadro/3`).
