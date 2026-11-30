import os

left = "X10/Y11/SLICEA.K0"
right = "X11/Y11/SLICEA.K0"
anchor = "X9/Y11/SLICEA.K0"
mode = os.environ["REGION_TEST_MODE"]
bels = set(ctx.getBels())
for bel in (left, right, anchor):
    assert bel in bels, "missing test BEL: " + bel

for name in ("restricted", "unrestricted", "anchor"):
    assert ctx.cells[name].type == "TRELLIS_COMB"
ctx.cells["anchor"].setAttr("BEL", anchor)

def region(name, bels):
    ctx.createRectangularRegion(name, 0, 0, -1, -1)
    for bel in bels:
        ctx.addBelToRegion(name, bel)
    ctx.constrainCellToRegion(name, name)

region("restricted", [left] if mode != "unrestricted" else [left, right])
region("unrestricted", [left, right])
if mode == "invalid":
    ctx.cells["restricted"].setAttr("BEL", right)
    ctx.cells["unrestricted"].setAttr("BEL", left)
