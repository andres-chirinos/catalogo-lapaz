---
type: Dataset
title: SEGUIMIENTO Y MONITOREO NUTRICIONAL ANUAL EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL
description: 'SEGUIMIENTO Y MONITOREO NUTRICIONAL ANUAL EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO
  INFANTIL ((En número de niños/as asistentes)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral.'
resource: /nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/datapackage.yaml
  title: Contrato Frictionless Data Package de SEGUIMIENTO Y MONITOREO NUTRICIONAL ANUAL EN LOS CENTROS
    MUNICIPALES PARA EL DESARROLLO INFANTIL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=114&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=114
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/datapackage.yaml
    sha256: 49ec8f7b5638cf7b1720e6963fb41e62d7da83c518124fcb377ddd88220bcd6d
  distributions:
  - path: /nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/data.csv
    sha256: 8e2161099b684bee2c44731094fa9205d2a8868e9dda2f43d2da45f3f051f881
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# SEGUIMIENTO Y MONITOREO NUTRICIONAL ANUAL EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL

SEGUIMIENTO Y MONITOREO NUTRICIONAL ANUAL EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `114` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** (En número de niños/as asistentes)
- **Última actualización SIT:** `2026-11-13T15:57:53.715Z`
- **Registros extraídos:** 448 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/datapackage.yaml) y [`data.csv`](../nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Durante el el primer trimestre de 2013 se considera 80 niños y niñas. Esta primera evaluación fue realizada en coordinación con la Universidad Mayor de San Andrés en la que se evaluaron a menores de 3 años de 14 Centros Infantiles Municipales.
- (2) Desde la gestión 2017 los Centros se denominan Centros Municipales para el Desarrollo Infantil.
- (3) Debido a la emergencia sanitaria por el COVID-19 y en cumplimiento de las Leyes Municipales N°407 y N°409, así como de la Resolución Ejecutiva 182/2020, los Centros Municipales para el Desarrollo Infantil suspendieron su atención presencial en marzo de 2020, procediendo al cierre definitivo por el resto de la gestión. Por este motivo, no se dispone de los datos de Seguimiento y Monitoreo Nutricional Anual, ya que la interrupción del servicio impidió realizar las evaluaciones mensuales y trimestrales programadas.
- DA: Desnutrición Aguda (se presenta en tres grados. Leve, moderada y severa)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c114-seguimiento-y-monitoreo-nutricional-anual-en-los-centros-municipales-p/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=114&o=c`, API `GET cuadro/114`).
