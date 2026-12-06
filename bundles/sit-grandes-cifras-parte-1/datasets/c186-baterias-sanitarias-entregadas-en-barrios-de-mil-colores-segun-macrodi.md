---
type: Dataset
title: BATERÍAS SANITARIAS ENTREGADAS EN BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BATERÍAS SANITARIAS ENTREGADAS POR EL PROGRAMA BARRIOS
  DE VERDAD Y DE MIL COLORES, (1) SEGÚN MACRODISTRITO, 2006 - 2021 (p) ((En número)). Fuente: Secretaría
  Municipal de Infraestructura Pública.'
resource: /nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/datapackage.yaml
  title: Contrato Frictionless Data Package de BATERÍAS SANITARIAS ENTREGADAS EN BARRIOS DE MIL COLORES,
    SEGÚN MACRODISTRITO (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=186&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=186
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/datapackage.yaml
    sha256: 60c665f7ccbc3dfcda550d93696163d309ee1c55d5aa67fb09f097a926bc40cf
  distributions:
  - path: /nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/data.csv
    sha256: b04613d852f2db82175770e656720cfd557f18ec4e18af053595a2d6f4ec1af5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2006-01-01'
      end: '2025-12-31'
---

# BATERÍAS SANITARIAS ENTREGADAS EN BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: BATERÍAS SANITARIAS ENTREGADAS POR EL PROGRAMA BARRIOS DE VERDAD Y DE MIL COLORES, (1) SEGÚN MACRODISTRITO, 2006 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `186` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-09T21:38:13.698Z`
- **Registros extraídos:** 1000 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/datapackage.yaml) y [`data.csv`](../nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2025 la Agencia por el Bien Común se incorpora a la estructura organizacional de la Secretaría Municipal de Infraestructura Pública, integrándose sus funciones a las competencias de dicha Secretaría
- Nota 2: El trabajo de Regularización del Derecho Propietario y Dotación Módulos Sanitarios no se ejecutan en el Área Rural (Macrodistritos Hampaturi y Zongo)
- (1) El Programa Barrios de Verdad inició las intervenciones a partir del año 2005, iniciando entregas a partir de la gestión 2006
- (2) Barrios mancomunados
- (3) San Juan de Tembladerani considera tres Barrios
- (4) No se ejecutó el componente de módulo sanitario en los proyectos del Octavo y Noveno concurso, debido a que no se cuenta con una normativa a nivel GAMLP que autorice y establezca la adquisición y dotación de accesorios y artefactos sanitarios a terceros

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c186-baterias-sanitarias-entregadas-en-barrios-de-mil-colores-segun-macrodi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=186&o=c`, API `GET cuadro/186`).
