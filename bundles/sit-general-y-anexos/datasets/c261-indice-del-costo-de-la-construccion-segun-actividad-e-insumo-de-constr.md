---
type: Dataset
title: ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN ACTIVIDAD E INSUMO DE CONSTRUCCIÓN
description: 'MUNICIPIO DE LA PAZ: ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN ACTIVIDAD E INSUMO DE CONSTRUCCIÓN,
  2010 - 2021 (p) ((Junio 2002 = 100)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/datapackage.yaml
  title: Contrato Frictionless Data Package de ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN ACTIVIDAD E INSUMO
    DE CONSTRUCCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=261&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=261
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/datapackage.yaml
    sha256: 54631480025862651f95d1ef872e98da778ea086cf91bbb84337d5ed284776ca
  distributions:
  - path: /nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/data.csv
    sha256: 9d00411702c28e8f880004612b97e1b1b7716cfed8edc582b5579a6bfb6b8f7c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN ACTIVIDAD E INSUMO DE CONSTRUCCIÓN

MUNICIPIO DE LA PAZ: ÍNDICE DEL COSTO DE LA CONSTRUCCIÓN SEGÚN ACTIVIDAD E INSUMO DE CONSTRUCCIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `261` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (Junio 2002 = 100)
- **Última actualización SIT:** `2023-07-21T22:42:49.356Z`
- **Registros extraídos:** 300 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/datapackage.yaml) y [`data.csv`](../nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Un número índice se utiliza para analizar y comparar un conjunto de datos en distintos momentos del tiempo y/ó del espacio. Ejemplo: el Índice General para el 2011 fue de 170,05, quiere decir que los precios de construcción aumentaron en un 70,05% respecto al año 2002.
- (1) Comprende la impermeabilización, instalación de faenas, limpieza y explanación del terreno, perforación de zanjas, relleno común y compactado, cepillado y lustrado de pisos, retiro de escombros y limpieza general.
- (2) Corresponde las maquinarias, herramientas menores y otros insumos (Combustibles y Lubricantes, etc.) que intervienen en las distintas actividades económicas de la construcción.
- (3) En el primer trimestre de 2012 se modifican los datos debido a complementación de las fuentes de información en categorías de ocupación.
- (4) Datos obtenidos hasta marzo de 2021.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c261-indice-del-costo-de-la-construccion-segun-actividad-e-insumo-de-constr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=261&o=c`, API `GET cuadro/261`).
