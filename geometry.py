import FreeCAD as App
import Part

def ring(outer_d, inner_d, width):
    return Part.makeCylinder(
        outer_d/2, width
    ).cut(
        Part.makeCylinder(inner_d/2, width)
    )
