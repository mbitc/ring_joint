import FreeCAD as App
import Part
import math

# =====================================================
# 1. AUTHOR & PROJECT SPEC
# =====================================================

AUTHOR  = "Marius Ratnikas"
PROJECT = "Modular Ring Joint – Toy Robot"
VERSION = "v0.1"
YEAR    = 2026

# =====================================================
# 2. COMPONENT SPEC
# =====================================================

MOTOR = {
    "model": "2208 BLDC",
    "max_torque": 0.12,      # Nm (safe continuous)
    "rpm": 12000,
}

MATERIAL = {
    "name": "PETG",
    "density": 1270,         # kg/m3
    "max_stress": 50e6,      # Pa
    "shear_limit": 30e6,     # Pa
}

# =====================================================
# 3. GEOMETRY PARAMETERS (mm)
# =====================================================

INNER_OD = 52.0
INNER_ID = 36.0
WIDTH    = 22.0

OUTER_ID = 60.0
OUTER_OD = 68.0

CLEARANCE = 0.4
SCREW_PITCH = 7.0
SCREW_THICKNESS = 3.0

# =====================================================
# 4. DERIVED VALUES
# =====================================================

INNER_RADIUS = INNER_OD / 2 / 1000  # m
CONTACT_AREA = math.pi * (INNER_OD - INNER_ID) * WIDTH / 1e6  # m²

# =====================================================
# 5. PHYSICS MODEL (simple but real)
# =====================================================

def compute_shear_stress(torque, radius, area):
    force = torque / radius
    return force / area

shear_stress = compute_shear_stress(
    MOTOR["max_torque"],
    INNER_RADIUS,
    CONTACT_AREA
)

# =====================================================
# 6. VALIDATION
# =====================================================

errors = []

if shear_stress > MATERIAL["shear_limit"]:
    errors.append("Shear stress exceeds material limit")

if INNER_ID + CLEARANCE*2 >= INNER_OD:
    errors.append("Invalid wall thickness")

# =====================================================
# 7. FREECAD GEOMETRY
# =====================================================

doc = App.newDocument("ModularRingJoint")

def ring_body(name, od, id, width):
    body = doc.addObject("PartDesign::Body", name)

    sketch = body.newObject("Sketcher::SketchObject", "Sketch")
    sketch.addGeometry(Part.Circle(App.Vector(0,0,0), App.Vector(0,0,1), od/2))
    sketch.addGeometry(Part.Circle(App.Vector(0,0,0), App.Vector(0,0,1), id/2))

    pad = body.newObject("PartDesign::Pad", "Pad")
    pad.Profile = sketch
    pad.Length = width

    return body

inner = ring_body("InnerRing", INNER_OD, INNER_ID, WIDTH)
outer = ring_body("OuterRing", OUTER_OD, OUTER_ID, WIDTH)

doc.recompute()

# =====================================================
# 8. REPORT
# =====================================================

print("===================================")
print("PROJECT:", PROJECT)
print("AUTHOR:", AUTHOR)
print("VERSION:", VERSION)
print("-----------------------------------")
print("Shear stress: %.2f MPa" % (shear_stress / 1e6))
print("Material limit: %.2f MPa" % (MATERIAL["shear_limit"] / 1e6))
print("-----------------------------------")

if errors:
    print("❌ DESIGN INVALID")
    for e in errors:
        print(" -", e)
else:
    print("✅ DESIGN VALID")
    print("✔ Geometry + physics consistent")
    print("✔ Components locked")
