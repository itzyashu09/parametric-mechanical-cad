import ezdxf


def export_2d_to_dxf(p, component):
    doc = ezdxf.new()
    msp = doc.modelspace()

    # ================= OFFSETS =================
    VIEW_GAP = 50     # spacing between views
    X_OFF = 0
    Y_OFF = 0
    TOP_Y_OFF = 200
    SIDE_X_OFF = 300

    # =========================
    # 🔵 PULLEY DXF
    # =========================

    if component == "Pulley":
        OD = p["pulley_od"]
    bore = p["bore_d"]
    W = p["pulley_width"]

    r = OD / 2
    SIDE_X_OFF = 250
    TOP_Y_OFF = 200

    # ---- FRONT VIEW ----
    x = [0, W, W, 0, 0]
    y = [r, r, -r, -r, r]

    for i in range(len(x) - 1):
        msp.add_line((x[i], y[i]), (x[i + 1], y[i + 1]))

    # ---- SIDE VIEW (SAME AS FRONT) ----
    for i in range(len(x) - 1):
        msp.add_line(
            (x[i] + SIDE_X_OFF, y[i]),
            (x[i + 1] + SIDE_X_OFF, y[i + 1])
        )

    # ---- TOP VIEW ----
    msp.add_circle((0, TOP_Y_OFF), r)
    msp.add_circle((0, TOP_Y_OFF), bore / 2)

    path = "cad_projection.dxf"
    doc.saveas(path)
    return path

    # =========================
    # 🔧 SHAFTS (STEPPED + HOLLOW)
    # =========================
    lengths = p["lengths"]
    diameters = p["diameters"]

    n = len(lengths)

    # ---------- FRONT VIEW ----------
    x = [0]
    y = []
    cx = 0

    for i in range(n):
        x.append(cx)
        y.append(diameters[i] / 2)
        cx += lengths[i]
        x.append(cx)
        y.append(diameters[i] / 2)

    for i in range(len(x) - 1):
        msp.add_line((x[i], y[i]), (x[i + 1], y[i + 1]))
        msp.add_line((x[i], -y[i]), (x[i + 1], -y[i + 1]))

    # ---------- TOP VIEW ----------
    for d in diameters:
        msp.add_circle((0, TOP_Y_OFF), d / 2)

    if component == "Hollow Shaft":
        msp.add_circle((0, TOP_Y_OFF), p["inner_d"] / 2)

    # ---------- SIDE VIEW ----------
    side_x = SIDE_X_OFF
    cx = 0
    x_side = [side_x]
    y_side = []

    for i in range(n):
        x_side.append(side_x + cx)
        y_side.append(diameters[i] / 2)
        cx += lengths[i]
        x_side.append(side_x + cx)
        y_side.append(diameters[i] / 2)

    for i in range(len(x_side) - 1):
        msp.add_line((x_side[i], y_side[i]), (x_side[i + 1], y_side[i + 1]))
        msp.add_line((x_side[i], -y_side[i]), (x_side[i + 1], -y_side[i + 1]))

    path = "cad_projection.dxf"
    doc.saveas(path)
    return path
