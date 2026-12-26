"""Arma cartel.png con los carteles vigentes hoy (hora argentina). Fechas inclusive."""
import json, sys
from datetime import datetime, timedelta, timezone
from PIL import Image
hoy = sys.argv[1] if len(sys.argv) > 1 else datetime.now(timezone(timedelta(hours=-3))).strftime("%Y-%m-%d")
vig = [Image.open(c["imagen"]).convert("RGBA") for c in json.load(open("carteles.json", encoding="utf-8")) if c["desde"] <= hoy <= c["hasta"]]
if vig:
    sep = 32
    out = Image.new("RGBA", (2200, sum(i.height + sep for i in vig)), (0, 0, 0, 0))
    y = 0
    for i in vig:
        out.paste(i, (0, y)); y += i.height + sep
else:
    out = Image.new("RGBA", (2200, 2), (0, 0, 0, 0))  # sin avisos: invisible
out.save("cartel.png")
print(hoy, len(vig), "vigentes", out.size)
