from geometry import ring
from config import *

def build(doc):
    inner = ring(INNER_OD, INNER_ID, WIDTH)
    outer = ring(OUTER_OD, OUTER_ID, WIDTH)

    inner_obj = doc.addObject("Part::Feature", "InnerRing")
    inner_obj.Shape = inner

    outer_obj = doc.addObject("Part::Feature", "OuterRing")
    outer_obj.Shape = outer
