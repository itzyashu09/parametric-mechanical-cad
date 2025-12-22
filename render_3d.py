import numpy as np
import plotly.graph_objects as go


# ================= BASIC GEOMETRY =================
def cylinder(radius, height, z0, res=80):
    t = np.linspace(0, 2 * np.pi, res)
    z = np.linspace(z0, z0 + height, res)
    t, z = np.meshgrid(t, z)
    x = radius * np.cos(t)
    y = radius * np.sin(t)
    return x, y, z


def disk(radius, z0, res=80):
    t = np.linspace(0, 2 * np.pi, res)
    r = np.linspace(0, radius, res)
    t, r = np.meshgrid(t, r)
    x = r * np.cos(t)
    y = r * np.sin(t)
    z = np.full_like(x, z0)
    return x, y, z


def annular(inner, outer, z0, res=80):
    t = np.linspace(0, 2 * np.pi, res)
    r = np.linspace(inner, outer, res)
    t, r = np.meshgrid(t, r)
    x = r * np.cos(t)
    y = r * np.sin(t)
    z = np.full_like(x, z0)
    return x, y, z


# ================= VISUAL HELPERS =================
def base_fig():
    fig = go.Figure()
    fig.update_layout(
        scene=dict(
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
            aspectmode="data"
        ),
        margin=dict(l=0, r=0, t=0, b=0)
    )
    return fig


def add_surface(fig, x, y, z, gray):
    fig.add_surface(
        x=x,
        y=y,
        z=z,
        surfacecolor=z,
        colorscale=[
            [0, f"rgb({gray},{gray},{gray})"],
            [1, "rgb(230,230,230)"]
        ],
        showscale=False,
        lighting=dict(
            ambient=0.3,
            diffuse=0.6,
            specular=1.0,
            roughness=0.15
        )
    )


def add_edge_circle(fig, radius, z0):
    t = np.linspace(0, 2 * np.pi, 300)
    fig.add_scatter3d(
        x=radius * np.cos(t),
        y=radius * np.sin(t),
        z=np.full_like(t, z0 + 0.02),
        mode="lines",
        line=dict(color="white", width=8),
        hoverinfo="skip",
        showlegend=False
    )


# ================= COMPONENTS =================
def stepped_shaft_3d(p):
    fig = base_fig()

    L1, L2, L3 = p["L1"], p["L2"], p["L3"]
    D1, D2, D3 = p["D1"], p["D2"], p["D3"]

    is_three_segment = L3 > 0 and D3 > 0

    # Segment 1
    add_surface(fig, *cylinder(D1 / 2, L1, 0), 90)
    add_surface(fig, *disk(D1 / 2, 0), 90)
    add_edge_circle(fig, D1 / 2, 0)

    # Segment 2
    add_surface(fig, *cylinder(D2 / 2, L2, L1), 120)
    add_surface(fig, *annular(D2 / 2, D1 / 2, L1), 110)
    add_edge_circle(fig, D2 / 2, L1)

    z_end = L1 + L2

    # Segment 3 (ONLY if selected)
    if is_three_segment:
        add_surface(fig, *cylinder(D3 / 2, L3, z_end), 150)
        add_surface(fig, *annular(D3 / 2, D2 / 2, z_end), 130)
        add_surface(fig, *disk(D3 / 2, z_end + L3), 150)
        add_edge_circle(fig, D3 / 2, z_end)
    else:
        add_surface(fig, *disk(D2 / 2, z_end), 120)

    return fig


def hollow_shaft_3d(p):
    fig = base_fig()

    L1, L2, L3 = p["L1"], p["L2"], p["L3"]
    D1, D2, D3 = p["D1"], p["D2"], p["D3"]
    inner = p["inner_d"]

    is_three_segment = L3 > 0 and D3 > 0

    total_L = L1 + L2 + (L3 if is_three_segment else 0)

    # Outer shaft
    add_surface(fig, *cylinder(D1 / 2, L1, 0), 90)
    add_surface(fig, *cylinder(D2 / 2, L2, L1), 120)

    if is_three_segment:
        add_surface(fig, *cylinder(D3 / 2, L3, L1 + L2), 150)

    # Inner hollow bore
    add_surface(fig, *cylinder(inner / 2, total_L, 0), 60)

    # Annular faces
    add_surface(fig, *annular(inner / 2, D1 / 2, 0), 100)
    add_surface(fig, *annular(inner / 2, D1 / 2, L1), 110)
    add_surface(fig, *annular(inner / 2, D2 / 2, L1 + L2), 130)

    if is_three_segment:
        add_surface(fig, *annular(inner / 2, D3 / 2, total_L), 150)

    # Edge highlights
    add_edge_circle(fig, D1 / 2, 0)
    add_edge_circle(fig, D2 / 2, L1)

    if is_three_segment:
        add_edge_circle(fig, D3 / 2, L1 + L2)

    add_edge_circle(fig, inner / 2, 0)
    add_edge_circle(fig, inner / 2, total_L)

    return fig


def pulley_3d(p):
    fig = base_fig()

    OD = p["pulley_od"]
    W = p["pulley_width"]
    bore = p["bore_d"]
    shaft_len = p["shaft_len"]

    groove_depth = 6
    groove_width = 12

    r_outer = OD / 2
    r_groove = r_outer - groove_depth

    z1 = (W - groove_width) / 2
    z2 = z1 + groove_width

    add_surface(fig, *cylinder(r_outer, z1, 0), 140)
    add_surface(fig, *cylinder(r_groove, groove_width, z1), 110)
    add_surface(fig, *cylinder(r_outer, W - z2, z2), 140)

    add_surface(fig, *disk(r_outer, 0), 150)
    add_surface(fig, *disk(r_outer, W), 150)

    add_surface(fig, *cylinder(bore / 2, W, 0), 60)
    add_surface(fig, *cylinder(bore / 2, shaft_len, -shaft_len / 2), 90)

    add_edge_circle(fig, r_outer, 0)
    add_edge_circle(fig, r_outer, W)
    add_edge_circle(fig, r_groove, z1)
    add_edge_circle(fig, r_groove, z2)

    return fig
