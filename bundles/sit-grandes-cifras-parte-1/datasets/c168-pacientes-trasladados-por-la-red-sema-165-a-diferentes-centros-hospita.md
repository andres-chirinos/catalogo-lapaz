---
type: Dataset
title: PACIENTES TRASLADADOS POR LA RED SEMA 165 A DIFERENTES CENTROS HOSPITALARIOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PACIENTES TRASLADADOS POR LA RED SEMA 165 A DIFERENTES
  CENTROS HOSPITALARIOS, 2010 - 2021 (p) ((En número y porcentaje)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/datapackage.yaml
  title: Contrato Frictionless Data Package de PACIENTES TRASLADADOS POR LA RED SEMA 165 A DIFERENTES
    CENTROS HOSPITALARIOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=168&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=168
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/datapackage.yaml
    sha256: 00056442a6971b16bf312530aefbc01c72d9cffd73539945e21e5b1bcefcbe5f
  distributions:
  - path: /nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/data.csv
    sha256: 9e0682365682127c9bce836b3e5cc17b6408eb7f4624c92f1ee513e188beeb98
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PACIENTES TRASLADADOS POR LA RED SEMA 165 A DIFERENTES CENTROS HOSPITALARIOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PACIENTES TRASLADADOS POR LA RED SEMA 165 A DIFERENTES CENTROS HOSPITALARIOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `168` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-09-07T13:25:52.718Z`
- **Registros extraídos:** 992 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/datapackage.yaml) y [`data.csv`](../nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2017 se incluyen a los Hospitales de 2º Nivel La Portada y Cotahuma de reciente creación
- IGBJ: Instituto Gastroenterológico Boliviano Japonés
- INO: Instituto Nacional de Oftalmología
- SEMA: Servicio Municipal de Ambulancia

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c168-pacientes-trasladados-por-la-red-sema-165-a-diferentes-centros-hospita/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=168&o=c`, API `GET cuadro/168`).
