"""Página 6b: diversificación de clientes, ¿en qué países se vería la meta? (Anexo I del documento).

Surge de la corrección de rumbo (sección 7.4 del documento, decisiones A-11 y A-12 de la bitácora): la regla para
el inversionista se descartó y la decisión del proyecto pasó a ser dónde debe buscar clientes Nvidia fuera de
EE.UU. y China. La meta original (más de 30% de las ventas fuera de EE.UU. y China) se corrigió porque casi todo
ese porcentaje es Taiwán.
"""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import estilos as E
import textos as T

REGIONES = [("pct_otros", "Resto del mundo (Europa, Medio Oriente, Asia sin China ni Taiwán…)", E.VERDE),
            ("pct_taiwan", "Taiwán (sobre todo ensambladores de servidores)", E.AZUL),
            ("pct_china", "China (incluye Hong Kong)", E.NARANJA),
            ("pct_eeuu", "EE.UU.", "#d9d8d3")]


def render(D):
    q = D["q"][D["q"].base == "sede_cliente"].copy()
    for c in ["eeuu", "china", "taiwan", "otros"]:
        q["pct_" + c] = q[c] / q.total * 100
    q["pct_fuera"] = q.pct_taiwan + q.pct_otros
    ult = q.iloc[-1]

    E.titulo("6b · Diversificación: ¿en qué países crecer?",
             "Corrección de rumbo: la dependencia de Nvidia se mudó de China a EE.UU., así que la pregunta útil es dónde "
             "puede buscar clientes fuera de ambos países. Aquí vemos dónde está hoy ese porcentaje y qué países podrían hacerlo crecer.")
    st.info("**Por qué existe esta página:** después de la presentación, la regla para el inversionista de la página 4b se "
            "descartó (la prueba a 20 días no la sostuvo) y la meta de diversificación se corrigió. Ver la sección 7.4 y el "
            "Anexo I del documento, y las decisiones A-11 y A-12 de la bitácora.")
    st.warning("**Antes de leer:** Nvidia no reporta ventas país por país. Sólo separa EE.UU., Taiwán, China (con Hong Kong) y "
               "\"otros\", y desde octubre de 2025 clasifica por la **sede de quien compra**, no por dónde se usan los chips "
               "(NVIDIA, 2025c, 2026a). Por eso Singapur llegó a pesar 18% de la facturación del año fiscal 2025 aunque menos "
               "de 2% de los envíos fue a Singapur (NVIDIA, 2025b). Todo lo de esta página es asociación y escenario, no causalidad.")

    E.tarjetas([(f"Fuera de EE.UU. y China ({ult.periodo})", f"{ult.pct_fuera:.1f}%", "casi en la meta original de 30%", "azul", "🌍"),
                ("…de eso, Taiwán", f"{ult.pct_taiwan:.1f}%", "ensambladores que venden a nubes de EE.UU.", "azul", "🏭"),
                ("…y el resto del mundo", f"{ult.pct_otros:.1f}%", "lo que de verdad es diversificar", "rosa", "🔎"),
                ("IA soberana que Nvidia esperaba (año fiscal 2026)", "> 20 mil MUSD", "≈ 9% de las ventas, pero no se ve como \"otros\"", "gris", "🏛️")])

    # ---------------- gráfica 1: peso por región (Figura 7 del documento)
    E.seccion("Dónde está hoy ese porcentaje", "Peso de cada región en las ventas de cada trimestre (base sede del cliente).")
    f = go.Figure()
    for col, nombre, color in REGIONES:
        f.add_trace(go.Bar(x=q.periodo, y=q[col], name=nombre, marker_color=color,
                           hovertemplate="%{y:.1f}%"))
    for x, v in zip(q.periodo, q.pct_fuera):
        f.add_annotation(x=x, y=v - 1.5, text=f"<b>{v:.0f}%</b>", showarrow=False, yanchor="top",
                         font=dict(color="white", size=13))
    f.add_trace(go.Scatter(x=q.periodo, y=[30] * len(q), mode="lines", name="Meta original: 30% fuera de EE.UU. y China",
                           line=dict(color="#111827", dash="dash", width=2), hoverinfo="skip"))
    f.update_layout(barmode="stack", yaxis=dict(title="% de las ventas del trimestre", range=[0, 100]))
    E.mostrar(E.fig(f, "Lo que está fuera de EE.UU. y China es casi todo Taiwán", alto=480, leyenda="Región"))
    E.explicacion(
        "Cada barra es un trimestre y suma 100% de las ventas. Abajo, en verde, el resto del mundo; encima, en azul, Taiwán; "
        "luego China (naranja) y EE.UU. (gris). El número blanco dentro del azul es lo que está fuera de EE.UU. y China (verde + azul). "
        "La línea punteada es la meta original de 30%.",
        f"Ese porcentaje rondó 20% y en {ult.periodo} llegó a {ult.pct_fuera:.1f}%, casi en la meta. Pero el salto vino de "
        f"Taiwán, no del resto del mundo, que bajó de {q.pct_otros.max():.1f}% a {ult.pct_otros:.1f}%. La meta casi se "
        "cumplía \"en papel\" sin que Nvidia vendiera más a clientes de otros países.")

    an = pd.DataFrame({"FY2026": q[q.anio_fiscal == 2026][["total", "eeuu", "china", "taiwan", "otros"]].sum(),
                       "FY2027 (1er semestre)": q[q.anio_fiscal == 2027][["total", "eeuu", "china", "taiwan", "otros"]].sum()}).T
    filas = []
    for nombre, col in [("EE.UU.", "eeuu"), ("China (con Hong Kong)", "china"), ("Taiwán", "taiwan"), ("Resto del mundo", "otros")]:
        filas.append([nombre] + sum([[f"{an.loc[p, col]/1000:,.1f}", f"{an.loc[p, col]/an.loc[p, 'total']*100:.1f}%"] for p in an.index], []))
    fu = an.taiwan + an.otros
    filas.append(["Fuera de EE.UU. y China (Taiwán + resto)"] + sum([[f"{fu[p]/1000:,.1f}", f"{fu[p]/an.loc[p, 'total']*100:.1f}%"] for p in an.index], []))
    with st.expander("Ver la tabla por año (miles de millones de USD)"):
        E.tabla(pd.DataFrame(filas, columns=["Región", "FY2026", "% FY2026", "FY2027 1er sem.", "% 1er sem."]),
                derecha=("FY2026", "% FY2026", "FY2027 1er sem.", "% 1er sem."))
        st.caption("Fuente: elaboración propia con datos de NVIDIA (2026a, 2026b). \"Resto del mundo\" = total menos EE.UU., China y Taiwán.")

    # ---------------- gráfica 2: países candidatos
    E.seccion("Qué países podrían hacerlo crecer",
              "Proyectos de IA soberana anunciados públicamente. Tamaño en GPU anunciadas (no son ventas confirmadas).")
    pc = pd.DataFrame(T.PAISES_CANDIDATOS, columns=["País", "Proyecto", "Tamaño anunciado", "gpu", "Dónde se vería", "Fuente"])
    g = pc.dropna(subset=["gpu"]).sort_values("gpu")
    g["musd"] = g.gpu * T.PRECIO_GPU_SUPUESTO / 1e6
    f2 = go.Figure(go.Bar(x=g.gpu, y=g["País"], orientation="h", marker_color=E.NARANJA, name="GPU anunciadas",
                          text=[f"{v:,.0f} GPU · ~{m/1000:,.2f} mil MUSD" for v, m in zip(g.gpu, g.musd)],
                          textposition="outside", hovertemplate="%{x:,.0f} GPU"))
    f2.update_layout(xaxis=dict(title="GPU anunciadas", range=[0, g.gpu.max() * 1.45]), showlegend=True)
    E.mostrar(E.fig(f2, "Corea del Sur y Reino Unido son los proyectos más grandes anunciados", alto=400,
                    leyenda="Tamaño", unificado=False))
    E.explicacion(
        f"Cada barra es un país y su largo es el número de GPU que se anunció. El texto agrega un orden de magnitud en dinero "
        f"usando {T.PRECIO_GPU_SUPUESTO:,} USD por GPU, un supuesto del equipo sólo para comparar tamaños (no es un precio publicado). "
        "Arabia Saudita y EAU suman las dos licencias (hasta 35,000 GB300 por empresa). Australia no aparece porque su anuncio "
        "es en gigawatts, no en GPU.",
        "Corea del Sur, Reino Unido y el Golfo (Arabia Saudita y EAU) son los candidatos más claros. Pero si el que compra es "
        "una nube de EE.UU. (Microsoft, CoreWeave) o un ensamblador de Taiwán, la venta se reporta en EE.UU. o en Taiwán, no en \"otros\".")
    E.tabla(pc.drop(columns="gpu"), alto=380)

    # ---------------- escenario
    E.seccion("Escenario: ¿alcanza para llegar a la meta?",
              "Mueve los supuestos y mira cuánto subiría el \"resto del mundo\". Es un escenario, no un pronóstico.")
    c1, c2 = st.columns(2)
    anios = c1.slider("¿En cuántos años se entregan los proyectos?", 1, 4, 2)
    cumple = c2.slider("¿Qué parte se materializa y se reporta como \"otros\"?", 0, 100, 100, step=10, format="%d%%")
    proyectos = g.musd.sum()
    resto_base = an.loc["FY2027 (1er semestre)", "otros"] * 2
    extra = proyectos / anios * cumple / 100
    resto_pct = (resto_base + extra) / T.VENTAS_FY2027_ESTIMADAS * 100
    E.tarjetas([("Proyectos de la tabla (suma)", f"~{proyectos/1000:,.0f} mil MUSD", "en varios años", "gris", "🧮"),
                ("Resto del mundo hoy (al año)", f"{resto_base/T.VENTAS_FY2027_ESTIMADAS*100:.1f}%", f"~{resto_base/1000:,.1f} mil MUSD", "rosa", "📍"),
                ("Resto del mundo con el escenario", f"{resto_pct:.1f}%", f"+{extra/1000:,.1f} mil MUSD al año", "azul", "📈"),
                ("Meta corregida", "4% a 6%", "en 24 meses (sin Taiwán)", "verde" if resto_pct >= 4 else "gris", "🎯")])
    E.explicacion(
        f"Se toma el resto del mundo de hoy (primer semestre del año fiscal 2027 por dos) y se le suman los proyectos de la tabla "
        f"repartidos en los años que elijas, por la parte que se materializa. Se divide entre unas ventas del año fiscal 2027 de "
        f"~{T.VENTAS_FY2027_ESTIMADAS/1000:,.0f} mil MUSD (semestre real + tercer trimestre real + guía del cuarto; NVIDIA, 2026e).",
        "Aun con todos los proyectos entregados en dos o tres años, el resto del mundo queda entre 2.6% y 3.3%: la meta corregida "
        "de 4% a 6% exige cerrar acuerdos nuevos, no sólo entregar los anunciados. La meta original de 30% se podía cumplir en "
        "papel gracias a Taiwán, pero eso no baja la dependencia de los grandes clientes de EE.UU.")

    st.markdown('<div class="nv-pregunta"><div class="nv-pq">La meta corregida (sección 7.2 del documento)</div>'
                "Medir dos cosas por separado: (1) <b>resto del mundo sin Taiwán</b>, con meta de 4% a 6% en 24 meses, "
                "y (2) los <b>ingresos de IA soberana</b> que Nvidia menciona en sus llamadas con inversionistas. Países a priorizar: "
                "Corea del Sur, Reino Unido, Arabia Saudita y EAU; después Francia, Alemania, India y Australia. "
                "<small>Propuesta del equipo; su efecto es esperado, no comprobado.</small></div>", unsafe_allow_html=True)
    with st.expander("Fuentes de esta página (APA 7)"):
        for r in T.REFERENCIAS_PAISES:
            st.markdown(f"- {r}")
        st.markdown("- Datos de ventas por región: NVIDIA (2026a, 2026b), ver referencias del documento.")
