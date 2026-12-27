---
type: Dataset
title: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN MACRODISTRITO POR GRUPO DE EDAD DE
  LA VÍCTIMA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES
  SEGÚN MACRODISTRITO POR GRUPO DE EDAD DE LA VÍCTIMA, 2010 - 2021 (p) ((En número)). Fuente: Secretaria
  Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN
    MACRODISTRITO POR GRUPO DE EDAD DE LA VÍCTIMA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=130&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=130
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml
    sha256: 6e3c0a30476bf62ab655a0b39e6aa91ff1852ad5802a7dec204c0f0ef4618f47
  distributions:
  - path: /nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/data.csv
    sha256: 5e71ce4589654315847e8a8c6e28ffd37e9cc8a4db3b656175e4ba0682f57ad0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN MACRODISTRITO POR GRUPO DE EDAD DE LA VÍCTIMA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REGISTRADOS EN LOS SERVICIOS LEGALES INTEGRALES SEGÚN MACRODISTRITO POR GRUPO DE EDAD DE LA VÍCTIMA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `130` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T14:57:22.066Z`
- **Registros extraídos:** 155 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml) y [`data.csv`](../nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La Línea 156, realiza las acciones inmediatas, posteriormente los casos son derivados a las Plataformas Macrodistritales que correspondan

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c130-casos-registrados-en-los-servicios-legales-integrales-segun-macrodistr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=130&o=c`, API `GET cuadro/130`).
