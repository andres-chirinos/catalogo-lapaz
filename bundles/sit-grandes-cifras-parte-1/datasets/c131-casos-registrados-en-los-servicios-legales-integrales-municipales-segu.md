---
type: Dataset
title: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES MUNICIPALES SEGÚN MACRODISTRITO Y PARENTESCO
  CON EL AGRESOR
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES
  MUNICIPALES SEGÚN MACRODISTRITO Y PARENTESCO CON EL AGRESOR, 2010 - 2021 (p) ((En número)). Fuente:
  Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría
  Municipal.'
resource: /nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES MUNICIPALES
    SEGÚN MACRODISTRITO Y PARENTESCO CON EL AGRESOR
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=131&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=131
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/datapackage.yaml
    sha256: 8a7531c123dda3980d0058b53181b31ac8639f29d5ffa73a7fd7c1adf087de2c
  distributions:
  - path: /nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/data.csv
    sha256: 8775c4e9f5ef3dcf1bb7d0d10b7208c0ec11e282a647178a2193162fd19baf31
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES MUNICIPALES SEGÚN MACRODISTRITO Y PARENTESCO CON EL AGRESOR

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES MUNICIPALES SEGÚN MACRODISTRITO Y PARENTESCO CON EL AGRESOR, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `131` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T14:58:26.112Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/datapackage.yaml) y [`data.csv`](../nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c131-casos-registrados-en-los-servicios-legales-integrales-municipales-segu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=131&o=c`, API `GET cuadro/131`).
