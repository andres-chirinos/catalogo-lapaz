---
type: Dataset
title: CASOS INICIADOS EN DEFENSORÍAS DE LA NIÑEZ Y ADOLESCENCIA SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS INICIADOS EN DEFENSORÍAS DE LA NIÑEZ Y ADOLESCENCIA
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de casos)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS INICIADOS EN DEFENSORÍAS DE LA NIÑEZ Y ADOLESCENCIA
    SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=137&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=137
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/datapackage.yaml
    sha256: e23e0bc97e9b9a1fac9c6d1ffea015337636e23b2b041b831678e9fb94b8642a
  distributions:
  - path: /nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/data.csv
    sha256: 66d90bef772c15edc4ee2dde335fbe2ac5ec31372c63fbbb94409b1c83d7ad6e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS INICIADOS EN DEFENSORÍAS DE LA NIÑEZ Y ADOLESCENCIA SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS INICIADOS EN DEFENSORÍAS DE LA NIÑEZ Y ADOLESCENCIA SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `137` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2026-09-10T15:22:08.239Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/datapackage.yaml) y [`data.csv`](../nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c137-casos-iniciados-en-defensorias-de-la-ninez-y-adolescencia-segun-macrod/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=137&o=c`, API `GET cuadro/137`).
