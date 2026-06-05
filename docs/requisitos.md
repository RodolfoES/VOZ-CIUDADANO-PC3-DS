# Especificación de Requisitos del Sistema - Voz del Ciudadano

Este documento detalla los requisitos funcionales y no funcionales para la plataforma digital **"Voz del Ciudadano"**, encargada de la automatización, gestión y congelamiento criptográfico de Iniciativas Legislativas Ciudadanas.

## 1. Requisitos Funcionales (RF)

### Gestión de Iniciativas y Colectivos
* **RF-01: Registro de Colectivos Civiles:** El sistema debe permitir el registro y autenticación segura de colectivos civiles organizados para que puedan actuar como autores de propuestas.
* **RF-02: Creación de Propuestas Normativas:** El sistema debe proveer una interfaz para redactar e ingresar una iniciativa legislativa, incluyendo título, exposición de motivos, cuerpo normativo (articulado) y anexos.
* **RF-03: Gestión de Recursos de Soporte:** El sistema debe permitir a los autores y ciudadanos adjuntar documentos complementarios, estudios técnicos, enlaces o recursos multimedia que sustenten la viabilidad de la propuesta.

### Proceso de Adhesión (Firmas)
* **RF-04: Recolección de Firmas Digitales:** El sistema debe permitir a los ciudadanos con identidad digital válida registrar su firma de apoyo a una iniciativa específica.
* **RF-05: Validación de Identidad y Duplicidad:** El sistema debe verificar en tiempo real que el firmante sea un ciudadano habilitado y asegurar que cada ciudadano firme una única vez por propuesta.

### Reglas de Negocio, Criptografía y Automatización
* **RF-06: Control del Plazo Constitucional:** El sistema debe activar un temporizador inalterable de 90 días calendario a partir de la publicación oficial de la propuesta. Superado este plazo, el estado de la propuesta cambiará automáticamente a "Expirada".
* **RF-07: Monitoreo del Límite de Firmas:** El sistema debe contabilizar de forma continua las firmas digitales válidas. Al alcanzar exactamente las 25,000 firmas, el sistema detendrá el proceso de recolección de manera inmediata.
* **RF-08: Congelamiento Criptográfico:** Al cumplirse el límite de 25,000 firmas dentro del plazo, el sistema debe generar un archivo inmutable de la propuesta y sus firmas, sellándolo mediante un hash criptográfico (e.g., SHA-256) y una firma digital del sistema.
* **RF-09: Distribución Parlamentaria Automática:** Tras el congelamiento, el sistema debe enviar el paquete digital de forma automática a la Oficina del Congreso a través de los servicios de interoperabilidad del Estado para su posterior asignación a comisiones.

### Interacción Ciudadana (Post-Publicación)
* **RF-10: Módulo de Comentarios y Modificaciones Sugeridas:** El sistema debe habilitar una sección pública de auditoría y debate donde los ciudadanos de la sociedad civil puedan enviar comentarios y proponer enmiendas al texto antes de su cierre.

---

## 2. Requisitos No Funcionales (RNF)

* **RNF-01: Seguridad e Inmutabilidad (Criptografía):** El mecanismo de congelamiento debe garantizar que el documento remitido al Congreso no pueda ser alterado de manera retroactiva (Principio de No Repudio).
* **RNF-02: Rendimiento y Optimización de Memoria:** El sistema debe ser capaz de procesar ráfagas concurrentes de firmas digitales, optimizando el uso de objetos en memoria para evitar degradación del servidor ante las 25,000 firmas simultáneas por propuesta.
* **RNF-03: Interoperabilidad:** La plataforma debe integrarse con los servicios externos de la Oficina del Congreso utilizando arquitecturas orientadas a servicios (API REST o SOAP) independientes de la tecnología del receptor.
* **RNF-04: Disponibilidad:** El sistema de votación y recolección de firmas debe garantizar una alta disponibilidad (99.9%) durante el periodo activo de las propuestas (24/7 durante los 90 días).