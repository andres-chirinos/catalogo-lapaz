---
type: Dataset
title: PRINCIPALES SERVICIOS DEL "CENTRO DE ESCUCHA Y ATENCIÓN A NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES"
  DEL MUNICIPIO DE LA PAZ
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRINCIPALES SERVICIOS DEL "CENTRO DE ESCUCHA Y ATENCIÓN
  A NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES" DEL MUNICIPIO DE LA PAZ, 2014 - 2021 (p) ((En número)).
  Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de
  Defensoría Municipal.'
resource: /nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/datapackage.yaml
  title: Contrato Frictionless Data Package de PRINCIPALES SERVICIOS DEL "CENTRO DE ESCUCHA Y ATENCIÓN
    A NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES" DEL MUNICIPIO DE LA PAZ
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=112&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=112
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/datapackage.yaml
    sha256: bfe9d100403afb972142eeb53a5c98bef01d17e616b2ddfe1ed3292d1609d744
  distributions:
  - path: /nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/data.csv
    sha256: 8da7754b4e29d85f6116937f4055c2bfcbe61051017b2d75f8aee8676bad8734
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2014-01-01'
      end: '2025-12-31'
---

# PRINCIPALES SERVICIOS DEL "CENTRO DE ESCUCHA Y ATENCIÓN A NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES" DEL MUNICIPIO DE LA PAZ

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRINCIPALES SERVICIOS DEL "CENTRO DE ESCUCHA Y ATENCIÓN A NIÑAS, NIÑOS Y ADOLESCENTES TRABAJADORES" DEL MUNICIPIO DE LA PAZ, 2014 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `112` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:28:14.898Z`
- **Registros extraídos:** 252 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/datapackage.yaml) y [`data.csv`](../nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1 : Desde el 8 de Julio del 2014, el municipio cuenta con un "Centro de Escucha y Atención a Niñas, Niños y Adolescentes Trabajadores" donde se desarrollan varios componentes que fortalecen las habilidades individuales y sociales de los mismos; se enseña computación, destrezas mentales por medio de juegos didácticos de lógica, matemática y razonamiento, brindando una atención integral con atención básica en salud, orientación jurídica, apoyo social y pedagógico. Los datos fueron relevados a partir del registro de asistencia de niñas, niños y adolescentes trabajadores al Centro de Escucha para participar en las diferentes áreas
- Nota 2: Inaugurado en julio de 2014, el Centro de Escucha y Atención a NNATs desarrolla componentes para el fortalecimiento de habilidades sociales, individuales y cognitivas. Su modelo de atención integral abarca las áreas pedagógica, social, jurídica y de salud. Cabe señalar que los datos estadísticos del programa provienen del registros de asistencia; sin embargo, para la gestión 2025, no se cuenta con registros actualizados debido a que el centro no fue abierto por el cierre temporal del proyecto.
- Nota 3: En la gestión 2025 no se reportan datos de atención, debido a un proceso de readecuación de los servicios municipales, orientado a fortalecer las estrategias de abordaje comunitario y protección infantil

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c112-principales-servicios-del-centro-de-escucha-y-atencion-a-ninas-ninos-y/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=112&o=c`, API `GET cuadro/112`).
