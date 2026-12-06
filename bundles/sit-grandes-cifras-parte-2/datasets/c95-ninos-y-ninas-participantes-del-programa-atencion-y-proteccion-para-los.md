---
type: Dataset
title: NIÑOS Y NIÑAS PARTICIPANTES DEL PROGRAMA "ATENCIÓN Y PROTECCIÓN PARA LOS NIÑOS Y NIÑAS TRABAJADORES"
  POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑOS Y NIÑAS PARTICIPANTES DEL PROGRAMA "ATENCIÓN
  Y PROTECCIÓN PARA LOS NIÑOS Y NIÑAS TRABAJADORES" POR MACRODISTRITO, 2011 - 2021 (p) ((En número de
  niños/as atendidos)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social
  Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/datapackage.yaml
  title: Contrato Frictionless Data Package de NIÑOS Y NIÑAS PARTICIPANTES DEL PROGRAMA "ATENCIÓN Y PROTECCIÓN
    PARA LOS NIÑOS Y NIÑAS TRABAJADORES" POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=95&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=95
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/datapackage.yaml
    sha256: 4fdede8fc9ad316a6801c65108848377bc13bb76876516b863882e58c8962a55
  distributions:
  - path: /nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/data.csv
    sha256: 518c349fd559a23606a0d1f7b5c7f60bba1c4d5a893af1adbf6ddb92aeeaea82
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# NIÑOS Y NIÑAS PARTICIPANTES DEL PROGRAMA "ATENCIÓN Y PROTECCIÓN PARA LOS NIÑOS Y NIÑAS TRABAJADORES" POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑOS Y NIÑAS PARTICIPANTES DEL PROGRAMA "ATENCIÓN Y PROTECCIÓN PARA LOS NIÑOS Y NIÑAS TRABAJADORES" POR MACRODISTRITO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `95` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número de niños/as atendidos)
- **Última actualización SIT:** `2026-11-13T15:56:56.130Z`
- **Registros extraídos:** 330 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/datapackage.yaml) y [`data.csv`](../nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El programa está dirigido a niñas, niños y adolescentes trabajadores (desde los 6 años hasta los 17) dedicados a alguna actividad laboral cuyo lugar de trabajo sea en la calle o algún negocio familiar y/o privado. Además el programa cuenta con varios componentes como el fortalecimiento de las habilidades individuales y sociales, también se brinda apoyo escolar, se brinda una atención integral con orientación legal, psicológica, pedagógica y se apoya en la elaboración de planes de vida
- Nota 2: Debido a la pausa administrativa y técnica del programa, no se generaron nuevas planillas de asistencia ni ingresos de casos, lo que imposibilita la cuantificación de participantes durante la gestión 2025
- n.d.: No Disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c95-ninos-y-ninas-participantes-del-programa-atencion-y-proteccion-para-los/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=95&o=c`, API `GET cuadro/95`).
