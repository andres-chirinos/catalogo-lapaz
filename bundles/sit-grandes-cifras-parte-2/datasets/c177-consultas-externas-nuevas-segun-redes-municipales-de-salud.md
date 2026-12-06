---
type: Dataset
title: CONSULTAS EXTERNAS NUEVAS SEGÚN REDES MUNICIPALES DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSULTAS EXTERNAS NUEVAS SEGÚN REDES MUNICIPALES
  DE SALUD, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/datapackage.yaml
  title: Contrato Frictionless Data Package de CONSULTAS EXTERNAS NUEVAS SEGÚN REDES MUNICIPALES DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=177&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=177
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/datapackage.yaml
    sha256: 8f124a20070ddc7f88e26e528db18b44838c630c0ca5ce1563283947afd580f6
  distributions:
  - path: /nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/data.csv
    sha256: fa7047fe437ba7088978d442f845eb138ce57d0e4730c7f414cd40b200a6df03
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONSULTAS EXTERNAS NUEVAS SEGÚN REDES MUNICIPALES DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSULTAS EXTERNAS NUEVAS SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `177` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-26T15:25:39.158Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/datapackage.yaml) y [`data.csv`](../nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c177-consultas-externas-nuevas-segun-redes-municipales-de-salud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=177&o=c`, API `GET cuadro/177`).
