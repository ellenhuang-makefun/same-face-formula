import os

PARTS = [
    "FACE Ruth Okafor,41: long oval, high cheeks, square chin; ",
    "wide dark-brown almond eyes,1 eye-width apart, straight brows, ",
    "broad nose, full lips,1mm front-tooth gap, deep porous skin,",
    "3mm mole below left eye, finger-wave bob to jaw, left parting. ",
    "Never slim/lighten/move mole.\n",
    "STYLE+LIGHT: Portra400 photo,fine grain; ",
    "teal #24555A, ochre #C58A2E, cream #F2E6CF; ",
    "4300K key 45° camera-left,3:1, cool rim right. ",
    "No neon/filter.\n",
    "TEMPLATE: [FACE]+[STYLE+LIGHT] verbatim+scene=[SCENE]; ",
    "pose=[waist-up,eyes to lens,neutral smile]; wardrobe=[ochre coat]; ",
    "camera=[85mm,f/2.8]. Brackets only; ",
    "swap FACE to reuse. Ref front/3/4,same seed; no hat/sunglasses.\n",
    "SCENES: 1 dawn bakery; 2 rainy tram; ",
    "3 rooftop tomatoes. Same face,mole,gap,palette,left key.\n",
    "CHECK score/8,pass>=7+mole/gap required: eye spacing=1 eye-width, mole under left eye, ",
    "gap if smiling, catchlight 10 o'clock, shadows fall right, ",
    "palette teal/ochre/cream, 5 fingers/hand, no extra mole/scar/earring/text. ",
    "Fail=regenerate,never redraw face.",
]
entry = "".join(PARTS)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
