import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np


def render_2d_projections(component, params):

    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=("Top View", "Front View", "Side View")
    )

    # =====================================================
    # HELICAL GEAR
    # =====================================================
    if component == "Helical Gear":
        module = params["module"]
        teeth = params["teeth"]
        face_width = params["face_width"]
        beta = params["helix_angle"]

        r = (module * teeth) / 2
        bore = r * 0.4
        t = np.linspace(0, 2*np.pi, 200)

        # Top view
        fig.add_trace(go.Scatter(x=r*np.cos(t), y=r *
                      np.sin(t), mode="lines"), 1, 1)
        fig.add_trace(go.Scatter(x=bore*np.cos(t), y=bore*np.sin(t),
                                 mode="lines", line=dict(dash="dash")), 1, 1)
        fig.add_trace(go.Scatter(x=[-r, r], y=[0, 0],
                                 mode="lines", line=dict(dash="dot")), 1, 1)
        fig.add_trace(go.Scatter(x=[0, 0], y=[-r, r],
                                 mode="lines", line=dict(dash="dot")), 1, 1)

        fig.add_annotation(text=f"β = {beta}°", x=r*0.7, y=-r*0.7,
                           showarrow=False, row=1, col=1)

        # Front view
        fig.add_trace(go.Scatter(
            x=[-r, r, r, -r, -r],
            y=[0, 0, face_width, face_width, 0],
            mode="lines"), 1, 2)

        fig.add_trace(go.Scatter(
            x=[-bore, bore, bore, -bore, -bore],
            y=[0, 0, face_width, face_width, 0],
            mode="lines", line=dict(dash="dash")), 1, 2)

        fig.add_trace(go.Scatter(x=[0, 0], y=[0, face_width],
                                 mode="lines", line=dict(dash="dot")), 1, 2)

        # Side view
        fig.add_trace(go.Scatter(
            x=[0, face_width, face_width, 0, 0],
            y=[-r, -r, r, r, -r],
            mode="lines"), 1, 3)

    # =====================================================
    # BEVEL GEAR
    # =====================================================
    elif component == "Bevel Gear":
        module = params["module"]
        teeth = params["teeth"]
        delta = params["cone_angle"]

        r = (module * teeth) / 2
        h = r * np.tan(np.deg2rad(delta))

        # Top view
        t = np.linspace(0, 2*np.pi, 200)
        fig.add_trace(go.Scatter(x=r*np.cos(t), y=r *
                      np.sin(t), mode="lines"), 1, 1)
        fig.add_trace(go.Scatter(x=[-r, r], y=[0, 0],
                                 mode="lines", line=dict(dash="dot")), 1, 1)
        fig.add_trace(go.Scatter(x=[0, 0], y=[-r, r],
                                 mode="lines", line=dict(dash="dot")), 1, 1)

        # Front view (cone)
        fig.add_trace(go.Scatter(
            x=[-r, 0, r, -r],
            y=[0, h, 0, 0],
            mode="lines"), 1, 2)

        fig.add_annotation(text=f"δ = {delta}°",
                           x=0, y=h*0.6,
                           showarrow=False, row=1, col=2)

        # Side view
        fig.add_trace(go.Scatter(
            x=[0, h, 0, 0],
            y=[-r, 0, r, -r],
            mode="lines"), 1, 3)

    # =====================================================
    # WORM WHEEL
    # =====================================================
    elif component == "Worm Wheel":
        d = params["diameter"]
        face_width = params["face_width"]

        r = d / 2
        bore = r * 0.4
        t = np.linspace(0, 2*np.pi, 200)

        # Top view
        fig.add_trace(go.Scatter(x=r*np.cos(t), y=r *
                      np.sin(t), mode="lines"), 1, 1)
        fig.add_trace(go.Scatter(x=bore*np.cos(t), y=bore*np.sin(t),
                                 mode="lines", line=dict(dash="dash")), 1, 1)
        fig.add_trace(go.Scatter(x=[-r, r], y=[0, 0],
                                 mode="lines", line=dict(dash="dot")), 1, 1)
        fig.add_trace(go.Scatter(x=[0, 0], y=[-r, r],
                                 mode="lines", line=dict(dash="dot")), 1, 1)

        # Front view
        fig.add_trace(go.Scatter(
            x=[-r, r, r, -r, -r],
            y=[0, 0, face_width, face_width, 0],
            mode="lines"), 1, 2)

        fig.add_trace(go.Scatter(
            x=[-bore, bore, bore, -bore, -bore],
            y=[0, 0, face_width, face_width, 0],
            mode="lines", line=dict(dash="dash")), 1, 2)

        # Side view
        fig.add_trace(go.Scatter(
            x=[0, face_width, face_width, 0, 0],
            y=[-r, -r, r, r, -r],
            mode="lines"), 1, 3)

    # =====================================================
    # CASTLE NUT
    # =====================================================
    elif component == "Castle Nut":
        af = params["across_flats"]
        height = params["height"]

        r = af / np.sqrt(3)
        t = np.linspace(0, 2*np.pi, 7)

        # Top view
        fig.add_trace(go.Scatter(x=r*np.cos(t), y=r *
                      np.sin(t), mode="lines"), 1, 1)
        fig.add_trace(go.Scatter(x=[-r, r], y=[0, 0],
                                 mode="lines", line=dict(dash="dot")), 1, 1)
        fig.add_trace(go.Scatter(x=[0, 0], y=[-r, r],
                                 mode="lines", line=dict(dash="dot")), 1, 1)

        # Front view
        fig.add_trace(go.Scatter(
            x=[-r, r, r, -r, -r],
            y=[0, 0, height, height, 0],
            mode="lines"), 1, 2)

        # Side view
        fig.add_trace(go.Scatter(
            x=[0, height, height, 0, 0],
            y=[-r, -r, r, r, -r],
            mode="lines"), 1, 3)

    # =====================================================
    # COMMON STYLING
    # =====================================================
    fig.update_layout(height=450, showlegend=False)
    fig.update_xaxes(scaleanchor="y", showgrid=True)
    fig.update_yaxes(showgrid=True)

    return fig
