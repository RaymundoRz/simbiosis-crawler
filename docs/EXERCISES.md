# Ejercicios / Issues sugeridos (8) para el template scraper-starter

1. Implementar getLicenseData en `src/pom/detail.page.ts`.
   - Objetivo: parsear campos del modal y devolver un DTO typed.
   - Verificación: añadir unit test que compare objeto parseado con HTML de muestra.

2. Añadir isSearchReady() en `HomePage` y usarlo antes de hacer `search()`.
   - Objetivo: encapsular precondiciones de la UI.
   - Verificación: test que falla cuando isSearchReady devuelve false.

3. Reemplazar `writeFile` síncrono por `fs.promises.writeFile` y manejar errores.
   - Objetivo: no bloquear event loop.
   - Verificación: linters stables y test que simule error de escritura.

4. Añadir un wrapper de retries en `src/utils/retry.ts` con opción de abort signal.
   - Objetivo: soportar cancelación y retries configurables.
   - Verificación: test de integración que use abort controller.

5. Implementar upload de artifacts a S3 (o simulado) después de generar PDF.
   - Objetivo: externalizar storage y limpiar disco local.
   - Verificación: artefactos subidos a bucket/local simulado.

6. Agregar un job de GH Actions que ejecute pruebas E2E contra una página de ejemplo
   (usar `playwright install --with-deps`).
   - Objetivo: pruebas reproducibles en CI.
   - Verificación: workflow que produce artifacts y pasa en PR.

7. Implementar paginación en POM (iterador async *rows()).
   - Objetivo: soportar búsquedas con múltiples páginas de resultados.
   - Verificación: test que recupere todos los rows de una HTML paginada.

8. Añadir trazas Playwright (trace) y guardar en caso de fallo.
   - Objetivo: mejorar debugging en CI.
   - Verificación: al fallar una ejecución E2E, existe un .zip trace disponible.

---

Puedes convertir cada ejercicio en un Issue en GitHub o en tareas en tu tracker; aquí están listos para copiar/pegar.
