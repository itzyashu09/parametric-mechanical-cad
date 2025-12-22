import matplotlib.pyplot as plt


def render_3_views_2d(p, component):

    # ==================================================
    # 🔵 PULLEY (UNCHANGED – ALREADY FIXED)
    # ==================================================
    if component == "Pulley":
        OD = p["pulley_od"]
        bore_d = p["bore_d"]
        W = p["pulley_width"]
        shaft_len = p["shaft_len"]

        r = OD / 2
        dim_color = "#cfcfcf"

        fig, axs = plt.subplots(1, 3, figsize=(16, 5))
        fig.patch.set_facecolor("#0e1117")

        for ax in axs:
            ax.set_facecolor("#0e1117")

        profile_x = [
            -shaft_len / 2, -W / 2, -W / 2,
            W / 2,  W / 2,  shaft_len / 2,
            shaft_len / 2,  W / 2,  W / 2,
            -W / 2, -W / 2, -shaft_len / 2,
            -shaft_len / 2
        ]
        profile_y = [
            r / 3,  r / 3,  r,
            r,  r / 3,  r / 3,
            -r / 3, -r / 3, -r,
            -r, -r / 3, -r / 3,
            r / 3
        ]

        # Front
        axs[0].plot(profile_x, profile_y, color="white", linewidth=2)
        axs[0].set_aspect("equal")
        axs[0].set_title("Front View", color="white")
        axs[0].axis("off")
        axs[0].text(0, r * 1.15, f"⌀{OD}", color=dim_color, ha="center")
        axs[0].text(0, -r * 1.25, f"Width = {W}", color=dim_color, ha="center")

        # Top
        ax = axs[1]
        ax.add_patch(plt.Circle((0, 0), r, fill=False,
                     linewidth=2.5, color="#7ec8ff"))
        ax.add_patch(plt.Circle((0, 0), bore_d / 2, fill=False,
                                linestyle=(0, (6, 4)), linewidth=2, color="#00d1b2"))
        ax.plot([-r * 1.3, r * 1.3], [0, 0],
                linestyle=(0, (3, 5)), color="#ff4b4b")
        ax.plot([0, 0], [-r * 1.3, r * 1.3],
                linestyle=(0, (3, 5)), color="#ff4b4b")
        ax.text(r * 1.05, 0, f"⌀{OD}", color=dim_color, va="center")
        ax.text(bore_d / 2 + r * 0.1, -r * 0.35, f"⌀{bore_d}", color=dim_color)
        ax.set_aspect("equal")
        ax.set_title("Top View", color="white")
        ax.axis("off")

        # Side
        axs[2].plot(profile_x, profile_y, color="orange", linewidth=2)
        axs[2].set_aspect("equal")
        axs[2].set_title("Side View", color="white")
        axs[2].axis("off")
        axs[2].text(0, -r * 1.35, f"Shaft Length = {shaft_len}",
                    color=dim_color, ha="center")

        return fig

    # ==================================================
    # 🔧 STEPPED + HOLLOW SHAFT (WITH DIMENSIONS)
    # ==================================================
    dim_color = "#cfcfcf"

    # Backward-safe parameter extraction
    if "lengths" in p and "diameters" in p:
        lengths = p["lengths"]
        diameters = p["diameters"]
    else:
        lengths, diameters = [], []
        for i in range(1, 7):
            Li = p.get(f"L{i}", 0)
            Di = p.get(f"D{i}", 0)
            if Li > 0 and Di > 0:
                lengths.append(Li)
                diameters.append(Di)

    n = len(lengths)
    total_L = sum(lengths)
    max_r = max(diameters) / 2

    fig, axs = plt.subplots(1, 3, figsize=(16, 5))
    fig.patch.set_facecolor("#0e1117")

    for ax in axs:
        ax.set_facecolor("#0e1117")

    # ---------------- FRONT VIEW ----------------
    ax = axs[0]
    x, y, z = [], [], 0
    centers = []

    for i in range(n):
        x.extend([z, z + lengths[i]])
        y.extend([diameters[i] / 2, diameters[i] / 2])
        centers.append(z + lengths[i] / 2)
        z += lengths[i]

    ax.plot(x, y, color="white", linewidth=2)
    ax.plot(x, [-v for v in y], color="white", linewidth=2)

    # Length dimensions
    y_dim = max_r * 1.15
    for i, c in enumerate(centers):
        ax.text(c, y_dim, f"L{i+1} = {lengths[i]}",
                color=dim_color, ha="center")

    ax.set_aspect("equal")
    ax.set_title("Front View", color="white")
    ax.axis("off")

    # ---------------- TOP VIEW ----------------
    ax = axs[1]

    for i, d in enumerate(diameters):
        ax.add_patch(
            plt.Circle((0, 0), d / 2, fill=False,
                       linewidth=2.5, color="#7ec8ff")
        )
        ax.text(d / 2 + max_r * 0.08,
                max_r * (0.15 - 0.15 * i),
                f"⌀D{i+1} = {d}",
                color=dim_color,
                va="center")

    if component == "Hollow Shaft":
        inner_d = p["inner_d"]
        ax.add_patch(
            plt.Circle((0, 0), inner_d / 2, fill=False,
                       linestyle=(0, (6, 4)),
                       linewidth=2, color="#00d1b2")
        )
        ax.text(inner_d / 2 + max_r * 0.08,
                -max_r * 0.35,
                f"⌀inner = {inner_d}",
                color=dim_color,
                va="center")

    ax.plot([-max_r * 1.3, max_r * 1.3], [0, 0],
            linestyle=(0, (3, 5)), color="#ff4b4b", linewidth=1.5)
    ax.plot([0, 0], [-max_r * 1.3, max_r * 1.3],
            linestyle=(0, (3, 5)), color="#ff4b4b", linewidth=1.5)

    ax.set_aspect("equal")
    ax.set_title("Top View", color="white")
    ax.axis("off")

    # ---------------- SIDE VIEW ----------------
    ax = axs[2]
    ax.plot(x, y, color="orange", linewidth=2)
    ax.plot(x, [-v for v in y], color="orange", linewidth=2)
    ax.set_aspect("equal")
    ax.set_title("Side View", color="white")
    ax.axis("off")

    return fig
