import streamlit as st

from render_3d import (
    stepped_shaft_3d,
    hollow_shaft_3d,
    pulley_3d
)

from render_2d import render_3_views_2d
from dxf_exporter import export_2d_to_dxf


# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Parametric Mechanical CAD Visualizer",
    layout="wide"
)

st.title("⚙️ Parametric Mechanical CAD Visualizer")


# ================= SIDEBAR =================
with st.sidebar:
    st.header("View Options")

    view_mode = st.radio(
        "View Mode",
        ["3D View", "2D Projections"]
    )

    component = st.selectbox(
        "Component",
        [
            "Stepped Shaft",
            "Hollow Shaft",
            "Pulley"
        ]
    )

    st.divider()
    st.header("Parameters")

    # -------- DEFAULT VALUES --------
    L1 = L2 = L3 = 0
    D1 = D2 = D3 = 0
    inner_d = 0

    pulley_od = pulley_width = bore_d = shaft_len = 0

    # ==================================================
    # STEPPED SHAFT
    # ==================================================
    if component == "Stepped Shaft":

        num_segments = st.slider(
            "Number of Segments",
            min_value=2,
            max_value=3,
            value=3
        )

        L1 = st.slider("Segment 1 Length (L1)", 20, 150, 50)
        D1 = st.slider("Segment 1 Diameter (D1)", 40, 140, 120)

        L2 = st.slider("Segment 2 Length (L2)", 20, 150, 40)
        D2 = st.slider("Segment 2 Diameter (D2)", 30, 120, 90)

        if num_segments == 3:
            L3 = st.slider("Segment 3 Length (L3)", 20, 150, 30)
            D3 = st.slider("Segment 3 Diameter (D3)", 20, 100, 60)
        else:
            L3 = 0
            D3 = 0

    # ==================================================
    # HOLLOW SHAFT
    # ==================================================
    elif component == "Hollow Shaft":

        num_segments = st.slider(
            "Number of Segments",
            min_value=2,
            max_value=3,
            value=3
        )

        L1 = st.slider("Segment 1 Length (L1)", 20, 150, 50)
        D1 = st.slider("Segment 1 Diameter (D1)", 40, 140, 120)

        L2 = st.slider("Segment 2 Length (L2)", 20, 150, 40)
        D2 = st.slider("Segment 2 Diameter (D2)", 30, 120, 90)

        if num_segments == 3:
            L3 = st.slider("Segment 3 Length (L3)", 20, 150, 30)
            D3 = st.slider("Segment 3 Diameter (D3)", 20, 100, 60)
        else:
            L3 = 0
            D3 = 0

        inner_d = st.slider("Inner Diameter (Hollow)", 10, 60, 30)

    # ==================================================
    # PULLEY
    # ==================================================
    elif component == "Pulley":
        pulley_od = st.slider("Pulley Outer Diameter", 60, 200, 120)
        pulley_width = st.slider("Pulley Width", 10, 60, 25)
        bore_d = st.slider("Pulley Bore Diameter", 10, 60, 30)
        shaft_len = st.slider("Pulley Shaft Length", 40, 200, 120)


# ================= PARAMETER DICTIONARY =================
params = {
    "L1": L1, "L2": L2, "L3": L3,
    "D1": D1, "D2": D2, "D3": D3,
    "inner_d": inner_d,

    "pulley_od": pulley_od,
    "pulley_width": pulley_width,
    "bore_d": bore_d,
    "shaft_len": shaft_len
}


# ================= DISPLAY =================
if view_mode == "3D View":

    if component == "Stepped Shaft":
        fig = stepped_shaft_3d(params)

    elif component == "Hollow Shaft":
        fig = hollow_shaft_3d(params)

    elif component == "Pulley":
        fig = pulley_3d(params)

    st.plotly_chart(fig, use_container_width=True)

else:
    st.subheader("2D Orthographic Projections")

    fig2d = render_3_views_2d(params, component)
    st.pyplot(fig2d)

    st.divider()
    if st.button("📄 Export 2D DXF"):
        path = export_2d_to_dxf(params, component)
        with open(path, "rb") as f:
            st.download_button(
                "⬇️ Download DXF",
                f,
                file_name="cad_projection.dxf",
                mime="application/dxf"
            )
