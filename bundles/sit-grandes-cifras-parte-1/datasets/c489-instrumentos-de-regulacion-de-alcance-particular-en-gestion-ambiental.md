---
type: Dataset
title: INSTRUMENTOS DE REGULACIÓN DE ALCANCE PARTICULAR EN GESTIÓN AMBIENTAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS DE REGULACIÓN DE ALCANCE PARTICULAR
  EN GESTIÓN AMBIENTAL, 2010 - 2021 (p) ((En número de documentos revisados)). Fuente: Autoridad Ambiental
  Municipal.'
resource: /nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/datapackage.yaml
  title: Contrato Frictionless Data Package de INSTRUMENTOS DE REGULACIÓN DE ALCANCE PARTICULAR EN GESTIÓN
    AMBIENTAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=489&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=489
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/datapackage.yaml
    sha256: a37bf5f6b64c90f7bce6d024d8d97282ce4de32e50e5456b98e15f2a81ed622f
  distributions:
  - path: /nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/data.csv
    sha256: 48b35ace0c0767c2ec7cb2be87dfd2b99315f7cbad9c712092bca4ef37a89836
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSTRUMENTOS DE REGULACIÓN DE ALCANCE PARTICULAR EN GESTIÓN AMBIENTAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSTRUMENTOS DE REGULACIÓN DE ALCANCE PARTICULAR EN GESTIÓN AMBIENTAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `489` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número de documentos revisados)
- **Última actualización SIT:** `2026-04-15T13:27:28.976Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/datapackage.yaml) y [`data.csv`](../nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La presentación de los diferentes Instrumentos de Regulación de Alcance Particular disminuyo las últimas gestiones desde que la Licencia Ambiental no es un requisito para el trámite del permiso de construcción
- (2) A partir de la promulgación del los Decretos Supremos Nº 3549 el 02 de mayo del 2018 y Decreto Supremo Nº 3856 de fecha 02 de abril de 2019 los cuales modifican y complementan el Reglamento de Prevención y Control Ambiental, dentro de su cuerpo este no reconoce como instancia revisora a las Alcaldías Municipales en este entendido ya no se revisan Instrumentos de Regulación de Alcance Particular de Actividades, Obras y Proyectos públicos y privados externos al GAMLP salvo que las mismas se encuentren en Áreas Protegidas Municipales
- (c.g): Competencia del Gobierno Autónomo Departamental de La Paz
- IRAP: Instrumentos de Regulación de Alcance Particular
- PPM-PASA: Programa de Prevención y Mitigación - Plan de Aplicación y Seguimiento Ambiental
- EEIA: Estudio de Evaluación de Impacto Ambiental
- FNCA: Formulario de Nivel de Categorización, Instrumento que reemplaza a la Ficha Ambiental a partir del 02 de mayo del 2018

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c489-instrumentos-de-regulacion-de-alcance-particular-en-gestion-ambiental/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=489&o=c`, API `GET cuadro/489`).
