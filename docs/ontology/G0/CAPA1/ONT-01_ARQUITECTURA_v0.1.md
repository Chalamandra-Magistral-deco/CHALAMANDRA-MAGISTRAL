# ONT-01 — Arquitectura Ontológica de Chalamandra Magistral

**Versión:** 0.1
**Estado:** BORRADOR
**Capa:** 1 — Organización empresarial
**Identificador ontológico:** ONT-01
**Ámbito:** Chalamandra Magistral
**Puerta de aprobación:** GATE 1

---

## 1. Propósito

Definir la frontera semántica, las familias conceptuales y el inventario inicial de clases de la ontología empresarial de Chalamandra Magistral.

ONT-01 representa exclusivamente la realidad organizacional y empresarial: identidad, dirección, gobierno, objetivos, actividades, decisiones, oferta comercial, procesos y economía.

Este documento constituye una propuesta de trabajo. No declara que las clases estén verificadas, implementadas o aprobadas.

## 2. Posición dentro de G0

| Ontología | Capa | Dominio |
|---|---:|---|
| ONT-01 | 1 | Organización empresarial: Chalamandra Magistral |
| ONT-02 | 2 | Motores: CatedralX y Agents |
| ONT-03 | 3 | Productos: MAGIS, SRAP e INTERACTIVE |
| ONT-04 | 4 | Infraestructura tecnológica |

La integración entre ontologías se gobierna mediante contratos transversales de identidad, relaciones, evidencia, procedencia, versionado y verificación.

La integración no constituye una quinta ontología ni permite mezclar clases.

El orden de construcción no implica dependencia automática entre todas las entidades de las capas.

## 3. Frontera semántica

### 3.1 Incluye

- Identidad y estructura organizacional.
- Propósito y dirección empresarial.
- Estrategia y objetivos.
- Gobierno, autoridad y políticas.
- Responsabilidades y actividades.
- Iniciativas y programas.
- Decisiones y registros.
- Oferta comercial y segmentos de clientes.
- Capacidades y procesos empresariales.
- Capital, presupuesto y eventos económicos.
- Ingresos, gastos e inversiones.

### 3.2 Excluye

| Dominio | Ontología propietaria |
|---|---|
| Repositorios, módulos, componentes de software y contratos internos de CatedralX y Agents | ONT-02 |
| Funcionalidades, componentes y servicios propios de productos | ONT-03 |
| APIs, bases de datos, almacenamiento, despliegues y proveedores tecnológicos | ONT-04 |

Las referencias entre capas requieren contrato explícito, identificador de origen y evidencia suficiente.

## 4. Inventario de clases candidatas

Las siguientes definiciones son provisionales. No constituyen aprobación taxonómica.

### 4.1 Identidad organizacional

| Clase | Definición de trabajo |
|---|---|
| Organization | Entidad organizacional identificable con identidad, propósito, estructura y responsabilidad empresarial. |
| BusinessUnit | Unidad organizacional especializada con responsabilidades y límites empresariales definidos. |

### 4.2 Dirección

| Clase | Definición de trabajo |
|---|---|
| Purpose | Razón fundamental de existencia de la organización. |
| Vision | Estado futuro deseado que orienta la organización. |
| Mission | Función y contribución que la organización asume. |
| Strategy | Elecciones y líneas de acción para alcanzar objetivos bajo restricciones. |

### 4.3 Gobierno

| Clase | Definición de trabajo |
|---|---|
| GovernanceBody | Instancia con responsabilidad formal de gobierno organizacional. |
| Policy | Regla o directriz aprobada que orienta o restringe actuaciones. |
| Authority | Facultad legítima y delimitada para ejercer competencias o tomar decisiones. |

### 4.4 Objetivos y medición

| Clase | Definición de trabajo |
|---|---|
| Objective | Estado o resultado deseado que la organización pretende alcanzar. |
| KeyResult | Resultado clave cuantificable que permite evaluar el progreso de un Objective. |
| Metric | Magnitud o indicador definido mediante regla de medición, unidad y método de cálculo. |

### 4.5 Iniciativas

| Clase | Definición de trabajo |
|---|---|
| Initiative | Esfuerzo organizado y delimitado para producir un cambio o resultado empresarial. |
| Program | Conjunto coordinado de iniciativas relacionadas. |

### 4.6 Actividades y responsabilidades

| Clase | Definición de trabajo |
|---|---|
| Activity | Unidad de trabajo o actuación dentro de un contexto empresarial. |
| Responsibility | Obligación o ámbito de rendición de cuentas asignado. |

### 4.7 Decisiones

| Clase | Definición de trabajo |
|---|---|
| Decision | Selección justificada de una alternativa dentro de un contexto de decisión. |
| DecisionRecord | Registro estructurado de contexto, justificación, autoridad, fecha y resultado de una Decision. |

### 4.8 Oferta comercial

| Clase | Definición de trabajo |
|---|---|
| Offer | Propuesta de valor comercial dirigida a un mercado o segmento bajo condiciones definidas. |
| ProductPortfolio | Conjunto organizado de productos y ofertas bajo responsabilidad organizacional. |
| CustomerSegment | Agrupación de clientes actuales o potenciales con características comercialmente relevantes. |

### 4.9 Procesos empresariales

| Clase | Definición de trabajo |
|---|---|
| BusinessProcess | Conjunto estructurado de actividades que transforma entradas en resultados de valor empresarial. |
| BusinessCapability | Capacidad organizacional para producir un resultado empresarial mediante recursos, conocimientos y procesos. |

### 4.10 Economía

| Clase | Definición de trabajo |
|---|---|
| Capital | Recursos financieros o valor económico disponible o comprometido, según definición explícita. |
| Budget | Plan cuantificado de ingresos, gastos, inversiones o asignaciones para un periodo. |
| EconomicEvent | Suceso económico identificable que produce o puede producir un efecto económico. |
| Revenue | Ingreso reconocido conforme a una regla contable o económica definida. |
| Expense | Consumo de recursos reconocido como gasto conforme a una regla definida. |
| Investment | Asignación de recursos con expectativa de beneficios futuros, horizonte y riesgo determinados. |

## 5. Principios de clasificación

1. Cada clase debe representar un concepto identificable y distinguible.
2. Diferencias de nombre no demuestran diferencias conceptuales.
3. Semejanzas de nombre no demuestran sinonimia.
4. Las familias organizan el inventario; no establecen herencia.
5. La presencia en un inventario no demuestra aprobación.
6. Las relaciones se formalizarán después de estabilizar las definiciones.
7. Las clases técnicas, comerciales y de infraestructura pertenecen a sus respectivas ontologías.
8. Toda decisión taxonómica debe registrar justificación y evidencia.

## 6. Contrato de formalización de clases

| Campo | Requisito |
|---|---|
| class_id | Identificador único en ONT-01 |
| canonical_name | Nombre canónico no ambiguo |
| definition | Definición formal |
| family | Familia conceptual justificada |
| attributes | Atributos, tipos y unidades |
| domain_constraints | Condiciones de pertenencia y validez |
| identity_rule | Regla para distinguir instancias |
| lifecycle_status | Estado del ciclo de vida |
| evidence_status | Estado epistemológico |
| relationships | Relaciones tipadas |
| cardinality | Cardinalidades justificadas |
| provenance | Fuente, autoría, fecha y método |
| validation_rules | Reglas verificables |

La ausencia de un campo obligatorio impide considerar completa la ficha.

## 7. Identidad y espacios de nombres

Sintaxis propuesta:

- `CM/G1/ORGANIZATION/001`
- `CM/G1/OBJECTIVE/001`
- `CM/G2/REPOSITORY/001`
- `CM/G3/PRODUCT/001`
- `CM/G4/API/001`

Son ejemplos sintácticos, no identificadores de entidades verificadas.

La unicidad se exige dentro de cada espacio de nombres. La composición debe permitir unicidad global sin eliminar la autonomía ontológica.

## 8. Estados

Se distinguen tres dimensiones:

**Estado taxonómico:** candidata, aceptada o eliminada.

**Estado epistemológico:** verificada, declarada, hipotética, desconocida o contradicha.

**Estado de ciclo de vida:** borrador, activa, suspendida, retirada o archivada.

Estas dimensiones no son intercambiables.

`UNKNOWN` no equivale a `CONTRADICTED`. La ausencia de evidencia no demuestra falsedad ni veracidad.

## 9. Criterios de salida de ONT-01

Antes de solicitar GATE 1 deben completarse:

1. Frontera semántica.
2. Inventario de clases.
3. Definiciones canónicas.
4. Atributos y vocabularios controlados.
5. Reglas de identidad.
6. Relaciones y cardinalidades.
7. Restricciones de dominio.
8. Evidencia y procedencia.
9. Temporalidad y ciclo de vida.
10. Modelo económico y trazabilidad.
11. Validadores y pruebas adversas.
12. Dictamen documentado.

## 10. Estado de aprobación

| Elemento | Estado |
|---|---|
| Arquitectura de cuatro ontologías | Declarada |
| Frontera de ONT-01 | Propuesta |
| Familias conceptuales | Candidatas |
| Inventario | Candidato |
| Definiciones | Borrador |
| Atributos | Pendientes |
| Relaciones | Pendientes |
| Cardinalidades | Pendientes |
| Evidencia | Pendiente |
| Validadores | Pendientes |
| GATE 1 | No aprobado |

## 11. Regla rectora

> Una capa no puede afirmar, clasificar ni validar la realidad de otra capa sin un contrato explícito, una referencia identificable y evidencia suficiente.

**Fin del documento — ONT-01 v0.1**
