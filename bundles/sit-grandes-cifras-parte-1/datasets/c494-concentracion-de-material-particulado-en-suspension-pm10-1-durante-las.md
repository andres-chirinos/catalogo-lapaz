---
type: Dataset
title: CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) (1) DURANTE LAS CAMPAÑAS DE SAN JUAN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN
  (PM10) (1) DURANTE LAS CAMPAÑAS DE SAN JUAN, 2010 - 2021 (p) ((En µg/m3)). Fuente: Autoridad Ambiental
  Municipal.'
resource: /nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10)
    (1) DURANTE LAS CAMPAÑAS DE SAN JUAN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=494&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=494
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/datapackage.yaml
    sha256: c2ccf0dce296a7cf41f4ab6c9200aa1e32423d5ca86c7321f094f2c6898793c0
  distributions:
  - path: /nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/data.csv
    sha256: 9abfc463ac4260fd65d26953713b094a7268ccee64cf1616b4975035b8aa2fb9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) (1) DURANTE LAS CAMPAÑAS DE SAN JUAN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) (1) DURANTE LAS CAMPAÑAS DE SAN JUAN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `494` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En µg/m3)
- **Última actualización SIT:** `2026-04-15T13:56:22.713Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/datapackage.yaml) y [`data.csv`](../nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El relevamiento de información en la festividad de San Juan empieza de 12 a.m. del 23 de junio y termina a las 12 a.m. del 24 de junio
- Nota 2: El valor guía anual es 150 microgramos/metro cúbico, según el RMCA y 50 µg/m3 según las guías de calidad del aire de la OMS - Actualización mundial 2005
- Nota 3: En la gestión 2020, no se presentan datos de las laderas este, oeste y sur, debido a las dificultades logísticas que se presentaron con la declaración de cuarentena en todo el territorio nacional
- Nota 4: Para la gestión 2023, no se tienen datos de la estación instalada en tránsito del centro, debido a que el acceso a la estación estaba limitado por la coordinación con los oficiales encargados
- Nota 5: En las gestiones 2024 y 2025, no se recopilaron los datos de la Estación de Cota Cota
- (1) Debido a los resultados de estudios efectuados recientemente gracias a los nuevos equipos que se disponen en la Red MoniCA La Paz, los valores de PM10, fueron corregidos a condiciones estandarizadas de presión y temperatura (25ºC y 1 atm) con carácter retrospectivo para todas las estaciones de monitoreo
- µg/m3: Microgramos por metro cúbico
- TR: Tránsito; CH: Cotahuma; CC: Cota Cota; VF: Villa Fátima
- OMS: Organización Mundial de la Salud
- RMCA: Reglamento en Materia de Contaminación Atmosférica, de la Ley de Medio Ambiente Nº 1333
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c494-concentracion-de-material-particulado-en-suspension-pm10-1-durante-las/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=494&o=c`, API `GET cuadro/494`).
