---
type: Dataset
title: ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO,
  2000 - 2021 (p) ((En metros cuadrados)). Fuente: Empresa Municipal de Asfaltos y Vías.'
resource: /nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=562&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=562
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml
    sha256: c15947c16a13d7a6ba151e5bfc28309a7b4e0980209ce7d7524ff9686ed91582
  distributions:
  - path: /nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/data.csv
    sha256: c66788c47fc8d63ebbe6534a832543a1abdf37144cc815e608f252938631324c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO, 2000 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `562` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Asfaltos y Vías
- **Unidad de medida:** (En metros cuadrados)
- **Última actualización SIT:** `2026-11-10T14:33:01.483Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La presente certificación corresponde a la información detallada en la gestión 2025, en el entendido que la información anterior a la mencionada gestión, fue validada con certificaciones, informes y con las autoridades correspondientes, en su momento dado
- (1) Refiere a aquellas intervenciones que corresponden a las áreas que se encuentran entre dos o más macrodistritos
- (2) Se añade el Macrodistrito Hampaturi en relación a la ejecución realizada en la gestión 2024 y reportada por la Gerencia Técnica
- n.a.: No aplica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c562-asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=562&o=c`, API `GET cuadro/562`).
