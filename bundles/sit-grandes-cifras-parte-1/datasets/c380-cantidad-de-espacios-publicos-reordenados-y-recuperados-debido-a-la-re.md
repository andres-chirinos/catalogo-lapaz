---
type: Dataset
title: CANTIDAD DE ESPACIOS PÚBLICOS REORDENADOS Y RECUPERADOS DEBIDO A LA REUBICACIÓN DE PUESTOS DE VENTA,
  SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE ESPACIOS PÚBLICOS REORDENADOS Y RECUPERADOS
  DEBIDO A LA REUBICACIÓN DE PUESTOS DE VENTA, SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En metros cuadrados)).
  Fuente: Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad.'
resource: /nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE ESPACIOS PÚBLICOS REORDENADOS Y RECUPERADOS
    DEBIDO A LA REUBICACIÓN DE PUESTOS DE VENTA, SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=380&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=380
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/datapackage.yaml
    sha256: 28c4e763e3e2f2434f2fb1038ec141fbc24ed4e254541f3bf45067df88018ea3
  distributions:
  - path: /nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/data.csv
    sha256: b40c8af82de9164c8747b93e2e47b927fbb3fb13eea28137671dfef38b2ee338
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE ESPACIOS PÚBLICOS REORDENADOS Y RECUPERADOS DEBIDO A LA REUBICACIÓN DE PUESTOS DE VENTA, SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE ESPACIOS PÚBLICOS REORDENADOS Y RECUPERADOS DEBIDO A LA REUBICACIÓN DE PUESTOS DE VENTA, SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `380` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En metros cuadrados)
- **Última actualización SIT:** `2026-09-08T21:01:15.099Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/datapackage.yaml) y [`data.csv`](../nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El ingreso de puestos de venta al Pasaje Marina Núñez del Prado y el ingreso de gremiales al Nuevo Mercado Lanza representaron índices altos en las respectivas gestiones, por lo que, existen cada vez menos espacios a recuperar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c380-cantidad-de-espacios-publicos-reordenados-y-recuperados-debido-a-la-re/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=380&o=c`, API `GET cuadro/380`).
