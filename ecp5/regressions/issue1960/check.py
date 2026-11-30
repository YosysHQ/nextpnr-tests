import os

expected = {"constrained": ("X10/Y11/SLICEA.K0", "X11/Y11/SLICEA.K0"),
            "unrestricted": ("X11/Y11/SLICEA.K0", "X10/Y11/SLICEA.K0")}
mode = os.environ["REGION_TEST_MODE"]
assert mode in expected, "invalid locked placement was accepted"
actual = (ctx.cells["restricted"].bel, ctx.cells["unrestricted"].bel)
assert actual == expected[mode], (mode, actual, expected[mode])
