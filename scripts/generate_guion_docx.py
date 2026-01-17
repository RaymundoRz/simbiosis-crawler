from docx import Document
from docx.shared import Pt

def add_heading(doc, text, level=1):
    doc.add_heading(text, level=level)

def add_paragraph(doc, text, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(11)

content = {
    'title': 'Guion para demo / entrevista — Crawler Simbiosis',
    'elevator': 'Este proyecto es un crawler basado en Playwright integrado en un monorepo Nx. Tiene páginas como POM (Page Object Model) para separar la lógica de interacción (p. ej. simbiosis-home.page.ts y simbiosis-about.page.ts), utilitarios para screenshots y scripts que orquestan búsquedas y guardan artefactos.',
    'objectives': [
        'Mostrar que el servicio/crawler se puede ejecutar localmente.',
        'Demostrar la búsqueda en NYSED (llenar input, buscar, abrir primer resultado).',
        'Tomar screenshots / guardar un PDF del perfil.',
        'Explicar decisiones técnicas (POM, esperas explícitas, centralización de utilidades).',
        'Responder preguntas sobre errores que surgieron (lockfile uuid, puerto en uso, flakiness de Playwright).'
    ],
    'preparation_cmds': [
        'cd /Users/raymundorojas/simbiosis-crawler',
        'npm install',
        'npx nx serve simbiosis'
    ],
    'serve_notes': 'Si aparece EADDRINUSE (puerto 30000 en uso):\n  lsof -i :30000\n  kill <PID>\nSi Nx queja de lockfile pruned por uuid@^9.0.1: npm install uuid@^9.0.1 --save-dev (parche rápido).',
    'steps': [
        ('Introducción (30–45s)', '"Voy a mostrar cómo el crawler realiza una búsqueda en la base de datos NYSED, captura resultados y guarda artefactos automatizados." — abrir el repo y señalar la estructura libs/playwright-scripts/src/lib/functions/simbiosis.'),
        ('Arquitectura (60s)', '"Usamos Nx para organizar proyectos. La lógica de navegación está en POMs — simbiosis-home.page.ts contiene los locators y métodos como fillLicenseNumber, clickGo y takeScreenshot." — mostrar archivos POM.'),
        ('Preparar y arrancar (30s)', 'Ejecutar npx nx serve simbiosis y confirmar URL.'),
        ('Ejecutar el script de ejemplo (60s)', 'Correr el script que orquesta la búsqueda: simbiosis.script.ts -> home.goto() -> fillLicenseNumber("145661") -> click Go -> usar SimbiosisAboutPage para capturar y descargar PDF. Resultado: screenshots en descargas/ y PDF.'),
        ('Mostrar artefactos y fallas mitigadas (45s)', 'Abrir descargas/ y explicar problemas resueltos: puerto ocupado, lockfile uuid, fill() no visible.'),
        ('Cierre técnico y próximos pasos (30s)', 'Mejoras pendientes: alinear versiones en package.json, añadir pruebas en CI, robustecer esperas en flujos críticos.')
    ],
    'phrases': [
        'Este repositorio es un monorepo Nx que contiene funciones y utilidades para crawler con Playwright.',
        'Implementé POMs sin try/catch en cada interacción; las esperas (waits) están centralizadas donde importan para evitar falsos negativos.',
        'La captura de pantalla es responsabilidad de un utilitario compartido (screenshot.utils.ts).',
        'Cuando ejecutamos localmente, asegurémonos de que el puerto 30000 esté libre y las dependencias coincidan entre workspaces.'
    ],
    'qa': [
        ('¿Por qué POM y no interacciones ad-hoc?', 'POM separa selectores y acciones, mejora mantenimiento y reuso; facilita pruebas y reduce duplicación.'),
        ('¿Por qué eliminaste try/catch en cada método del POM?', 'try/catch en cada acción oculta fallos y complica debugging. Es mejor dejar que la test runner o el orquestador capture errores y los maneje en un solo lugar.'),
        ('¿Cómo evitas flakiness en Playwright?', 'Uso esperas explícitas (e.g., locator.waitFor({ state: "visible" })), evitar count() para lógica de control, y emplear retries en el runner para operaciones idempotentes.'),
        ('¿Qué pasó con el error de fill() que decía "element is not visible"?', 'El input estaba en el DOM pero oculto; la solución fue abrir el panel/dropdown correspondiente y esperar explícitamente visible antes de fill().' ),
        ('¿Qué es descargas/ y por qué está ahí?', 'Carpeta por defecto para screenshots y PDF; configurable por env var en el util.'),
        ('¿Cómo arreglar uuid y pruned lockfile?', 'Alinear la versión de uuid entre root y paquetes o actualizar referencias y regenerar lockfile. En CI, mantener lockfile unificado.' )
    ],
    'notes': 'Locators principales: simbiosis-home.page.ts (input #searchInput, botón Go, #searchTable). Scripts: simbiosis.script.ts. Screenshots a descargas/. Para cambiar la licencia, modifica fillLicenseNumber("145661").',
    'checklist': [
        'npm install completado',
        'Puerto 30000 libre',
        'npx nx serve simbiosis corriendo',
        'Ejecutar script demo y confirmar artefactos en descargas/'
    ]
}

doc = Document()


# Detalle por archivo (explicaciones para incluir en el Word)
file_sections = {
    'libs/playwright-scripts/src/lib/functions/simbiosis/pages/simbiosis-home.page.ts': {
        'purpose': 'POM para la página de búsqueda NYSED. Centraliza selectores y acciones (seleccionar tipo, profesión, rellenar input y disparar búsqueda).',
        'key_methods': [
            'goto() - navega a la URL de búsqueda',
            'searchLicense(licenseNumber) - flujo completo para seleccionar tipo/profesión y buscar',
            'navToAboutUs() - abre el detalle del primer resultado y retorna AboutPage'
        ],
        'declarations': [
            'static url: string - URL pública de la página',
            'static selectors: Record[string,string] - mapa de selectores usados en la UI',
            'get locators(): Record[string, Locator] - crea Playwright locators desde selectors'
        ],
        'methods': {
            'goto()': 'async goto(): Promise<void> — navega a la URL con waitUntil: networkidle',
            'searchLicense(licenseNumber)': 'async searchLicense(licenseNumber: string): Promise<void> — flujo completo de búsqueda (dropdowns, fill, click Go)',
            'navToAboutUs()': 'async navToAboutUs(): Promise<SimbiosisAboutPage> — abre modal de detalles y retorna POM de detalle'
        },
        'improvements': [
            'Agregar isSearchReady() y validaciones previas',
            'Extraer retries/backoff para fills/clicks',
            'Soporte para paginación en resultados si aplica',
            'Exponer timeouts como parámetro o config'
        ],
        'interview_q': [
            ('¿Cómo evitarías flakiness en fills y clicks?', 'Retries con backoff, esperar visibilidad y animaciones, y centralizar timeouts.'),
            ('¿Qué devuelve navToAboutUs?','Retorna una instancia de SimbiosisAboutPage y espera que el modal esté visible.')
        ],
        'tests_suggestions': [
            'Test de humo: goto() carga la página y aparece #searchInput',
            'Test E2E: searchLicense con licencia conocida devuelve modal visible'
        ]
    },
    'libs/playwright-scripts/src/lib/functions/simbiosis/pages/simbiosis-about.page.ts': {
        'purpose': 'POM para el modal de detalle (license detail). Espera contenido y expone helpers para extraer datos del modal.',
        'key_methods': [
            'waitForContentLoaded() - espera que el modal y su contenido estén visibles',
        ],
        'declarations': [
            'static selectors: detailModal, modalBody, tableLoading',
            'get locators(): creates locators for those selectors'
        ],
        'methods': {
            'waitForContentLoaded()': 'async waitForContentLoaded(): Promise<void> — espera modalBody visible, tableLoading hidden, networkidle y 3s extra',
        },
        'improvements': [
            'Crear getLicenseData() que devuelva un objeto estructurado',
            'Manejo seguro para cerrar modal y paginación interna si existe'
        ],
        'interview_q': [
            ('¿Cómo extraerías datos estructurados del modal?', 'Mapear selectores a campos y retornar un DTO; testear contra cambios de DOM.')
        ],
        'tests_suggestions': [
            'Verificar que waitForContentLoaded completa cuando el modal se muestra',
            'Probar getLicenseData en un HTML de muestra'
        ]
    },
    'libs/playwright-scripts/src/lib/functions/simbiosis/utils/screenshot.utils.ts': {
        'purpose': 'Utilidades para capturas: full page, elemento y modal. Centraliza nombres de archivo y carpeta destino.',
        'key_methods': [
            'takeScreenshot(page, filename)',
            'takeElementScreenshot(page, selector, filename)'
        ],
        'declarations': [
            'SCREENSHOTS_DIR - directorio objetivo (env var SCREENSHOTS_DIR o descargas/)',
            'ensureScreenshotsDir() - crea carpeta si hace falta'
        ],
        'methods': {
            'takeScreenshot': 'async takeScreenshot(page, filename, options?) => Promise<string> — toma screenshot full page por defecto',
            'takeElementScreenshot': 'async takeElementScreenshot(page, selector, filename) => Promise<string> — espera selector visible y toma screenshot del elemento',
            'takeModalScreenshot': 'wrapper para takeElementScreenshot usando [role="dialog"]'
        },
        'improvements': [
            'Agregar manifest JSON con metadatos por captura',
            'Rotación/retención para limpiar artefactos viejos'
        ],
        'interview_q': [
            ('¿Por qué centralizar screenshots?', 'Facilita debugging, consistencia en nombres y permite añadir metadata de forma uniforme.')
        ],
        'tests_suggestions': [
            'Probar que takeScreenshot crea el archivo esperado en SCREENSHOTS_DIR',
            'Probar que takeElementScreenshot lanza timeout si selector no aparece'
        ]
    },
    'libs/playwright-scripts/src/lib/shared/playwright.page.ts': {
        'purpose': 'Clase base para POMs; define contractos Selectors/Locators y un goto() común.',
        'declarations': [
            'abstract class Selectors',
            'abstract class Locators',
            'class PlaywrightPage - getters SubClass/url, property page'
        ],
        'methods': {
            'goto()': 'async goto(): Promise<void> — assert this.url, waitForResponse(this.url) y page.goto(this.url).',
        },
        'improvements': [
            'Parametrizar estrategia de espera en goto (networkidle, selector, etc.)',
            'Agregar helpers retry/logging/capture'
        ],
        'interview_q': [
            ('¿Por qué una clase base?', 'Evita duplicación y asegura convenciones entre POMs; punto único para mejoras transversales.')
        ],
        'tests_suggestions': [
            'Test que goto() falle si no hay static url',
            'Test que goto() respete la estrategia de espera configurada'
        ]
    },
    'libs/playwright-scripts/src/lib/functions/simbiosis/simbiosis.script.ts': {
        'purpose': 'Orquestador del flujo: instancia POMs, ejecuta la búsqueda, espera el detalle y guarda un PDF/screenshot. Mantiene la responsabilidad de coordinar pasos y guardar artefactos.',
        'declarations': [
            'constructor(page: Page, config: Functions.Simbiosis.SimbiosisInputSchemaDto)',
            'run(): Promise<Functions.Simbiosis.SimbiosisOutputSchemaDto>'
        ],
        'methods': {
            'run()': 'async run(): Promise<Functions.Simbiosis.SimbiosisOutputSchemaDto> — crea POM, busca licenseNumber (hardcodeado), abre detalle, genera PDF y guarda archivo.'
        },
        'code_snippet': [
            "const homePage = new SimbiosisHomePage(this.page);",
            "await homePage.goto();",
            "await homePage.searchLicense(licenseNumber);",
            "const aboutPage = await homePage.navToAboutUs();",
            "const pdfBuffer = await this.page.pdf({ format: 'A4', printBackground: true });",
            "writeFileSync(pdfPath, new Uint8Array(pdfBuffer));"
        ],
        'improvements': [
            'Extraer licenseNumber a config/DTO y validar con Zod',
            'Usar fs.promises.writeFile en lugar de writeFileSync para no bloquear',
            'Agregar middleware de errores que capture artifacts y reintente'
        ],
        'interview_q': [
            ('¿Qué harías si necesitas procesar miles de licencias?', 'Implementar cola y worker pool, limitar concurrencia y reuse de contexts/browsers.')
        ],
        'tests_suggestions': [
            'Test unitario: run() crea carpeta downloads si no existe',
            'E2E: run() genera PDF con tamaño > 1KB para una licencia de prueba'
        ]
    }
}
add_paragraph(doc, content['serve_notes'])

add_heading(doc, 'Paso a paso de la demo', level=2)
for title, desc in content['steps']:
    add_heading(doc, title, level=3)
    add_paragraph(doc, desc)

add_heading(doc, 'Frases listas para decir', level=2)
for p in content['phrases']:
    add_paragraph(doc, f'- {p}')

add_heading(doc, 'Preguntas esperadas y respuestas', level=2)
for q, a in content['qa']:
    add_paragraph(doc, f'Q: {q}', bold=True)
    add_paragraph(doc, f'A: {a}')

add_heading(doc, 'Notas técnicas rápidas', level=2)
add_paragraph(doc, content['notes'])

add_heading(doc, 'Checklist', level=2)
for c in content['checklist']:
    add_paragraph(doc, f'- {c}')

add_paragraph(doc, '')
add_paragraph(doc, 'Generado automáticamente por script.')

# Añadir detalle por archivo
add_heading(doc, 'Detalle por archivo', level=2)
for filepath, info in file_sections.items():
    add_heading(doc, filepath, level=3)
    add_paragraph(doc, f"Propósito: {info['purpose']}")
    add_paragraph(doc, 'Métodos clave:')
    for m in info.get('key_methods', []):
        add_paragraph(doc, f'- {m}')
    add_paragraph(doc, 'Mejoras propuestas:')
    for im in info.get('improvements', []):
        add_paragraph(doc, f'- {im}')
    add_paragraph(doc, 'Preguntas y respuestas (ejemplos):')
    for q, a in info.get('interview_q', []):
        add_paragraph(doc, f'Q: {q}', bold=True)
        add_paragraph(doc, f'A: {a}')

output_path = 'guion_demo_simbiosis.docx'

doc.save(output_path)
print(f'Archivo creado: {output_path}')
