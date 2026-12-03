# Registro de evidencia técnica — aplicaciones públicas de Chalamandra Magistral

**Fecha de inspección:** 2026-12-03  
**Repositorio documental:** `Chalamandra-Magistral-deco/CHALAMANDRA-MAGISTRAL`  
**Método:** recuperación HTTP de HTML y bundles JavaScript públicos; búsqueda de cadenas y lectura de fragmentos alrededor de llamadas identificables.  
**Naturaleza:** inspección estática del cliente. No equivale a prueba de backend, seguridad, autenticación real, pagos, persistencia ni aceptación funcional.

## 1. Alcance y criterio probatorio

Se inspeccionaron los seis hosts públicos:

- `interactive.chalamandramagistral.com`
- `triada.chalamandramagistral.com`
- `pirinola.chalamandramagistral.com`
- `systemdecode.chalamandramagistral.com`
- `tricentric.chalamandramagistral.com`
- `oraculo.chalamandramagistral.com`

En la ronda HTTP comunicada, los seis respondieron **HTTPS 200** en la ruta raíz. Esto acredita respuesta HTTP de la página raíz en el momento de la prueba; no acredita que la aplicación termine de renderizar, que sus APIs estén disponibles ni que sus operaciones de negocio concluyan.

Criterios:
- **Observado en cliente:** cadena, URL, método o llamada presente en el bundle.
- **Contrato cliente identificable:** método HTTP, ruta, parámetros o estructura de respuesta observables.
- **No probado:** disponibilidad del servidor, permisos, políticas RLS, datos, autenticación real, pago, webhook, entrega o resultado de negocio.
- Los conteos de palabras como `supabase`, `stripe` o `error` no se usan como métrica funcional: los bundles incluyen código de dependencias y SDKs.

## 2. Matriz ejecutiva

| Aplicación | Evidencia estática identificada | Estado probatorio |
|---|---|---|
| Interactive | Payment Link de Stripe; `GET /api/verify-payment`; `POST /api/contact`; Calendly y WhatsApp | Contratos cliente y destinos comerciales observados; compra y entrega no probadas |
| Triada | `POST /api/gemini`; Microsoft Entra mediante MSAL; adquisición/renovación de token | Flujo cliente identificable; API y tenant no probados |
| Pirinola | Referencias textuales a Stripe/checkout en el bundle inicial; sin dominio Stripe extraído de sus URLs | Insuficiente para afirmar integración de pago |
| SystemDecode | Cliente Supabase; métodos de Auth; proyecto `qusrfuwduxpuidowofgc` | Autenticación cliente identificada; tablas/RPC de negocio no localizadas en la búsqueda realizada |
| TriCentric | Supabase Auth; tres tablas; tres RPC; Edge Function `srap-analysis`; Payment Link de Stripe en CTA «COMPRAR LA VERSIÓN DIGITAL» dentro de «Mapa de decisiones» | CTA comercial externo confirmado; verificación de pago, webhook, activación y entrega no localizados en el bundle inspeccionado |
| Oráculo | `POST /api/oracle`; solicitud con `method`, `context`, `situation` | Contrato cliente identificable; backend y respuesta real no probados |

## 3. Evidencia por aplicación

### 3.1 Interactive

Bundle inspeccionado: `/assets/index-CcRtp-G0.js`.

Evidencia:
- Payment Link de Stripe presente en el bundle: `https://buy.stripe.com/cNi8wP0DF8ds2Pu6uCgfu01`.
- Calendly: `https://calendly.com/chalamandra/discovery`.
- Destino WhatsApp construido dinámicamente mediante `wa.me`; el número observado en el fragmento estaba vacío, por lo que no se acredita un destino utilizable.
- Formulario de contacto: `POST /api/contact`, con JSON que incluye los campos del formulario. El cliente comprueba respuesta HTTP satisfactoria y muestra estados de éxito/error.
- Verificación de pago: `GET /api/verify-payment?session_id=...`.
- El cliente acepta la verificación únicamente si la respuesta es satisfactoria, `verified` es verdadero y `service === "discovery"`.
- El código muestra estados `CHECKOUT PENDIENTE DE CONFIGURACIÓN` y `ENTREGA INTERACTIVA PENDIENTE`. El CTA de adquisición condiciona el enlace a la configuración de la URL de la aplicación entregable; el propio texto indica configurar `VITE_DISCOVERY_APP_URL` después de desplegar y verificar dicha aplicación.

Dictamen: existe lógica cliente de contacto y verificación de pago, además de un Payment Link. No se probó una sesión de Stripe, webhook, endpoint de verificación, activación de compra ni entrega. El estado de configuración pendiente impide clasificar el recorrido comercial completo como operativo.

### 3.2 Triada

Bundle inspeccionado: `/assets/index-HL5nBzhQ.js`.

Evidencia:
- Solicitud `POST /api/gemini`.
- El cliente serializa el payload como JSON y añade `Authorization: Bearer <access_token>` cuando obtiene token.
- Se identificaron llamadas MSAL: `acquireTokenSilent`, `acquireTokenRedirect`, `loginRedirect` y `logoutRedirect`.
- La búsqueda de `loginPopup` no encontró coincidencias; no documentar autenticación popup.
- El cliente trata HTTP 401 como sesión no autorizada y dispara un evento para solicitar autenticación/renovación.

Dictamen: integración cliente con Microsoft Entra/MSAL y una ruta de API Gemini identificadas. No se verificaron tenant, scopes, registro de aplicación, secretos de servidor, disponibilidad de `/api/gemini`, autorización ni respuesta de Gemini.

### 3.3 Pirinola

Bundle inicial inspeccionado: `/assets/index-CnBvELz0.js`.

Evidencia:
- Aparecen coincidencias textuales con `stripe` y `checkout`.
- La extracción de URLs no encontró un dominio de Stripe ni un destino de pago identificable.
- En esta ronda no se recuperaron nombres de tablas, rutas API propias ni contratos de pago.

Dictamen: evidencia insuficiente para afirmar que Pirinola tenga checkout o cobro integrado. Pendiente inspeccionar chunks lazy-loaded y el flujo visible de la aplicación. No clasificar como producto con pago operativo.

### 3.4 SystemDecode

Bundle inspeccionado: `/assets/index-DD6uleOU.js`.

Proyecto Supabase identificado:
- Host: `qusrfuwduxpuidowofgc.supabase.co`.
- Se observó una clave con prefijo `sb_publishable_` en el bundle. No se reproduce aquí su valor. Una publishable key está diseñada para uso cliente y no equivale a una clave `service_role`; su exposición no acredita por sí sola una vulnerabilidad.

Métodos de autenticación identificados:
- `signInWithPassword`
- `signUp`
- `signOut`
- `getSession`
- `getUser`
- `onAuthStateChange`

La búsqueda de llamadas cliente con nombres literales en `.from("...")` y `.rpc("...")` no devolvió nombres de tablas o RPC de negocio para este bundle. El bundle sí contiene código del SDK de Supabase y rutas/servicios internos como `/api/broadcast`, `/vector`, `/iceberg` y `/recovery`; no deben interpretarse automáticamente como endpoints propios de la aplicación ni como operaciones de negocio verificadas. La cadena `http://localhost:9999` aparece dentro del bundle, pero no se atribuye al backend de producción.

Dictamen: cliente Supabase y operaciones de Auth identificados. Modelo de datos de negocio, funciones Edge propias, políticas RLS y arquitectura de servidor quedan pendientes de rastreo. La ausencia de nombres literales en esta búsqueda no demuestra ausencia de base de datos.

### 3.5 TriCentric

Bundle inspeccionado: `/assets/index-BWOUFAtZ.js`.

Proyecto Supabase identificado:
- Host: `xgupisrhrihiymmwdlqg.supabase.co`.
- Se observó una clave con prefijo `sb_publishable_`; no se reproduce su valor.

Métodos de autenticación identificados:
- `signInWithPassword`
- `signUp`
- `signOut`
- `getSession`
- `getUser`
- `onAuthStateChange`

Tablas referenciadas por llamadas cliente:
- `tricentric_practices`
- `user_achievements`
- `user_profiles`

RPC referenciadas por llamadas cliente:
- `complete_evaluation`
- `complete_tricentric_practice`
- `ensure_user_profile`

Función Edge:
- `srap-analysis`, invocada mediante `supabase.functions.invoke`.
- El cliente obtiene la sesión y exige una sesión antes de ejecutar el análisis; si no existe, muestra un mensaje de inicio de sesión.

Comercio — componente `hw` de la sección `offer`:
- Variable `cw` definida con el Payment Link: `https://buy.stripe.com/8x228raef65k1Lq6uCgfu00`.
- El componente presenta la oferta «Mapa de decisiones» y el encabezado «¿Tienes una decisión difícil?».
- Describe tres etapas: «01 · OBSERVA», «02 · EXPLORA» y «03 · ELIGE».
- Presenta dos CTA distintos: «COMENZAR EL MAPA», con destino interno `#exam`, y «COMPRAR LA VERSIÓN DIGITAL», con `href:cw`, `target:"_blank"` y `rel:"noreferrer"`.
- La inspección del bundle no encontró referencias asociadas a este componente a `MXN`, `USD`, `precio`, `premium`, `entrega`, `success_url`, `session_id`, `verify-payment` o `webhook`. Las coincidencias de `download` observadas corresponden a código genérico del SDK, no a una entrega comercial identificada.

Dictamen: queda confirmado un CTA comercial que dirige a un Stripe Payment Link desde la oferta «Mapa de decisiones». El CTA de uso gratuito `#exam` y el CTA de compra externa son recorridos separados en el componente inspeccionado. No hay evidencia en este bundle de que el pago desbloquee `#exam`, registre derechos de compra o active una entrega digital. No se identificaron en esta inspección precio, Checkout Session controlada por la aplicación, URL de retorno, verificación server-side, webhook ni mecanismo de fulfillment. Las tablas, RPC y Edge Function de Supabase continúan siendo referencias cliente; sus definiciones y permisos no se han probado.

### 3.6 Oráculo

Bundle inspeccionado: `/assets/index-BORKyY5N.js`.

Evidencia:
- Solicitud `POST /api/oracle`.
- JSON enviado: `{ method, context, situation }`.
- El cliente comprueba `response.ok`, procesa JSON y busca texto en la primera respuesta de `candidates`.

Dictamen: contrato de solicitud/respuesta identificable en el cliente. No se verificaron disponibilidad de la ruta, proveedor de IA, autenticación, límites, validación del servidor ni resultados reales.

## 4. Comparación de proyectos Supabase

| Aplicación | Project ref | Tablas de negocio identificadas | RPC identificadas |
|---|---|---|---|
| SystemDecode | `qusrfuwduxpuidowofgc` | No localizadas en esta inspección | No localizadas en esta inspección |
| TriCentric | `xgupisrhrihiymmwdlqg` | `tricentric_practices`, `user_achievements`, `user_profiles` | `complete_evaluation`, `complete_tricentric_practice`, `ensure_user_profile` |

Son dos proyectos distintos. No hay evidencia en esta inspección que justifique consolidarlos, fusionarlos o modificar sus configuraciones.

## 5. Riesgos y verificaciones pendientes

1. **Interactive:** probar en entorno controlado el endpoint de verificación, webhook firmado, correspondencia de servicio/Price ID, configuración de `VITE_DISCOVERY_APP_URL` y control de acceso a la entrega. No simular pagos reales sin autorización.
2. **Triada:** verificar tenant, scopes, redirect URIs, protección de `/api/gemini`, validación del token en servidor y límites de consumo.
3. **Pirinola:** inspeccionar chunks lazy-loaded y confirmar si hay flujo de pago o solo cadenas residuales.
4. **SystemDecode:** rastrear componentes que llaman a Supabase, migraciones, funciones Edge, tablas y políticas RLS. No asumir que la ausencia de `.from("...")` en el bundle principal significa ausencia de datos.
5. **TriCentric:** revisar definiciones SQL/migraciones de las tres RPC y tres tablas, RLS, autorización de la Edge Function y manejo de errores.
6. **Oráculo:** revisar implementación server-side de `/api/oracle`, proveedor, validación de entradas y límites.
7. **Todos:** realizar pruebas funcionales con cuentas/datos de prueba, sin exponer secretos ni datos personales; registrar comando, fecha, respuesta y resultado.

## 6. Límites y regla de cambio

- Un HTTP 200 en la raíz no certifica el funcionamiento de APIs, login, pagos, persistencia ni generación.
- Una llamada cliente no acredita que la ruta exista o esté desplegada.
- Una tabla o RPC nombrada en un bundle no acredita su definición o permisos en la base de datos.
- Una URL de Stripe no acredita Payment Intent, Checkout Session, webhook, conciliación ni entrega.
- Los bundles pueden contener SDKs, dependencias, cadenas residuales y módulos no ejecutados.
- No se hicieron cambios de DNS, Vercel, Supabase, Stripe, Workers, código de aplicación ni secretos.
- Este registro actualiza la evidencia documental; no autoriza cambios en los servicios auditados.

## 7. Fuentes de evidencia

Fuente primaria: bundles JavaScript públicos recuperados desde los seis hosts indicados, con nombres de archivo y cadenas/métodos consignados por aplicación. Para TriCentric, la inspección de terminal del 2026-12-03 recuperó el fragmento completo del componente comercial desde `/assets/index-BWOUFAtZ.js`, incluyendo la definición de `cw` y el componente `hw`. No se conservaron aquí copias binarias ni hashes SHA-256 de los bundles; por tanto, este registro describe la evidencia observada en esa fecha, no una reproducción criptográficamente fijada.

---
