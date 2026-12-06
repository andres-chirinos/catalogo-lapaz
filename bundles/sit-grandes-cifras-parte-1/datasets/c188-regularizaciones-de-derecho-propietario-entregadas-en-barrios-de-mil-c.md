---
type: Dataset
title: REGULARIZACIONES DE DERECHO PROPIETARIO ENTREGADAS EN BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO
  (1)(2)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REGULARIZACIONES DE DERECHO PROPIETARIO ENTREGADAS
  (1) POR EL PROGRAMA BARRIOS DE VERDAD Y DE MIL COLORES (2) SEGÚN MACRODISTRITO, 2006 - 2021 (p) ((En
  número)). Fuente: Secretaría Municipal de Infraestructura Pública.'
resource: /nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/datapackage.yaml
  title: Contrato Frictionless Data Package de REGULARIZACIONES DE DERECHO PROPIETARIO ENTREGADAS EN BARRIOS
    DE MIL COLORES, SEGÚN MACRODISTRITO (1)(2)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=188&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=188
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/datapackage.yaml
    sha256: 5869f9d033513b4ba3c8c6a3629bde2205a298355e9f9faa0552d9dd374c78e3
  distributions:
  - path: /nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/data.csv
    sha256: 6c4eb2db76b1891377e40d79d4c83a9ce72faeba9ddffc4117daa0a5ad0f4582
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2006-01-01'
      end: '2021-12-31'
---

# REGULARIZACIONES DE DERECHO PROPIETARIO ENTREGADAS EN BARRIOS DE MIL COLORES, SEGÚN MACRODISTRITO (1)(2)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REGULARIZACIONES DE DERECHO PROPIETARIO ENTREGADAS (1) POR EL PROGRAMA BARRIOS DE VERDAD Y DE MIL COLORES (2) SEGÚN MACRODISTRITO, 2006 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `188` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-09T21:41:11.671Z`
- **Registros extraídos:** 109 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/datapackage.yaml) y [`data.csv`](../nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2025 la ABC se incorpora a la estructura organizacional de la Secretaría Municipal de Infraestructura Pública, integrándose sus funciones a las competencias de dicha Secretaría
- Nota 2: Para proyectos con financiamiento BCP o BISA, el Programa Barrios de Verdad y de Mil Colores desarrolla labores de asesoramiento al vecino para que desarrolle sus trámites ante la distintas instancias de administración pública
- (1) Certificados Catastrales, Registros en Derechos Reales, Títulos de Propiedad y otros
- (2) El Programa Barrios de Verdad y de Mil Colores inició las intervenciones a los Barrios de Verdad a partir del año 2005, efectuando la entrega de proyectos a partir de la gestión 2006
- (3) Barrios Mancomunados
- (4) San Juan de Tembladerani considera tres barrios
- (5) El Proyecto de Catastro Masivo del GAMLP, de acuerdo a su cronograma de trabajo, se hace cargo de la regularización de los documentos de catastro urbano, habiendo entregado documentos regularizados cuyas cifras expuestas corresponden a la regularización de folio real, declaratoria de herederos y catastro urbano
- (6) Dada la situación del barrio, los procesos de RDP no son viables
- (7) No se ejecutará el componente de regularización del derecho propietario en los proyectos del Octavo y Noveno curso, debido a que aún no se cuenta con una normativa a nivel GAMLP que autorice y establezca la capacidad de gestionar documentos de propiedad hacia los vecinos que cuenten con algún tipo de documentación de propiedad sobre los inmuebles
- PBVMC: Programa Barrios de Verdad y de Mil Colores
- RDP: Regularización Derecho Propietario
- ABC: Agencia por el Bien Común

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c188-regularizaciones-de-derecho-propietario-entregadas-en-barrios-de-mil-c/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=188&o=c`, API `GET cuadro/188`).
