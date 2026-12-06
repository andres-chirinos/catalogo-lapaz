---
type: Dataset
title: GASTOS DE ADMINISTRACIÓN E INVERSIÓN EJECUTADOS LA AGENCIA POR EL BIEN COMÚN, SEGÚN FUENTE DE FINANCIAMIENTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE ADMINISTRACIÓN E INVERSIÓN EJECUTADOS POR
  EL PROGRAMA BARRIOS DE VERDAD Y DE MIL COLORES SEGÚN FUENTE DE FINANCIAMIENTO, 2005 - 2021 (p) ((En
  bolivianos)). Fuente: Secretaría Municipal de Infraestructura Pública.'
resource: /nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/datapackage.yaml
  title: Contrato Frictionless Data Package de GASTOS DE ADMINISTRACIÓN E INVERSIÓN EJECUTADOS LA AGENCIA
    POR EL BIEN COMÚN, SEGÚN FUENTE DE FINANCIAMIENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=189&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=189
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/datapackage.yaml
    sha256: 4015abb2df887cfe1b525dd58ff7921c6af829515aa733fdd45e0dd6b5f66db8
  distributions:
  - path: /nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/data.csv
    sha256: 6539880f4241f2164a3de4b2628e805b331bdddd3e90cb5264803fa922ec6143
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2005-01-01'
      end: '2025-12-31'
---

# GASTOS DE ADMINISTRACIÓN E INVERSIÓN EJECUTADOS LA AGENCIA POR EL BIEN COMÚN, SEGÚN FUENTE DE FINANCIAMIENTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE ADMINISTRACIÓN E INVERSIÓN EJECUTADOS POR EL PROGRAMA BARRIOS DE VERDAD Y DE MIL COLORES SEGÚN FUENTE DE FINANCIAMIENTO, 2005 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `189` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-09T21:41:38.302Z`
- **Registros extraídos:** 63 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/datapackage.yaml) y [`data.csv`](../nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2025 la Agencia por el Bien Común se incorpora a la estructura organizacional de la Secretaría Municipal de Infraestructura Pública, integrándose sus funciones a las competencias de dicha Secretaría

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c189-gastos-de-administracion-e-inversion-ejecutados-la-agencia-por-el-bien/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=189&o=c`, API `GET cuadro/189`).
