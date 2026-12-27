---
type: Dataset
title: SISTEMAS INFORMÁTICOS DESARROLLADOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SISTEMAS INFORMÁTICOS DESARROLLADOS, 2010 - 2021
  (p) ((Sistemas informáticos)). Fuente: Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección
  de Tecnologías.'
resource: /nodes/c53-sistemas-informaticos-desarrollados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c53-sistemas-informaticos-desarrollados/datapackage.yaml
  title: Contrato Frictionless Data Package de SISTEMAS INFORMÁTICOS DESARROLLADOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=53&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=53
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c53-sistemas-informaticos-desarrollados/datapackage.yaml
    sha256: 428a8b337f2bc2a210d8b2fc871e1d435ce5288d67e46c207d8794071ecc7544
  distributions:
  - path: /nodes/c53-sistemas-informaticos-desarrollados/data.csv
    sha256: 5384b17716eeb68fa395c5047f833e3acd7839fcc608323d0dd965038b52aaa9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# SISTEMAS INFORMÁTICOS DESARROLLADOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SISTEMAS INFORMÁTICOS DESARROLLADOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `53` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Tecnologías
- **Unidad de medida:** (Sistemas informáticos)
- **Última actualización SIT:** `2026-09-11T20:40:09.620Z`
- **Registros extraídos:** 232 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c53-sistemas-informaticos-desarrollados/datapackage.yaml) y [`data.csv`](../nodes/c53-sistemas-informaticos-desarrollados/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- FUM: Formulario Único Municipal
- PMC: Padrón Municipal de Contribuyente

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c53-sistemas-informaticos-desarrollados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=53&o=c`, API `GET cuadro/53`).
