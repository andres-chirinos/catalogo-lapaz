---
type: Dataset
title: EQUIPO DE APOYO CENTROS DE DÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EQUIPO DE APOYO CENTROS DE DÍA, 2014 - 2021 (p) ((Cantidad
  de personas)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral.'
resource: /nodes/c116-equipo-de-apoyo-centros-de-dia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c116-equipo-de-apoyo-centros-de-dia/datapackage.yaml
  title: Contrato Frictionless Data Package de EQUIPO DE APOYO CENTROS DE DÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=116&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=116
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c116-equipo-de-apoyo-centros-de-dia/datapackage.yaml
    sha256: dc1e1b595c33dd62de55aa919cb6bc7ddf99a204ddb367d0532a080279dd9e68
  distributions:
  - path: /nodes/c116-equipo-de-apoyo-centros-de-dia/data.csv
    sha256: 1942e371127c456008bb48ad4492c147bc604b34d56c2edcbbd143434b376b75
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2014-01-01'
      end: '2025-12-31'
---

# EQUIPO DE APOYO CENTROS DE DÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EQUIPO DE APOYO CENTROS DE DÍA, 2014 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `116` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** (Cantidad de personas)
- **Última actualización SIT:** `2026-09-10T15:32:49.343Z`
- **Registros extraídos:** 36 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c116-equipo-de-apoyo-centros-de-dia/datapackage.yaml) y [`data.csv`](../nodes/c116-equipo-de-apoyo-centros-de-dia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El proyecto piloto Centros de Día inicia actividades a partir de la gestión 2011
- Nota 2: El proyecto "Centros de Día" se encuentra dirigido a niños, niñas y adolescentes entre 6 a 18 años de edad, donde la atención se basa en 4 ejes de desarrollo divididos de la siguiente manera: Desarrollo Social y de la Personalidad, Psicológico y Emocional, Desarrollo Físico y Motriz, y Cognitivo Intelectual; el objetivo del proyecto es el fortalecer el desarrollo social y de la personalidad de los niños y niñas beneficiarios
- Nota 3: El proyecto beneficia a niñas, niños y adolescentes desde los 6 años hasta los 18
- (1) Para 2020, de acuerdo a lo establecido en el Decreto Supremo Nº4179, previo análisis técnico de la situación, y en consideración a la Constitución Política del Estado que en su Artículo 18, Parágrafo I determina que “Todas las personas tienen derecho a la salud”, y que en su Artículo 60 señala que “Es deber del Estado, la sociedad y la familia garantizar la prioridad del interés superior de la niña, niño y adolescente, que comprende la preeminencia de sus derechos, la primacía en recibir protección y socorro en cualquier circunstancia, la prioridad en la atención de los servicios públicos y privados, y el acceso a una administración de justicia pronta, oportuna y con asistencia de personal especializado”. Es de esta forma que a partir del 13 de marzo de 2020 los Centros de Día quienes brindan un servicio de atención y apoyo pedagógico a niñas, niños y adolescentes desde los seis 6 a los 18 años a través de un programa de voluntariado suspendiendo las actividades de capacitación presencial para los voluntarios e inscripción de los niños y adolescentes a los Centros de Día preservando el derecho fundamental a la salud y la vida de las niñas, niños, adolescentes y voluntarios, como plan de contingencia para prevenir el contagio y propagación del Coronavirus (COVID-19) Asimismo de acuerdo a la Resolución Ejecutiva Nº 182/2020 de fecha 05 de octubre de 2020 resuelve en su “ARTÍCULO SEGUNDO.- AUTORIZAR el cambio de la modalidad de servicios presencial a una modalidad de servicio virtual, que establezca la continuidad de los proyectos y/o servicios: Centros de Día (…) dependientes de la Secretaría Municipal de Desarrollo Social, en lo que queda de la gestión 2020.” En este sentido, la unidad de la infancia, la Niñez y la Adolescencia realizó actividades virtuales dirigidas a las niñas, niños y adolescentes de 6 a 17 años que viven en el municipio de La Paz
- (2) Para 2024 y 2025 , los centros de día se cerraron por falta de población

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c116-equipo-de-apoyo-centros-de-dia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=116&o=c`, API `GET cuadro/116`).
