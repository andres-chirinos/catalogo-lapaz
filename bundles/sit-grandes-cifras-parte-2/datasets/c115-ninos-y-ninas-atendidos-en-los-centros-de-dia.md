---
type: Dataset
title: NIÑOS Y NIÑAS ATENDIDOS EN LOS CENTROS DE DÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑOS Y NIÑAS ATENDIDOS EN LOS CENTROS DE DÍA, 2011
  - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social
  Integral.'
resource: /nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/datapackage.yaml
  title: Contrato Frictionless Data Package de NIÑOS Y NIÑAS ATENDIDOS EN LOS CENTROS DE DÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=115&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=115
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/datapackage.yaml
    sha256: cc905fd50c49b5c8a650d80f02d55a3dbf617eb97ff10334ef8715b3b4af3334
  distributions:
  - path: /nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/data.csv
    sha256: 1d1f226515ddeb3a1dbdb9db1c8418598b7e70f4860a559da61fb2f8bdead738
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# NIÑOS Y NIÑAS ATENDIDOS EN LOS CENTROS DE DÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑOS Y NIÑAS ATENDIDOS EN LOS CENTROS DE DÍA, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `115` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:32:14.216Z`
- **Registros extraídos:** 360 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/datapackage.yaml) y [`data.csv`](../nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El proyecto piloto CDD inicia actividades a partir de 2011
- Nota 2: El proyecto está dirigido a niñas y niños de 6 a 18 años de edad donde la atención se basa en 4 ejes de desarrollo divididos de la siguiente manera: Desarrollo Social y de la Personalidad, Psicológico y Emocional, Desarrollo Físico y Motriz, y el Cognitivo Intelectual, para fortalecer el desarrollo social y de la personalidad de los niños y niñas beneficiarios del proyecto
- Nota 3: Desde la gestión 2017, el proyecto beneficia a niñas y niños desde los 6 años hasta los 16
- (1) Para 2020, de acuerdo a lo establecido en el Decreto Supremo Nº4179, previo análisis técnico de la situación, y en consideración a la Constitución Política del Estado que en su Artículo 18, Parágrafo I determina que “Todas las personas tienen derecho a la salud”, y que en su Artículo 60 señala que “Es deber del Estado, la sociedad y la familia garantizar la prioridad del interés superior de la niña, niño y adolescente, que comprende la preeminencia de sus derechos, la primacía en recibir protección y socorro en cualquier circunstancia, la prioridad en la atención de los servicios públicos y privados, y el acceso a una administración de justicia pronta, oportuna y con asistencia de personal especializado ”Es de esta forma que a partir del 13 de marzo de 2020 los Centros de Día quienes brindan un servicio de atención y apoyo pedagógico a niñas, niños y adolescentes desde los seis 6 a los 18 años a través de un programa de voluntariado suspendiendo las actividades de capacitación presencial para los voluntarios e inscripción de los niños y adolescentes a los Centros de Día preservando el derecho fundamental a la salud y la vida de las niñas, niños, adolescentes y voluntarios, como plan de contingencia para prevenir el contagio y propagación del Coronavirus (COVID-19) Asimismo de acuerdo a la Resolución Ejecutiva Nº 182/2020 de fecha 05 de octubre de 2020 resuelve en su “ARTÍCULO SEGUNDO.- AUTORIZAR el cambio de la modalidad de servicios presencial a una modalidad de servicio virtual, que establezca la continuidad de los proyectos y/o servicios: Centros de Día (…) dependientes de la Secretaría Municipal de Desarrollo Social, en lo que queda de la gestión 2020.” En este sentido, la unidad de la infancia, la Niñez y la Adolescencia realizó actividades virtuales dirigidas a las niñas, niños y adolescentes de 6 a 17 años que viven en el Municipio de La Paz
- (2) Los centros de día atendieron de manera virtual, dando así un total de 20 Centros. No se cuenta con datos de los CDD por macrodistrito en la gestión 2021.
- (3) Para 2024 los centros de día se cerraron por falta de población
- (4) Las gestiones 2024 y 2025 no presentan registros, ya que se ha planteado su integración al Proyecto de Centros de Apoyo Pedagógico para garantizar una gestión más eficiente y de mayor impacto.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c115-ninos-y-ninas-atendidos-en-los-centros-de-dia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=115&o=c`, API `GET cuadro/115`).
