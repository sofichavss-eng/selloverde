# ===============================================================
#  Sello Verde · Domino's Pizza — Estado
#  Sistema completo con diseño, colores, emojis y tarjetas
# ===============================================================

import streamlit as st
import pandas as pd
import json, os, uuid
from datetime import datetime

st.set_page_config(page_title="Sello Verde · Domino's", page_icon="🌿", layout="centered")

DATA_FILE = "sello_data.json"
CERT_FILE = "sello_certificados.json"
EVID_DIR = "sello_evidencias"

# ===============================================================
# ESTILOS (A + B) – BONITO – MODERNO
# ===============================================================
st.markdown("""
<style>

body { background-color: #ffffff; }

/* Tarjetas con borde verde y sombra suave */
.card {
    background: #ffffff;
    border-radius: 15px;
    padding: 18px 22px;
    margin: 15px 0;
    border-left: 6px solid #2d6a4f;
    box-shadow: 0 3px 10px rgba(0,0,0,0.08);
}

/* Títulos verdes */
h1, h2, h3, h4 {
    color: #2d6a4f !important;
    font-weight: 900;
}

/* Botón verde suave */
div.stButton > button:first-child {
    background-color: #2d6a4f !important;
    color: white !important;
    border-radius: 10px !important;
    padding: 10px 18px;
    font-weight: 600;
    border: none;
}
div.stButton > button:first-child:hover {
    background-color: #1b4332 !important;
}

/* Botón estilo Domino’s (rojo) */
.botondominos {
    background-color: #e63946;
    color: white;
    border-radius: 10px;
    padding: 10px 18px;
    border: none;
    font-weight: 700;
}

/* Etiquetas */
label, .stSelectbox label {
    font-weight: 700 !important;
    color: #004b91 !important;
}

</style>
""", unsafe_allow_html=True)


# ===============================================================
# Helper: crear archivos y carpetas iniciales
# ===============================================================
def ensure_files():
    if not os.path.exists(EVID_DIR):
        os.makedirs(EVID_DIR)

    if not os.path.exists(DATA_FILE):
        # Tres sedes iniciales
        sample = {
            "sedes": {
                "Domino_Miraflores": {
                    "nombre": "Domino's - Miraflores",
                    "municipio": "Miraflores",
                    "registros": []
                },
                "Domino_SanIsidro": {
                    "nombre": "Domino's - San Isidro",
                    "municipio": "San Isidro",
                    "registros": []
                },
                "Domino_LimaCentro": {
                    "nombre": "Domino's - Lima Centro",
                    "municipio": "Lima",
                    "registros": []
                }
            }
        }
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(sample, f, indent=2, ensure_ascii=False)

    if not os.path.exists(CERT_FILE):
        with open(CERT_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=2, ensure_ascii=False)


def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(d):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)


def load_certs():
    with open(CERT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_certs(c):
    with open(CERT_FILE, "w", encoding="utf-8") as f:
        json.dump(c, f, indent=2, ensure_ascii=False)


# ===============================================================
# Lógica de puntaje — realista, simple, bonito
# ===============================================================
def nivel_por_score(score):
    if score >= 76:
        return "Oro"
    elif score >= 41:
        return "Plata"
    return "Bronce"


def score_from_record(rec):
    map_lvl = {"low":1.0, "medium":0.6, "high":0.2}

    w = map_lvl.get(rec.get("waste_level","medium"),0.6)
    e = map_lvl.get(rec.get("energy_level","medium"),0.6)

    practices = rec.get("practices", {})
    p_pct = sum(1 for v in practices.values() if v) / len(practices) if practices else 0.0

    score = (0.30*w + 0.30*e + 0.40*p_pct) * 100
    return round(score, 1)


# ===============================================================
# UI principal: header
# ===============================================================
ensure_files()
data = load_data()
certs = load_certs()

col1, col2 = st.columns([1,6])
with col1:
    if os.path.exists("logo.png"):
        st.image("logo.png", width=70)
with col2:
    st.markdown("<h1>🌿 Sello Verde · Domino's Pizza</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='color:#004b91'>Plataforma Estado–Empresa para Operación Responsable</h4>", unsafe_allow_html=True)

st.markdown("---")

rol = st.selectbox("Entrar como:", ["Empresa (Domino's)","Estado (Inspector)"])

if rol == "Estado (Inspector)":
    pwd = st.text_input("Contraseña del inspector:", type="password")
    if pwd != "inspect2025":
        st.warning("Contraseña incorrecta.")
        st.stop()


# ===============================================================
# PANEL EMPRESA
# ===============================================================
def empresa_panel():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🏢 Panel de Empresa — Registro mensual ecológico")
    st.markdown("</div>", unsafe_allow_html=True)

    sedes = data["sedes"]
    sel = st.selectbox("Selecciona sede:", list(sedes.keys()),
                       format_func=lambda k: sedes[k]["nombre"])
    sede = sedes[sel]

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📅 Registrar mes")
    month = st.date_input("Fecha (mes a registrar):").strftime("%Y-%m")
    waste_level = st.selectbox("Nivel de residuos:", ["low","medium","high"],
                               format_func=lambda x: {"low":"Bajo","medium":"Medio","high":"Alto"}[x])
    energy_level = st.selectbox("Consumo energético:", ["low","medium","high"],
                                format_func=lambda x: {"low":"Bajo","medium":"Medio","high":"Alto"}[x])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🍃 Buenas prácticas (ON/OFF)")
    p1 = st.checkbox("Uso de cajas biodegradables", value=True)
    p2 = st.checkbox("Separación de residuos", value=True)
    p3 = st.checkbox("Iluminación LED", value=True)
    p4 = st.checkbox("Donación de alimentos no vendidos", value=False)
    practices = {
        "cajas_biodegradables": p1,
        "separacion_residuos": p2,
        "iluminacion_led": p3,
        "donacion_alimentos": p4
    }
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📸 Evidencia del mes")
    up = st.file_uploader("Subir foto (opcional):", type=["png","jpg","jpeg"])
    if up:
        fn = f"{sel}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{up.name}"
        path = os.path.join(EVID_DIR, fn)
        with open(path, "wb") as f:
            f.write(up.getbuffer())
        evidence_url = path
        st.success("Evidencia guardada.")
    else:
        evidence_url = None
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Guardar registro mensual"):
        registro = {
            "id": str(uuid.uuid4())[:8],
            "month": month,
            "waste_level": waste_level,
            "energy_level": energy_level,
            "practices": practices,
            "evidence": evidence_url,
            "created_at": datetime.now().isoformat()
        }
        sede["registros"].append(registro)
        save_data(data)
        st.success("Registro guardado correctamente.")

    st.markdown("---")
    st.subheader("🧾 Historial de registros")

    rows = []
    for r in reversed(sede["registros"][-12:]):
        score = score_from_record(r)
        rows.append({
            "Mes": r["month"],
            "Score": score,
            "Residuos": r["waste_level"],
            "Energía": r["energy_level"],
            "Prácticas": f"{sum(1 for v in r['practices'].values() if v)}/{len(r['practices'])}",
            "Evidencia": "Sí" if r.get("evidence") else "No"
        })

    if rows:
        st.dataframe(pd.DataFrame(rows))
    else:
        st.info("Aún no hay registros.")


# ===============================================================
# PANEL ESTADO
# ===============================================================
def estado_panel():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🛠️ Panel del Estado — Revisión ecológica")
    st.markdown("</div>", unsafe_allow_html=True)

    sedes = data["sedes"]

    tabla = []
    for key, sede in sedes.items():
        if sede["registros"]:
            r = sede["registros"][-1]
            score = score_from_record(r)
            nivel = nivel_por_score(score)
            evidencia = "Sí" if r.get("evidence") else "No"
        else:
            score = None
            nivel = "Sin datos"
            evidencia = "No"

        tabla.append({
            "id": key,
            "Sede": sede["nombre"],
            "Municipio": sede["municipio"],
            "Último score": score if score is not None else "-",
            "Nivel": nivel,
            "Evidencia": evidencia
        })

    st.dataframe(pd.DataFrame(tabla))

    st.markdown("### 🏆 Emitir Sello Verde")
    sel = st.selectbox("Seleccionar sede:", list(sedes.keys()),
                       format_func=lambda k: sedes[k]["nombre"])
    sede = sedes[sel]

    if sede["registros"]:
        last = sede["registros"][-1]
        score = score_from_record(last)
        nivel = nivel_por_score(score)

        color_nivel = {
            "Oro": "#ffd700",
            "Plata": "#adb5bd",
            "Bronce": "#c08457"
        }[nivel]

        st.markdown(f"""
        <div class='card'>
        <h3>🏅 Nivel actual: <span style='color:{color_nivel}'>{nivel}</span></h3>
        <p>Puntaje: <b>{score}</b> / 100</p>
        <div style='background:#e6e6e6; border-radius:10px; height:15px;'>
            <div style='width:{score}%; background:{color_nivel}; height:15px; border-radius:10px;'></div>
        </div>
        </div>
        """, unsafe_allow_html=True)

        if last.get("evidence") and os.path.exists(last["evidence"]):
            st.image(last["evidence"], width=300)

        if st.button("Emitir Sello Verde"):
            reg = {
                "id": str(uuid.uuid4())[:8],
                "sede_id": sel,
                "sede_nombre": sede["nombre"],
                "score": score,
                "nivel": nivel,
                "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "emitido_por": "Inspector (DEMO)"
            }
            certs.append(reg)
            save_certs(certs)
            st.success("Sello emitido correctamente.")

    else:
        st.info("La sede no tiene registros.")


# ===============================================================
# RENDER FINAL
# ===============================================================
if rol == "Empresa (Domino's)":
    empresa_panel()
else:
    estado_panel()

st.markdown("---")
st.caption("🌿 Sello Verde · Domino's Pizza · Proyecto académico 2025")