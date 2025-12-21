# ⚙️ Parametric Mechanical CAD Designer

A **web-based parametric CAD application** developed using **Python and Streamlit** that allows users to design and visualize common **mechanical components** in **interactive 3D** and export their drawings for CAD use.

This project is intended for **educational purposes**, particularly for **CAD EL / Mini Project demonstrations**.

---

## 📌 Project Overview

The Parametric Mechanical CAD Designer provides an intuitive interface where users can:

- Select a mechanical component
- Modify geometric parameters using sliders
- View the component in interactive 3D
- Change the visual appearance (color/material)
- Export 2D projections as DXF for AutoCAD

The application follows a **modular architecture**, separating geometry generation, rendering, and export functionality.

---

## 🧩 Features

- Parametric design of mechanical components
- Interactive 3D visualization
- User-selectable colors/materials
- Orthographic 2D projection export (DXF)
- Clean and modular code structure
- Real-time updates based on user input

---

## 🔩 Supported Components

- Helical Gear
- Bevel Gear
- Castle Nut
- Bolt

> Note: The models are **conceptual representations** intended for visualization and learning, not manufacturing-grade CAD models.

---

## 🛠️ Technologies Used

- **Python 3**
- **Streamlit** – Web application framework
- **Plotly** – Interactive 3D visualization
- **NumPy** – Mathematical computations
- **EZDXF** – DXF file generation

---

## 📂 Project Structure

parametric_cad_website/
│
├── app.py # Main Streamlit application
├── geometry_engine.py # Parametric geometry generation
├── render_3d.py # 3D visualization logic
├── dxf_exporter.py # DXF export for 2D drawings
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---


