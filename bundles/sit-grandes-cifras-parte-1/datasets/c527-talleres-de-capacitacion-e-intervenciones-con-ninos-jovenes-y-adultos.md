---
type: Dataset
title: TALLERES DE CAPACITACIÓN E INTERVENCIONES CON NIÑOS, JÓVENES Y ADULTOS SOBRE CULTURA CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TALLERES DE CAPACITACIÓN E INTERVENCIONES CON NIÑOS,
  JÓVENES Y ADULTOS SOBRE CULTURA CIUDADANA , 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal
  de Culturas y Turismo - Dirección de Formación Cultural y Fomento a la Ciudadanía.'
resource: /nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/datapackage.yaml
  title: Contrato Frictionless Data Package de TALLERES DE CAPACITACIÓN E INTERVENCIONES CON NIÑOS, JÓVENES
    Y ADULTOS SOBRE CULTURA CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=527&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=527
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/datapackage.yaml
    sha256: 582e8637babd26bd53a9c38643afce3f2f618604fbdb06ebd29605b4c930dad0
  distributions:
  - path: /nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/data.csv
    sha256: c7ddaf7faa300687e3f2b9ef7a6324c8c10ed359b3934f76fff31ca79e8ff0f3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TALLERES DE CAPACITACIÓN E INTERVENCIONES CON NIÑOS, JÓVENES Y ADULTOS SOBRE CULTURA CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TALLERES DE CAPACITACIÓN E INTERVENCIONES CON NIÑOS, JÓVENES Y ADULTOS SOBRE CULTURA CIUDADANA , 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `527` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas y Turismo - Dirección de Formación Cultural y Fomento a la Ciudadanía
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-30T15:30:04.934Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/datapackage.yaml) y [`data.csv`](../nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se entiende por capacitación Formal a la que considera contenidos pedagógicos y metodología en las capacitaciones, contempla un trabajo interinstitucional coordinado con el Ex SEDUCA y el Min. de Educación; y considera una carga horaria para las Unidades Educativas y docentes y trabajan con la institución. Se entiende por capacitación Informal cuando se trabaja con grupos sociales organizados sindicalmente por afinidad y trabajo. (Ej. vendedoras del mercado, choferes)
- Nota 2: Antes llamada Dirección de Formación Ciudadana Integral luego definida como Dirección de la Felicidad y Formación Ciudadana Integral. A partir de la gestión 2021 con la nueva reestructuración del GAMLP la dirección se denomina Dirección de Formación Cultural y Fomento a la Ciudadanía
- Nota 3: La gestión 2022, 2023 y 2024 no se realizó la capacitación Formal debido a que se considera contenidos pedagógicos y metodología en las capacitaciones, además de ser un trabajo coordinado con el Ex SEDUCA y el Min. de Educación; considerando una carga horaria para las Unidades Educativas
- SEDUCA: Servicio Departamental de Educación
- GAMLP: Gobierno Autónomo Municipal de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c527-talleres-de-capacitacion-e-intervenciones-con-ninos-jovenes-y-adultos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=527&o=c`, API `GET cuadro/527`).
