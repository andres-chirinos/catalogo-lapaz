---
type: Dataset
title: INFRAESTRUCTURAS POLICIALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INFRAESTRUCTURAS POLICIALES, 2010 - 2022 ((Número
  total de edificaciones)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección
  de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c450-infraestructuras-policiales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c450-infraestructuras-policiales/datapackage.yaml
  title: Contrato Frictionless Data Package de INFRAESTRUCTURAS POLICIALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=450&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=450
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c450-infraestructuras-policiales/datapackage.yaml
    sha256: 615cc9a64a06db6069edff7b0d7fa181eb929e52bcbcfa13f31d7309dee7d118
  distributions:
  - path: /nodes/c450-infraestructuras-policiales/data.csv
    sha256: f4685ceed52e42b5f6df4dc62569a894cfbfa6bc394067a76e0c5d9be24d14ac
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INFRAESTRUCTURAS POLICIALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INFRAESTRUCTURAS POLICIALES, 2010 - 2022.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `450` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (Número total de edificaciones)
- **Última actualización SIT:** `2026-09-04T15:15:48.633Z`
- **Registros extraídos:** 208 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c450-infraestructuras-policiales/datapackage.yaml) y [`data.csv`](../nodes/c450-infraestructuras-policiales/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c450-infraestructuras-policiales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=450&o=c`, API `GET cuadro/450`).
