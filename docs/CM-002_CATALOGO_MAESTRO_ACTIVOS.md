# CM-002 — Catálogo Maestro de Activos
## Chalamandra Magistral DecoX

**Versión:** 1.0  
**Fecha de corte:** 2026-11-28  
**Fuente primaria:** GitHub, organización `Chalamandra-Magistral-deco`  
**Repositorio maestro propuesto:** `CHALAMANDRA-MAGISTRAL`  
**Estado:** Inventario documental inicial; no equivale a auditoría integral de código, operación, propiedad intelectual, despliegues ni finanzas.

---

## 1. Propósito y regla de control

Este catálogo registra los repositorios como activos de una sola empresa. No convierte automáticamente cada repositorio en un producto, una unidad de negocio, una propiedad intelectual jurídicamente acreditada o un servicio operativo.

**Regla:** ningún activo se considera operativo, rentable, comercialmente disponible o jurídicamente propiedad de la empresa sin evidencia específica.

### 1.1 Claves de evidencia

| Código | Significado | Qué permite afirmar |
|---|---|---|
| GH | Metadatos observados en GitHub | Existencia del repositorio, visibilidad, rama predeterminada |
| RD | README recuperado desde la rama predeterminada | Función y arquitectura declaradas por el repositorio |
| SRC | Código o configuración inspeccionados | Implementación observable en archivos concretos |
| TEST | Pruebas ejecutadas y resultado reproducible | Comportamiento probado dentro del alcance de la prueba |
| DEP | Despliegue inspeccionado en la plataforma | Estado de un despliegue concreto |
| FIN | Registro financiero o transacción verificable | Precio activo, cobro, comisión, coste, reembolso o margen |
| LEG | Documento jurídico verificable | Titularidad, licencia, cesión, contrato o autorización |
| H | Hipótesis / recomendación | Propuesta que requiere validación |
| P | Pendiente | No hay evidencia suficiente |

**Importante:** en esta versión, la evidencia de función y arquitectura procede principalmente de README (RD). No se ejecutaron pruebas, no se inspeccionaron despliegues ni se conectó Stripe. Por tanto, no se atribuye estado de producción a los repositorios por el solo hecho de que el README lo declare.

## 2. Resultado de la lectura de GitHub

- Repositorios accesibles: **22**.
- Rama predeterminada observada: **main en los 22**.
- Visibilidad: **15 públicos y 7 privados**.
- README recuperado: **20**.
- README no recuperado (404): **2** — `Pirinola-` y `Chalamandra-all`.
- No se verificó la titularidad jurídica de código, marca, contenidos, dominios ni cuentas de terceros.
- No se inspeccionaron todos los archivos, historial completo, acciones CI, secretos, permisos de colaboradores ni despliegues.
- No se verificaron ventas, clientes, transacciones, precios activos, costes reales ni márgenes.

Fuente de inventario: listado de repositorios de GitHub consultado el 2026-11-28. Los enlaces de evidencia apuntan al README de la rama `main` cuando fue recuperado.

## 3. Catálogo maestro — una fila por repositorio

Convenciones económicas:
- **Precio vigente:** no verificado, salvo que exista una transacción o configuración comercial activa inspeccionada. Una cifra mencionada en README no se considera precio activo.
- **Ventas / ingreso / costes / margen:** no verificados en esta auditoría.
- **Valor comercial:** valoración cualitativa de oportunidad, no tasación ni ingreso reconocido.
- **Decisión:** recomendación de cartera, no orden de modificación o eliminación.

| ID | Repositorio / activo | Tipo | Función documentada | Estado documentado | Evidencia técnica disponible | Dependencias declaradas / visibles | Precio vigente | Ventas e ingreso | Costes y margen | Valor comercial | Riesgos principales | Decisión recomendada |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CM-ACT-001 | [CHALAMANDRA-MAGISTRAL](https://github.com/Chalamandra-Magistral-deco/CHALAMANDRA-MAGISTRAL) | Portal institucional / canal | Punto de entrada institucional, metodología, contacto, privacidad y términos | Producción comprobada en Vercel el 2026-12-03; `www` HTTP 200 y apex HTTP 301 hacia `www`; deployment READY asociado a `main` | README, respuesta HTTPS/HTML, canonical, DNS Cloudflare, asociación de dominio y metadata de deployment Vercel | Vercel, Cloudflare DNS, GTM, Formspree, dominio y contenido | No aplica como producto; precios no verificados | P | P | Alto como canal y activo de identidad; no es ingreso por sí mismo | Analítica, consentimiento, formularios, consistencia de dominio, conversión y mantenimiento; variación histórica de A del apex aún sin explicación | Mantener como portal central; conservar `www` como canónico; no cambiar DNS sin evidencia y autorización |
| CM-ACT-002 | [CatedralX](https://github.com/Chalamandra-Magistral-deco/CatedralX) | Motor interno de análisis financiero experimental | Procesa series de precios, métricas, etiquetas analíticas y evaluación posterior | README declara desarrollo; explícitamente no validado para trading real ni ejecución de órdenes | README; estructura declarada `elite/`, `BIN/`, `tests/`, `docs/`; pruebas no ejecutadas en esta auditoría | Python 3.12+, dependencias lock, datos de mercado, estado local | No comercializar actualmente | P | P | Alto como I+D interno; valor monetario no demostrado | Riesgo financiero, sobreinterpretación de buy/sell/hold, backtesting y validación insuficientes | Mantener interno; prohibir promesas de rentabilidad y conexión a capital real |
| CM-ACT-003 | [Tricentric-Integration](https://github.com/Chalamandra-Magistral-deco/Tricentric-Integration) | Aplicación / producto candidato SRAP | Autoevaluación gamificada HEAD·HEART·BODY; evaluación, prácticas, XP y análisis IA | README describe arquitectura de producción endurecida; pruebas de integración real y despliegue no verificados aquí | README; React 19, TypeScript, Supabase, PostgreSQL/RLS, Edge Functions; lista de pruebas manuales | Supabase Auth/DB/RLS/Edge Functions, Gemini, Vercel | No documentado | P | P | Medio-alto como producto digital si se define público, resultado y soporte | Dependencia de Supabase/Gemini, cuotas, privacidad, claims de salud; no es diagnóstico médico ni de salud mental | Mantener como candidato; probar flujo completo, costes por usuario y propuesta comercial |
| CM-ACT-004 | [SYSTEM_DECODE_MAGIS-v12.0-FLUX](https://github.com/Chalamandra-Magistral-deco/SYSTEM_DECODE_MAGIS-v12.0-FLUX) | Plataforma SaaS / espacio multimodal | Análisis, búsqueda con fuentes, imagen, vídeo, voz, conversación y créditos | README describe autenticación, créditos y API server-side; pagos Stripe opcionales/configurables, no verificados en cuenta | README; React/TS, Vercel Functions, Supabase, Gemini/Veo, Stripe opcional; migraciones y rutas declaradas | Vercel, Supabase, Gemini/Veo, Stripe opcional, almacenamiento y observabilidad | No hay precio activo verificado | P | P; coste IA real desconocido | Alto como candidato recurrente, condicionado a coste unitario y retención | Créditos no equivalen a coste del proveedor; generación multimedia puede ser costosa; configuración de pagos y seguridad por probar | Priorizar medición de coste por operación y límites de consumo antes de vender planes |
| CM-ACT-005 | [Pirinola-](https://github.com/Chalamandra-Magistral-deco/Pirinola-) | Repositorio sin clasificar | No determinado | Repositorio existe; README devolvió 404 | Solo metadatos GH; no hay evidencia RD recuperada | P | No determinado | P | P | Indeterminado | Clasificación inventada si se asigna función sin leer archivos | Inspeccionar árbol, descripción, commits y archivos; mantener “sin clasificar” hasta entonces |
| CM-ACT-006 | [Chalamandra-all](https://github.com/Chalamandra-Magistral-deco/Chalamandra-all) | Repositorio privado sin clasificar | No determinado | Repositorio existe y es privado; README devolvió 404 | Solo metadatos GH; contenido no recuperado | P | No determinado | P | P | Indeterminado | Visibilidad privada y falta de documentación impiden caracterización | Inspección autorizada de árbol y documentación; no inferir función por el nombre |
| CM-ACT-007 | [Chalamandra-Magistral-Decodificadora](https://github.com/Chalamandra-Magistral-deco/Chalamandra-Magistral-Decodificadora) | Portfolio / experiencia interactiva | Mandala Vivo, portafolio, Flow Malandro y módulos SRAP declarados | README se autodefine “Production Ready”; no se verificó despliegue ni pruebas | README; React 18, Firebase/Firestore, Chart.js, Vercel declarados | Firebase Auth/Firestore, Vercel, Chart.js, contenidos metodológicos | No documentado | P | P | Medio; posible canal de demostración y módulo de experiencia | Afirmación de producción no verificada; solapamiento con SRAP, 6 Sombreros y otras experiencias | Revisar duplicidad y decidir si queda como portfolio o se integra como módulo |
| CM-ACT-008 | [chalamandra-6-sombreros](https://github.com/Chalamandra-Magistral-deco/chalamandra-6-sombreros) | Aplicación de decisión / entrenamiento cognitivo | Método de seis sombreros, escalera estratégica, entrenador, análisis de coherencia y tutor IA | README declara funcionalidades; no se ejecutaron ni validaron | README; React, Gemini, APIs serverless, localStorage y Web Audio declarados | Gemini, Vercel, navegador, almacenamiento local | No documentado | P | P | Medio como módulo de un Laboratorio de Decisiones | Solapamiento con Triada, CHMADEX-DIAL y análisis cognitivo; claims psicológicos requieren límites | Consolidar concepto y catálogo; evitar SKU separado hasta probar demanda |
| CM-ACT-009 | [Blueprint-Chalamandra---SRAP-Barrio-Edition](https://github.com/Chalamandra-Magistral-deco/Blueprint-Chalamandra---SRAP-Barrio-Edition) | Prototipo / demo | Experiencia web ligera gamificada SRAP | README declara checkout provisional con respuesta 501; no procesa pagos ni emite autorización Premium | README; estructura demo, endpoint checkout provisional y pruebas declaradas | Navegador, posible Vercel; checkout no operativo según README | No vendible como checkout activo | P | P | Bajo-medio como prototipo y material de prueba | No procesa pagos; riesgo de confundir demo con producto cobrado | Mantener como prototipo; no anunciar compra ni Premium hasta implementar y probar |
| CM-ACT-010 | [Bunker-magistral](https://github.com/Chalamandra-Magistral-deco/Bunker-magistral) | Infraestructura / experimento | README describe Docker/Qiskit, Cloudflare Tunnel, Flask y logs | Declaraciones del README; infraestructura real no inspeccionada | README; no se validaron procesos, recursos ni activos financieros mencionados | Docker, Qiskit, Cloudflare Tunnel, Flask, almacenamiento local | No aplica | P | P | Indeterminado; potencial infraestructura de I+D | Cifras de “capital de inicio” en README no prueban fondos; secretos/datos sensibles requieren inspección | Clasificar como I+D hasta demostrar función, coste, disponibilidad y responsable |
| CM-ACT-011 | [CHALAMANDRA-S-BUNKER](https://github.com/Chalamandra-Magistral-deco/CHALAMANDRA-S-BUNKER) | Aplicación AI Studio / prototipo | README genérico indica app generada desde AI Studio | Función de negocio no identificada en README | README de scaffold; URL AI Studio y pasos locales | Google AI Studio, Node.js, Gemini API key | No documentado | P | P | Indeterminado | README no explica problema, usuario ni resultado; gestión de API key | Identificar función real y solapamiento antes de mantenerlo como producto |
| CM-ACT-012 | [CHMADEX-DIAL](https://github.com/Chalamandra-Magistral-deco/CHMADEX-DIAL) | Extensión Chrome / motor dialéctico | Tesis, antítesis, síntesis; contexto del navegador y análisis híbrido | README describe extensión y configuración; autenticación real requiere tenant externo no disponible según README | README; Manifest V3, React, Gemini, Chrome Prompt API, OIDC/Entra y Upstash declarados | Chrome, Gemini, Microsoft Entra, Upstash, Vercel | No documentado | P | P | Medio como componente de Decision Lab | Configuración OIDC no verificada; overlap con Triada/6 Sombreros; coste de IA y privacidad | Mantener como módulo técnico; no vender como SKU independiente hasta probar auth y valor diferencial |
| CM-ACT-013 | [Chalamandra-Triada](https://github.com/Chalamandra-Magistral-deco/Chalamandra-Triada) | Aplicación de análisis dialéctico | Flujo CHOLA (tesis), MALANDRA (antítesis), FRESA (síntesis) y niveles de salida | README declara flujo y controles; configuración real del tenant no verificada | README; Node.js, MSAL/Entra, Gemini, Upstash, tests con mocks declarados | Microsoft Entra, Gemini, Upstash, Vercel | No documentado | P | P | Medio; módulo de decisión y estrategia | Tenant/credenciales no disponibles para prueba según README; overlap con CHMADEX y 6 Sombreros | Consolidar en una sola familia de producto y medir cuál implementación se conserva |
| CM-ACT-014 | [Challamandra-Analisis-cognitivo](https://github.com/Chalamandra-Magistral-deco/Challamandra-Analisis-cognitivo) | Analizador de texto / herramienta IA | Análisis dialéctico, retórico, SRAP, falacias, banderas rojas y comparación de textos | README describe funciones; no se verificó ejecución | README; React/Vite/TS, Gemini, streaming, localStorage; Vite config inyecta variable API_KEY según README | Gemini, Vite, navegador | No documentado | P | P | Medio como herramienta especializada si la precisión se valida | El README declara inyección de GEMINI_API_KEY en build; revisar bundle y configuración antes de publicar. No se afirma fuga confirmada | Auditoría de secretos prioritaria; validar precisión, claims y privacidad |
| CM-ACT-015 | [Gemini-Flash-1](https://github.com/Chalamandra-Magistral-deco/Gemini-Flash-1) | Aplicación full-stack de chat IA | Chat streaming, generación de imagen, historial, autenticación y PostgreSQL | README declara despliegue Replit Autoscale; estado actual no verificado | README; React/Vite, Express, PostgreSQL, Drizzle, Passport, Gemini | Replit, PostgreSQL, Gemini AI Integrations | No documentado | P | P | Medio como componente o alternativa funcional | Solapamiento con MAGIS; coste Replit/DB/IA y seguridad de sesiones por medir | Evaluar si se integra en MAGIS o se archiva tras comparación técnica |
| CM-ACT-016 | [INTERACTIVE-DECOX](https://github.com/Chalamandra-Magistral-deco/INTERACTIVE-DECOX) | Portal comercial / catálogo / checkout | Marketing de ofertas, catálogo, enlaces de pago, verificación de Stripe y entrega a app autónoma | README documenta flujo server-side; no se inspeccionó cuenta Stripe ni se probó compra | README; React/Vite, API de verificación, webhook firmado, variables server-only y públicas | Vercel, Gemini, Stripe, Resend, app Sesión Descubrimiento | No hay precio activo verificado; README menciona un Payment Link de 99 MXN y advierte no reutilizarlo para ofertas USD 27/397 | P | P | Alto como canal transaccional, sujeto a prueba end-to-end | La app de entrega no exige derecho de compra ni cuentas de cliente; URL pública; link de 99 MXN no debe reutilizarse para otros servicios | Prioridad comercial; validar Price IDs, Payment Links, webhook, entrega y control de acceso |
| CM-ACT-017 | [Insightify-Chalamandra](https://github.com/Chalamandra-Magistral-deco/Insightify-Chalamandra) | Extensión Chrome / análisis local | Analiza texto de pestaña solo bajo clic; Prompt API local, blacklist hash y caché | README documenta límites y roadmap; compatibilidad real depende de Chrome/hardware | README; Manifest V3, Chrome Prompt API, chrome.storage; requisitos de hardware declarados | Chrome 138+, Prompt API, ChromeOS/hardware compatible | Sin precio; candidato beta gratuita | P | P; coste de soporte/compatibilidad pendiente | Medio como utilidad gratuita y captación | Requisitos altos de hardware; ChromeOS no universal; blacklist sync y caché tienen implicaciones de privacidad | Beta gratuita controlada; medir compatibilidad y uso antes de monetizar |
| CM-ACT-018 | [OMNI-CHALAMANDRA-decox](https://github.com/Chalamandra-Magistral-deco/OMNI-CHALAMANDRA-decox) | Sistema multiagente / I+D | Pipeline multiagente, ancla geométrica, capa de auditoría GEORGE y salida estructurada declarados | README describe visión y arquitectura; claims no verificados por pruebas independientes | README; pipeline descrito; no se validó cada agente, métrica ni garantía matemática | Gemini, TypeScript/JavaScript, Canvas, WebAudio, APIs y componentes propios | No documentado | P | P | Alto como investigación potencial; valor comercial no probado | Afirmaciones como “no puede alucinar” o “verified output” no deben usarse como garantía sin validación formal | Mantener como I+D; convertir claims en hipótesis medibles y pruebas falsables |
| CM-ACT-019 | [brand.kit](https://github.com/Chalamandra-Magistral-deco/brand.kit) | Activo de marca / documentación | README se presenta como sistema de identidad y nodos de marca | README recuperado parcialmente; contenido restante y estructura completa no auditados | README; artefacto de marca y diagrama parcial | Marca, contenidos, identidad visual y otros canales | No aplica | P | P | Alto como activo transversal no monetizable directamente | Derechos sobre tipografías, imágenes, frases y materiales no acreditados | Conservar como fuente de identidad; auditar licencias y coherencia de marca |
| CM-ACT-020 | [chalamandra-agent-engine](https://github.com/Chalamandra-Magistral-deco/chalamandra-agent-engine) | Motor interno de agentes / orquestación | Coordinación, planificación, adaptadores, TaskBus, worker y rutas de integración con CatedralX | README declara arquitectura; adaptadores y capacidades verificadas varían; Ollama es el único adaptador indicado como verificado por la suite local actual | README; Python, core, adapters, registry, pipeline, telemetry, tests; pruebas no ejecutadas aquí | Python, modelos locales/nube, API/worker, TaskBus, CatedralX y verificadores | No vender como producto independiente por ahora | P | P; costes de inferencia e infraestructura pendientes | Alto como infraestructura interna | Capacidades declaradas no equivalen a verificadas; controles anfitriones y autorizaciones separadas; no ejecutar acciones financieras sin permisos | Mantener como motor interno; medir fiabilidad, coste y límites de herramientas |
| CM-ACT-021 | [Or-culo-Chalamandra](https://github.com/Chalamandra-Magistral-deco/Or-culo-Chalamandra) | App AI Studio / prototipo sin clasificar | README genérico de AI Studio; no define función comercial | Función no identificada | README de scaffold; enlace AI Studio | Google AI Studio, Node.js, Gemini API key | No documentado | P | P | Indeterminado | El nombre no demuestra funcionalidad, calidad ni oferta | Inspeccionar código y definir función antes de incluirlo en catálogo comercial |
| CM-ACT-022 | [SESION-DESCUBRIMIENTO-DECOX](https://github.com/Chalamandra-Magistral-deco/SESION-DESCUBRIMIENTO-DECOX) | Aplicación de entrega / producto digital | Diagnóstico de cinco fases y generación de Ruta Inicial + PDF/A4 y JSON | README describe app autónoma; URL real de producción aún debe configurarse y probarse según README | README; React/Vite, Express, API discovery, catálogo espejo, localStorage y memoria volátil de servidor | INTERACTIVE-DECOX, despliegue independiente, catálogo canónico, posible IA | README declara referencia USD 27 en flujo previsto; no es precio activo verificado | P | P; coste de IA/infraestructura y soporte pendiente | Alto como entregable pagado si se asegura acceso y persistencia adecuada | Sesiones en memoria volátil; ID de sesión no autentica; no valida compra; URL pública | Prioridad de producto junto a INTERACTIVE; no vender acceso privado ni historial persistente hasta implementar control de acceso y persistencia |

## 4. Arquitectura de cartera recomendada

Una empresa, múltiples activos con funciones distintas. No convertir cada repositorio en una unidad comercial.

### 4.1 Núcleo institucional y comercial
- **CHALAMANDRA-MAGISTRAL:** identidad, confianza, información y captación.
- **INTERACTIVE-DECOX:** catálogo, marketing de producto, checkout y verificación.
- **SESION-DESCUBRIMIENTO-DECOX:** ejecución del diagnóstico y entrega.
- **brand.kit:** sistema transversal de identidad.

### 4.2 Ofertas y familias de producto candidatas
1. **Descubrimiento y estrategia:** Sesión Descubrimiento, diagnóstico acompañado y ruta de 90 días.
2. **Plataforma IA:** MAGIS, con cuotas limitadas por coste real.
3. **Reflexión y decisión:** SRAP, Triada, 6 Sombreros, CHMADEX-DIAL y análisis cognitivo como una sola familia a consolidar.
4. **Utilidades gratuitas / adquisición:** Insightify como beta y activos de contenido.

### 4.3 Infraestructura interna e I+D
- CatedralX.
- chalamandra-agent-engine.
- OMNI-CHALAMANDRA-decox.
- Bunker-magistral.
- CHALAMANDRA-S-BUNKER.
- Gemini-Flash-1 (decidir si es alternativa o se integra).
- Repositorios sin clasificar: Pirinola- y Chalamandra-all.

## 5. Precios: propuesta de prueba, no precios activos

Las cifras siguientes son **hipótesis de precio para experimentación comercial**, no precios configurados en Stripe ni tarifas aprobadas. No publicar hasta comprobar alcance, coste, tiempo humano, impuestos, comisiones, entrega y capacidad.

| Oferta candidata | Precio de prueba MXN | Modalidad | Condición antes de vender |
|---|---:|---|---|
| Sesión Descubrimiento digital | $529 | Pago único | URL desplegada, flujo de compra/entrega probado, límites de acceso definidos y entregable comprobado |
| Diagnóstico Magistral acompañado | $1,990 | Pago único | Alcance, duración, informe y tiempo de trabajo definidos |
| Ruta Magistral 90 | $7,900 | Proyecto | Entregables, calendario, KPIs, dos seguimientos y capacidad de entrega definidos |
| MAGIS Inicial | $199 | Mensual | Cuota de texto y coste máximo por usuario medidos |
| MAGIS Plus | $399 | Mensual | Límites de texto, imagen/voz/vídeo separados y margen medido |
| MAGIS Studio | $899 | Mensual | Coste de uso intensivo, soporte y límites operativos medidos |
| SRAP Individual | $149 | Pago único | Experiencia, privacidad y resultado verificables |
| SRAP Profundo | $299 | Pago único | Informe y ruta implementados y probados |
| Laboratorio de Decisiones | $149–$299 | Por análisis | Consolidar herramientas duplicadas y probar demanda |
| Oráculo | Sin precio | Pendiente | Identificar función y resultado antes de fijar oferta |

### 5.1 Datos económicos que faltan por oferta
Para cada oferta deben registrarse:
- precio publicado y moneda;
- ID de producto y precio activo del proveedor de pago;
- número de ventas pagadas y reembolsos;
- ingreso bruto realmente cobrado;
- comisión de pago e impuestos aplicables;
- coste de IA por operación y coste por cliente;
- coste variable de infraestructura;
- coste fijo de infraestructura asignado;
- horas humanas de venta, entrega y soporte;
- margen de contribución y resultado operativo.

### 5.2 Fórmulas de control

Ingreso bruto reconocido a partir de transacciones pagadas:

\[
IB=\sum_{j=1}^{N} importe\_bruto_j
\]

Margen de contribución:

\[
MC=IB-R-T-CC-CAI-CINF_v-CV_o
\]

Resultado operativo:

\[
RO=MC-CINF_f-CF
\]

Donde:
- (R): reembolsos;
- (T): impuestos y retenciones aplicables;
- (CC): comisiones de cobro;
- (CAI): coste de IA;
- (CINF_v): infraestructura variable;
- (CV_o): otros costes variables;
- (CINF_f): infraestructura fija;
- (CF): otros costes fijos.

No sumar el mismo coste de infraestructura como variable y fijo. No confundir créditos internos de producto con coste monetario del proveedor.

## 6. Dependencias críticas y riesgos transversales

| ID | Dependencia / riesgo | Activos afectados | Evidencia actual | Control requerido |
|---|---|---|---|---|
| CM-DEP-001 | Pago correcto y verificación server-side | INTERACTIVE-DECOX, Sesión Descubrimiento | RD describe Stripe Checkout/webhook y verificación; cuenta Stripe no inspeccionada | Compra de prueba, validar Price ID, webhook, reembolso y entrega |
| CM-DEP-002 | Derecho de acceso post-pago | Sesión Descubrimiento | RD declara que la app no exige credencial de compra | Token/entitlement firmado o autenticación y autorización por usuario |
| CM-DEP-003 | Persistencia real de sesiones | Sesión Descubrimiento | RD declara estado servidor en memoria volátil | DB persistente, aislamiento por usuario, retención y recuperación |
| CM-DEP-004 | Coste por uso IA | MAGIS, SRAP, Triada, CHMADEX, 6 Sombreros, OMNI | Proveedores y modelos declarados; costes reales no medidos | Instrumentar tokens/operaciones, presupuestos, cuotas y alertas |
| CM-DEP-005 | Secretos en build cliente | Análisis cognitivo y cualquier app Vite | README de análisis cognitivo declara inyección de GEMINI_API_KEY por Vite | Inspeccionar configuración y bundle generado; rotar si hay exposición confirmada |
| CM-DEP-006 | Identidad y autorización | Triada, CHMADEX, SRAP, MAGIS | README documenta proveedores de identidad y controles; no se probaron tenants reales | Pruebas de login, autorización, expiración, cuotas y aislamiento |
| CM-DEP-007 | Claims de precisión / seguridad | CatedralX, OMNI, análisis cognitivo | README contiene límites y/o afirmaciones técnicas; validación independiente pendiente | Benchmarks, pruebas falsables, documentación de límites y revisión de marketing |
| CM-DEP-008 | Duplicidad de producto | 6 Sombreros, Triada, CHMADEX, análisis cognitivo, Decodificadora | Funciones declaradas con solapamiento | Matriz de capacidades y decisión de consolidación |
| CM-DEP-009 | Dependencia de plataforma/navegador | Insightify, CHMADEX | Chrome Prompt API y extensiones declaradas | Matriz de compatibilidad, fallback y soporte |
| CM-DEP-010 | Titularidad y licencias | Todos | Repositorios y README no acreditan titularidad jurídica completa | Inventario de autores, licencias, cesiones, dependencias y activos de terceros |

## 7. Plan de validación prioritario

### P0 — Antes de cobrar por una oferta digital
1. Verificar despliegue real y URL canónica.
2. Completar una compra de prueba con producto/precio correcto.
3. Confirmar webhook y verificación de pago server-side.
4. Confirmar que la entrega corresponde al producto comprado.
5. Implementar acceso autorizado cuando el producto sea privado.
6. Medir coste por operación y definir límites.
7. Publicar condiciones, privacidad, cancelación y reembolso coherentes con el flujo real.

### P1 — Antes de escalar
1. Medir embudo: visitas → leads → conversaciones → pagos → entregas → reembolsos.
2. Medir margen de contribución por producto.
3. Medir tiempo humano de venta, soporte y entrega.
4. Consolidar herramientas duplicadas.
5. Identificar repositorios sin función comercial o técnica vigente.
6. Verificar licencias, propiedad intelectual y secretos.

### P2 — Gobierno continuo
- Mantener un responsable por activo.
- Registrar cambios de estado con evidencia y fecha.
- No eliminar ni archivar repositorios sin revisión de dependencias, historial, despliegues y activos derivados.
- Mantener el inventario sincronizado con GitHub y con los registros financieros.
- Separar estado documental, estado técnico, estado de despliegue y estado comercial.

## 8. Registro mínimo de evidencia para la siguiente versión

La siguiente actualización debe adjuntar, por activo:
- commit SHA de la rama auditada;
- rutas exactas de los archivos inspeccionados;
- resultado de pruebas ejecutadas, con comando y fecha;
- URL y estado del despliegue, si aplica;
- configuración comercial activa, sin exponer secretos;
- evidencia financiera agregada y conciliada;
- titularidad/licencia y responsables.

## 9. Decisiones ejecutivas propuestas

1. **No ampliar el número de productos** hasta que existan ventas y margen verificables.
2. **Priorizar la ruta comercial INTERACTIVE-DECOX → Sesión Descubrimiento**, una vez resueltos pago, entrega, acceso y persistencia.
3. **Medir MAGIS antes de definir suscripciones**: cuota, coste por usuario y margen.
4. **Consolidar la familia de decisión** en vez de vender como productos independientes varias implementaciones parcialmente solapadas.
5. **Mantener CatedralX, Agents y OMNI como I+D interno** mientras no exista validación independiente y un caso comercial seguro.
6. **No clasificar Pirinola- ni Chalamandra-all** hasta inspeccionar su contenido.
7. **No afirmar ingresos, rentabilidad, producción o titularidad** sin evidencia FIN, DEP, TEST o LEG, según corresponda.

---

**Cierre:** este catálogo es una línea base documental del portafolio de repositorios de Chalamandra Magistral DecoX. El siguiente salto de madurez no es crear más activos: es probar los flujos existentes, medir coste y conversión, y acreditar qué activos producen valor económico real.


## 10. Actualización de evidencia — dominio institucional y despliegue (2026-12-03)

Esta sección actualiza la línea base del activo **CM-ACT-001** con pruebas de DNS, HTTPS y trazabilidad de producción realizadas el 2026-12-03. No sustituye las reservas de alcance de las secciones anteriores: no se han auditado ventas, costes, conversión ni todas las funciones internas del portal.

### 10.1 DNS autoritativo observado

Nameservers delegados:
- `lucy.ns.cloudflare.com`
- `norm.ns.cloudflare.com`

SOA consultado en ambos:
- MNAME: `lucy.ns.cloudflare.com`
- RNAME: `dns.cloudflare.com`
- Serial: `2421408414`
- Refresh: `10000`; Retry: `2400`; Expire: `604800`; Minimum: `1800`

El serial y los parámetros SOA coincidieron en las consultas realizadas a ambos nameservers. Esto no prueba por sí solo que todas las respuestas DNS sean idénticas en cada nodo anycast o instante.

### 10.2 Registros DNS observados

| Nombre | Tipo | Valor observado |
|---|---|---|
| `chalamandramagistral.com` | A | `64.29.17.1`, `216.198.79.1` en la ronda más reciente; también se observaron anteriormente `64.29.17.65`, `216.198.79.65` |
| `www` | CNAME | `456c8d5bbdf78746.vercel-dns-017.com` |
| `interactive` | CNAME | `4e33289ab7aa5ae2.vercel-dns-017.com` |
| `triada` | CNAME | `38cca33ba2839761.vercel-dns-017.com` |
| `pirinola` | CNAME | `ee704d4a3fb96700.vercel-dns-017.com` |
| `systemdecode` | CNAME | `ed24609492b0d3a5.vercel-dns-017.com` |
| `tricentric` | CNAME | `4c38bd9f91da1aaa.vercel-dns-017.com` |
| `oraculo` | CNAME | `b5cd75d857d3a639.vercel-dns-017.com` |

Los seis subdominios de aplicaciones y `www` devolvieron los CNAME indicados en las consultas a Lucy y Norm. La existencia del CNAME no demuestra por sí sola la disponibilidad funcional de cada aplicación.

**Variación histórica del apex:** en distintas rondas se observaron los pares Vercel terminados en `.1` y `.65`. En la última ronda comparativa, Lucy y Norm respondieron ambos con el par `.1` por UDP y TCP. El SOA se mantuvo coincidente. La causa de la variación no quedó identificada; no clasificar como propagación incompleta ni como configuración incorrecta sin evidencia adicional.

### 10.3 Correo y políticas de dominio

Los MX se comprobaron con consultas UDP y TCP a ambos nameservers. Las cuatro respuestas fueron consistentes:

| Prioridad | Destino |
|---:|---|
| 100 | `route1.mx.cloudflare.net.` |
| 80 | `route3.mx.cloudflare.net.` |
| 95 | `route2.mx.cloudflare.net.` |

La salida multilineal confirmó los nombres absolutos correctos; una salida anterior concatenada no representaba el destino real. No se detectó motivo para cambiar los MX.

TXT observados en el apex:
- `atlassian-sending-domain-verification=5200ef89-5891-46c6-bd55-c574a5376042`
- `google-site-verification=x1nuAArJmQjW7N7sbnpkPQnlCcZw9uAlUw81tN9Gj3A`
- `v=spf1 include:_spf.mx.cloudflare.net ~all`

DMARC observado:
- `v=DMARC1; p=quarantine; rua=mailto:6699686f34384fed865e10cc999ab4a9@dmarc-reports.cloudflare.net,mailto:bb2e815690f0888375f972f6@rua.dnsdoctor.dev`

Estas consultas prueban publicación DNS de los registros, no la entregabilidad integral del correo ni el alineamiento efectivo de mensajes.

### 10.4 HTTPS, redirección y canonical

Pruebas realizadas el 2026-12-03:

| URL | Resultado |
|---|---|
| `https://chalamandramagistral.com/` | HTTP 301 a `https://www.chalamandramagistral.com/` |
| `https://www.chalamandramagistral.com/` | HTTP 200; servidor Vercel |

El HTML descargado desde la URL final declaró:
- Title: `Chalamandra Magistral DecoX | Consultoría, metodologías y diseño de sistemas`
- Canonical: `https://www.chalamandramagistral.com/`

En una descarga posterior, `curl` informó IP remota `64.29.17.1`, URL final `https://www.chalamandramagistral.com/` y HTTP 200. Una ejecución previa falló al escribir en `/tmp` (curl 23); la descarga posterior a `$HOME/chalamandra-home.html` se completó y permitió inspeccionar title y canonical.

Cabeceras observadas incluyeron `server: Vercel`, `strict-transport-security: max-age=63072000`, `x-frame-options: DENY`, `x-content-type-options: nosniff` y `content-security-policy-report-only`. Esta última indica modo de reporte, no aplicación de bloqueo CSP; requiere evaluación específica antes de afirmar que CSP está haciendo enforcement.

### 10.5 Asociación Vercel y deployment de producción

Registro de inspección de Vercel reportado el 2026-12-03:

| Campo | Valor |
|---|---|
| Proyecto | `chalamandra-magistral-hlxd` |
| Project ID | `prj_bM0Y4bv6f1qdRV7Iz1NHnAsqG5LJ` |
| Dominio apex | `chalamandramagistral.com`, verificado; redirección a `www` (301) |
| Dominio canónico | `www.chalamandramagistral.com`, verificado |
| Deployment | `dpl_GaN4uXDT5s6qir2zz6Skni17AoHe` |
| Estado | `READY` |
| Repositorio | `Chalamandra-Magistral-deco/CHALAMANDRA-MAGISTRAL` |
| Rama | `main` |
| Commit de producción | `9c8d18aedaebff9aad4d4645b316c1c5bbf070a4` |
| Mensaje | `fix(build): vercel-build usa venv en ${TMPDIR:-/tmp} para Termux y Vercel` |

El commit existe en GitHub y se reportó el check de Vercel como `success`. Esta trazabilidad identifica el commit asociado al deployment inspeccionado; **no demuestra que el HEAD local de Termux coincida**. Esa comparación queda pendiente.

### 10.6 Dictamen y límites

**Verificado en el alcance de las pruebas:**
1. Los nameservers responden autoritativamente y comparten SOA serial.
2. MX son consistentes por UDP/TCP en ambos nameservers.
3. SPF y DMARC están publicados.
4. `www` y los seis subdominios consultados apuntan mediante CNAME a destinos Vercel.
5. Apex redirige a `www`; `www` responde HTTPS 200.
6. Title y canonical identifican a `www` como URL canónica.
7. Proyecto Vercel, dominios y deployment de producción fueron identificados en la inspección reportada.

**Pendiente:**
- Explicar la variación histórica de las respuestas A del apex.
- Comparar el commit de producción con el HEAD local y con el estado actual de la rama `main`.
- Auditar el contenido y comportamiento funcional del portal, formularios, analítica, consentimiento y CSP.
- Probar la disponibilidad funcional de cada subdominio de aplicación por separado.
- Verificar entregabilidad real del correo, no solo publicación de DNS.

**Control:** no se modificaron registros DNS, configuración Vercel, Workers, código de aplicación ni despliegues durante esta auditoría. Cualquier cambio posterior requiere evidencia específica y autorización explícita.

---

## 11. Actualización de evidencia — aplicaciones públicas (2026-12-03)

Se incorpora el registro técnico detallado en [CM-003 — Evidencia técnica de aplicaciones públicas](CM-003_EVIDENCIA_TECNICA_APLICACIONES_PUBLICAS.md). La inspección es estática sobre HTML y bundles JavaScript públicos; no certifica funcionamiento de backend, autenticación, pagos, persistencia ni seguridad.

### 11.1 Resumen de evidencia

| Activo / aplicación | Evidencia nueva | Estado probatorio |
|---|---|---|
| Interactive | Payment Link Stripe; `GET /api/verify-payment`; `POST /api/contact`; Calendly; CTA condicionado a configuración de `VITE_DISCOVERY_APP_URL` | Lógica cliente observada; compra y entrega no probadas; el propio cliente muestra estados pendientes |
| Triada | `POST /api/gemini`; MSAL/Entra con `acquireTokenSilent`, `acquireTokenRedirect`, `loginRedirect`, `logoutRedirect` | Integración cliente identificada; tenant y API no probados |
| Pirinola | Cadenas `stripe` y `checkout`, sin URL Stripe extraída | Evidencia insuficiente para afirmar pago integrado |
| SystemDecode | Proyecto Supabase `qusrfuwduxpuidowofgc`; métodos Supabase Auth | Auth cliente identificada; tablas/RPC de negocio no localizadas en esta búsqueda |
| TriCentric | Proyecto Supabase `xgupisrhrihiymmwdlqg`; tres tablas, tres RPC, Edge Function `srap-analysis`; CTA «COMPRAR LA VERSIÓN DIGITAL» en «Mapa de decisiones» dirigido a Stripe Payment Link | CTA comercial externo confirmado; precio, verificación, webhook, registro de compra, activación y entrega no demostrados |
| Oráculo | `POST /api/oracle` con `method`, `context`, `situation` | Contrato cliente identificable; backend no probado |

### 11.2 Diferenciación de evidencia

- La respuesta HTTPS 200 de la ruta raíz de los seis hosts acredita disponibilidad HTTP de esa ruta en el momento de la prueba, no funcionalidad integral.
- Las cadenas de SDK y sus conteos no se interpretan como operaciones de negocio.
- Los dos project refs Supabase corresponden a proyectos distintos; no hay base para fusionarlos ni reconfigurarlos.
- Las tablas y RPC identificadas en TriCentric son nombres referenciados por el cliente; sus definiciones, parámetros, efectos y políticas no se han inspeccionado.
- La presencia de Payment Links de Stripe no demuestra cobro, webhook ni entrega.
- No se ejecutaron llamadas de autenticación, RPC, Edge Functions, APIs de generación ni transacciones.

### 11.3 Prioridades de verificación

1. Interactive: endpoint de verificación, webhook, configuración de URL de entrega y autorización post-pago.
2. Triada: tenant/scopes Entra y validación server-side del token en `/api/gemini`.
3. Pirinola: chunks lazy-loaded y recorrido real para determinar si existe checkout.
4. SystemDecode: migraciones, tablas, RLS y llamadas de datos no visibles como literales en el bundle principal.
5. TriCentric: definir SQL, RLS, RPC y permisos de `srap-analysis`; investigar por separado si existe un mecanismo externo de verificación de Stripe, registro de compra, activación y entrega. El bundle solo acredita un CTA a Payment Link.
6. Oráculo: implementación server-side de `/api/oracle`, validación y límites.

**Regla:** los hallazgos actualizan el inventario de evidencia, no el estado de producción ni el estado comercial de los activos. No se modificaron DNS, servicios Supabase, Stripe, Workers, código de aplicación ni despliegues.
