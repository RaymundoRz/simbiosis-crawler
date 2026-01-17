# Scraper Starter

Plantilla mínima para un scraper con TypeScript + Playwright + Zod + retry util.

Estructura:
- `src/pom/` POMs (HomePage, DetailPage)
- `src/utils/retry.ts` util genérico de retry
- `src/schema/input.schema.ts` Zod schema de entrada
- `src/run.ts` Orquestador de ejemplo que genera un PDF en `downloads/`

Cómo usar:

```bash
cd scraper-starter
npm install
npx playwright install
npm run smoke
```

Notas:
- `page.pdf()` puede no funcionar en algunos entornos headless sin dependencias.
- Esta plantilla es un punto de partida; modifica selectores y URL según tu objetivo.
