# Sistema de Voz Ciudadana

Plataforma digital para automatizar el procesamiento de Iniciativas Legislativas de los Ciudadanos, permitiendo la recolección de firmas y distribución parlamentaria.

##  Descripción de la Práctica
El sistema gestiona la creación de propuestas normativas y la validación del límite constitucional de 25,000 firmas en un máximo de 90 días, aplicando un congelamiento criptográfico para su envío al Congreso.

##  Patrones Estructurales Aplicados
* **Proxy:** Controla el acceso de escritura tras el congelamiento o vencimiento de los 90 días.
* **Facade:** Orquesta el proceso de criptografía y envío al congreso.
* **Composite:** Estructura la propuesta y sus sub-artículos.
* **Decorator:** Permite agregar comentarios, modificaciones y recursos.
* **Flyweight:** Optimiza la gestión en memoria de las 25,000 firmas digitales.
* **Adapter:** Conecta nuestro sistema con la API de la Oficina del Congreso.
* **Bridge:** Desacopla la lógica de distribución a las comisiones parlamentarias.

##  Documentación
Toda la documentación requerida se encuentra en la carpeta `/docs`:
* [Requisitos Funcionales](docs/requisitos.md)
* [Historias de Usuario](docs/historias_de_usuario.md)
* [Casos de Prueba](docs/casos_de_prueba.md)