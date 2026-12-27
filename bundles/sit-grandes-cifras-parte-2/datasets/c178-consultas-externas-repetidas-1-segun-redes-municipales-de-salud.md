---
type: Dataset
title: CONSULTAS EXTERNAS REPETIDAS (1) SEGÚN REDES MUNICIPALES DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSULTAS EXTERNAS REPETIDAS (1) SEGÚN REDES MUNICIPALES
  DE SALUD, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/datapackage.yaml
  title: Contrato Frictionless Data Package de CONSULTAS EXTERNAS REPETIDAS (1) SEGÚN REDES MUNICIPALES
    DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=178&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=178
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/datapackage.yaml
    sha256: c53ed67e7735e7a68f51944902bb9f6f6101f09efee8deacb9aefd25ce359009
  distributions:
  - path: /nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/data.csv
    sha256: d80557d8e43e7748cc8cf2ef9adcbe3828475ff88db24e72045010a13fbf014f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONSULTAS EXTERNAS REPETIDAS (1) SEGÚN REDES MUNICIPALES DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONSULTAS EXTERNAS REPETIDAS (1) SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `178` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-26T15:27:28.257Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/datapackage.yaml) y [`data.csv`](../nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Consulta externa repetida es el número de veces que el usuario acude a un establecimiento de salud por un diagnóstico determinado
- (2) El dato de tercer nivel se refiere a la atención brindada en el complejo hospitalario

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c178-consultas-externas-repetidas-1-segun-redes-municipales-de-salud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=178&o=c`, API `GET cuadro/178`).
