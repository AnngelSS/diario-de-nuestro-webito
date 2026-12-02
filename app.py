import json
from datetime import date
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Diario de Huevaldo", page_icon="🥚", layout="centered")

# ---------------------------------------------------------------
# Datos del personaje
# ---------------------------------------------------------------
NOMBRE = "Huevaldo Cáscara Ibáñez"
APODOS = "“Huevo”, “Don Huevo” o “Ingeniero Cascarón”"
FRASES = [
    "“No estoy enojado, es mi cara natural.”",
    "“Me rompo solo cuando es examen final.”",
    "“Todo tiene solución… menos la cáscara.”",
    "“Las pendientes son como mi ánimo: tienden a cero.”",
    "“Un huevo en obra es un huevo con casco.”",
    "“Cinco minutitos más… de sueño.”",
]
STATS = {
    "Sarcasmo": 95,
    "Sueño": 88,
    "Paciencia": 35,
    "Cálculo": 72,
    "Valentía": 55,
    "Fragilidad": 99,
}
AMIGOS = [
    "🐥 Pollito Papa (el optimista)",
    "🐰 Conejo Azul (el callado)",
    "🧸 Sr. Peluche (confidente)",
    "💜 Mancuernas gemelas",
]
ANIMOS = {
    "harto": "😒 Harto",
    "pensativo": "🤔 Pensativo",
    "emocionado": "🤩 Emocionado",
    "dormido": "😴 Dormido",
}

ENTRADAS_BASE = [
    {"fecha": "2 nov 2026", "titulo": "Paseo por la acera de la plaza", "animo": "pensativo",
     "texto": "Hoy me sacaron a pasear por la plaza. Las baldosas forman círculos concéntricos y no pude evitar calcular el radio. Los arbustos recortados me miraron raro. Les devolví la mirada de huevo cansado, que es la única que tengo."},
    {"fecha": "4 nov 2026", "titulo": "Conocí a Pollito Papa y a Conejo Azul", "animo": "emocionado",
     "texto": "Dos juguetes con cara de papa me adoptaron. Pollito Papa sonríe todo el día, es insoportable y lo quiero. Conejo Azul no dijo nada, pero me puso la mano en el hombro. Amistad sólida, como el hormigón a los 28 días."},
    {"fecha": "7 nov 2026", "titulo": "Maratón de derivadas", "animo": "harto",
     "texto": "Me pusieron frente al libro de Cálculo: ángulos de inclinación, tangentes, intersecciones de curvas. tan θ = f′(x) y yo con ganas de f′(x) = salir corriendo. Una taza gigante me hizo sombra toda la tarde. Al menos el punto (3,2) me salió."},
    {"fecha": "10 nov 2026", "titulo": "Película con el Sr. Peluche", "animo": "dormido",
     "texto": "Vimos algo en la laptop con teclas moradas. Yo lo seguí con un ojo y el Sr. Peluche con los dos. En el reflejo de la pantalla se veía una vela y mi cara de “ya no entiendo la trama”. Me dormí antes de los créditos."},
    {"fecha": "13 nov 2026", "titulo": "Subí al muro de ladrillo", "animo": "emocionado",
     "texto": "Me encaramaron sobre un ladrillo de seis huecos con mortero fresco. Desde ahí vi el barrio entero. En mi cáscara dice “I ♥ Civil”, y hoy sí lo sentí. Eso sí: un solo empujón y soy tortilla."},
    {"fecha": "16 nov 2026", "titulo": "Escondido bajo la almohada", "animo": "dormido",
     "texto": "Intenté desaparecer debajo de la almohada para no ir a clases. Plan perfecto, excepto que la manta azul es tan brillante que se me ve desde el espacio. Me descubrieron en 4 minutos."},
    {"fecha": "19 nov 2026", "titulo": "Práctica de letra técnica", "animo": "harto",
     "texto": "Hojas y hojas de abecedario y números en bloque: 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3… Un 8 corregido en rojo me miró con desprecio. Estoy seguro de que esa asignatura me odia."},
    {"fecha": "23 nov 2026", "titulo": "Noche de parlante luminoso", "animo": "emocionado",
     "texto": "A oscuras, el parlante brillaba como una galaxia con luces azules. Yo estaba a su lado, mitad ángel, mitad sospechoso. Sonó una canción que sentí en toda la yema. Hoy el huevo bailó (internamente)."},
    {"fecha": "26 nov 2026", "titulo": "Día de topografía", "animo": "pensativo",
     "texto": "Me dejaron junto al prisma sobre un montón de arena, al pie del jalón rojo y blanco. Soy el punto más pequeño del terreno. Si el nivel marca bien, quizás hoy sí soy un hito importante."},
    {"fecha": "30 nov 2026", "titulo": "Gimnasio: equipo 2 kg", "animo": "harto",
     "texto": "Me pusieron entre dos mancuernas moradas de 2 kg. Es el único peso que puedo soportar con dignidad. Fuerza de voluntad: 12 %. Fuerza de cáscara: 0,4 N."},
]

# ---------------------------------------------------------------
# Guardado de entradas propias (archivo JSON local)
# Nota: en Streamlit Community Cloud el disco se reinicia al reiniciar
# la app, así que las entradas nuevas pueden perderse.
# ---------------------------------------------------------------
ARCHIVO = Path("mis_entradas.json")


def cargar():
    if ARCHIVO.exists():
        try:
            return json.loads(ARCHIVO.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
    return []


def guardar(entradas):
    try:
        ARCHIVO.write_text(json.dumps(entradas, ensure_ascii=False, indent=2), encoding="utf-8")
    except OSError:
        st.warning("No pude guardar en disco; la entrada vive solo en esta sesión.")


if "mias" not in st.session_state:
    st.session_state.mias = cargar()
if "frase" not in st.session_state:
    st.session_state.frase = FRASES[0]

# ---------------------------------------------------------------
# Barra lateral: perfil
# ---------------------------------------------------------------
with st.sidebar:
    st.markdown("<div style='font-size:90px;text-align:center'>🥚</div>", unsafe_allow_html=True)
    st.header(NOMBRE)
    st.caption(APODOS + " · estudiante de Ingeniería Civil")
    st.markdown(f"*{st.session_state.frase}*")
    if st.button("Frase del día"):
        import random
        st.session_state.frase = random.choice(FRASES)
        st.rerun()
    st.subheader("Atributos")
    for nombre, valor in STATS.items():
        st.caption(nombre)
        st.progress(valor / 100)
    st.subheader("Amigos")
    for a in AMIGOS:
        st.write(a)

# ---------------------------------------------------------------
# Cuerpo principal
# ---------------------------------------------------------------
st.title("📓 Diario de Huevaldo")

tab_diario, tab_nueva = st.tabs(["📚 Diario", "✍️ Nueva entrada"])

with tab_diario:
    opciones = ["todos"] + list(ANIMOS.keys())
    filtro = st.radio(
        "Filtrar por ánimo",
        opciones,
        horizontal=True,
        format_func=lambda k: "📚 Todos" if k == "todos" else ANIMOS[k],
    )
    todas = st.session_state.mias + list(reversed(ENTRADAS_BASE))
    mostrar = [e for e in todas if filtro == "todos" or e["animo"] == filtro]

    if not mostrar:
        st.info("Sin entradas con ese ánimo todavía.")
    for e in mostrar:
        with st.container(border=True):
            st.caption(f"{e['fecha']} · {ANIMOS[e['animo']]}")
            st.subheader(e["titulo"])
            st.write(e["texto"])

with tab_nueva:
    with st.form("nueva", clear_on_submit=True):
        titulo = st.text_input("Título", placeholder="Ej. Examen de Hormigón")
        animo = st.selectbox("Ánimo", list(ANIMOS.keys()), format_func=lambda k: ANIMOS[k])
        texto = st.text_area("Querido diario…", height=140)
        enviado = st.form_submit_button("Guardar entrada", type="primary")
    if enviado:
        if titulo.strip() and texto.strip():
            st.session_state.mias.insert(0, {
                "fecha": date.today().strftime("%d/%m/%Y"),
                "titulo": titulo.strip(),
                "animo": animo,
                "texto": texto.strip(),
            })
            guardar(st.session_state.mias)
            st.success("¡Entrada guardada! Mírala en la pestaña Diario.")
        else:
            st.error("Falta el título o el texto.")
