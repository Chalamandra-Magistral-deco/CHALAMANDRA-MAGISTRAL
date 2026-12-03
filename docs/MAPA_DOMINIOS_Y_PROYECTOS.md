# Mapa de dominios y proyectos — Chalamandra Magistral

**Versión:** 1.0  
**Fecha de corte:** 2026-12-03  
**Repositorio:** `Chalamandra-Magistral-deco/CHALAMANDRA-MAGISTRAL`  
**Estado:** Mapa operativo documentado con evidencia DNS, HTTPS y Vercel; no equivale a auditoría funcional de todas las aplicaciones.

## 1. Principio de arquitectura

- `chalamandramagistral.com` es la identidad y puerta de entrada institucional de la empresa.
- `www.chalamandramagistral.com` es el hostname canónico del portal institucional.
- Los subdominios separan aplicaciones y productos.
- CatedralX y Agents son motores internos; no son el punto de entrada institucional ni deben confundirse con las ofertas comerciales.
- Los nombres de proyecto de Vercel son identificadores internos y no tienen que coincidir con los nombres comerciales.
- La asociación DNS o de dominio no demuestra que la aplicación esté funcional, segura, vendible o generando ingresos.

## 2. Mapa dominio → DNS → Vercel

| Host público | DNS observado | Destino DNS | Proyecto Vercel asociado según inventario/inspección | Función declarada |
|---|---|---|---|---|
| `chalamandramagistral.com` | A | `64.29.17.1`, `216.198.79.1` en la ronda más reciente; históricamente también `64.29.17.65`, `216.198.79.65` | `chalamandra-magistral-hlxd` | Entrada institucional; redirección 301 a `www` |
| `www.chalamandramagistral.com` | CNAME | `456c8d5bbdf78746.vercel-dns-017.com` | `chalamandra-magistral-hlxd` | Portal institucional canónico |
| `interactive.chalamandramagistral.com` | CNAME | `4e33289ab7aa5ae2.vercel-dns-017.com` | `interactive-decox` | Aplicación/producto Interactive DecoX |
| `triada.chalamandramagistral.com` | CNAME | `38cca33ba2839761.vercel-dns-017.com` | `chalamandra-triada` | Aplicación Triada |
| `pirinola.chalamandramagistral.com` | CNAME | `ee704d4a3fb96700.vercel-dns-017.com` | `pirinola-neural` | Aplicación Pirinola |
| `systemdecode.chalamandramagistral.com` | CNAME | `ed24609492b0d3a5.vercel-dns-017.com` | `system-decode-magis-v12-0-flux` | Producto SystemDecode |
| `tricentric.chalamandramagistral.com` | CNAME | `4c38bd9f91da1aaa.vercel-dns-017.com` | `tricentric-integration` | Aplicación Tricentric Integration |
| `oraculo.chalamandramagistral.com` | CNAME | `b5cd75d857d3a639.vercel-dns-017.com` | `or-culo-chalamandra` | Producto Oráculo Chalamandra |

**Alcance:** los CNAME de `www` y los seis subdominios se observaron en consultas DNS a ambos nameservers. Las asociaciones de proyectos de subdominios proceden del inventario previo; en esta fase se inspeccionó directamente en Vercel el proyecto institucional y sus dos dominios. No se afirma que los seis proyectos de aplicaciones hayan sido revalidados en el panel de Vercel durante esta ronda.

## 3. Nameservers y SOA

Nameservers delegados:
- `lucy.ns.cloudflare.com`
- `norm.ns.cloudflare.com`

SOA observado en ambos:
- MNAME: `lucy.ns.cloudflare.com`
- RNAME: `dns.cloudflare.com`
- Serial: `2421408414`
- Refresh: `10000`
- Retry: `2400`
- Expire: `604800`
- Minimum: `1800`

Los seriales coincidieron en las consultas realizadas. Esto no elimina la posibilidad de variación de respuestas entre nodos anycast o momentos distintos.

## 4. Variación histórica del apex A

Se observaron dos pares de direcciones en distintas rondas:

- Par `.1`: `64.29.17.1`, `216.198.79.1`
- Par `.65`: `64.29.17.65`, `216.198.79.65`

En la ronda más reciente, Lucy y Norm devolvieron el par `.1` por UDP y TCP. El SOA mantuvo el mismo serial. La causa de la variación no se determinó.

**No inferir:** propagación incompleta, zona mal sincronizada, error de configuración ni necesidad de cambiar registros. No se autoriza ningún cambio DNS a partir de esta evidencia aislada.

## 5. Correo del dominio

MX verificados por UDP y TCP en ambos nameservers:

| Prioridad | Destino |
|---:|---|
| 100 | `route1.mx.cloudflare.net.` |
| 80 | `route3.mx.cloudflare.net.` |
| 95 | `route2.mx.cloudflare.net.` |

TXT apex:
- `atlassian-sending-domain-verification=5200ef89-5891-46c6-bd55-c574a5376042`
- `google-site-verification=x1nuAArJmQjW7N7sbnpkPQnlCcZw9uAlUw81tN9Gj3A`
- `v=spf1 include:_spf.mx.cloudflare.net ~all`

DMARC:
`v=DMARC1; p=quarantine; rua=mailto:6699686f34384fed865e10cc999ab4a9@dmarc-reports.cloudflare.net,mailto:bb2e815690f0888375f972f6@rua.dnsdoctor.dev`

La verificación acredita publicación de registros DNS, no la entregabilidad completa ni la autenticación efectiva de mensajes reales.

## 6. Comportamiento HTTPS del portal institucional

Pruebas del 2026-12-03:

| URL | Resultado |
|---|---|
| `https://chalamandramagistral.com/` | HTTP 301 → `https://www.chalamandramagistral.com/` |
| `https://www.chalamandramagistral.com/` | HTTP 200, servidor Vercel |

HTML recuperado:
- Title: `Chalamandra Magistral DecoX | Consultoría, metodologías y diseño de sistemas`
- Canonical: `https://www.chalamandramagistral.com/`

Cabeceras observadas incluyen HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff` y `Content-Security-Policy-Report-Only`. CSP está en modo de reporte en la respuesta observada; no afirmar que aplica bloqueo.

## 7. Proyecto Vercel institucional y deployment

Inspección reportada el 2026-12-03:

| Campo | Valor |
|---|---|
| Proyecto Vercel | `chalamandra-magistral-hlxd` |
| Project ID | `prj_bM0Y4bv6f1qdRV7Iz1NHnAsqG5LJ` |
| Apex | `chalamandramagistral.com`, verificado, redirect a `www` |
| Producción/canónico | `www.chalamandramagistral.com`, verificado |
| Deployment | `dpl_GaN4uXDT5s6qir2zz6Skni17AoHe` |
| Estado | `READY` |
| Repositorio | `Chalamandra-Magistral-deco/CHALAMANDRA-MAGISTRAL` |
| Rama | `main` |
| Commit | `9c8d18aedaebff9aad4d4645b316c1c5bbf070a4` |
| Mensaje | `fix(build): vercel-build usa venv en ${TMPDIR:-/tmp} para Termux y Vercel` |

El commit se reportó existente en GitHub y con check de Vercel `success`. Falta comparar ese SHA con el HEAD local de Termux; no afirmar sincronía local.

## 8. Inventario de correo y aplicaciones: límites de alcance

- El registro `api.chalamandramagistral.com` no apareció en las consultas DNS previas. Esto no demuestra ausencia de APIs internas, rutas serverless o servicios externos.
- La disponibilidad funcional de los seis subdominios no se ha validado con pruebas HTTP y funcionales en esta actualización.
- El proyecto institucional y sus dominios se inspeccionaron en Vercel. Las asociaciones de los seis proyectos de aplicaciones corresponden al inventario previo y requieren revalidación individual si se necesita certeza actual.
- La publicación DNS no demuestra propiedad jurídica, estado comercial, ventas, margen ni seguridad integral.

## 9. Pendientes de validación

1. Explicar la variación histórica del apex A con evidencia adicional.
2. Comparar el commit de producción con el HEAD local y con la rama `main`.
3. Validar individualmente HTTP/TLS y funcionamiento de cada subdominio.
4. Revalidar en Vercel la asociación de cada aplicación.
5. Revisar CSP, formularios, analítica, consentimiento y contenido institucional.
6. Probar entregabilidad real de correo y alineamiento SPF/DKIM/DMARC.

## 10. Regla de cambio

Este documento registra hechos; no autoriza cambios. No modificar DNS, dominios Vercel, Workers, repositorios ni despliegues sin evidencia específica, análisis de impacto y autorización expresa.

---

**Documento relacionado:** [CM-002 — Catálogo Maestro de Activos](CM-002_CATALOGO_MAESTRO_ACTIVOS.md).
