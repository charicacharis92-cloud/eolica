"""
Parque Eólico — Aplicación de Dimensionamiento y Costos
Streamlit + SQLite3 + Plotly
"""

import streamlit as st
import sqlite3
import math
import numpy as np
import plotly.graph_objects as go
import os

# ─────────────────────────────────────────────
# Configuración de página
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Parque Eólico Alfa",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CSS Custom
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Outfit', 'Inter', sans-serif;
}

/* Main Header */
.main-header {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    padding: 2rem 2.5rem;
    border-radius: 20px;
    margin-bottom: 2rem;
    color: white;
    box-shadow: 0 10px 40px -10px rgba(15, 23, 42, 0.5);
    position: relative;
    overflow: hidden;
}
.main-header::after {
    content: '';
    position: absolute;
    top: 0; left: 0; width: 100%; height: 4px;
    background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
}
.main-header h1 {
    margin: 0; font-size: 2.2rem; font-weight: 700; letter-spacing: -0.5px;
    background: linear-gradient(to right, #ffffff, #e2e8f0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.main-header p {
    margin: 0.5rem 0 0 0; color: #94a3b8; font-size: 1.05rem; font-weight: 300;
}

/* Cards */
.calc-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 4px 12px -2px rgba(0, 0, 0, 0.06), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
    position: relative;
    overflow: hidden;
    transition: box-shadow 0.3s ease, transform 0.2s ease;
}
.calc-card:hover {
    box-shadow: 0 8px 24px -4px rgba(0, 0, 0, 0.1), 0 4px 8px -2px rgba(0, 0, 0, 0.04);
    transform: translateY(-1px);
}
.calc-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
    border-radius: 16px 16px 0 0;
}
.calc-card h3 {
    color: #0f172a;
    margin-top: 0;
    font-size: 1.15rem;
    font-weight: 700;
    text-transform: none;
    letter-spacing: -0.2px;
    padding-bottom: 0.75rem;
    padding-left: 1rem;
    border-bottom: 2px solid #f1f5f9;
    border-left: 4px solid #38bdf8;
    margin-bottom: 1.25rem;
    display: flex;
    align-items: center;
}

/* Input Fields Highlight */
div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {
    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;
    background-color: #f8fafc !important;
    box-shadow: inset 0 2px 4px 0 rgba(0, 0, 0, 0.02) !important;
    transition: all 0.2s ease;
}
div[data-baseweb="input"] > div:focus-within, div[data-baseweb="select"] > div:focus-within {
    border-color: #38bdf8 !important;
    background-color: #ffffff !important;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.15), inset 0 2px 4px 0 rgba(0, 0, 0, 0.02) !important;
}
.stNumberInput label, .stSelectbox label, .stSlider label, .stTextInput label {
    font-weight: 600 !important;
    color: #0f172a !important;
    font-size: 0.95rem !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0f172a;
    border-right: 1px solid #1e293b;
}
section[data-testid="stSidebar"] .stMarkdown, 
section[data-testid="stSidebar"] p, 
section[data-testid="stSidebar"] h1, 
section[data-testid="stSidebar"] h2, 
section[data-testid="stSidebar"] h3 {
    color: #f8fafc !important;
}
section[data-testid="stSidebar"] hr {
    border-color: #1e293b;
}
/* Style the sidebar button */
section[data-testid="stSidebar"] .stButton button {
    background-color: rgba(255, 255, 255, 0.05);
    color: #f8fafc;
    border: 1px solid rgba(255, 255, 255, 0.1);
    transition: all 0.2s ease;
}
section[data-testid="stSidebar"] .stButton button:hover {
    background-color: rgba(239, 68, 68, 0.1);
    color: #fca5a5;
    border-color: rgba(239, 68, 68, 0.2);
}

/* Metrics */
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 1.25rem;
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1);
    position: relative;
    overflow: hidden;
}
[data-testid="stMetric"]::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0; width: 4px;
    background: linear-gradient(180deg, #38bdf8, #818cf8);
    border-radius: 4px 0 0 4px;
}
[data-testid="stMetric"] label { 
    color: #64748b !important; 
    font-weight: 500 !important; 
    font-size: 0.9rem !important;
}
[data-testid="stMetric"] [data-testid="stMetricValue"] { 
    color: #0f172a !important; 
    font-weight: 700 !important;
    font-size: 1.8rem !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    background: #f1f5f9;
    padding: 8px;
    border-radius: 16px;
    margin-bottom: 1.5rem;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    font-weight: 500;
    padding: 0.75rem 1.5rem;
    color: #64748b;
    transition: all 0.2s ease;
}
.stTabs [aria-selected="true"] {
    background: #ffffff !important;
    color: #0f172a !important;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Constantes
# ─────────────────────────────────────────────
R_ESPECIFICO = 287.05  # J/(kg·K)
COSTO_POR_KW_EUR = 1351  # €/kW instalado
TASA_EUR_USD = 1.08
TASA_EUR_MXN = 21.50
PARQUE_NOMBRE = "Parque Eólico Alfa"
PARQUE_UBICACION = "Oaxaca, México — 16.43°N, 95.02°W"

RUGOSIDAD_OPCIONES = {
    "Clase 0: Superficie de agua, terreno abierto, superficie lisa": 0.0002,
    "Clase 0.5: Pistas de hormigón, aeropuertos, césped": 0.0024,
    "Clase 1: Edificios muy dispersos, colinas redondas": 0.03,
    "Clase 1.5: Campo con casas y arbolado (8 m), distancia 1,250 m": 0.055,
    "Clase 2: Campo con casas y arbolado (8 m), distancia 500 m": 0.1,
    "Clase 2.5: Campo con muchas casas y arbolado (8 m), distancia 250 m": 0.2,
    "Clase 3: Pueblos, bosques y terreno accidentado y desigual": 0.4,
    "Clase 3.5: Ciudades con edificios altos": 0.8,
    "Clase 4: Grandes ciudades con edificios muy elevados": 1.6,
}

# ─────────────────────────────────────────────
# Módulo 1: Base de datos y autenticación
# ─────────────────────────────────────────────
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db")

def init_db():
    """Inicializa la BD SQLite con datos de prueba."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)
    c.execute("SELECT COUNT(*) FROM users")
    if c.fetchone()[0] == 0:
        test_users = [
            ("admin", "admin123", "Carlos Rodríguez", "Ingeniero de Proyectos"),
            ("user1", "pass456", "María López", "Analista de Costos"),
            ("user2", "pass789", "Juan García", "Director Técnico"),
        ]
        c.executemany("INSERT INTO users VALUES (?, ?, ?, ?)", test_users)
    conn.commit()
    conn.close()

def authenticate(user_id: str, password: str):
    """Valida credenciales y retorna (name, role) o None."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT name, role FROM users WHERE id = ? AND password = ?", (user_id, password))
    result = c.fetchone()
    conn.close()
    return result

def get_all_users():
    """Obtiene todos los usuarios de la base de datos."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, name, role FROM users")
    users = c.fetchall()
    conn.close()
    return users

def add_user(user_id, password, name, role):
    """Agrega un nuevo usuario a la base de datos."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (user_id, password, name, role))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def delete_user(user_id):
    """Elimina un usuario de la base de datos."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    rows = c.rowcount
    conn.close()
    return rows > 0

def update_user(user_id, name=None, role=None, password=None):
    """Actualiza los datos de un usuario existente."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    if name is not None:
        c.execute("UPDATE users SET name = ? WHERE id = ?", (name, user_id))
    if role is not None:
        c.execute("UPDATE users SET role = ? WHERE id = ?", (role, user_id))
    if password is not None and password.strip():
        c.execute("UPDATE users SET password = ? WHERE id = ?", (password, user_id))
    conn.commit()
    conn.close()

def login_screen():
    """Muestra la pantalla de inicio de sesión."""
    logo_svg = """
<svg width="72" height="72" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="12" cy="12" r="2.5" />
    <path d="M12 9.5V3" />
    <path d="M14.16 13.25l5.63 3.25" />
    <path d="M9.84 13.25L4.21 16.5" />
    <path d="M12 14.5v7.5" stroke="#94a3b8" />
</svg>
"""
    html_str = f"""
<div style="text-align:center; margin-top:4rem; margin-bottom:2rem;">
<div style="margin-bottom:1.5rem; display:inline-block; padding:1rem; border-radius:50%; background:#ffffff; box-shadow:0 4px 6px -1px rgba(0,0,0,0.05); border:1px solid #e2e8f0;">
{logo_svg.strip()}
</div>
<h1 style="color:#0f172a; margin:0; font-size:2.5rem; font-weight:700; letter-spacing:-1px;">Parque Eólico Alfa</h1>
<p style="color:#64748b; font-size:1.1rem; margin-top:0.5rem;">Sistema de Dimensionamiento y Análisis de Costos</p>
</div>
"""
    st.markdown(html_str, unsafe_allow_html=True)

    col_l, col_c, col_r = st.columns([1, 1.2, 1])
    with col_c:
        st.markdown("---")
        st.markdown("##### Iniciar Sesión")
        user_id = st.text_input("ID de Usuario", placeholder="ej. admin")
        password = st.text_input("Contraseña", type="password", placeholder="••••••••")

        if st.button("Ingresar", use_container_width=True, type="primary"):
            if not user_id or not password:
                st.error("Completa ambos campos.")
                return
            result = authenticate(user_id, password)
            if result:
                st.session_state.logged_in = True
                st.session_state.user_name = result[0]
                st.session_state.user_role = result[1]
                st.session_state.user_id = user_id
                st.rerun()
            else:
                st.error("Credenciales incorrectas.")



def show_sidebar():
    """Muestra el sidebar con info del usuario y del parque."""
    with st.sidebar:
        logo_svg_sidebar = """
<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="12" cy="12" r="2.5" />
    <path d="M12 9.5V3" />
    <path d="M14.16 13.25l5.63 3.25" />
    <path d="M9.84 13.25L4.21 16.5" />
    <path d="M12 14.5v7.5" stroke="#64748b" />
</svg>
"""
        html_str = f"""
<div style="text-align:center; padding:1.5rem 0;">
<div style="margin-bottom:0.5rem;">{logo_svg_sidebar.strip()}</div>
<h3 style="color:#f8fafc; margin:0; font-weight:600;">{PARQUE_NOMBRE}</h3>
<p style="font-size:0.85rem; color:#94a3b8; margin-top:0.5rem;">UBICACIÓN: {PARQUE_UBICACION}</p>
</div>
"""
        st.markdown(html_str, unsafe_allow_html=True)
        st.markdown("---")
        st.markdown(f"Usuario: **{st.session_state.user_name}**")
        st.markdown(f"Cargo: {st.session_state.user_role}")
        st.markdown("---")
        if st.button("Cerrar Sesión", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

# ─────────────────────────────────────────────
# Módulo 2: Datos del Entorno
# ─────────────────────────────────────────────
def tab_entorno():
    """Pestaña de datos del entorno."""
    st.markdown('<div class="calc-card"><h3>Propiedades del Aire</h3>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        presion = st.number_input("Presión atmosférica (Pa)", min_value=80000.0, max_value=110000.0, value=101325.0, step=100.0)
    with c2:
        temperatura = st.number_input("Temperatura promedio (°C)", min_value=-40.0, max_value=60.0, value=20.0, step=0.5)
    with c3:
        t_kelvin = temperatura + 273.15
        if t_kelvin > 0:
            densidad = presion / (R_ESPECIFICO * t_kelvin)
        else:
            densidad = 0.0
        st.metric("Densidad del aire (kg/m³)", f"{densidad:.4f}")
    st.markdown('</div>', unsafe_allow_html=True)

    # Rugosidad
    st.markdown('<div class="calc-card"><h3>Rugosidad del Terreno</h3>', unsafe_allow_html=True)
    rugosidad_sel = st.selectbox("Seleccione la clase de rugosidad:", list(RUGOSIDAD_OPCIONES.keys()))
    z_0 = RUGOSIDAD_OPCIONES[rugosidad_sel]
    st.info(f"Longitud de rugosidad seleccionada: **z₀ = {z_0} m**")
    st.markdown('</div>', unsafe_allow_html=True)

    # Perfil logarítmico del viento
    st.markdown('<div class="calc-card"><h3>Perfil Logarítmico del Viento</h3>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        h_estacion = st.number_input("Altura estación meteorológica (m)", min_value=0.1, max_value=200.0, value=10.0, step=1.0)
    with c2:
        v_estacion = st.number_input("Velocidad del viento en estación (m/s)", min_value=0.0, max_value=50.0, value=7.0, step=0.1)
    with c3:
        h_buje = st.number_input("Altura futura del buje (m)", min_value=0.1, max_value=300.0, value=80.0, step=1.0)

    # Validación y cálculo
    v_buje = 0.0
    if h_estacion <= 0 or h_buje <= 0:
        st.error("Las alturas deben ser mayores a cero.")
    elif h_estacion <= z_0 or h_buje <= z_0:
        st.error(f"Las alturas deben ser mayores a z₀ ({z_0} m) para el cálculo logarítmico.")
    else:
        ln_buje = math.log(h_buje / z_0)
        ln_estacion = math.log(h_estacion / z_0)
        if ln_estacion == 0:
            st.error("Error en el cálculo: división por cero.")
        else:
            v_buje = v_estacion * (ln_buje / ln_estacion)
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Velocidad del viento a altura del buje", f"{v_buje:.2f} m/s", delta=f"{v_buje - v_estacion:+.2f} m/s vs estación")
            with col_b:
                factor = ln_buje / ln_estacion
                st.metric("Factor de corrección", f"{factor:.3f}")

    st.markdown('</div>', unsafe_allow_html=True)

    # Guardar en session_state
    st.session_state.densidad = densidad
    st.session_state.v_buje = v_buje
    st.session_state.z_0 = z_0

# ─────────────────────────────────────────────
# Módulo 3: Configuración del Aerogenerador
# ─────────────────────────────────────────────
def tab_turbina():
    """Pestaña de configuración del aerogenerador."""
    densidad = st.session_state.get("densidad", 1.225)
    v_buje = st.session_state.get("v_buje", 0.0)

    if v_buje <= 0:
        st.warning("Primero configura los datos del entorno en la pestaña Datos Entorno para obtener una velocidad de viento válida.")
        return

    # Rotor
    st.markdown('<div class="calc-card"><h3>Rotor del Aerogenerador</h3>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        radio = st.number_input("Radio del rotor (m)", min_value=1.0, max_value=120.0, value=45.0, step=1.0)
    with c2:
        area = math.pi * radio ** 2
        st.metric("Área de barrido", f"{area:,.1f} m²")
    with c3:
        p_disp_w = 0.5 * densidad * area * (v_buje ** 3)
        p_disp_kw = p_disp_w / 1000.0
        st.metric("Potencia disponible", f"{p_disp_kw:,.1f} kW")

    st.caption(f"P_disp = 0.5 × {densidad:.4f} × {area:,.1f} × {v_buje:.2f}³ = **{p_disp_w:,.0f} W** ({p_disp_kw:,.1f} kW)")
    st.markdown('</div>', unsafe_allow_html=True)

    # Eficiencias
    st.markdown('<div class="calc-card"><h3>Eficiencias del Sistema</h3>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        cp = st.slider("Rotor (Cp / Betz)", 0.0, 1.0, 0.40, 0.01, help="Límite de Betz teórico ≈ 0.593")
    with c2:
        eta_caja = st.slider("Caja multiplicadora", 0.0, 1.0, 0.95, 0.01)
    with c3:
        eta_gen = st.slider("Generador", 0.0, 1.0, 0.97, 0.01)
    with c4:
        eta_trafo = st.slider("Transformador", 0.0, 1.0, 0.99, 0.01)

    eta_total = cp * eta_caja * eta_gen * eta_trafo
    p_neta_w = p_disp_w * eta_total
    p_neta_kw = p_neta_w / 1000.0

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.metric("Eficiencia total", f"{eta_total:.4f}", delta=f"{eta_total * 100:.1f}%")
    with col_b:
        st.metric("Potencia eléctrica neta (W)", f"{p_neta_w:,.0f}")
    with col_c:
        st.metric("Potencia eléctrica neta (kW)", f"{p_neta_kw:,.2f}")

    st.markdown('</div>', unsafe_allow_html=True)

    # Guardar en session_state
    st.session_state.p_neta_kw = p_neta_kw
    st.session_state.eta_total = eta_total
    st.session_state.area = area
    st.session_state.radio = radio

# ─────────────────────────────────────────────
# Módulo 4: Dimensionamiento del Parque y Costos
# ─────────────────────────────────────────────
def tab_costos():
    """Pestaña de dimensionamiento y costos."""
    p_neta_kw = st.session_state.get("p_neta_kw", 0.0)

    if p_neta_kw <= 0:
        st.warning("Primero configura la turbina en la pestaña Turbina para obtener la potencia neta.")
        return

    st.markdown('<div class="calc-card"><h3>Potencia Objetivo del Parque</h3>', unsafe_allow_html=True)
    p_objetivo_mw = st.number_input("Potencia objetivo (MW)", min_value=0.1, max_value=5000.0, value=50.0, step=1.0)
    p_objetivo_kw = p_objetivo_mw * 1000.0

    n_turbinas = math.ceil(p_objetivo_kw / p_neta_kw)
    st.markdown('</div>', unsafe_allow_html=True)

    # Métricas principales
    st.markdown('<div class="calc-card"><h3>Resultados del Dimensionamiento</h3>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Potencia neta por turbina", f"{p_neta_kw:,.2f} kW")
    with c2:
        st.metric("Aerogeneradores necesarios", f"{n_turbinas}")
    st.markdown('</div>', unsafe_allow_html=True)

    # Costos
    potencia_instalada_kw = n_turbinas * p_neta_kw
    costo_eur = potencia_instalada_kw * COSTO_POR_KW_EUR
    costo_usd = costo_eur * TASA_EUR_USD
    costo_mxn = costo_eur * TASA_EUR_MXN

    st.markdown('<div class="calc-card"><h3>Resumen Financiero</h3>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Potencia instalada total", f"{potencia_instalada_kw:,.0f} kW")
    with c2:
        st.metric("Costo total (EUR)", f"€{costo_eur:,.0f}")
    with c3:
        st.metric("Costo total (USD)", f"${costo_usd:,.0f}")
    with c4:
        st.metric("Costo total (MXN)", f"${costo_mxn:,.0f}")

    st.success(f"""
    **Resumen del Parque Eólico**

    | Concepto | Valor |
    |---|---|
    | Potencia objetivo | {p_objetivo_mw} MW |
    | Potencia por turbina | {p_neta_kw:,.2f} kW |
    | N.º de aerogeneradores | {n_turbinas} |
    | Potencia instalada total | {potencia_instalada_kw:,.0f} kW |
    | Tarifa de instalación | €{COSTO_POR_KW_EUR}/kW |
    | **Costo total (EUR)** | **€{costo_eur:,.0f}** |
    | **Costo total (USD)** | **${costo_usd:,.0f}** |
    | **Costo total (MXN)** | **${costo_mxn:,.0f}** |
    | Tasa EUR→USD | {TASA_EUR_USD} |
    | Tasa EUR→MXN | {TASA_EUR_MXN} |
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Módulo 5: Visualización Gráfica
# ─────────────────────────────────────────────
def tab_grafica():
    """Pestaña de visualización gráfica."""
    densidad = st.session_state.get("densidad", 1.225)
    area = st.session_state.get("area", 0.0)
    eta_total = st.session_state.get("eta_total", 0.0)

    if area <= 0 or eta_total <= 0:
        st.warning("Configura los datos del entorno y la turbina primero.")
        return

    st.markdown('<div class="calc-card"><h3>Curva de Potencia Simplificada</h3>', unsafe_allow_html=True)

    velocidades = np.arange(3, 26, 0.5)
    potencias_kw = [0.5 * densidad * area * (v ** 3) * eta_total / 1000.0 for v in velocidades]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=velocidades, y=potencias_kw,
        mode='lines',
        name='Potencia Eléctrica Neta',
        line=dict(color='#38bdf8', width=4, shape='spline'),
        fill='tozeroy',
        fillcolor='rgba(56, 189, 248, 0.1)',
        hovertemplate='<b>Viento:</b> %{x:.1f} m/s<br><b>Potencia:</b> %{y:,.1f} kW<extra></extra>',
    ))

    v_buje = st.session_state.get("v_buje", 0)
    if v_buje > 0:
        p_actual = 0.5 * densidad * area * (v_buje ** 3) * eta_total / 1000.0
        fig.add_trace(go.Scatter(
            x=[v_buje], y=[p_actual],
            mode='markers+text',
            name='Punto de operación actual',
            marker=dict(size=14, color='#e74c3c', symbol='star', line=dict(width=2, color='white')),
            text=[f'{p_actual:,.0f} kW'],
            textposition='top center',
            textfont=dict(size=12, color='#e74c3c', family='Inter'),
        ))

    fig.update_layout(
        xaxis_title='Velocidad del viento (m/s)',
        yaxis_title='Potencia eléctrica neta (kW)',
        template='plotly_white',
        height=500,
        margin=dict(l=60, r=30, t=40, b=60),
        font=dict(family='Inter', size=13),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
        xaxis=dict(gridcolor='#e8ecf1', dtick=2),
        yaxis=dict(gridcolor='#e8ecf1'),
        plot_bgcolor='#fafbfd',
    )

    st.plotly_chart(fig, use_container_width=True)
    st.caption(f"Curva calculada con ρ = {densidad:.4f} kg/m³, A = {area:,.1f} m², η = {eta_total:.4f}")
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Módulo 6: Información y Fórmulas
# ─────────────────────────────────────────────
def tab_teoria():
    """Pestaña de explicación teórica y fórmulas."""
    st.markdown('<div class="calc-card"><h3>1. Densidad del Aire (Gases Ideales)</h3>', unsafe_allow_html=True)
    st.markdown("La densidad del aire varía según la presión atmosférica y la temperatura, afectando directamente la cantidad de energía cinética disponible en el viento.")
    st.latex(r"\rho = \frac{P}{R \cdot T}")
    st.markdown("""
    * **P** = Presión atmosférica en Pascales (Pa)
    * **R** = Constante de los gases ideales para el aire seco (287.05 J/(kg·K))
    * **T** = Temperatura absoluta en Kelvin (°C + 273.15)
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="calc-card"><h3>2. Perfil Logarítmico del Viento</h3>', unsafe_allow_html=True)
    st.markdown("La fricción con la superficie terrestre frena el viento. La ley del perfil logarítmico permite extrapolar la velocidad medida en una estación meteorológica a la altura real del buje del aerogenerador.")
    st.latex(r"v = v_{\text{estación}} \cdot \frac{\ln(h_{\text{buje}} / z_0)}{\ln(h_{\text{estación}} / z_0)}")
    st.markdown("""
    * **h** = Alturas de interés (buje y estación)
    * **z₀** = Longitud de rugosidad, depende estrictamente del tipo de terreno. Terrenos más rugosos (ciudades, bosques) frenan más el viento en capas bajas.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="calc-card"><h3>3. Energía Cinética y Potencia Disponible</h3>', unsafe_allow_html=True)
    st.markdown("La potencia que transporta el viento a través del área de barrido del rotor es proporcional al cubo de la velocidad. Esto significa que un pequeño aumento en el viento produce un enorme aumento en la energía.")
    st.latex(r"P_{\text{disp}} = \frac{1}{2} \cdot \rho \cdot A \cdot v^3")
    st.markdown("""
    * **A** = Área de barrido ($\pi \cdot r^2$)
    * Al duplicar la velocidad del viento, la potencia disponible se multiplica por ocho ($2^3 = 8$).
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="calc-card"><h3>4. Límite de Betz y Eficiencia</h3>', unsafe_allow_html=True)
    st.markdown("Ninguna turbina eólica puede capturar el 100% de la energía del viento. El **Límite de Betz** establece teóricamente que el máximo extraíble es el 59.3% (o 16/27).")
    st.latex(r"P_{\text{neta}} = P_{\text{disp}} \cdot (C_p \cdot \eta_{\text{caja}} \cdot \eta_{\text{gen}} \cdot \eta_{\text{trafo}})")
    st.markdown("""
    * **Cp** = Coeficiente de potencia del rotor (Acotado por Betz, $\le 0.593$)
    * Las demás eficiencias ($\eta$) representan las pérdidas por fricción mecánica y conversión eléctrica/transformación.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Módulo 7: Panel de Administración
# ─────────────────────────────────────────────
import pandas as pd

def tab_admin():
    """Panel de administración para gestionar usuarios."""
    users = get_all_users()

    # ── Sección: Tabla de Usuarios con acciones ──
    st.markdown('<div class="calc-card"><h3>Gestión de Usuarios</h3>', unsafe_allow_html=True)

    if users:
        # Encabezado de la tabla
        header_cols = st.columns([1.2, 2, 2, 1, 1])
        header_cols[0].markdown("**ID**")
        header_cols[1].markdown("**Nombre Completo**")
        header_cols[2].markdown("**Cargo**")
        header_cols[3].markdown("**Editar**")
        header_cols[4].markdown("**Eliminar**")
        st.markdown("<hr style='margin:0.25rem 0; border-color:#e2e8f0;'>", unsafe_allow_html=True)

        # Filas de la tabla
        for uid, uname, urole in users:
            row_cols = st.columns([1.2, 2, 2, 1, 1])
            row_cols[0].markdown(f"`{uid}`")
            row_cols[1].markdown(uname)
            row_cols[2].markdown(urole)

            # Botón Editar
            with row_cols[3]:
                edit_key = f"editing_{uid}"
                if st.button("✏️ Editar", key=f"btn_edit_{uid}"):
                    # Toggle: si ya se está editando, cerrar; si no, abrir
                    if st.session_state.get(edit_key):
                        st.session_state.pop(edit_key, None)
                    else:
                        # Cerrar cualquier otro formulario de edición abierto
                        for k in list(st.session_state.keys()):
                            if k.startswith("editing_"):
                                st.session_state.pop(k)
                        st.session_state[edit_key] = True
                    st.rerun()

            # Botón Eliminar (no permitir eliminar al admin)
            with row_cols[4]:
                if uid == "admin":
                    st.markdown("🔒", help="El admin no puede ser eliminado")
                else:
                    confirm_key = f"confirm_delete_{uid}"
                    if st.session_state.get(confirm_key):
                        c_yes, c_no = st.columns(2)
                        with c_yes:
                            if st.button("✅ Sí", key=f"yes_{uid}"):
                                delete_user(uid)
                                st.session_state.pop(confirm_key, None)
                                st.rerun()
                        with c_no:
                            if st.button("❌ No", key=f"no_{uid}"):
                                st.session_state.pop(confirm_key, None)
                                st.rerun()
                    else:
                        if st.button("🗑️ Eliminar", key=f"del_{uid}"):
                            st.session_state[confirm_key] = True
                            st.rerun()

            # Formulario de edición inline (aparece debajo de la fila si está activo)
            if st.session_state.get(f"editing_{uid}"):
                with st.container():
                    st.markdown(f"<hr style='margin:0.25rem 0; border-color:#38bdf8;'>", unsafe_allow_html=True)
                    st.markdown(f"##### ✏️ Editando: {uname}")
                    with st.form(f"form_edit_{uid}"):
                        e_c1, e_c2, e_c3 = st.columns(3)
                        with e_c1:
                            edit_name = st.text_input("Nombre Completo", value=uname, key=f"ename_{uid}")
                        with e_c2:
                            edit_role = st.text_input("Cargo", value=urole, key=f"erole_{uid}")
                        with e_c3:
                            edit_pass = st.text_input("Nueva Contraseña (vacío = sin cambio)", type="password", key=f"epass_{uid}")
                        btn_c1, btn_c2, _ = st.columns([1, 1, 3])
                        with btn_c1:
                            save = st.form_submit_button("💾 Guardar", type="primary")
                        with btn_c2:
                            cancel = st.form_submit_button("Cancelar")
                        if save:
                            if not edit_name.strip() or not edit_role.strip():
                                st.error("El nombre y el cargo no pueden estar vacíos.")
                            else:
                                update_user(uid, name=edit_name.strip(), role=edit_role.strip(), password=edit_pass)
                                st.session_state.pop(f"editing_{uid}", None)
                                st.success(f"Usuario '{uid}' actualizado correctamente.")
                                st.rerun()
                        if cancel:
                            st.session_state.pop(f"editing_{uid}", None)
                            st.rerun()

            st.markdown("<hr style='margin:0.25rem 0; border-color:#f1f5f9;'>", unsafe_allow_html=True)
    else:
        st.info("No hay usuarios registrados.")

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Sección: Agregar Nuevo Usuario ──
    st.markdown('<div class="calc-card"><h3>Agregar Nuevo Usuario</h3>', unsafe_allow_html=True)
    with st.form("form_add_user", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            new_id = st.text_input("ID de Usuario *")
            new_name = st.text_input("Nombre Completo *")
        with c2:
            new_pass = st.text_input("Contraseña *", type="password")
            new_role = st.text_input("Cargo *")

        submitted = st.form_submit_button("Crear Usuario", type="primary")
        if submitted:
            if not new_id or not new_name or not new_pass or not new_role:
                st.error("Por favor completa todos los campos.")
            else:
                success = add_user(new_id, new_pass, new_name, new_role)
                if success:
                    st.success(f"Usuario '{new_id}' agregado exitosamente.")
                    st.rerun()
                else:
                    st.error("El ID de usuario ya existe. Elige uno diferente.")

    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Aplicación Principal
# ─────────────────────────────────────────────
def main():
    init_db()

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:
        login_screen()
        return  # ← Bloquea todo el contenido si no está autenticado

    # ─── Usuario autenticado ───
    show_sidebar()

    logo_svg_small = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 12px; margin-bottom: -4px;">
    <circle cx="12" cy="12" r="2.5" />
    <path d="M12 9.5V3" />
    <path d="M14.16 13.25l5.63 3.25" />
    <path d="M9.84 13.25L4.21 16.5" />
    <path d="M12 14.5v7.5" stroke="#94a3b8" />
</svg>
"""
    
    html_str = f"""
<div class="main-header">
<h1 style="display:flex; align-items:center;">{logo_svg_small.strip()} {PARQUE_NOMBRE}</h1>
<p>Sistema de Dimensionamiento Técnico y Análisis de Costos &nbsp;•&nbsp; Usuario: {st.session_state.user_name}</p>
</div>
"""
    st.markdown(html_str, unsafe_allow_html=True)

    is_admin = st.session_state.get("user_id") == "admin"
    
    tab_names = [
        "Datos Entorno",
        "Turbina",
        "Costos",
        "Gráfica",
        "Teoría y Fórmulas",
    ]
    if is_admin:
        tab_names.append("Panel Admin")

    tabs = st.tabs(tab_names)

    with tabs[0]:
        tab_entorno()
    with tabs[1]:
        tab_turbina()
    with tabs[2]:
        tab_costos()
    with tabs[3]:
        tab_grafica()
    with tabs[4]:
        tab_teoria()
    if is_admin:
        with tabs[5]:
            tab_admin()


if __name__ == "__main__":
    main()
