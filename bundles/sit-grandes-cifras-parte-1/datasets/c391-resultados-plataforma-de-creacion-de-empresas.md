---
type: Dataset
title: RESULTADOS PLATAFORMA DE CREACIÓN DE EMPRESAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE CREACIÓN DE EMPRESAS, 2011
  - 2021 (p) ((En número y en bolivianos)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Actividades
  Económicas, Promoción de Inversiones y Turismo.'
resource: /nodes/c391-resultados-plataforma-de-creacion-de-empresas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c391-resultados-plataforma-de-creacion-de-empresas/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS PLATAFORMA DE CREACIÓN DE EMPRESAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=391&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=391
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c391-resultados-plataforma-de-creacion-de-empresas/datapackage.yaml
    sha256: 0baa88873991e6d6aeb5c8b42406c46569544c4886ffa769e8da2b151198d007
  distributions:
  - path: /nodes/c391-resultados-plataforma-de-creacion-de-empresas/data.csv
    sha256: b64ee5d33dd43e2b9d5e429bd03d421452362a994f30326eb0ce04446fd8cff9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# RESULTADOS PLATAFORMA DE CREACIÓN DE EMPRESAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESULTADOS PLATAFORMA DE CREACIÓN DE EMPRESAS, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `391` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En número y en bolivianos)
- **Última actualización SIT:** `2026-09-07T19:57:23.464Z`
- **Registros extraídos:** 120 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c391-resultados-plataforma-de-creacion-de-empresas/datapackage.yaml) y [`data.csv`](../nodes/c391-resultados-plataforma-de-creacion-de-empresas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Los premios en efectivo son recursos del GAMLP y gestionados por la alianza con instituciones privadas, dichos premios son entregados de manera directa de las instituciones a los ganadores del concurso; por su parte, los premios en especie son gestionados por la alianza con instituciones privadas, dichos premios son entregados de manera directa de las instituciones a los ganadores del concurso
- Nota 2: Como parte del proceso de incubación se gestiona la participación de unidades económicas en ferias multisectoriales o de articulación con otras instituciones
- Nota 3: Los eventos 'La Paz crea', 'ADN del emprendedor', 'Innprendiendo en La Paz' y otros eventos de emprendimiento se realizan según solicitud de los emprendedores del municipio y recursos disponibles
- (1) Desde el año 2013 el premio emprendedores ya no considero dentro de su convocatoria a las microempresas mayores a 1 año de antigüedad, siendo que estas son directamente consideradas en el marco del Premio Empresarial La Paz Líder
- (2) Desde el año 2014 se decidió dividir el concurso en dos rangos: emprendedores con ideas de negocios y emprendimientos en marcha, menores a un año
- (3) En 2014 y 2015 el taller denominado 'Gestación de Negocios' cambio de contenido y alcance, denominándose a partir de 2016 como 'Semillero de Emprendimientos'
- (4) Desde el año 2016 se consideró que los Emprendedores ya no presenten un Plan de negocio sino más bien presenten un Perfil Empresarial, además, se consideró el 'Premio Emprendedores' como parte del proceso de Creación de Empresas y el 'Premio Emprendedores' cambio de denominación a 'Premio Emprende La Paz'
- (5) En 2017 se añadió una categoría para emprendimientos sociales,
- (6) Desde 2018 se añadió una categoría para emprendimientos creativos y/o negocios culturales
- Nota 4: En la gestión 2025, la plataformas de creación de empresas se encargó de organizar y ejecutar el concurso MI PRIMER NEGOCIO para jóvenes emprendedores

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c391-resultados-plataforma-de-creacion-de-empresas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=391&o=c`, API `GET cuadro/391`).
