---
type: Dataset
title: ROMPEMUELLES (MEZCLA ASFÁLTICA Y PINTADO BASE) PARA VÍAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ROMPEMUELLES (MEZCLA ASFÁLTICA Y PINTADO BASE) PARA
  VÍAS SEGÚN MACRODISTRITO, 2012 - 2021 (p) ((En metros lineales)). Fuente: Secretaría Municipal de Infraestructura
  Pública - Dirección de Mantenimiento.'
resource: /nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/datapackage.yaml
  title: Contrato Frictionless Data Package de ROMPEMUELLES (MEZCLA ASFÁLTICA Y PINTADO BASE) PARA VÍAS
    SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=207&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=207
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/datapackage.yaml
    sha256: 93f0b487130dcb324995b7fbb00a348303d4aa0f1eab2ce53c578fb7a5800550
  distributions:
  - path: /nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/data.csv
    sha256: 5850e93ba830b2f2a1bdfc174a1e465c01fbbb365ed5470a77288bdbc44bd800
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# ROMPEMUELLES (MEZCLA ASFÁLTICA Y PINTADO BASE) PARA VÍAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ROMPEMUELLES (MEZCLA ASFÁLTICA Y PINTADO BASE) PARA VÍAS SEGÚN MACRODISTRITO, 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `207` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-10-30T13:14:32.298Z`
- **Registros extraídos:** 98 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/datapackage.yaml) y [`data.csv`](../nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Ítem no se encontraba habilitado en las gestiones 2023, 2024 y 2025.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c207-rompemuelles-mezcla-asfaltica-y-pintado-base-para-vias-segun-macrodist/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=207&o=c`, API `GET cuadro/207`).
