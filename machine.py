import cadquery as cq
from cadquery import exporters

# Dimensions approximatives
L = 1000  # Longueur totale de la machine
l = 600   # Largeur
H = 1200  # Hauteur totale

# ---------------------------
# Châssis avec roulettes
# ---------------------------
chassis = cq.Workplane("XY").box(L, l, 100).translate((0, 0, 50))

# ---------------------------
# Corps cylindrique central
# ---------------------------
tube = cq.Workplane("XY").cylinder(H-200, 200).translate((0, 0, 150))

# ---------------------------
# Trémie (pyramide tronquée)
# ---------------------------
trémie = cq.Workplane("XY").polyhedron(
    points=[
        (-150,-150,H-100),(150,-150,H-100),(150,150,H-100),(-150,150,H-100),
        (-100,-100,H),(100,-100,H),(100,100,H),(-100,100,H)
    ],
    faces=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
)

# ---------------------------
# Coffret électrique
# ---------------------------
coffret = cq.Workplane("XY").box(200, 100, 300).translate((L/2 - 100, 0, 250))

# ---------------------------
# Moteur simplifié
# ---------------------------
moteur = cq.Workplane("XY").cylinder(150, 100).translate((-L/2 + 100, 0, 150))

# ---------------------------
# Assemblage final
# ---------------------------
machine = chassis.union(tube).union(trémie).union(coffret).union(moteur)

# ---------------------------
# Export STEP
# ---------------------------
exporters.export(machine, "machine_simplifiee.step")
print("Fichier STEP créé : machine_simplifiee.step")
