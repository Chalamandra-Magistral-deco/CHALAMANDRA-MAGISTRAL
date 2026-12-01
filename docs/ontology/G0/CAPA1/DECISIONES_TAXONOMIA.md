# Decisiones taxonomia ONT-01

## DEC-TAX-001 - BusinessUnit ~ OrganizationalUnit

Decision: OPCION B, Especializacion
Regla: BusinessUnit SUB OrganizationalUnit
Estado: DECLARED, no VERIFIED
Evidencia pendiente: organigrama + presupuesto + oferta + P&L de una BusinessUnit real

## DEC-TAX-002 - BusinessProcess ~ Process

Decision: OPCION A, Sinonimos en ONT-01
Regla: Conservar BusinessProcess, eliminar Process de ONT-01
Estado: DECLARED, no VERIFIED

## DEC-TAX-003 - BusinessCapability ~ Capability

Decision: OPCION A, Sinonimos en ONT-01
Regla: Conservar BusinessCapability, eliminar Capability de ONT-01
Estado: DECLARED, no VERIFIED

## DEC-REL-001 - REQUIRES BusinessCapability ~ Resource

Decision: Propagar DEC-TAX-003 a relaciones
Regla: REQUIRES usa BusinessCapability, no Capability
Estado: DECLARED, no VERIFIED

## DEC-REL-002 - SUPPORTED_BY fuera de tabla de negocio

Decision: SUPPORTED_BY es relacion de procedencia, no relacion de negocio
Regla: SUPPORTED_BY(Claim, Evidence) especificada en G0_CAPA1_EVIDENCIA.md, sin Entity como dominio
Estado: DECLARED, no VERIFIED

## DEC-REL-003 - SUPPORTS excluida

Decision: SUPPORTS fuera del catalogo aceptado hasta definicion operacional + evidencia
Regla: DEFINES = origen, SUPPORTS = contribucion sin origen, admite solo con 1 ejemplo con contrafactual
Estado: DECLARED, no VERIFIED

## DEC-TAX-004 - Objective ~ KeyResult

Decision: OPCION C, Completamente distintas
Regla: Objective es meta, KeyResult es prueba medible de Objective
Estado: DECLARED, no VERIFIED

## DEC-TAX-005 - Metric ~ KeyResult

Decision: OPCION C, Completamente distintas
Regla: Metric es definicion de medicion, KeyResult es instancia con Metric + Target + valor actual para Objective
Estado: DECLARED, no VERIFIED

## DEC-TAX-006 - Offer ~ ProductPortfolio

Decision: OPCION C, Completamente distintas
Regla: Offer es propuesta unica, ProductPortfolio es conjunto organizado que contiene Offer
Estado: DECLARED, no VERIFIED

## DEC-TAX-007 - Activity ~ Responsibility

Decision: OPCION C, Completamente distintas
Regla: Activity es trabajo ejecutable, Responsibility es obligacion de rendir cuentas por Activity / Outcome / Decision
Estado: DECLARED, no VERIFIED

## DEC-TAX-008 - Vision ~ Mission

Decision: OPCION C, Completamente distintas
Regla: Vision es futuro deseado con horizonte, Mission es funcion y contribucion presente con beneficiarios y ambito
Estado: DECLARED, no VERIFIED

## DEC-TAX-009 - Mission ~ Purpose

Decision: OPCION C, Completamente distintas
Regla: Purpose es razon fundamental de existencia, Mission es funcion y contribucion presente que realiza Purpose
Estado: DECLARED, no VERIFIED

## DEC-TAX-010 - Initiative ~ Program

Decision: OPCION C, Completamente distintas
Regla: Initiative es esfuerzo unico delimitado, Program es conjunto coordinado de Initiative relacionadas bajo gobierno comun
Estado: DECLARED, no VERIFIED

