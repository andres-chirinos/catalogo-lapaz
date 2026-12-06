---
type: Dataset
title: SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES QUE ACTUALMENTE TIENEN SU CARNET
  DE SALUD, 2010-2024 (p)
description: En 2024, el 62% de los niños, niñas y adolescente que actualmente cuentas con carnet de salud
  presenta un estado nutricional normal, y el 23% tiene riesgo de sobrepeso
resource: /nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/datapackage.yaml
  title: Contrato Frictionless Data Package de SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES
    QUE ACTUALMENTE TIENEN SU CARNET DE SALUD, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=172)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F172.csv
  title: Espejo histórico en Kaggle (datasets/172.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/datapackage.yaml
    sha256: df51e87eafa836d561d6ba680bfe7e3508a7d556861cf586af0deb7433a69b48
  distributions:
  - path: /nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/data.csv
    sha256: d75e0a9ab5379eca54e96e76849e09c1b2b319b7680e0128669b668c8ed1ac7a
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/172
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/nutricion-educacion.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES QUE ACTUALMENTE TIENEN SU CARNET DE SALUD, 2010-2024 (p)

En 2024, el 62% de los niños, niñas y adolescente que actualmente cuentas con carnet de salud presenta un estado nutricional normal, y el 23% tiene riesgo de sobrepeso[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Salud, Nutrición y Deportes
- **Entidad custodia / fuente:** Secretaría Municipal de Educación y Desarrollo Social - Dirección de Educación
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=172` (última actualización SIT: `2025-07-23T20:21:40.114Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=84` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/datapackage.yaml) y [`data.csv`](../nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-actualmente-tiene/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=172`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/172.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
