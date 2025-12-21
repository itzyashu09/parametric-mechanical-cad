# ⚙️ Parametric Mechanical CAD Designer
### CAD Engineering Laboratory (EL) Project

A **Python + Streamlit based Parametric Mechanical CAD Web Application** that allows users to design mechanical components interactively, visualize them in real-time, and export the designs as **DXF files** compatible with AutoCAD and other CAD software.

---

## 📌 Project Overview

Parametric modeling is a core concept in modern mechanical design, enabling engineers to modify designs efficiently by changing parameters rather than redrawing components from scratch.

This project implements a **web-based parametric CAD tool** where users can:
- Select mechanical components
- Modify dimensional parameters
- Instantly visualize the design in 2D/3D
- Export CAD-ready DXF files

The application is developed as part of the **CAD Engineering Laboratory (EL)** to demonstrate the integration of **mechanical design principles with software engineering**.

---

## 🎯 Objectives

- To develop a parametric CAD modeling application using Python  
- To allow real-time modification of mechanical components  
- To visualize components in 2D and 3D  
- To export designs in DXF format for AutoCAD compatibility  
- To create a deployable web-based CAD system  

---

## 🧩 Features

- Parametric mechanical component design  
- Real-time slider-based parameter control  
- Interactive 2D and 3D visualization  
- Wireframe and solid view modes  
- DXF export functionality  
- AutoCAD-compatible output  
- Simple and user-friendly interface  
- Web-based access without installing CAD software  

---

## 🔧 Mechanical Components Implemented

- Helical Gear  
- Bevel Gear  
- Worm Wheel  
- Castle Nut  

The modular design allows additional mechanical components to be added easily in the future.

---

## 🛠️ Technology Stack

| Category | Technology |
|--------|-----------|
| Programming Language | Python 3 |
| Web Framework | Streamlit |
| Visualization | Plotly |
| Numerical Computation | NumPy |
| CAD File Export | ezdxf |
| Deployment Platform | Streamlit Cloud |
| Version Control | Git & GitHub |

---

## 📁 Project Structure

```plaintext
parametric-mechanical-cad/
│
├── app.py                 # Main Streamlit application
├── geometry_engine.py     # Parametric geometry calculations
├── dxf_exporter.py        # DXF file export logic
├── requirements.txt       # Required Python libraries
├── README.md              # Project documentation
└── assets/                # Images and resources (optional)

## ⚙️ System Working

-The user selects a mechanical component from the sidebar
-Design parameters are adjusted using sliders and input fields
-Parametric equations generate the geometry dynamically
-The component is rendered using Plotly in 2D/3D
-On export, the geometry is converted into DXF format
-The DXF file can be opened and edited in AutoCAD

## 📐 DXF Export Details

-Generates standard DXF files
-Supports lines, circles, and polylines
-Maintains correct scale and proportions
-Compatible with:
AutoCAD
LibreCAD
DraftSight
Fusion 360 (import)

🚀 Installation and Execution

Step 1: Clone the Repository
git clone https://github.com/your-username/parametric-mechanical-cad.git
cd parametric-mechanical-cad

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Run the Application
streamlit run app.py

The application will open automatically in the browser.

🌐 Deployment on Streamlit Cloud

Upload the project to GitHub
Open Streamlit Cloud
Click Create App
Select:
Repository name
Branch: main
Main file: app.py
Click Deploy
The application will be available online 24/7.

📊 Applications

Engineering laboratory demonstrations
CAD learning and education
Rapid prototyping
Conceptual mechanical design
Academic projects

🔮 Future Scope

Additional mechanical components
STEP and STL export support
Assembly modeling
Motion and stress analysis
User authentication system
Cloud-based design storage

🧠 Learning Outcomes

Understanding of parametric CAD concepts
Practical experience with computational geometry
DXF file generation knowledge
Web-based engineering tool development
Integration of mechanical and software engineering

⭐ Acknowledgement
We sincerely thank our faculty members and institution for their guidance and support throughout the development of this project.

---



