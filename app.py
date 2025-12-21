import streamlit as st

from render_3d import (
    render_helical_gear,
    render_bevel_gear,
    render_worm_wheel,
    render_castle_nut
)

from render_2d import render_2d_projections
import dxf_exporter


# ================= PAGE CONFIG =================
st.set_page_config(layout="wide")
st.title("Parametric Mechanical CAD Visualizer")

# ================= SIDEBAR =================
with st.sidebar:
    st.header("Component Selection")

    component = st.selectbox(
        "Select Mechanical Component",
        [
            "Helical Gear",
            "Bevel Gear",
            "Worm Wheel",
            "Castle Nut"
        ]
    )

    st.divider()
    st.subheader("View Options")

    view_mode = st.radio(
        "View Mode",
        ["3D View", "2D Projections"]
    )

    st.divider()
    st.subheader("Parameters")

# ================= PARAMETERS =================
params = {}

if component == "Helical Gear":
    params["teeth"] = st.sidebar.slider("Teeth", 10, 50, 20)
    params["module"] = st.sidebar.slider("Module (mm)", 1.0, 5.0, 2.0)
    params["helix_angle"] = st.sidebar.slider("Helix Angle (°)", 10, 45, 25)
    params["face_width"] = st.sidebar.slider("Face Width (mm)", 10, 50, 30)

elif component == "Bevel Gear":
    params["teeth"] = st.sidebar.slider("Teeth", 10, 40, 20)
    params["module"] = st.sidebar.slider("Module (mm)", 1.0, 5.0, 2.5)
    params["cone_angle"] = st.sidebar.slider("Cone Angle (°)", 20, 60, 45)

elif component == "Worm Wheel":
    params["diameter"] = st.sidebar.slider("Wheel Diameter (mm)", 30, 100, 60)
    params["face_width"] = st.sidebar.slider("Face Width (mm)", 20, 60, 30)

elif component == "Castle Nut":
    params["across_flats"] = st.sidebar.slider("Across Flats (mm)", 10, 40, 20)
    params["height"] = st.sidebar.slider("Height (mm)", 10, 40, 20)
    params["slots"] = st.sidebar.slider("Slots", 4, 8, 6)

# ================= MAIN VIEW =================
if view_mode == "3D View":

    if component == "Helical Gear":
        fig = render_helical_gear(params)
    elif component == "Bevel Gear":
        fig = render_bevel_gear(params)
    elif component == "Worm Wheel":
        fig = render_worm_wheel(params)
    elif component == "Castle Nut":
        fig = render_castle_nut(params)

    st.plotly_chart(fig, use_container_width=True)

else:
    st.subheader("2D Orthographic Projections")

    fig_2d = render_2d_projections(component, params)
    st.plotly_chart(fig_2d, use_container_width=True)

    st.divider()

    if st.button("Export DXF"):
        dxf_bytes = dxf_exporter.export_to_dxf(
            component=component,
            params=params,
            part_name=component
        )

        st.download_button(
            "Download DXF",
            dxf_bytes,
            file_name=f"{component}.dxf",
            mime="application/dxf"
        )
