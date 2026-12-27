---
type: Dataset
title: INSTALACIÓN DE NUEVOS POSTES DE ALUMBRADO PÚBLICO (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTALACIÓN DE NUEVOS POSTES DE ALUMBRADO PÚBLICO
  (1), 2010 - 2021 (p) ((En número de instalaciones)). Fuente: Secretaría Municipal de Infraestructura
  Pública - Dirección de Mantenimiento.'
resource: /nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTALACIÓN DE NUEVOS POSTES DE ALUMBRADO PÚBLICO (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=198&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=198
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/datapackage.yaml
    sha256: 47ba7e20276215021187c63a9962682102940f4f99479e7499a56e2d549f704e
  distributions:
  - path: /nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/data.csv
    sha256: 5a39d24941ae282f0123b2a6646c7227d4ae92344a898187bbe58822e07088c1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSTALACIÓN DE NUEVOS POSTES DE ALUMBRADO PÚBLICO (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTALACIÓN DE NUEVOS POSTES DE ALUMBRADO PÚBLICO (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `198` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de instalaciones)
- **Última actualización SIT:** `2026-10-29T20:09:48.073Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/datapackage.yaml) y [`data.csv`](../nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se refiere al emplazamiento de postes de alumbrado público en la ciudad de La Paz
- (2) A partir de la gestión 2024 la instalación de nuevos postes para el servicio de alumbrado público es solo competencia de la Unidad de Servicios Eléctricos y Semaforización de la Dirección de Mantenimiento de la Secretaría Municipal de Infraestructura Pública, quedando fuera de esta acción las nueve (9) Subalcaldías

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c198-instalacion-de-nuevos-postes-de-alumbrado-publico-1/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=198&o=c`, API `GET cuadro/198`).
