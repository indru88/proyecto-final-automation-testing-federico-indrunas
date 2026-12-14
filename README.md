# Proyecto Final de Automatización QA

Framework de pruebas funcionales en Python y Pytest para el flujo de compra de
[SauceDemo](https://www.saucedemo.com/) y el recurso `/posts` de
[JSONPlaceholder](https://jsonplaceholder.typicode.com/guide/).

Selenium WebDriver y Page Object Model separan los selectores y las interacciones
de las aserciones UI. Requests ejecuta las solicitudes HTTP. Los casos
parametrizados leen CSV y JSON, y Faker genera nombres ficticios con una semilla
fija para una variante del checkout.

## Instalación

Se requiere Python 3.12, Google Chrome, Git y acceso a Internet. Selenium Manager
resuelve ChromeDriver durante la primera ejecución local.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En PowerShell, activá el entorno con `.\.venv\Scripts\Activate.ps1`.
El modo visible requiere una sesión gráfica. Agregá `--headless` en servidores
o terminales sin pantalla. Las variables de entorno son opcionales.

| Variable | Uso | Predeterminado |
| --- | --- | --- |
| `UI_BASE_URL` | URL raíz de la UI | `https://www.saucedemo.com` |
| `API_BASE_URL` | URL raíz de la API | `https://jsonplaceholder.typicode.com` |
| `CHROME_BINARY` | Ruta de una instalación de Chrome específica | Detección automática |

## Ejecución

```bash
pytest
pytest --headless -m ui
pytest -m api
pytest --headless -m smoke
pytest --headless -m regression
pytest --headless -m e2e
pytest --headless --html=reports/report.html --self-contained-html
```

- `passed` indica que se cumplieron las aserciones. `failed` indica un fallo
  durante el caso y `error` suele señalar problemas de preparación o cierre.
  `skipped` identifica casos omitidos.
- El HTML muestra el estado y la duración por caso. Expandí una fila para ver
  el detalle del fallo y la captura, cuando el navegador esté disponible.
- Las capturas PNG se guardan en `screenshots/` con nombre de caso y fecha UTC.
  El log en `logs/automation.log` registra pasos, errores y rutas de capturas,
  con rotación por tamaño. Los artefactos locales se excluyen de Git.

## Estructura

| Ubicación | Contenido |
| --- | --- |
| `pages/` | Page Objects de login, inventario, carrito y checkout |
| `tests/ui/` y `tests/api/` | Escenarios UI y API con aserciones |
| `data/` | Credenciales públicas de demo, datos ficticios y cuerpos POST |
| `conftest.py` y `utils/` | Fixtures, logging, lectores y captura de evidencia |
| `reports/`, `screenshots/`, `logs/` | Resultados generados al ejecutar |
| `.github/workflows/tests.yml` | Workflow de GitHub Actions |

## GitHub Actions

El workflow se dispara al hacer push a `main` o abrir un pull request hacia
esa rama. Ejecuta Python 3.12 y Chrome headless en Ubuntu. Conserva el HTML,
los logs y las capturas disponibles como el artefacto `evidencia-qa`, incluso
si pytest falla. El estado de la primera ejecución quedará disponible en
**Actions → Automatización QA** tras publicar el repositorio.

## Limitaciones y trazabilidad

Los servicios demo pueden cambiar o quedar temporalmente inaccesibles.
JSONPlaceholder simula POST y DELETE. El POST devuelve un ID de ejemplo y
el recurso original sigue disponible después del DELETE. La suite cubre
Chrome de escritorio y evita umbrales de latencia como condición de aprobación.

El [documento QA](docs/QA.md) contiene la matriz de cobertura, los resultados
de la ejecución y la verificación del mecanismo de capturas.
