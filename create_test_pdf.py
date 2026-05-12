from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=12)

scenes = [
    "Scene 1: A young woman stands alone on a vast golden beach at sunset. The sky is painted in shades of orange and pink.",
    "Scene 2: Ocean waves crash powerfully against dark rocky shores. White foam spreads across the rocks.",
    "Scene 3: A tall lighthouse stands on a cliff, its light beginning to glow as dusk approaches.",
    "Scene 4: The woman walks slowly along the shoreline, her feet touching the water's edge.",
    "Scene 5: Seagulls fly in formation against the colorful evening sky.",
    "Scene 6: The lighthouse beam sweeps across the darkening ocean water.",
    "Scene 7: The woman sits on a rock, watching the horizon as the sun slowly disappears.",
    "Scene 8: Stars begin to appear in the deep blue sky above the ocean.",
    "Scene 9: The lighthouse glows brightly against the now dark night sky.",
    "Scene 10: The woman smiles peacefully, looking up at the stars above the endless ocean."
]

for scene in scenes:
    pdf.multi_cell(0, 10, scene)
    pdf.ln(5)

pdf.output("test_scenes.pdf")
print("✅ test_scenes.pdf created!")