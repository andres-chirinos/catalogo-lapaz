---
type: Dataset
title: RESULTADOS PLATAFORMA DE EMPLEABILIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE EMPLEABILIDAD, 2010 - 2021
  (p) ((En número de instituciones académicas, personas y porcentaje)). Fuente: Secretaría Ejecutiva Municipal
  - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c393-resultados-plataforma-de-empleabilidad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c393-resultados-plataforma-de-empleabilidad/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS PLATAFORMA DE EMPLEABILIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=393&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=393
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c393-resultados-plataforma-de-empleabilidad/datapackage.yaml
    sha256: 6a49dfff7f77748785d0da0101eea7a74302f7ead78ee6fbcc8d7bd4685ddf05
  distributions:
  - path: /nodes/c393-resultados-plataforma-de-empleabilidad/data.csv
    sha256: cbc908b4b2437561c33bcf20bc30a78637ccb41ff38d2dacb8336e1dabb4535c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RESULTADOS PLATAFORMA DE EMPLEABILIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE EMPLEABILIDAD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `393` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número de instituciones académicas, personas y porcentaje)
- **Última actualización SIT:** `2026-09-07T19:56:26.054Z`
- **Registros extraídos:** 1136 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c393-resultados-plataforma-de-empleabilidad/datapackage.yaml) y [`data.csv`](../nodes/c393-resultados-plataforma-de-empleabilidad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2015, los proyectos Centro de Jóvenes y Empleo, Mi Primer Negocio y Capacitación en áreas técnicas conforman la plataforma de empleabilidad, trabajando bajo 3 pilares soft skills, formación técnica e inserción laboral o autoempleo
- Nota 2: Los servicios de capacitación interna se brindan en los ambientes del centro de jóvenes y empleo; y Los servicios de capacitación externa se brindan por pasantes a estudiantes de colegio y partir del año 2018 la capacitación en modelos de negocio abrió su cobertura de participación a estudiantes de institutos técnicos del área metropolitana de La Paz.
- Nota 3: A partir del año 2015 el concurso denominado "Cultura Emprendedora" cambio de denominación a "Mi Primer Negocio", no afectando la estructura del concurso
- Nota 4: Desde 2015 se realizó la monetización de los premios en especie otorgados por instituciones privadas directamente a los ganadores del concurso. En el 2020 no se realizó la actividad por presupuesto y por los acontecimientos de la pandemia
- Nota 5: Desde la gestión 2023 las inserciones laborales se realizan a través de la Bolsa de Empleo SMILE (Sistema Municipal de Inserción Laboral Y Emprendimiento)
- Nota 6; Desde el 1 de octubre de la gestión 2024 se realizó el lanzamiento de la plataforma virtual Bolsa de Empleo SMILE por lo que se cuenta con 3243 inscritos en la misma
- (1) Desde el año 2011 según la Ley Nº 070 "Ley de Educación Avelino Siñani - Elizardo Pérez", se denomina los 2 últimos cursos de secundaria como 5to y 6to de secundaria, anteriormente llamados 3º y 4º de secundaria
- (2) Desde 2017 se contabilizó el número aproximado de cursos de capacitación desarrollados en las unidades educativas y/o institutos técnicos
- (3) Según sea el área técnica de capacitación se contrata una ICAP (Empresa Consultora) o un Consultor Individual
- (4) En la gestión 2018 el proceso de inserción laboral se realizará hasta mayo 2019, siendo los datos presentados resultados preliminares
- CJE: Centro de Jóvenes y Empleo
- DEXE: Seminario "Descubriendo tu espíritu emprendedor"
- ICAP: Instituto de Capacitación
- Nota 7: En la gestión 2025, el concurso MI PRIMER NEGOCIO se organizo y ejecuto por la PLATAFORMA EN SERVICIOS DE CREACIÓN DE EMPRESAS

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c393-resultados-plataforma-de-empleabilidad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=393&o=c`, API `GET cuadro/393`).
