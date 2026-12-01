# G0 - CAPA 1 - Relaciones
> Estado: DECLARED, pendientes de formalizar despues de estabilizar clases.

| Relacion | Dominio | Rango | Cardinalidad |
|---|---|---|---|
| CONTAINS | Organization | OrganizationalUnit | 1:N |
| GOVERNS | GovernanceBody | Organization | N:1 |
| HAS_AUTHORITY | Role | Authority | N:M |
| ESTABLISHES | GovernanceBody | Policy | N:M |
| PURSUES | Organization | Purpose | 1:1 |
| DEFINES | Strategy | Objective | N:M |
| IMPLEMENTS | Initiative | Strategy | N:1 |
| MAKES | Authority | Decision | N:M |
| CONSTRAINS | Policy | Decision | N:M |
| TARGETS | Offer | CustomerSegment | N:M |
| ADDRESSES | Offer | Opportunity | N:M |
| REQUIRES | BusinessCapability | Resource | N:M |
| ALLOCATES | Decision | Resource | N:M |
| GENERATES | Offer | EconomicEvent | N:M |
| MEASURES | Metric | Objective | N:M |
| EXPOSES_TO | Activity | Risk | N:M |
| MITIGATES | Policy | Risk | N:M |
| RESULTS_IN | Decision | Outcome | N:M |
| RECORDS_REVENUE | EconomicEvent | Revenue | 1:1 |
| INCURS_EXPENSE | EconomicEvent | Expense | 1:1 |
| UPDATES_CAPITAL | EconomicEvent | Capital | 1:1 |


## Decisiones sobre relaciones

### DEC-REL-001 — REQUIRES
Dominio: BusinessCapability.
Rango: Resource.
Estado: DECLARED.
Fundamento: la relación expresa una dependencia de recursos.
Pendiente: definir qué constituye un requisito de recurso y demostrar instancias reales.
Referencia taxonómica: DEC-TAX-003. Esta referencia no demuestra por sí misma la relación.

### DEC-REL-002 — Evidencia y procedencia
SUPPORTED_BY no pertenece al catálogo de relaciones empresariales de esta capa.
Su especificación corresponde al modelo transversal de evidencia.
Estado: DECLARED.
Pendiente: definir sujeto probatorio, objeto probatorio, procedencia y criterios de aceptación.

### DEC-REL-003 — SUPPORTS
Estado: NO ADMITIDA EN EL CATÁLOGO ACEPTADO.
Definición pendiente: contribución causal o instrumental de una estrategia al logro de un objetivo que no necesariamente define.
Condición de admisión: definición operacional, criterios de identificación y evidencia verificable.
No se equipara con DEFINES.
