---
type: Dataset
title: CANTIDAD Y PORCENTAJE DE NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE LA PAZ ATENDIDOS
  POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD Y PORCENTAJE DE NIÑAS, NIÑOS Y ADOLESCENTES
  TRABAJADORES DEL MUNICIPIO DE LA PAZ ATENDIDOS POR MACRODISTRITO, 2011 - 2021 (p) ((En número y porcentaje)).
  Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de
  Defensoría Municipal.'
resource: /nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD Y PORCENTAJE DE NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES
    DEL MUNICIPIO DE LA PAZ ATENDIDOS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=111&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=111
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/datapackage.yaml
    sha256: bea10ec19abcfb7c4cccbf42b05a4aa68837773b7cac647da8425984b63937d1
  distributions:
  - path: /nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/data.csv
    sha256: d3d41b7fd65e4c83f8fec9703196a9d679bc3b74e55842970dde708fe98c3d38
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CANTIDAD Y PORCENTAJE DE NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE LA PAZ ATENDIDOS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD Y PORCENTAJE DE NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES DEL MUNICIPIO DE LA PAZ ATENDIDOS POR MACRODISTRITO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `111` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-11-13T15:43:09.714Z`
- **Registros extraídos:** 300 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/datapackage.yaml) y [`data.csv`](../nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El objetivo general del Programa "Atención y Protección para Niñas, Niños y Adolescentes Trabajadores del Municipio" es "Reducir el riesgo social de niñas, niños y adolescentes trabajadores en el Municipio de La Paz, prestando un servicio integral y contribuyendo a su calidad de vida por medio de la implementación de proyectos, atención especializada y apoyo en la elaboración de planes de vida"
- Nota 2: Las niñas, niños y adolescentes trabajadores que asisten al Centro de Escucha en función a su disponibilidad de tiempo, significa que la población es variable e informal, toda vez que proceden de mercados céntricos, unidades educativas tanto diurnas como nocturnas, y otras instituciones avocadas a la temática y actividades realizadas en distintos espacios
- (1) Para 2022 no se tienen datos de niñas, niños y adolescentes en el mercado informal, ninguno de ellos se encuentra registrado en el Ministerio de Trabajo, Art. 131 parágrafo II de la ley 548
- (2) Actualmente, el Centro de Escucha NNATs (ubicado en la Av. Uruguay, Subalcaldía Periférica) no se encuentra operativo. Por este motivo, el programa no generó datos ni actividad reportable durante la gestión 2025.
- n.d.: No hay dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c111-cantidad-y-porcentaje-de-ninas-ninos-y-adolescentes-trabajadores-del-m/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=111&o=c`, API `GET cuadro/111`).
