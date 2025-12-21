"""
Geometry Engine Module
Parametric 3D geometry for mechanical components
Compatible with Streamlit + Plotly + DXF exporter
"""

import numpy as np
from typing import Tuple, Dict, List


# =====================================================
# BASE CLASS
# =====================================================
class MechanicalComponent:
    def __init__(self):
        self.x = []
        self.y = []
        self.z = []
        self.pitch_diameter = 0
        self.outer_diameter = 0

    def get_vertices(self) -> List[tuple]:
        return list(zip(self.x, self.y, self.z))


# =====================================================
# HELICAL GEAR
# =====================================================
class HelicalGear(MechanicalComponent):
    def __init__(self, teeth, module, pressure_angle, helix_angle, face_width, bore_radius):
        super().__init__()

        self.teeth = teeth
        self.module = module
        self.pressure_angle = pressure_angle
        self.helix_angle = helix_angle
        self.face_width = face_width
        self.bore_radius = bore_radius

        self.pitch_diameter = teeth * module
        self.pitch_radius = self.pitch_diameter / 2
        self.outer_radius = self.pitch_radius + module
        self.root_radius = self.pitch_radius - 1.25 * module

        self._generate()

    def _generate(self):
        layers = 30
        segs = 24

        for l in range(layers + 1):
            z = (l / layers - 0.5) * self.face_width
            twist = (l / layers) * np.radians(self.helix_angle)

            for t in range(self.teeth):
                base_ang = t * 2 * np.pi / self.teeth
                for s in range(segs):
                    frac = s / segs
                    r = self.root_radius + frac * \
                        (self.outer_radius - self.root_radius)
                    ang = base_ang + frac * (2 * np.pi / self.teeth) + twist
                    self.x.append(r * np.cos(ang))
                    self.y.append(r * np.sin(ang))
                    self.z.append(z)


# =====================================================
# BEVEL GEAR
# =====================================================
class BevelGear(MechanicalComponent):
    def __init__(self, teeth, module, face_width, bore_radius):
        super().__init__()
        self.teeth = teeth
        self.module = module
        self.face_width = face_width
        self.bore_radius = bore_radius

        self.pitch_radius = (teeth * module) / 2
        self._generate()

    def _generate(self):
        layers = 25
        segs = 80

        for l in range(layers + 1):
            z = (l / layers) * self.face_width
            taper = 1 - 0.4 * (l / layers)

            for i in range(segs):
                ang = (i / segs) * 2 * np.pi
                tooth = np.sin(ang * self.teeth) * self.module * 0.3
                r = (self.pitch_radius + tooth) * taper
                self.x.append(r * np.cos(ang))
                self.y.append(r * np.sin(ang))
                self.z.append(z)


# =====================================================
# WORM WHEEL (FIXED – VISIBLE TEETH)
# =====================================================
class WormWheel(MechanicalComponent):
    """
    Worm Wheel with DISCRETE TEETH (not sinusoidal)
    Exam-safe geometric approximation
    """

    def generate_worm_wheel(module, teeth, width):
        layers = 40
        segs = teeth * 12

        pitch_radius = teeth * module / 2
        outer_radius = pitch_radius + module
        root_radius = pitch_radius - 1.2 * module

        Z = np.linspace(-width/2, width/2, layers)
        TH = np.linspace(0, 2*np.pi, segs)

        X = np.zeros((layers, segs))
        Y = np.zeros((layers, segs))
        ZZ = np.zeros((layers, segs))

        tooth_pitch = 2*np.pi / teeth
        tooth_width = tooth_pitch * 0.55

        for i, z in enumerate(Z):
            throat = np.cos((i/layers - 0.5)*np.pi) * module * 0.5

            for j, th in enumerate(TH):
                local = th % tooth_pitch
                if local < tooth_width:
                    r = outer_radius + throat
                else:
                    r = root_radius + throat

                X[i, j] = r * np.cos(th)
                Y[i, j] = r * np.sin(th)
                ZZ[i, j] = z

        return {
            "surface": True,
            "X": X,
            "Y": Y,
            "Z": ZZ
        }


# =====================================================
# CASTLE NUT
# =====================================================
class CastleNut(MechanicalComponent):
    def __init__(self, outer_radius, inner_radius, height):
        super().__init__()
        self.outer_radius = outer_radius
        self.inner_radius = inner_radius
        self.height = height
        self._generate()

    def _generate(self):
        layers = 20
        segs = 6

        for l in range(layers + 1):
            z = (l / layers) * self.height
            for i in range(segs):
                ang = i * 2 * np.pi / segs
                self.x.append(self.outer_radius * np.cos(ang))
                self.y.append(self.outer_radius * np.sin(ang))
                self.z.append(z)


# =====================================================
# WRAPPER FUNCTIONS (USED BY app.py)
# =====================================================
def generate_helical_gear(module, teeth, width, helix_angle):
    gear = HelicalGear(
        teeth=teeth,
        module=module,
        pressure_angle=20,
        helix_angle=helix_angle,
        face_width=width,
        bore_radius=module * 1.5
    )
    return {
        "vertices": gear.get_vertices(),
        "faces": []
    }


def generate_bevel_gear(module, teeth, width):
    gear = BevelGear(
        teeth=teeth,
        module=module,
        face_width=width,
        bore_radius=module * 1.5
    )
    return {
        "vertices": gear.get_vertices(),
        "faces": []
    }


def generate_worm_wheel(module, teeth, width):
    wheel = WormWheel(
        teeth=teeth,
        module=module,
        face_width=width,
        bore_radius=module * 1.5
    )
    return {
        "vertices": wheel.get_vertices(),
        "faces": []
    }


def generate_castle_nut(module, teeth, width):
    nut = CastleNut(
        outer_radius=module * teeth / 4,
        inner_radius=module,
        height=width
    )
    return {
        "vertices": nut.get_vertices(),
        "faces": []
    }


def generate_bolt(module, teeth, width):
    # Simple cylindrical bolt
    comp = MechanicalComponent()
    segs = 40

    for i in range(segs):
        ang = i * 2 * np.pi / segs
        comp.x.append(module * np.cos(ang))
        comp.y.append(module * np.sin(ang))
        comp.z.append(0)

        comp.x.append(module * np.cos(ang))
        comp.y.append(module * np.sin(ang))
        comp.z.append(width)

    return {
        "vertices": comp.get_vertices(),
        "faces": []
    }
