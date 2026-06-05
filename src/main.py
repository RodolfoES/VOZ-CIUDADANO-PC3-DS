import hashlib
from abc import ABC, abstractmethod
from datetime import datetime, timedelta

# --- Patrón Composite ---
# Para manejar la estructura jerárquica de la propuesta
class ComponenteNormativo(ABC):
    @abstractmethod
    def mostrar(self, nivel=0): pass

class Articulo(ComponenteNormativo): 
    def __init__(self, titulo, contenido):
        self.titulo = titulo
        self.contenido = contenido
        
    def mostrar(self, nivel=0):
        print("  " * nivel + f"Articulo: {self.titulo} - {self.contenido}")

class Seccion(ComponenteNormativo): 
    def __init__(self, nombre):
        self.nombre = nombre
        self.hijos = []
        
    def agregar(self, componente: ComponenteNormativo):
        self.hijos.append(componente)
        
    def mostrar(self, nivel=0):
        print("  " * nivel + f"Seccion: {self.nombre}")
        for hijo in self.hijos:
            hijo.mostrar(nivel + 1)

# --- Patrón Flyweight ---
# Para no saturar la memoria con 25,000 objetos complejos
class TipoFirmaDigital: 
    def __init__(self, algoritmo="SHA-256", validador_reniec=True):
        self.algoritmo = algoritmo
        self.validador = validador_reniec

class FabricaTiposFirma:
    _tipos = {}
    @staticmethod
    def obtener_tipo(algoritmo="SHA-256"):
        if algoritmo not in FabricaTiposFirma._tipos:
            FabricaTiposFirma._tipos[algoritmo] = TipoFirmaDigital(algoritmo)
        return FabricaTiposFirma._tipos[algoritmo]

class Firma: 
    def __init__(self, dni, tipo_firma: TipoFirmaDigital):
        self.dni = dni
        self.fecha_hora = datetime.now()
        self.tipo_firma = tipo_firma

# --- Clases base para la Propuesta ---
class PropuestaBase(ABC):
    @abstractmethod
    def agregar_firma(self, firma: Firma): pass
    @abstractmethod
    def agregar_anexo(self, texto: str): pass
    @abstractmethod
    def get_info(self) -> str: pass

class PropuestaConcreta(PropuestaBase):
    def __init__(self, titulo, autor, fecha_creacion=None):
        self.titulo = titulo
        self.autor = autor
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.firmas = []
        self.anexos = []
        self.estado = "Activa"
        self.cuerpo = Seccion(titulo)
        
    def agregar_firma(self, firma: Firma):
        self.firmas.append(firma)
        
    def agregar_anexo(self, texto: str):
        self.anexos.append(texto)
        
    def get_info(self) -> str:
        return f"Propuesta: {self.titulo} | Estado: {self.estado} | Firmas: {len(self.firmas)}"

# --- Patrón Decorator ---
# Para añadir comentarios o recursos sin tocar la clase original
class PropuestaDecorator(PropuestaBase):
    def __init__(self, propuesta: PropuestaBase):
        self._propuesta = propuesta
    def agregar_firma(self, firma: Firma): self._propuesta.agregar_firma(firma)
    def agregar_anexo(self, texto: str): self._propuesta.agregar_anexo(texto)
    def get_info(self) -> str: return self._propuesta.get_info()

class ComentarioDecorator(PropuestaDecorator):
    def __init__(self, propuesta: PropuestaBase, comentario: str):
        super().__init__(propuesta)
        self.comentario = comentario
        
    def get_info(self) -> str:
        return self._propuesta.get_info() + f"\n  [Comentario adjunto]: {self.comentario}"

# --- Patrón Proxy ---
# Intercepta y valida reglas de negocio antes de modificar la propuesta
class PropuestaProxy(PropuestaBase):
    def __init__(self, propuesta: PropuestaConcreta):
        self.propuesta_real = propuesta
        self.limite_firmas = 25000
        self.dias_limite = 90

    def _chequear_reglas(self) -> bool:
        if self.propuesta_real.estado == "Congelada":
            print("[Proxy] Error: Acceso denegado. La propuesta esta congelada.")
            return False
            
        delta_dias = (datetime.now() - self.propuesta_real.fecha_creacion).days
        if delta_dias > self.dias_limite:
            self.propuesta_real.estado = "Expirada"
            print("[Proxy] Error: El plazo legal de 90 dias ha finalizado.")
            return False
            
        return True

    def agregar_firma(self, firma: Firma):
        if not self._chequear_reglas(): return False
        self.propuesta_real.agregar_firma(firma)
        
        # Validacion del limite constitucional
        if len(self.propuesta_real.firmas) >= self.limite_firmas:
            self.propuesta_real.estado = "Congelada"
            print(f"[Proxy] Limite de {self.limite_firmas} firmas alcanzado. Bloqueando propuesta...")
        return True

    def agregar_anexo(self, texto: str):
        if not self._chequear_reglas(): return False
        self.propuesta_real.agregar_anexo(texto)
        print("[Proxy] Anexo registrado correctamente.")
        return True

    def get_info(self) -> str:
        return self.propuesta_real.get_info()

# --- Patrón Adapter ---
# Para conectar con el sistema del Congreso
class CongresoLegacyAPI: 
    def receive_xml_data(self, xml_payload):
        print(f"[API Congreso] Datos recibidos en formato XML:\n{xml_payload}")

class CongresoAdapter:
    def __init__(self):
        self.api_vieja = CongresoLegacyAPI()
        
    def enviar_al_congreso(self, titulo: str, hash_crypto: str):
        xml_format = f"<iniciativa><titulo>{titulo}</titulo><hash_sha256>{hash_crypto}</hash_sha256></iniciativa>"
        self.api_vieja.receive_xml_data(xml_format)

# --- Patrón Bridge ---
# Desacopla la logica de distribucion a las comisiones
class ImplementadorComision(ABC): 
    @abstractmethod
    def procesar_expediente(self, titulo): pass

class ComisionConstitucion(ImplementadorComision):
    def procesar_expediente(self, titulo):
        print(f"[Comision de Constitucion] Evaluando viabilidad de la iniciativa: '{titulo}'")

class Distribuidor(ABC): 
    def __init__(self, comision: ImplementadorComision):
        self.comision = comision
    @abstractmethod
    def despachar(self, titulo): pass

class DistribuidorOficial(Distribuidor):
    def despachar(self, titulo):
        print("[Distribuidor] Asignando expediente a la comision de trabajo...")
        self.comision.procesar_expediente(titulo)

# --- Patrón Facade ---
# Orquestador principal del sistema
class VozCiudadanaFacade:
    def __init__(self):
        self.bd_propuestas = {}
        self.adapter = CongresoAdapter()
        self.tipo_firma_compartido = FabricaTiposFirma.obtener_tipo() 

    def registrar_propuesta(self, id_prop, titulo, autor, dias_antiguedad=0):
        fecha = datetime.now() - timedelta(days=dias_antiguedad)
        prop_real = PropuestaConcreta(titulo, autor, fecha_creacion=fecha)
        proxy = PropuestaProxy(prop_real)
        self.bd_propuestas[id_prop] = proxy
        print(f"[Sistema] Propuesta '{titulo}' registrada con ID: {id_prop}.")
        return proxy

    def firmar_masivamente(self, id_prop, cantidad_firmas):
        propuesta_proxy = self.bd_propuestas.get(id_prop)
        if not propuesta_proxy: return
        
        print(f"[Sistema] Ingresando lote de {cantidad_firmas} firmas para {id_prop}...")
        for i in range(cantidad_firmas):
            firma = Firma(f"DNI-{i}", self.tipo_firma_compartido)
            exito = propuesta_proxy.agregar_firma(firma)
            
            if exito and propuesta_proxy.propuesta_real.estado == "Congelada":
                self._ejecutar_cierre_criptografico(propuesta_proxy.propuesta_real)
                break 

    def _ejecutar_cierre_criptografico(self, propuesta_real: PropuestaConcreta):
        print("\n--- Ejecutando proceso de cierre y envio ---")
        
        data_cruda = f"{propuesta_real.titulo}-{len(propuesta_real.firmas)}".encode()
        hash_cripto = hashlib.sha256(data_cruda).hexdigest()
        print(f"Hash SHA-256 generado: {hash_cripto}")
        
        self.adapter.enviar_al_congreso(propuesta_real.titulo, hash_cripto)
        
        distribuidor = DistribuidorOficial(ComisionConstitucion())
        distribuidor.despachar(propuesta_real.titulo)
        print("--- Proceso completado ---\n")


# --- Bloque de Pruebas / Testing ---
if __name__ == "__main__":
    sistema = VozCiudadanaFacade()

    print("\n--- PRUEBA 1: Creacion y estructura (Composite / Decorator) ---")
    prop1 = sistema.registrar_propuesta("P-01", "Ley de Proteccion Animal", "Colectivo Vida")
    
    prop1.propuesta_real.cuerpo.agregar(Articulo("Art. 1", "Proteccion de fauna urbana."))
    prop1.propuesta_real.cuerpo.mostrar()
    
    prop1_con_comentario = ComentarioDecorator(prop1, "Se sugiere especificar el presupuesto en el Art. 2.")
    print(prop1_con_comentario.get_info())

    print("\n--- PRUEBA 2: Validacion de expiracion de tiempo (Proxy) ---")
    prop_expirada = sistema.registrar_propuesta("P-02", "Reforma de Transporte", "Asociacion Civil", dias_antiguedad=95)
    sistema.firmar_masivamente("P-02", 1)

    print("\n--- PRUEBA 3: Disparo de congelamiento por limite de firmas (Facade, Bridge, Adapter) ---")
    prop_exitosa = sistema.registrar_propuesta("P-03", "Ley de Modernizacion Educativa", "Sindicato de Profesores")
    
    # Inyeccion directa para pruebas (simulando 24,998 firmas ya existentes)
    prop_exitosa.propuesta_real.firmas = [Firma("00000000", FabricaTiposFirma.obtener_tipo())] * 24998
    print(f"Log: La propuesta P-03 tiene actualmente {len(prop_exitosa.propuesta_real.firmas)} firmas.")
    
    sistema.firmar_masivamente("P-03", 5)

    print("\n--- PRUEBA 4: Restriccion de escritura post-congelamiento (Proxy) ---")
    print("Log: Intentando agregar anexo a propuesta congelada...")
    prop_exitosa.agregar_anexo("Modificacion de ultima hora al texto sustitutorio.")