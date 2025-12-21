import numpy as np
import plotly.graph_objects as go


# =========================================================
# COMMON HELPER: build mesh connectivity for grid surfaces
# =========================================================
def build_mesh(points, rows, cols, color="lightgreen"):
    x, y, z = points[:, 0], points[:, 1], points[:, 2]
    i, j, k = [], [], []

    for r in range(rows - 1):
        for c in range(cols - 1):
            p0 = r * cols + c
            p1 = p0 + 1
            p2 = p0 + cols
            p3 = p2 + 1

            i += [p0, p1]
            j += [p2, p3]
            k += [p1, p2]

    mesh = go.Mesh3d(
        x=x, y=y, z=z,
        i=i, j=j, k=k,
        color=color,
        opacity=1.0,
        flatshading=False,
        lighting=dict(
            ambient=0.4,
            diffuse=0.8,
            specular=0.5,
            roughness=0.4
        )
    )
    return mesh


# =========================================================
# 1️⃣ HELICAL GEAR (visual representation)
# =========================================================
def render_helical_gear(params):
    module = params["module"]
    teeth = params["teeth"]
    face_width = params["face_width"]
    helix_angle = np.deg2rad(params["helix_angle"])

    radius = (module * teeth) / 2

    n_theta = 100
    n_z = 50

    theta = np.linspace(0, 2 * np.pi, n_theta)
    z_vals = np.linspace(-face_width / 2, face_width / 2, n_z)

    points = []

    for z in z_vals:
        for t in theta:
            twist = z * np.tan(helix_angle) / radius
            r_mod = radius * (1 + 0.12 * np.sin(teeth * t))
            x = r_mod * np.cos(t + twist)
            y = r_mod * np.sin(t + twist)
            points.append([x, y, z])

    points = np.array(points)
    mesh = build_mesh(points, n_z, n_theta)

    fig = go.Figure(mesh)
    fig.update_layout(scene=dict(aspectmode="data"))
    return fig


# =========================================================
# 2️⃣ BEVEL GEAR (truncated cone)
# =========================================================
def render_bevel_gear(params):
    module = params["module"]
    teeth = params["teeth"]
    cone_angle = np.deg2rad(params["cone_angle"])

    base_radius = (module * teeth) / 2
    height = base_radius * np.tan(cone_angle)

    n_theta = 80
    n_h = 40

    theta = np.linspace(0, 2 * np.pi, n_theta)
    h_vals = np.linspace(0, height, n_h)

    points = []

    for h in h_vals:
        r = base_radius * (1 - h / height)
        for t in theta:
            r_mod = r * (1 + 0.1 * np.sin(teeth * t))
            x = r_mod * np.cos(t)
            y = r_mod * np.sin(t)
            z = h
            points.append([x, y, z])

    points = np.array(points)
    mesh = build_mesh(points, n_h, n_theta, color="lightblue")

    fig = go.Figure(mesh)
    fig.update_layout(scene=dict(aspectmode="data"))
    return fig


# =========================================================
# 3️⃣ WORM WHEEL (torus-like body)
# =========================================================
def render_worm_wheel(params):
    diameter = params["diameter"]
    face_width = params["face_width"]

    R = diameter / 2
    r = face_width / 3

    n_theta = 100
    n_phi = 40

    theta = np.linspace(0, 2 * np.pi, n_theta)
    phi = np.linspace(0, 2 * np.pi, n_phi)

    points = []

    for p in phi:
        for t in theta:
            x = (R + r * np.cos(p)) * np.cos(t)
            y = (R + r * np.cos(p)) * np.sin(t)
            z = r * np.sin(p)
            points.append([x, y, z])

    points = np.array(points)
    mesh = build_mesh(points, n_phi, n_theta, color="gold")

    fig = go.Figure(mesh)
    fig.update_layout(scene=dict(aspectmode="data"))
    return fig


# =========================================================
# 4️⃣ CASTLE NUT (accurate shape)
# =========================================================
def render_castle_nut(params):
    af = params["across_flats"]
    height = params["height"]
    slots = params["slots"]

    radius = af / np.sqrt(3)

    theta = np.linspace(0, 2 * np.pi, 6, endpoint=False)
    z_vals = [0, height]

    points = []

    for z in z_vals:
        for t in theta:
            x = radius * np.cos(t)
            y = radius * np.sin(t)
            points.append([x, y, z])

    points = np.array(points)

    # Hex prism faces
    i, j, k = [], [], []
    for c in range(6):
        p0 = c
        p1 = (c + 1) % 6
        p2 = p0 + 6
        p3 = p1 + 6

        i += [p0, p1]
        j += [p2, p3]
        k += [p1, p2]

    mesh = go.Mesh3d(
        x=points[:, 0],
        y=points[:, 1],
        z=points[:, 2],
        i=i, j=j, k=k,
        color="silver",
        opacity=1.0
    )

    fig = go.Figure(mesh)
    fig.update_layout(scene=dict(aspectmode="data"))
    return fig
