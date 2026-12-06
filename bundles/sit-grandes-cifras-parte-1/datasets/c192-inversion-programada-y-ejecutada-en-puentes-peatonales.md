---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES PEATONALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES PEATONALES,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Infraestructura Pública.'
resource: /nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES PEATONALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=192&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=192
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/datapackage.yaml
    sha256: 753fcbe5aa1cb1d41a20cbc7da06e10c329bb7f89a15721d2ebfe7e50ce8bc96
  distributions:
  - path: /nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/data.csv
    sha256: 9b2b4f051c46fee4b3f24b3e13c6a7c3b4d4f212aea9fb2b9b486fb06186c322
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES PEATONALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PUENTES PEATONALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `192` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-10T14:26:22.031Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/datapackage.yaml) y [`data.csv`](../nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La inversión 2012, 2013 y 2014 no fueron programadas, mas son requerimientos vecinales a la Máxima Autoridad Ejecutiva (MAE). El monto de ejecución es calculado por el costo de refacción de trabajos (materiales, mano de obra y maquinaria)
- (1) Para la gestión 2016 la Dirección de Puentes e Infraestructuras Especiales, dependiente de la Secretaría Municipal de Infraestructura Pública, no contó con un presupuesto asignado para puentes peatonales
- (2) Durante las gestiones 2017 y 2018 la Dirección de Puentes e Infraestructuras Especiales, dependiente de la Secretaría Municipal de Infraestructura Pública, realizó el Mantenimiento del Puente la Llamita del Macrodistrito Periférica (puente Peatonal y Vehicular) teniendo como fecha de Recepción Definitiva el 23/03/2018
- (3) Durante la gestión 2019 la Dirección de Puentes e Infraestructuras Especiales, dependiente de la Secretaría Municipal de Infraestructura Pública, realizó el Mantenimiento del Puente Yurumani en la comunidad de Zongo. (puente Peatonal y Vehicular)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c192-inversion-programada-y-ejecutada-en-puentes-peatonales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=192&o=c`, API `GET cuadro/192`).
