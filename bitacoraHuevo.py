
import streamlit as st

NOMBRE_APLICACION = "BITACORA DEL HUEVO KAI"
CUIDADORES_DEL_HUEVO = ["David Lopez", "Fabricio Mentasti", "Rodrigo Amaya"]
REGISTROS_INICIALES = [
    {"fecha": "30/10/2026", "lugar": "Junto a una estatua",
     "titulo": "Nuestro primer paseo",
     "descripcion": "Comenzamos nuestra aventura llevando a Kai junto a una estatua. Fue el inicio de nuestra responsabilidad como cuidadores.",
     "imagen": "imagenes/estatua.jpeg"},

    {"fecha": "02/11/2026", "lugar": "Sobre unas plantas",
     "titulo": "Un descanso en la naturaleza",
     "descripcion": "Llevamos a Kai al campo y lo colocamos cuidadosamente encima de unas plantas.",
     "imagen": "imagenes/plantas.jpeg"},

    {"fecha": "05/11/2026", "lugar": "Encima de un cono",
     "titulo": "Nuevas alturas",
     "descripcion": "Nuestro pequeño compañero Kai termino encima de un cono. Tuvimos que asegurarnos de que no se cayera.",
     "imagen": "imagenes/cono.jpeg"},

    {"fecha": "08/11/2026", "lugar": "Frente a una palmera",
     "titulo": "Un encuentro tropical",
     "descripcion": "Fotografiamos a Kai frente a una palmera. Parecia estar disfrutando de unas vacaciones.",
     "imagen": "imagenes/palmera.jpeg"},

    {"fecha": "11/11/2026", "lugar": "En una fuente",
     "titulo": "Una visita refrescante",
     "descripcion": "Visitamos una fuente y aprovechamos para tomar fotografias junto al agua.",
     "imagen": "imagenes/fuente.jpeg"},

    {"fecha": "14/11/2026", "lugar": "Monumento de la plazuela",
     "titulo": "Turismo por la ciudad",
     "descripcion": "Llevamos a Kai hasta el monumento de la plazuela Sucre. Fue una parada interesante.",
     "imagen": "imagenes/plazuela.jpeg"},

    {"fecha": "18/11/2026", "lugar": "Encima de una camioneta",
     "titulo": "Nos fuimos de viaje",
     "descripcion": "Kai nos acompaño durante un viaje encima de la camioneta.",
     "imagen": "imagenes/automovil.jpeg"},

    {"fecha": "21/11/2026", "lugar": "Con su doble de riesgo",
     "titulo": "Conocimos a su reemplazo",
     "descripcion": "Kai conoció a su doble de riesgo, otro Kai.",
     "imagen": "imagenes/doble_riesgo.jpeg"},

    {"fecha": "26/11/2026", "lugar": "En una silla",
     "titulo": "Estacionamiento prohibido",
     "descripcion": "Encontramos una silla con un letrero que decia 'Prohibido estacionarse'. Kai decidio posar alli.",
     "imagen": "imagenes/silla.jpeg"},

    {"fecha": "01/12/2026", "lugar": "Frente a un arbol de navidad",
     "titulo": "Una aventura navideña",
     "descripcion": "Terminamos nuestra bitacora llevando a Kai frente a un arbol de navidad.",
     "imagen": "imagenes/navidad.jpeg"}
]

def ConfigurarPagina():
    st.set_page_config(
        page_title=NOMBRE_APLICACION,
        layout="centered"
    )

def InicializarRegistros():
    if "registros" not in st.session_state:
        st.session_state.registros = REGISTROS_INICIALES.copy()

def MostrarEncabezado():
    st.title("Bitacora del Huevo Kai")
    st.subheader("Una aventura entre tres cuidadores")
    st.write(
        "Durante mas de un mes compartimos la responsabilidad "
        "de cuidar nuestro huevo y llevarlo a diferentes lugares."
    )
    st.info("Periodo: 2do Semestre UCB 2026")

def MostrarCuidadores():
    st.subheader("Nuestros cuidadores")
    columnas = st.columns(3)

    for indice, cuidador in enumerate(CUIDADORES_DEL_HUEVO):
        columnas[indice].write(cuidador)

def MostrarEstadisticas():
    st.subheader("Resumen de la aventura")
    columnas = st.columns(3)
    columnas[0].metric("Registros", len(st.session_state.registros))
    columnas[1].metric("Cuidadores", len(CUIDADORES_DEL_HUEVO))
    columnas[2].metric(
        "Aventuras nuevas",
        len(st.session_state.registros) - len(REGISTROS_INICIALES)
    )

def AgregarAventura():
    st.subheader("Agregar una nueva aventura")
    with st.form("formulario_aventura"):
        fechaAventura = st.date_input("Fecha de la aventura")
        lugarAventura = st.text_input("¿Donde estuvo Kai?")
        tituloAventura = st.text_input("Titulo de la aventura")
        descripcionAventura = st.text_area("Describe lo que sucedio")
        imagenAventura = st.file_uploader(
            "Selecciona una fotografia",
            type=["jpg", "jpeg", "png"]
        )
        enviado = st.form_submit_button("Guardar aventura")
        if enviado:
            if lugarAventura.strip() and tituloAventura.strip() and descripcionAventura.strip():

                nuevoRegistro = {
                    "fecha": fechaAventura.strftime("%d/%m/%Y"),
                    "lugar": lugarAventura,
                    "titulo": tituloAventura,
                    "descripcion": descripcionAventura,
                    "imagen": imagenAventura
                }
                st.session_state.registros.append(nuevoRegistro)
                st.success("Nueva aventura agregada correctamente.")
            else:
                st.warning("Completa todos los campos antes de guardar.")

def MostrarRegistro(registro):
    with st.expander(
        f"{registro['fecha']} - {registro['titulo']}"
    ):
        st.write(f"Lugar: {registro['lugar']}")
        st.write(registro["descripcion"])
        if registro.get("imagen"):
            st.image(
                registro["imagen"],
                caption=registro["titulo"],
                use_container_width=True
            )

def MostrarBitacora():
    st.subheader("Nuestro recorrido")
    for registro in st.session_state.registros:
        MostrarRegistro(registro)

def MostrarCierre():
    st.divider()
    st.subheader("Reflexion final")
    st.write(
        "Esta experiencia nos permitio compartir momentos, "
        "organizarnos y asumir una responsabilidad en equipo. "
        "Aunque nuestro compañero era solamente un huevo, "
        "cada salida se convirtio en una nueva anecdota. "
        "Nunca olvidaremos todas las aventuras que vivimos juntos."
    )
    st.caption("Bitacora elaborada por los tres cuidadores - 2026")

def EjecutarAplicacion():
    ConfigurarPagina()
    InicializarRegistros()
    MostrarEncabezado()
    MostrarCuidadores()
    MostrarEstadisticas()
    MostrarBitacora()
    st.divider()
    AgregarAventura()
    st.divider()
    MostrarCierre()

EjecutarAplicacion()