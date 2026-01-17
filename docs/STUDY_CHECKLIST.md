# Guía de estudio: TypeScript + Playwright + Scraping (Checklist imprimible)

Esta guía está pensada para que la domines a largo plazo y construyas sistemas robustos de scraping con Playwright, TypeScript y arquitectura escalable.

## Resumen rápido
- Prioridad: TypeScript (fundamentos → avanzado), Playwright (POM, esperas), arquitectura (retries, observabilidad, colas). 
- Formato: read, implement, test. Haz ejercicios prácticos y añade tests.

---

## 1. TypeScript esencial (da confianza para producción)
- [ ] Entender tipos primitivos, arrays, tuplas y enums
- [ ] Interfaces vs type aliases
- [ ] Functions: parámetros opcionales, default values, async/Promise<T>
- [ ] Strict mode: habilitar `strict: true` en tsconfig
- [ ] Generics: funciones y clases genéricas
- [ ] Union / Intersection types y discriminated unions
- [ ] Utility types: Partial, Pick, Omit, Record, ReturnType, Parameters
- [ ] keyof, typeof y index signatures
- [ ] Declaraciones .d.ts y consumo de librerías sin tipos

## 2. TypeScript avanzado (para infra y utilitarios)
- [ ] Mapped types y conditional types
- [ ] Advanced generics (constraints, infer)
- [ ] Tipos para errores: Result/Either pattern
- [ ] Tipado para entorno Node vs browser (lib dom/node)
- [ ] Configurar tsconfig (paths, baseUrl, declaration)

## 3. Playwright y scraping (fiabilidad)
- [ ] Conceptos: Browser, BrowserContext, Page, Locator, ElementHandle
- [ ] Estrategias de espera: waitForSelector, locator.waitFor, waitForLoadState
- [ ] Captura: page.screenshot, page.pdf, tracing, video
- [ ] POM (Page Object Model): diseño y responsabilidades
- [ ] Manejo de flakiness: retries, backoff, waitFor visible vs click directo
- [ ] Reuso de contexts y pooling de navegadores
- [ ] Headless vs headful y limitaciones de page.pdf en entornos

## 4. Arquitectura y operaciones
- [ ] Separación: POMs (seletores/acciones) + Orquestador (flows) + Workers
- [ ] Retries/backoff y circuit-breaker
- [ ] Queue-based processing: SQS/Redis/Rabbit + worker pool
- [ ] Observabilidad: screenshots, HTML, traces, métricas, logs estructurados
- [ ] Artefactos: naming conventions, retención y subida a storage (S3)
- [ ] Legal: robots.txt, TOS, rate limiting

## 5. Testing y CI
- [ ] Unit tests (Vitest/Jest) para utilitarios y parsers
- [ ] E2E tests reproducibles con Playwright y POMs
- [ ] Humo en CI: job que levante servicio y ejecute un flujo breve
- [ ] Guardar artefactos (screenshots/videos/html) en runs de CI

## 6. Buenas prácticas y antipatróns
- [ ] Evitar `any` salvo justificado
- [ ] No usar sleeps fijos; usar esperas basadas en selectores
- [ ] No abrir demasiados browsers sin límite
- [ ] Guardar artifacts en fallo
- [ ] No comprometer secrets en el repo

## 7. Ejercicios sugeridos (rápido → avanzado)
- Nivel básico: DTOs TypeScript + parsing simple (HTML → DTO)
- Nivel intermedio: POMs + E2E que usen POMs
- Nivel intermedio: retry util genérico + Zod validator
- Nivel avanzado: worker pool + cola + upload artifacts

## 8. Recursos recomendados
- TypeScript Handbook (official)
- Effective TypeScript (Dan Vanderkam)
- Playwright docs (official)
- Zod docs
- MDN web docs

## 9. Plan de 3 meses (hitos)
- Mes 1: TypeScript + Playwright básico + POM
- Mes 2: Retries, Zod, tests y robustecimiento del POM
- Mes 3: Concurrency, queue workers, CI y observabilidad

---

Generado: checklist para estudiar y aplicar en proyectos de scraping con Playwright y TypeScript.
