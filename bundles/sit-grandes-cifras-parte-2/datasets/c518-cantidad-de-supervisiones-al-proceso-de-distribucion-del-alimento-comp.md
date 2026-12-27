---
type: Dataset
title: CANTIDAD DE SUPERVISIONES AL PROCESO DE DISTRIBUCIÓN DEL ALIMENTO COMPLEMENTARIO ESCOLAR EN EL
  ÁREA RURAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE SUPERVISIONES AL PROCESO DE DISTRIBUCIÓN
  DEL ALIMENTO COMPLEMENTARIO ESCOLAR EN EL ÁREA RURAL, 2010 - 2021 (p) ((En número de veces)). Fuente:
  Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE SUPERVISIONES AL PROCESO DE DISTRIBUCIÓN DEL
    ALIMENTO COMPLEMENTARIO ESCOLAR EN EL ÁREA RURAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=518&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=518
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/datapackage.yaml
    sha256: 3443211ae1cc27397b9684106743e7f3c3d4d42bba8dbe66dd780a36f6dae399
  distributions:
  - path: /nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/data.csv
    sha256: 04a4500e7f3ee941f98720a19362fb8d4d13ced2992ed96a42e24cee4a067f41
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE SUPERVISIONES AL PROCESO DE DISTRIBUCIÓN DEL ALIMENTO COMPLEMENTARIO ESCOLAR EN EL ÁREA RURAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE SUPERVISIONES AL PROCESO DE DISTRIBUCIÓN DEL ALIMENTO COMPLEMENTARIO ESCOLAR EN EL ÁREA RURAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `518` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En número de veces)
- **Última actualización SIT:** `2026-10-14T21:19:20.298Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/datapackage.yaml) y [`data.csv`](../nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La supervisión se realiza de acuerdo a la cobertura que ejecuta cada empresa
- Nota 2: El contrato con la proveedora LACTEOSBOL en las gestiones 2017- 2018 no incluye el ingreso a las áreas rurales
- Nota 3: En la gestión 2019, los meses de octubre y noviembre surgieron conflictos sociales que interrumpieron los ingresos al área rural
- Nota 4: En la gestión 2020, solo se realizó entrega a los Centros Educativos hasta el 13 de marzo debido a la suspensión nacional de las labores escolares por el COVID-19
- Nota 5: En la gestión 2020, el ingreso al área rural se encuentra definida por la UNACE según los menús cíclicos establecidos
- Nota 6: Debido a la pandemia por el COVID-19 en la gestión 2021 no se generó ningún contrato para la provisión de Alimento Complementario Escolar
- Nota 7: Huacallani, se encuentra en el área rural del Macrodistrito Sur (detrás de la Muela del Diablo)
- Nota 8: El número de ingresos al área rural y su frecuencia están en función a coordinaciones con los núcleos de cada Centro Educativo
- Nota 9: Para la gestión 2021 no se suscribieron contratos debido a la pandemia
- LACTEOSBOL: Empresa Pública Nacional Estratégica Lácteos de Bolivia
- UNACE: Unidad de Alimentación Complementaria Escolar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c518-cantidad-de-supervisiones-al-proceso-de-distribucion-del-alimento-comp/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=518&o=c`, API `GET cuadro/518`).
