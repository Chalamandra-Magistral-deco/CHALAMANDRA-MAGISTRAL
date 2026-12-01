# G0 - CAPA 1 - Evidencia

Estados probatorios: VERIFIED, PARTIALLY_VERIFIED, DECLARED, HYPOTHESIS, UNKNOWN, CONTRADICTED, NOT_APPLICABLE.
Estados ciclo de vida: DRAFT, ACTIVE, SUSPENDED, RETIRED, ARCHIVED.

Regla: EXISTENCIA EN EL GRAFO NO ES VERIFICACION.

## SUPPORTED_BY - Relacion de procedencia
SUPPORTED_BY(Claim, Evidence)
Claim = afirmacion de clase | afirmacion de relacion | afirmacion de decision
Regla: Evidence no respalda Evidence.
Estado: DECLARED, no VERIFIED
