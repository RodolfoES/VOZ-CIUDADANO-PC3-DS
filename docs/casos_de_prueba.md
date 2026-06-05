# Casos de Prueba - Sistema Voz del Ciudadano

Casos de prueba diseñados para validar el cumplimiento de las reglas de negocio y comprobar la correcta implementación de las restricciones de los patrones estructurales.

## CP-01: Validación de Bloqueo por Expiración de Plazo (90 días)
* **ID:** CP-01
* **Componente / Patrón Asociado:** Lógica de Negocio / Patrón Proxy (Control de Acceso Temporizado)
* **Precondiciones:** Existe una propuesta legislativa con 15,000 firmas cuyo registro tiene 91 días de antigüedad (Estado: Expirada).
* **Pasos de Ejecución:**
  1. Iniciar sesión como un ciudadano válido que no haya firmado previamente la propuesta.
  2. Navegar a la propuesta expirada.
  3. Intentar ejecutar la acción `agregarFirma()`.
* **Resultado Esperado:** El sistema (a través del Proxy) intercepta la petición, bloquea la inserción, lanza una excepción de tipo `PropuestaExpiradaException` y el contador se mantiene en 15,000.

---

## CP-02: Gatillo Automático de Congelamiento por Límite Constitucional
* **ID:** CP-02
* **Componente / Patrón Asociado:** Subsistema de Cierre / Patrón Facade (`VozCiudadanaFacade`)
* **Precondiciones:** Una iniciativa legislativa se encuentra activa en el día 45 con exactamente 24,999 firmas válidas.
* **Pasos de Ejecución:**
  1. Enviar una petición válida para registrar la firma número 25,000.
  2. Verificar el cambio de estado de la propuesta en la base de datos.
  3. Comprobar la generación de la firma criptográfica del archivo.
* **Resultado Esperado:** El sistema procesa la firma, el estado cambia inmediatamente a "Congelada", se genera el Hash SHA-256 inmutable y la Facade orquesta el envío exitoso hacia la API adaptada del Congreso.

---

## CP-03: Restricción de Modificaciones Post-Congelamiento
* **ID:** CP-03
* **Componente / Patrón Asociado:** Seguridad de Contenido / Patrón Proxy y Patrón Decorator
* **Precondiciones:** Una iniciativa legislativa ha alcanzado las 25,000 firmas y su estado actual es "Congelada".
* **Pasos de Ejecución:**
  1. Intentar inyectar una propuesta de modificación o un recurso técnico (`agregarComentario()` o `agregarRecurso()`).
* **Resultado Esperado:** El Proxy de seguridad bloquea la modificación de la estructura del objeto (evitando que actúen los Decorators), retornando un error de "Acceso Denegado: Propuesta Inmutable".

---

## CP-04: Optimización de Consumo de Memoria en Firmas Concurrentes
* **ID:** CP-04
* **Componente / Patrón Asociado:** Gestión de Memoria / Patrón Flyweight (Peso Mosca)
* **Precondiciones:** El sistema recibe una alta concurrencia de firmas digitales (simulación de 10,000 ciudadanos firmando en paralelo).
* **Pasos de Ejecución:**
  1. Ejecutar un script de pruebas de carga automatizadas enviando 10,000 peticiones de firmas.
  2. Monitorear el volcado de memoria (Heap Memory) del servidor.
* **Resultado Esperado:** Los objetos compartidos intrínsecos de la clase `Firma` (metadatos compartidos, formato de validación) se instancian una sola vez en la fábrica de Flyweights. La memoria consumida por las firmas se mantiene optimizada y lineal, sin duplicar los datos pesados e invariables de la firma por cada ciudadano.

## EVIDENCIA DE LOS CASOS DE PRUEBA REALIZADOS :

![Evidencia de casos de prueba](./casos%20de%20prueba%20evidencia%20.png)
