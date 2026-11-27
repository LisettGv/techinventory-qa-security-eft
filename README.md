# 🛡️ TechInventory — Aseguramiento de la Calidad, Seguridad y Cumplimiento Normativo (ISY1102)

Repositorio oficial de evidencias, automatización de pruebas y remediaciones arquitectónicas desarrolladas para la **Evaluación Final Transversal (EFT)** de la asignatura *Seguridad y Calidad en el Desarrollo de Software* (Duoc UC - Sección 003D).

## 👥 Equipo de Trabajo
- **Integrantes:** Lisett Granadillo, Benjamín Báez
- **Docente:** Prof. Erwin Aguilera Segura
- **Fecha:** Diciembre 2026

---

## 🧪 Resumen de Pruebas Ejecutadas (Enfoque Shift-Left)

| Caso | Herramienta | Tipo de Prueba | Resultado Clave | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **CP-01** | Selenium WebDriver | Funcional E2E | Flujo de login y catálogo validado en **4.46 s** (0 errores) | ✅ Aprobado |
| **CP-02** | SonarQube | Análisis Estático (SAST) | Quality Gate **Passed** · **0** vulnerabilidades críticas · 16 code smells | ✅ Aprobado |
| **CP-03** | OWASP ZAP | Seguridad Dinámica (DAST) | Inyección SQL neutralizada (**HTTP 200 OK**) · FAIL-NEW: 0 | ✅ Aprobado |
| **CP-04** | Apache JMeter | Carga y Estrés | **200 usuarios concurrentes** · Latencia prom. **22 ms** · **0.00%** error | ✅ Aprobado |
| **CP-05** | Google Lighthouse | Auditoría Web Local | Mejores Prácticas **100/100** · SEO **91/100** · Accesibilidad **81/100** | ✅ Aprobado |
| **CP-06** | GTmetrix | Rendimiento Web Externo | **Grado A** (98% Performance) · LCP **853 ms** · TBT **0 ms** | ✅ Aprobado |

---

## 🛠️ Remediaciones Técnicas Implementadas

- **`DEF-01` (Grave):** Implementación de `GlobalExceptionHandler` en Spring Boot para suprimir *stack traces* en producción y responder con mensajes JSON genéricos (`HTTP 400/500`).
- **`DEF-02` (Moderado):** Incorporación de cabeceras HTTP de endurecimiento (`Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`).
- **`MEJ-01` (Preventivo):** Automatización de *Quality Gates* con SonarQube y OWASP ZAP mediante GitHub Actions (`.github/workflows/security-quality-ci.yml`).