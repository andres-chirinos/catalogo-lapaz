---
type: Dataset
title: MANTENIMIENTO DE LUMINARIAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MANTENIMIENTO DE LUMINARIAS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección de
  Mantenimiento.'
resource: /nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de MANTENIMIENTO DE LUMINARIAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=199&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=199
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml
    sha256: 7740ed63de62c2dc3b8a255a1cc1e7a09d144a09d1bd7d7258d677f6eb76bd68
  distributions:
  - path: /nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/data.csv
    sha256: 1460f06b7b8d59fb1c8f4721d1305e8299feb3831c059adee6a39c34d01628ec
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MANTENIMIENTO DE LUMINARIAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MANTENIMIENTO DE LUMINARIAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `199` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-29T20:10:20.408Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El mantenimiento de luminarias consiste en el control continuo para el buen funcionamiento de cada uno de los 5 componentes que conforman el sistema de luminaria (balasto, foto control, ignitor, condensador y lámpara)
- Nota 2: Mantenimiento correctivo refiere a las operaciones que son asignadas cotidianamente, por ejemplo estas operaciones se presentan a través de llamadas de emergencia a la línea gratuita 155 (Opción 5)
- Nota 3: Mantenimiento preventivo refiere a la programación y ejecución anual de operaciones en todos los macrodistritos
- Nota 4: Las intervenciones fueron realizadas en puntos de Iluminación (PI)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c199-mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=199&o=c`, API `GET cuadro/199`).
