# Proyecto Final de Automatización QA

## 1. Storytelling

Una persona entra en SauceDemo para comprar una mochila. Inicia sesión, revisa el
catálogo, ordena los productos por precio y agrega la mochila al carrito. Confirma
el contenido, completa el formulario con datos ficticios, revisa el resumen y
finaliza la compra. SauceDemo muestra «Thank you for your order!».

## 2. Requerimientos ágiles

| Épica | Feature | Historia | Criterio de aceptación |
| --- | --- | --- | --- |
| Compra web | Autenticación | HU-01. Como visitante quiero iniciar sesión para acceder a los productos. | Una cuenta válida llega al inventario. Credenciales inválidas y cuentas bloqueadas muestran el aviso correspondiente y conservan el formulario. |
| Compra web | Catálogo | HU-02. Como comprador quiero ordenar por precio para comparar productos. | Se muestran varios productos y se conserva el catálogo al ordenar los precios de menor a mayor. |
| Compra web | Carrito | HU-03. Como comprador quiero gestionar el contenido del carrito. | La mochila aparece al agregarla y desaparece al retirarla. |
| Compra web | Checkout | HU-04. Como comprador quiero obtener confirmación al finalizar el pedido. | El resumen incluye la mochila y el sitio confirma la compra. |
| API REST | Lectura | HU-05. Como consumidor de la API quiero consultar publicaciones y reconocer una búsqueda sin resultado. | El recurso existente devuelve su esquema JSON. El inexistente responde 404 con objeto vacío. |
| API REST | Escritura simulada | HU-06. Como consumidor de la API quiero comprobar las respuestas de alta y baja. | El alta devuelve 201 y los datos enviados con ID 101. La baja devuelve 200 con objeto vacío y el recurso original permanece consultable. |

## 3. Plan de pruebas

- **Alcance**. Autenticación, catálogo, carrito y compra en Chrome de escritorio, y métodos GET, POST y DELETE para publicaciones en JSONPlaceholder.
- **Objetivo**. Validar el resultado observable de cada comportamiento y conservar evidencia diagnóstica cuando falle un caso UI.
- **Estrategia**. Smoke para acceso a inventario y lectura de un post. Regresión para todos los escenarios, con datos parametrizados y un perfil de navegador nuevo por ejecución UI.
- **Recursos**. Python 3.12, Pytest, Selenium, Chrome, Requests, los dos servicios públicos y datos ficticios versionados en el repositorio. GitHub Actions ejecutará la misma suite en Ubuntu.
- **Cronograma de trabajo**. Primera etapa de configuración y datos, segunda etapa de automatización UI y API, y tercera etapa de ejecución, evidencias, documentación y publicación.
- **Criterio de salida**. Pasan los casos mínimos, el reporte incluye duraciones, un fallo controlado produce evidencia incrustada y se verifica la ejecución de CI tras publicar el repositorio.

## 4. Casos de prueba

| Caso | Historia | Tipo | Pasos y datos | Resultado esperado |
| --- | --- | --- | --- | --- |
| UI-001 | HU-01 | Positivo, smoke | Abrir login y enviar la cuenta pública estándar del CSV. | El inventario muestra Products. |
| UI-002 | HU-01 | Negativo | Enviar credenciales incorrectas y, en otra ejecución, usar la cuenta bloqueada del CSV. | El aviso coincide con la causa y el formulario sigue disponible. |
| UI-003 | HU-02 | Positivo | Autenticarse, leer catálogo y precios, y elegir precio ascendente. | Se conservan los productos y precios en el orden esperado. |
| UI-004 | HU-03 | Positivo | Agregar Sauce Labs Backpack, abrir el carrito y retirarla. | La mochila aparece antes de retirarla y el carrito queda vacío. |
| UI-005 | HU-04 | E2E | Agregar la mochila, iniciar checkout, cargar datos fijos o nombres de Faker con semilla 42, revisar el resumen y finalizar. | El resumen muestra la mochila y el sitio confirma el pedido. |
| API-001 | HU-05 | Positivo, smoke | GET `/posts/1`. | 200, objeto JSON con ID 1, tipos correctos y texto presente. |
| API-002 | HU-06 | Positivo | POST `/posts` con los dos payloads del JSON externo. | 201, ID 101 y valores enviados con los tipos esperados. |
| API-003 | HU-06 | Positivo | DELETE `/posts/1` y consultar el mismo recurso con GET. | 200 y objeto vacío. El GET sigue devolviendo el post 1. |
| API-005 | HU-05 | Negativo | GET `/posts/999999`. | 404 con objeto JSON vacío. |

## 5. Ejecución

Ejecución local del 14 de diciembre de 2026 contra los servicios públicos,
en Linux con Python 3.12.3 y Chrome 156. Pytest terminó con código 0.

| Caso | Resultado en la suite headless |
| --- | --- |
| UI-001 | 1 aprobado |
| UI-002 | 2 aprobados |
| UI-003 | 1 aprobado |
| UI-004 | 1 aprobado |
| UI-005 | 2 aprobados |
| API-001 | 1 aprobado |
| API-002 | 2 aprobados |
| API-003 | 1 aprobado |
| API-005 | 1 aprobado |

La ejecución headless duró 15,49 s. La verificación adicional en Chrome visible
pasó los 7 casos UI, con los 5 casos API deseleccionados por el filtro.

## 6. Gestión de defectos

La suite funcional pasó completa. El fallo deliberado de la verificación de
capturas queda registrado como una comprobación del framework.

Para un defecto real, registrar ID, caso asociado, ambiente, datos, pasos,
resultado esperado y obtenido, severidad, prioridad, estado y enlace a evidencia.
El ciclo propuesto es abierto, en corrección, listo para verificar y cerrado.
Si la verificación reproduce el defecto, se reabre.

## 7. Métricas y cobertura

- 12 ejecuciones, 12 aprobadas, 0 fallidas y 0 omitidas en la suite headless.
- Tasa de aprobación de la ejecución base: 100 % (12 de 12).
- Cobertura de casos obligatorios: 5 de 5 UI y 3 de 3 API. Se suma un caso
  negativo de recurso inexistente y tres variantes de datos sobre los casos base.

## 8. Evidencias

- `reports/report.html` contiene la corrida completa en modo headless.
- `reports/ui-visible.html` contiene la verificación en modo visible.
- `reports/evidence-check.html` contiene un fallo deliberado en un test temporal
  que abre el login y falla una aserción. Se verificó un PNG en `screenshots/`
  y el mismo contenido incrustado en el HTML. El test temporal se retiró.
- `logs/automation.log` reúne los pasos y el registro de la captura.

Las rutas corresponden a artefactos locales generados. GitHub Actions los
conserva en el artefacto `evidencia-qa` para sus propias ejecuciones.

## 9. Conclusiones y mejoras propuestas

Quedaron verificados los flujos críticos de compra, los escenarios negativos y
las respuestas esperadas de los tres métodos HTTP. El checkout con datos
deterministas y las capturas en HTML facilitan repetir y diagnosticar una corrida.
Como extensión funcional, se propone cubrir el checkout con campos obligatorios
faltantes y el carrito con más de un producto.
