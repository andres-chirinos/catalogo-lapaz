---
type: Dataset
title: CAMPAÑAS PARA EL CUIDADO DEL MEDIO AMBIENTE LLEVADAS A CABO POR EL VOLUNTARIADO AMBIENTAL MUNICIPAL
  SEGÚN TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPAÑAS PARA EL CUIDADO DEL MEDIO AMBIENTE LLEVADAS
  A CABO POR EL VOLUNTARIADO AMBIENTAL MUNICIPAL SEGÚN TIPO, 2010 - 2021 (p) ((En número)). Fuente: Autoridad
  Ambiental Municipal.'
resource: /nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPAÑAS PARA EL CUIDADO DEL MEDIO AMBIENTE LLEVADAS A
    CABO POR EL VOLUNTARIADO AMBIENTAL MUNICIPAL SEGÚN TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=484&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=484
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/datapackage.yaml
    sha256: db4cb3f23a3abd3311569c4e024178336bac7c5bde4b40c8cf36d70d14bc8a2d
  distributions:
  - path: /nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/data.csv
    sha256: b3187a9afb6648846860e03c50e074a6b810a511a9d852a0c3c82228d58a5ede
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMPAÑAS PARA EL CUIDADO DEL MEDIO AMBIENTE LLEVADAS A CABO POR EL VOLUNTARIADO AMBIENTAL MUNICIPAL SEGÚN TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPAÑAS PARA EL CUIDADO DEL MEDIO AMBIENTE LLEVADAS A CABO POR EL VOLUNTARIADO AMBIENTAL MUNICIPAL SEGÚN TIPO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `484` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T23:50:35.005Z`
- **Registros extraídos:** 224 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/datapackage.yaml) y [`data.csv`](../nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de Julio de 2015, la Dirección de Gestión Ambiental se convierte en Secretaría Municipal de Gestión Ambiental - SMGA y el Voluntariado Ambiental Municipal pasa a depender directamente de Despacho
- Nota 2: Debido a la emergencia sanitaria, no se contó con el apoyo del VAM a fin de resguardar y garantizar la salud de los voluntarios
- Nota 3: Las actividades de 2023 para control ambiental incluyen: Monitoreo y control de calidad fisicoquímica de cuerpos de agua, Evaluación de parámetros contaminantes atmosféricos y Operativos de control de contaminación acústica
- (1) El mes de septiembre de la gestión 2011, se crea el Voluntariado Ambiental, dependiente de la Dirección de Gestión Ambiental
- (2) "Educación Ambiental" fue un programa que se implementó para las gestiones 2000 hasta el 2002, se descontinuó por falta de recursos hasta el 2010, orientando nuevamente a estas campañas de educación
- (3) Escuela Amiga es un programa de la Dirección Municipal de Educación, en el cual una de sus líneas fue la educación ambiental (principalmente temas relacionados a forestación). Para la gestión 2009, se estableció una alianza con la Organización Panamericana de la Salud, por lo que el nombre del programa cambió a Escuela Promotora Amiga, realizándose capacitaciones en temas de forestación
- (4) Día de la No Bocina, es una campaña de sensibilización en conmemoración al “Día Internacional de la concienciación sobre el Ruido”, con la finalidad de concienciar a la población paceña acerca de las consecuencias en la salud tanto física como mental por el uso indiscriminado de la bocina
- DIADESOL: Día de la Solidaridad

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c484-campanas-para-el-cuidado-del-medio-ambiente-llevadas-a-cabo-por-el-vol/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=484&o=c`, API `GET cuadro/484`).
