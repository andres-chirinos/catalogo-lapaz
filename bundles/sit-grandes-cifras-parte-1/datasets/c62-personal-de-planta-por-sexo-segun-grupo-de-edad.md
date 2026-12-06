---
type: Dataset
title: PERSONAL DE PLANTA POR SEXO SEGÚN GRUPO DE EDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL DE PLANTA POR SEXO SEGÚN GRUPO DE EDAD,
  2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Administración y Finanzas - Dirección
  de Gestión de Recursos Humanos.'
resource: /nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAL DE PLANTA POR SEXO SEGÚN GRUPO DE EDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=62&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=62
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/datapackage.yaml
    sha256: 4b05497011488ec50dac905ea9495b8cef78dd4f2d608e8c6ae4057c7bfbb0aa
  distributions:
  - path: /nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/data.csv
    sha256: f68be2cb3866e7eb123e8f1076e9b81ab34fe0a91eb1de34e965347c790883b0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAL DE PLANTA POR SEXO SEGÚN GRUPO DE EDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL DE PLANTA POR SEXO SEGÚN GRUPO DE EDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `62` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T23:29:15.316Z`
- **Registros extraídos:** 224 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/datapackage.yaml) y [`data.csv`](../nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c62-personal-de-planta-por-sexo-segun-grupo-de-edad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=62&o=c`, API `GET cuadro/62`).
