---
type: Dataset
title: CONTROL DE VECTORES EN DESRATIZACIÓN, DESINSECTACIÓN Y DESINFECCIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTROL DE VECTORES DE LA UNIDAD DE SALUD INTEGRAL
  DE ANIMALES Y ZOONOSIS, 2015-2022 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano
  -Dirección de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis.'
resource: /nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/datapackage.yaml
  title: Contrato Frictionless Data Package de CONTROL DE VECTORES EN DESRATIZACIÓN, DESINSECTACIÓN Y
    DESINFECCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=610&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=610
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/datapackage.yaml
    sha256: 526a6fe0360a5657b0573a189fe794b5fa7f4a4783e2855e4d3adc6671d38b0c
  distributions:
  - path: /nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/data.csv
    sha256: 26a2243c14402bec55aac6a79689fa746f4603d144586d9a1f0c37ca8dfe75d1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONTROL DE VECTORES EN DESRATIZACIÓN, DESINSECTACIÓN Y DESINFECCIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTROL DE VECTORES DE LA UNIDAD DE SALUD INTEGRAL DE ANIMALES Y ZOONOSIS, 2015-2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `610` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:48:18.766Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/datapackage.yaml) y [`data.csv`](../nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Dentro de los procedimientos municipales la Unidad de Salud Integral de Animales y Zoonosis, se efectúa el control de zoonosis provocadas por vectores como los roedores, para el control de la población se efectúa la actividad denominada Desratización con la aplicación de Biológico rodencida especifico para la especie, y en atención a simple solicitud. Así tambien se efectúa la desinfección físico química de ambientes solicitados y desinsectación mediante fumigación.
- (2) Unidades Educativas, mercados, ambientes municipales y plazas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c610-control-de-vectores-en-desratizacion-desinsectacion-y-desinfeccion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=610&o=c`, API `GET cuadro/610`).
