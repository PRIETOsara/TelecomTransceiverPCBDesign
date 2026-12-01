# mirror_rx.py - places the "slave" half of each RX channel as a mirror of the "master" half
# Run in KiCad: Tools -> Scripting Console
# SAVE THE BOARD FIRST: changes made by this script cannot be undone with Ctrl+Z
import pcbnew
from collections import Counter

MASTER = "P"   # "P" = you place the UNK1P* half, "N" = you place the UNK1N* half
CHANNELS_TO_PROCESS = ["RX1", "RX2", "RX3", "RX4"]   # remove any you don't want touched

# Pairs (N side, P side). The first pair (connectors) defines the symmetry axis.
CHANNELS = {
    "RX1": [("UNK1N2", "UNK1P2"), ("C5", "C6"), ("R21", "R22"), ("R9", "R11"), ("R10", "R12"),
            ("Rb5", "Rb6"), ("Re5", "Re6")],
    "RX2": [("UNK1N1", "UNK1P1"), ("C3", "C4"), ("R17", "R18"), ("R5", "R7"), ("R6", "R8"),
            ("Rb3", "Rb4"), ("Re3", "Re4")],
    "RX3": [("UNK1N3", "UNK1P3"), ("C7", "C8"), ("R23", "R24"), ("R13", "R15"), ("R14", "R16"),
            ("Rb7", "Rb8"), ("Re7", "Re8")],
    "RX4": [("UNK1N4", "UNK1P4"), ("C9", "C11"), ("R25", "R26"), ("R27", "R29"), ("R28", "R30"),
            ("Rb9", "Rb10"), ("Re9", "Re10")],
}

board = pcbnew.GetBoard()
dups = [r for r, c in Counter(f.GetReference() for f in board.GetFootprints()).items() if c > 1]
if dups:
    raise Exception("Duplicate references on the PCB: %s. Delete the extra ones and run again." % dups)

def fp(ref):
    f = board.FindFootprintByReference(ref)
    if f is None:
        raise Exception("Footprint not found: " + ref)
    return f

for name in CHANNELS_TO_PROCESS:
    pairs = CHANNELS[name]
    a = fp(pairs[0][0]).GetPosition()
    b = fp(pairs[0][1]).GetPosition()
    horizontal = abs(b.y - a.y) >= abs(b.x - a.x)   # connectors stacked vertically -> horizontal axis
    axis = (a.y + b.y) // 2 if horizontal else (a.x + b.x) // 2
    for n, p in pairs:
        master, slave = (fp(p), fp(n)) if MASTER == "P" else (fp(n), fp(p))
        pos = master.GetPosition()
        ang = master.GetOrientationDegrees()
        if horizontal:
            slave.SetPosition(pcbnew.VECTOR2I(pos.x, 2 * axis - pos.y))
            slave.SetOrientationDegrees(-ang)
        else:
            slave.SetPosition(pcbnew.VECTOR2I(2 * axis - pos.x, pos.y))
            slave.SetOrientationDegrees(180 - ang)
    print("%s: mirror applied (%s)" % (name, "horizontal axis" if horizontal else "vertical axis"))

pcbnew.Refresh()
print("Done.")