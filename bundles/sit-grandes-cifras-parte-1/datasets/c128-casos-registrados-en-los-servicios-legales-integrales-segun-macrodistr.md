---
type: Dataset
title: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano
  -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN
    MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=128&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=128
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml
    sha256: 489192fb6624d42e00e871cb3ff08f43376a5fa034c02120c624abc31396d71e
  distributions:
  - path: /nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/data.csv
    sha256: d8a15a6cbb725fe762b85ba7a44ea736a6cc45720e979e63dc9349d2b0b5b312
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `128` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-22T19:42:23.432Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml) y [`data.csv`](../nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2008, los Servicios Legales Integrales Municipales (SLIMs) y las Defensorías de la Niñez y la Adolescencia (DNAs) pasan a conformar las Plataformas de Atención Integral a la Familia

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c128-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=128&o=c`, API `GET cuadro/128`).
