import tkinter as tk
from tkinter import ttk, messagebox, font
import json
import os

# ─────────────────────────────────────────────
#  BASE DE DATOS INICIAL DE PALABRAS
# ─────────────────────────────────────────────
PALABRAS_INICIALES = {
    # ── De la Sopa de Letras ──────────────────
    "APLICACION": "Programa informático diseñado para realizar un conjunto específico de tareas en beneficio del usuario.",
    "BPM": "Business Process Management. Disciplina de gestión que mejora los procesos de negocio de una organización de forma sistemática.",
    "CLIENTE": "Aplicación o sistema que accede a los servicios proporcionados por un servidor dentro de una arquitectura cliente-servidor.",
    "COMERCIO": "Actividad económica consistente en el intercambio de bienes, productos o servicios entre personas o empresas.",
    "COMPETENCIA": "Conjunto de capacidades y habilidades que posee una organización o sistema para desempeñar eficientemente sus funciones.",
    "CONTABILIDAD": "Sistema de registro, clasificación y análisis de las transacciones financieras de una empresa u organización.",
    "COSTOS": "Conjunto de gastos económicos necesarios para la producción de un bien o la prestación de un servicio.",
    "CRM": "Customer Relationship Management. Software que gestiona las interacciones de una empresa con sus clientes actuales y potenciales.",
    "DATOS": "Representación simbólica (numérica, alfabética, etc.) de un atributo o variable cuantitativa o cualitativa.",
    "DISTRIBUCION": "Proceso de hacer llegar productos o servicios desde el productor hasta el consumidor final.",
    "EFICIENCIA": "Capacidad de lograr los objetivos planteados con el menor uso posible de recursos.",
    "ELECTRONICO": "Relativo a los dispositivos o sistemas que operan controlando el flujo de electrones.",
    "EMPRESA": "Organización con fines de lucro que combina capital, trabajo y tecnología para producir bienes o servicios.",
    "ERP": "Enterprise Resource Planning. Sistema que integra los procesos operativos y productivos de una empresa en una sola plataforma.",
    "FABRICACION": "Proceso de transformación de materias primas en productos terminados mediante maquinaria y mano de obra.",
    "FACTURACION": "Proceso de emitir facturas como soporte de las operaciones comerciales realizadas entre empresa y cliente.",
    "FIDELIZACION": "Conjunto de estrategias orientadas a lograr que los clientes repitan sus compras y se conviertan en clientes habituales.",
    "FINANZAS": "Rama de la economía que estudia la obtención y gestión del dinero, la inversión y otros activos financieros.",
    "GESTION": "Conjunto de acciones que permiten planificar, organizar, dirigir y controlar los recursos de una organización.",
    "HIBRIDA": "Arquitectura o solución que combina entornos on-premise (local) con entornos de nube pública o privada.",
    "HORIZONTAL": "Integración entre sistemas del mismo nivel jerárquico dentro de una organización o cadena de valor.",
    "INDUSTRIA": "Conjunto de actividades y procesos destinados a la transformación de materias primas en productos elaborados.",
    "INFORMACION": "Conjunto de datos organizados y procesados que tienen significado, relevancia y propósito para el receptor.",
    "INTEGRACION": "Proceso de combinar diferentes sistemas, aplicaciones o componentes para que funcionen como una unidad coherente.",
    "INVENTARIO": "Registro detallado de los bienes y mercancías que posee una empresa en un momento determinado.",
    "LOGISTICA": "Gestión del flujo eficiente de bienes, servicios e información desde el origen hasta el consumidor final.",
    "MANAGEMENT": "Término inglés que hace referencia a la administración y gestión de recursos dentro de una organización.",
    "MARKETING": "Conjunto de estrategias y técnicas orientadas a satisfacer las necesidades del mercado y promover productos/servicios.",
    "MERCADO": "Espacio donde compradores y vendedores interactúan para intercambiar bienes, servicios o información.",
    "NEGOCIO": "Actividad económica orientada a generar beneficios mediante la oferta de bienes o servicios.",
    "ONBOARDING": "Proceso de incorporación de nuevos usuarios, empleados o clientes a un sistema, plataforma o empresa.",
    "PLANIFICACION": "Proceso de definición de objetivos y determinación de los medios y acciones necesarias para alcanzarlos.",
    "PROCESOS": "Conjunto de actividades secuenciales o paralelas que transforman entradas en salidas con valor añadido.",
    "PRODUCTIVIDAD": "Relación entre los resultados obtenidos y los recursos utilizados en un proceso productivo.",
    "PROVEEDORES": "Empresas o personas que suministran bienes, servicios o recursos a otra organización.",
    "PUBLICIDAD": "Forma de comunicación pagada orientada a influir en el comportamiento del consumidor respecto a un producto.",
    "RECURSOS": "Elementos disponibles (humanos, tecnológicos, financieros, materiales) para llevar a cabo una actividad.",
    "RECURSOSHUMANOS": "Área de la empresa encargada de gestionar el talento humano: selección, formación, desarrollo y bienestar.",
    "SALUD": "Estado de bienestar físico, mental y social de una persona; sector que gestiona la atención sanitaria.",
    "SCM": "Supply Chain Management. Gestión integral de la cadena de suministro desde el proveedor hasta el cliente final.",
    "SECTOR": "División de la economía que agrupa empresas con actividades similares o del mismo tipo de mercado.",
    "SERVICIO": "Actividad intangible que satisface una necesidad del cliente sin resultar en la propiedad de ningún bien.",
    "SISTEMA": "Conjunto de elementos interrelacionados que trabajan juntos para lograr un objetivo común.",
    "SOFTWARE": "Conjunto de programas, instrucciones y datos que permiten a un ordenador realizar tareas específicas.",
    "SUPPLYCHAIN": "Cadena de suministro: red de empresas e individuos involucrados en la creación y distribución de un producto.",
    "TECNOLOGIA": "Conjunto de conocimientos, métodos y herramientas aplicados para resolver problemas o satisfacer necesidades.",
    "TRAZABILIDAD": "Capacidad de seguir el recorrido o historial de un producto, proceso o dato a lo largo de toda su cadena.",
    "USUARIO": "Persona que utiliza un sistema informático, aplicación o servicio para satisfacer una necesidad.",
    "VENTAS": "Proceso mediante el cual una empresa ofrece y entrega bienes o servicios a cambio de una contraprestación.",
    "VERTICAL": "Integración entre sistemas de diferentes niveles jerárquicos (proveedor → fabricante → distribuidor → cliente).",
    # ── Del PDF S04_SII (términos técnicos) ──────
    "MIDDLEWARE": "Software intermediario que conecta diferentes aplicaciones, sistemas o componentes, facilitando su comunicación e interoperabilidad sin que ellas se conozcan directamente.",
    "ESB": "Enterprise Service Bus. Arquitectura de integración centralizada que conecta múltiples aplicaciones mediante transformación de mensajes, enrutamiento y conversión de protocolos.",
    "SOA": "Service-Oriented Architecture. Arquitectura de software donde las funcionalidades se exponen como servicios reutilizables con interfaces estandarizadas.",
    "IPAAS": "Integration Platform as a Service. Plataforma en la nube que permite conectar aplicaciones, datos y servicios en entornos híbridos sin instalar middleware local.",
    "API": "Application Programming Interface. Conjunto de reglas y protocolos que permite que diferentes aplicaciones se comuniquen e intercambien datos entre sí.",
    "MICROSERVICIOS": "Estilo arquitectónico donde una aplicación se construye como un conjunto de pequeños servicios independientes, cada uno con su propia lógica y despliegue.",
    "CONTENEDOR": "Unidad de software que empaqueta código y sus dependencias para ejecutarse de forma aislada en cualquier entorno de infraestructura.",
    "KUBERNETES": "Plataforma de código abierto para la orquestación, despliegue y gestión automatizada de aplicaciones en contenedores.",
    "MOM": "Message-Oriented Middleware. Tipo de middleware que permite la comunicación entre aplicaciones mediante el envío y recepción de mensajes asíncronos.",
    "RPC": "Remote Procedure Call. Protocolo que permite a un programa ejecutar un procedimiento en otro sistema remoto como si fuera local.",
    "SOAP": "Simple Object Access Protocol. Protocolo estándar basado en XML para el intercambio de información estructurada en servicios web.",
    "REST": "Representational State Transfer. Estilo arquitectónico para diseñar servicios web que usa HTTP y opera sobre recursos identificados por URLs.",
    "WSDL": "Web Services Description Language. Lenguaje basado en XML que describe la interfaz de un servicio web, sus operaciones y cómo acceder a ellos.",
    "CORBA": "Common Object Request Broker Architecture. Estándar que permite que objetos de software en diferentes lenguajes y plataformas se comuniquen en red.",
    "PAAS": "Platform as a Service. Modelo de computación en la nube que proporciona una plataforma para desarrollar, ejecutar y gestionar aplicaciones sin gestionar infraestructura.",
    "SAAS": "Software as a Service. Modelo donde el software se distribuye como servicio en la nube, accesible vía internet sin instalación local.",
    "JSON": "JavaScript Object Notation. Formato ligero de intercambio de datos, legible por humanos y fácilmente procesable por máquinas.",
    "XML": "eXtensible Markup Language. Lenguaje de marcado que define reglas para codificar documentos en un formato legible tanto por humanos como por máquinas.",
    "TPM": "Transaction Processing Monitor. Middleware transaccional que gestiona y supervisa la ejecución de transacciones distribuidas de extremo a extremo.",
    "KAFKA": "Plataforma de streaming de eventos de código abierto (Apache Kafka) usada para construir pipelines de datos en tiempo real y aplicaciones de streaming.",
    "PIPELINE": "Secuencia de procesos o etapas encadenadas donde la salida de una es la entrada de la siguiente, usada en procesamiento de datos.",
    "NUBE": "Modelo de computación que ofrece recursos informáticos (servidores, almacenamiento, software) bajo demanda a través de internet.",
    "ORQUESTACION": "Coordinación automatizada de múltiples servicios, procesos o sistemas para completar un flujo de trabajo complejo.",
    "ADAPTADOR": "Componente de software que permite que dos sistemas incompatibles se comuniquen, traduciendo formatos o protocolos.",
    "PROTOCOLO": "Conjunto de reglas y estándares que regulan el formato y la secuencia de mensajes intercambiados entre sistemas.",
}

# Archivo donde se persisten las palabras agregadas por el usuario
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "palabras_usuario.json")

def cargar_palabras_usuario():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def guardar_palabras_usuario(extra: dict):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(extra, f, ensure_ascii=False, indent=2)

# ─────────────────────────────────────────────
#  PALETA DE COLORES  (estilo "terminal/lexicon")
# ─────────────────────────────────────────────
C = {
    "bg":        "#0D1117",
    "surface":   "#161B22",
    "surface2":  "#1C2333",
    "border":    "#30363D",
    "accent":    "#58A6FF",
    "accent2":   "#3FB950",
    "warn":      "#F78166",
    "text":      "#E6EDF3",
    "text_dim":  "#8B949E",
    "highlight": "#1F4068",
    "tag_bg":    "#0E4429",
    "tag_text":  "#3FB950",
}

# ─────────────────────────────────────────────
#  APLICACION PRINCIPAL
# ─────────────────────────────────────────────
class DiccionarioApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Diccionario SII — Middleware & Sistemas de Información")
        self.root.geometry("1000x680")
        self.root.minsize(820, 560)
        self.root.configure(bg=C["bg"])

        # Cargar diccionario completo
        self.palabras_extra = cargar_palabras_usuario()
        self.diccionario = {**PALABRAS_INICIALES, **self.palabras_extra}

        self._build_ui()
        self._actualizar_lista()

    # ── Construcción de UI ──────────────────
    def _build_ui(self):
        # Fuentes
        self.f_title  = font.Font(family="Courier New", size=15, weight="bold")
        self.f_label  = font.Font(family="Courier New", size=10, weight="bold")
        self.f_body   = font.Font(family="Courier New", size=10)
        self.f_mono   = font.Font(family="Courier New", size=11)
        self.f_def    = font.Font(family="Georgia",     size=11)
        self.f_count  = font.Font(family="Courier New", size=9)

        # ── Header ──
        hdr = tk.Frame(self.root, bg=C["surface"], pady=12)
        hdr.pack(fill="x")

        tk.Label(hdr, text="▸ DICCIONARIO SII",
                 font=self.f_title, fg=C["accent"], bg=C["surface"]).pack(side="left", padx=20)
        self.lbl_count = tk.Label(hdr, text="", font=self.f_count,
                                  fg=C["text_dim"], bg=C["surface"])
        self.lbl_count.pack(side="right", padx=20)

        sep = tk.Frame(self.root, bg=C["border"], height=1)
        sep.pack(fill="x")

        # ── Cuerpo ──
        body = tk.Frame(self.root, bg=C["bg"])
        body.pack(fill="both", expand=True, padx=0, pady=0)

        # Panel izquierdo (lista + búsqueda)
        left = tk.Frame(body, bg=C["surface"], width=300)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        # Buscador
        search_fr = tk.Frame(left, bg=C["surface"], pady=10, padx=10)
        search_fr.pack(fill="x")

        tk.Label(search_fr, text="BUSCAR PALABRA", font=self.f_label,
                 fg=C["accent"], bg=C["surface"]).pack(anchor="w")

        self.var_busq = tk.StringVar()
        self.var_busq.trace_add("write", lambda *_: self._filtrar())

        entry_fr = tk.Frame(search_fr, bg=C["border"], pady=1, padx=1)
        entry_fr.pack(fill="x", pady=(4, 0))
        self.entry_busq = tk.Entry(entry_fr, textvariable=self.var_busq,
                                   font=self.f_mono, fg=C["text"], bg=C["surface2"],
                                   insertbackground=C["accent"],
                                   relief="flat", bd=4)
        self.entry_busq.pack(fill="x")
        self.entry_busq.bind("<Return>", lambda e: self._buscar_exacto())

        # Lista de palabras
        list_fr = tk.Frame(left, bg=C["surface"])
        list_fr.pack(fill="both", expand=True, padx=6, pady=(0, 6))

        sb = ttk.Scrollbar(list_fr, orient="vertical")
        self.listbox = tk.Listbox(list_fr, yscrollcommand=sb.set,
                                  font=self.f_body, fg=C["text"], bg=C["surface2"],
                                  selectbackground=C["highlight"],
                                  selectforeground=C["accent"],
                                  activestyle="none", relief="flat",
                                  highlightthickness=0, borderwidth=0)
        sb.config(command=self.listbox.yview)
        self.listbox.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self.listbox.bind("<<ListboxSelect>>", self._mostrar_definicion)

        # Panel derecho (definición + agregar)
        right = tk.Frame(body, bg=C["bg"])
        right.pack(side="left", fill="both", expand=True)

        # ── Definición ──
        def_fr = tk.Frame(right, bg=C["surface2"], padx=20, pady=16)
        def_fr.pack(fill="both", expand=True, padx=10, pady=(10, 5))

        tag_row = tk.Frame(def_fr, bg=C["surface2"])
        tag_row.pack(anchor="w", fill="x")

        self.lbl_tag = tk.Label(tag_row, text="", font=self.f_label,
                                fg=C["tag_text"], bg=C["tag_bg"],
                                padx=8, pady=2)
        self.lbl_tag.pack(side="left")

        self.lbl_fuente = tk.Label(tag_row, text="", font=self.f_count,
                                   fg=C["text_dim"], bg=C["surface2"])
        self.lbl_fuente.pack(side="right")

        self.lbl_palabra = tk.Label(def_fr, text="Selecciona una palabra →",
                                    font=font.Font(family="Courier New", size=20, weight="bold"),
                                    fg=C["accent"], bg=C["surface2"], anchor="w")
        self.lbl_palabra.pack(fill="x", pady=(8, 6))

        sep2 = tk.Frame(def_fr, bg=C["border"], height=1)
        sep2.pack(fill="x", pady=(0, 10))

        self.txt_def = tk.Text(def_fr, font=self.f_def, fg=C["text"], bg=C["surface2"],
                               relief="flat", bd=0, wrap="word", height=6,
                               state="disabled", insertbackground=C["accent"],
                               highlightthickness=0)
        self.txt_def.pack(fill="both", expand=True)

        # ── Agregar nueva palabra ──
        add_fr = tk.LabelFrame(right, text="  + AGREGAR NUEVA PALABRA  ",
                               font=self.f_label, fg=C["accent2"],
                               bg=C["bg"], bd=1, relief="groove",
                               labelanchor="nw")
        add_fr.pack(fill="x", padx=10, pady=(0, 10))

        row1 = tk.Frame(add_fr, bg=C["bg"])
        row1.pack(fill="x", padx=12, pady=(10, 4))

        tk.Label(row1, text="PALABRA:", font=self.f_label,
                 fg=C["text_dim"], bg=C["bg"], width=12, anchor="w").pack(side="left")
        self.var_nueva = tk.StringVar()
        tk.Entry(row1, textvariable=self.var_nueva, font=self.f_mono,
                 fg=C["text"], bg=C["surface2"], insertbackground=C["accent"],
                 relief="flat", bd=4).pack(side="left", fill="x", expand=True)

        row2 = tk.Frame(add_fr, bg=C["bg"])
        row2.pack(fill="x", padx=12, pady=(0, 4))

        tk.Label(row2, text="DEFINICIÓN:", font=self.f_label,
                 fg=C["text_dim"], bg=C["bg"], width=12, anchor="w").pack(side="left", anchor="n", pady=4)
        self.txt_nueva_def = tk.Text(row2, font=self.f_def, fg=C["text"], bg=C["surface2"],
                                     insertbackground=C["accent"], relief="flat", bd=4,
                                     wrap="word", height=3, highlightthickness=0)
        self.txt_nueva_def.pack(side="left", fill="x", expand=True)

        btn_row = tk.Frame(add_fr, bg=C["bg"])
        btn_row.pack(fill="x", padx=12, pady=(4, 10))

        tk.Button(btn_row, text="GUARDAR PALABRA",
                  font=self.f_label, fg=C["bg"], bg=C["accent2"],
                  activebackground="#2EA043", activeforeground=C["bg"],
                  relief="flat", bd=0, padx=16, pady=6,
                  cursor="hand2", command=self._agregar_palabra).pack(side="left")

        tk.Button(btn_row, text="LIMPIAR",
                  font=self.f_label, fg=C["text_dim"], bg=C["surface"],
                  activebackground=C["surface2"], activeforeground=C["text"],
                  relief="flat", bd=0, padx=16, pady=6,
                  cursor="hand2", command=self._limpiar_form).pack(side="left", padx=(8, 0))

        self.lbl_status = tk.Label(btn_row, text="", font=self.f_count,
                                   fg=C["accent2"], bg=C["bg"])
        self.lbl_status.pack(side="right", padx=8)

    # ── Métodos de lógica ───────────────────

    def _actualizar_lista(self, filtro=""):
        self.listbox.delete(0, "end")
        filtro_up = filtro.upper()
        palabras = sorted(self.diccionario.keys())
        visibles = [p for p in palabras if filtro_up in p]
        for p in visibles:
            marker = "★ " if p in self.palabras_extra else "  "
            self.listbox.insert("end", f"{marker}{p}")
        self.lbl_count.config(
            text=f"{len(visibles)} / {len(self.diccionario)} palabras"
        )

    def _filtrar(self):
        self._actualizar_lista(self.var_busq.get().strip())

    def _buscar_exacto(self):
        term = self.var_busq.get().strip().upper()
        if term in self.diccionario:
            self._mostrar_palabra(term)

    def _mostrar_definicion(self, _event=None):
        sel = self.listbox.curselection()
        if not sel:
            return
        raw = self.listbox.get(sel[0]).strip()
        palabra = raw.lstrip("★ ").strip()
        self._mostrar_palabra(palabra)

    def _mostrar_palabra(self, palabra: str):
        if palabra not in self.diccionario:
            return
        definicion = self.diccionario[palabra]
        fuente = "★ Agregada por usuario" if palabra in self.palabras_extra else "▸ Diccionario base"

        self.lbl_tag.config(text=f" {palabra} ")
        self.lbl_fuente.config(text=fuente)
        self.lbl_palabra.config(text=palabra)

        self.txt_def.config(state="normal")
        self.txt_def.delete("1.0", "end")
        self.txt_def.insert("end", definicion)
        self.txt_def.config(state="disabled")

    def _agregar_palabra(self):
        palabra = self.var_nueva.get().strip().upper()
        definicion = self.txt_nueva_def.get("1.0", "end").strip()

        if not palabra:
            messagebox.showwarning("Campo vacío", "Por favor escribe una palabra.")
            return
        if not definicion:
            messagebox.showwarning("Campo vacío", "Por favor escribe la definición.")
            return

        ya_existe = palabra in PALABRAS_INICIALES
        self.palabras_extra[palabra] = definicion
        self.diccionario[palabra] = definicion
        guardar_palabras_usuario(self.palabras_extra)

        self._actualizar_lista(self.var_busq.get().strip())
        self._mostrar_palabra(palabra)

        if ya_existe:
            self.lbl_status.config(text=f"✓ Definición de '{palabra}' actualizada")
        else:
            self.lbl_status.config(text=f"✓ '{palabra}' guardada exitosamente")

        self._limpiar_form()

    def _limpiar_form(self):
        self.var_nueva.set("")
        self.txt_nueva_def.delete("1.0", "end")
        self.root.after(3000, lambda: self.lbl_status.config(text=""))


# ─────────────────────────────────────────────
#  ENTRADA
# ─────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = DiccionarioApp(root)
    root.mainloop()