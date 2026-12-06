---
type: Dataset
title: RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS DEL CONSUMO DE ALIMENTO COMPLEMENTARIO
  ESCOLAR PARA RECICLAJE
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS
  DEL CONSUMO DE ALIMENTO COMPLEMENTARIO ESCOLAR PARA RECICLAJE, 2015 - 2021 (p) ((En kilogramos)). Fuente:
  Autoridad Ambiental Municipal.'
resource: /nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS
    DEL CONSUMO DE ALIMENTO COMPLEMENTARIO ESCOLAR PARA RECICLAJE
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=487&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=487
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/datapackage.yaml
    sha256: 106b36982af6e0198df7575d53035f5c5332f2bcf3c6c2a29499b4b53030d876
  distributions:
  - path: /nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/data.csv
    sha256: e740def2c4c02ca93ddd68ba50921a0ff60e542c36f19a21546298d77065e3e3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS DEL CONSUMO DE ALIMENTO COMPLEMENTARIO ESCOLAR PARA RECICLAJE

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS RECICLABLES RECUPERADOS DE UNIDADES EDUCATIVAS DEL CONSUMO DE ALIMENTO COMPLEMENTARIO ESCOLAR PARA RECICLAJE, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `487` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En kilogramos)
- **Última actualización SIT:** `2026-09-11T23:20:20.761Z`
- **Registros extraídos:** 77 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/datapackage.yaml) y [`data.csv`](../nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Debido a la emergencia sanitaria, se paralizó el año escolar durante la gestión 2020 por lo que no se pudo recolectar una mayor cantidad de residuos reciclables, por el mismo tema en la gestión 2021 se realizaron clases virtuales por lo que no se llevó adelante una recolección de residuos reciclables de unidades educativas
- Nota 2: El programa Escuelas Sustentables dependiente del despacho de la Secretaria Municipal de Gestión Ambiental y Energías Renovables, se consolidó en la gestión 2022 por lo que no se cuentan con datos para esa gestión
- Nota 3: Las cantidades de residuos incluyen principalmente papel, cartón, botellas pet, bolsas de leche y nylon
- (1) Desde la gestión 2015, la Secretaría Municipal de Gestión Ambiental ahora Secretaría Municipal de Gestión Ambiental y Energías Renovables coordina la recolección de residuos reciclables generados en el desayuno escolar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c487-residuos-reciclables-recuperados-de-unidades-educativas-del-consumo-de/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=487&o=c`, API `GET cuadro/487`).
