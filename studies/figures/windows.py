"""Regenerate windows.svg from cumulative strict crossing counts."""

import csv
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "windows103" / "direct-100000000000.csv"
ROOTS = (47, 143, 274, 142, 214, 322, 412, 430, 484, 646, 970, 1456)


def weight(r):
    # Geometric sums for exponents with 2**e * r = 4 or 7 modulo 9.
    return Fraction((0, 20, 40, 0, 17, 10, 0, 5, 34)[r % 9], 21*r)


def intervals():
    counts = {0: (0, 0)}
    with SOURCE.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        high = [int(key[1:]) << 32 for key in reader.fieldnames if key.startswith("J")]
        assert len(high) == 11
        for row in reader:
            counts[int(row["N"])] = int(row["A"]), int(row["D"])
    model = 100*(weight(47)+weight(143)) / (sum(map(weight, ROOTS)) - sum(map(weight, high)))

    def interval(lo, hi):
        start, end = counts[lo*10**9], counts[hi*10**9]
        a, d = (v-u for u, v in zip(start, end))
        share = Fraction(100*a, d)
        return f"({lo}, {hi}]", share, share-model

    rows = [interval(i, i+10) for i in range(0, 100, 10)]
    rows.append(interval(60, 80))
    assert rows[6][2] < 0 < rows[7][2]
    assert signed(rows[-1][2]) == "−0.001209"
    return model, rows


def signed(number):
    return f"{float(number):+.6f}".replace("-", "−")


def render():
    model, rows = intervals()
    # Use one horizontal scale for every row, including the pooled counts.
    zero, scale = 502, 800
    svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="660"
     viewBox="0 0 800 660" role="img" aria-labelledby="title desc">
  <title id="title">At 103, two interval errors nearly cancel</title>
  <desc id="desc">Strict A share minus the mod 9 estimate in percentage points.
  For starts in billions, the gaps in (60, 70] and (70, 80] are
  {signed(rows[6][2])} and {signed(rows[7][2])}. Pooling the crossing counts
  gives {signed(rows[-1][2])} in (60, 80]. The ten intervals begin at n = 3.</desc>
  <rect width="800" height="660" fill="#fff"/>
  <g font-family="Arial, Liberation Sans, sans-serif" fill="#132e42">
    <text x="24" y="41" font-size="30" font-weight="bold">At 103, two interval errors nearly cancel</text>
    <text x="24" y="74" font-size="22" fill="#42576a">Strict A share minus the mod 9 estimate of {float(model):.6f}%</text>
    <g font-size="20" fill="#42576a" font-weight="bold">
      <text x="24" y="118">Starts (billions)</text>
      <text x="302" y="118" text-anchor="end">A share</text>
      <text x="776" y="118" text-anchor="end">Gap (pp)</text>
    </g>
    <rect x="12" y="387" width="776" height="84" rx="6" fill="#edf3f6"/>
    <rect x="12" y="563" width="776" height="56" rx="6" fill="#e0ebf1"/>
    <path d="M12 131H788 M12 555H788" stroke="#c5d2db"/>"""]
    for tick in (-2, -1, 0, 1):
        x = zero + tick * scale // 10
        label = f"{tick/10:+.1f}".replace("-", "−") if tick else "0"
        stroke = "#c5d2db" if tick else "#63798b"
        svg.append(f"""    <path d="M{x} 131V612" stroke="{stroke}" stroke-width="{1 if tick else 2}"/>
    <text x="{x}" y="118" text-anchor="middle" font-size="20" fill="#42576a">{label}</text>""")
    for i, (label, share, gap) in enumerate(rows):
        pooled = i == 10
        y = 591 if pooled else 156 + 42*i
        if pooled:
            label = f'<tspan x="24" dy="-13">Pooled</tspan><tspan x="24" dy="25">{label}</tspan>'
        color = "#132e42" if pooled else ("#00766b" if gap > 0 else "#b7411b")
        weight = "bold" if i in (6, 7, 10) else "normal"
        x = zero + float(gap)*scale
        if abs(gap) < Fraction(1, 100):
            mark = f'<circle cx="{x:.3f}" cy="{y}" r="5"/>'
        else:
            mark = f'<rect x="{min(x, zero):.3f}" y="{y-12}" width="{abs(x-zero):.3f}" height="24"/>'
        svg.append(f"""    <g font-size="23" font-weight="{weight}">
      <text x="24" y="{y+8}">{label}</text>
      <text x="302" y="{y+8}" text-anchor="end">{float(share):.6f}%</text>
      <g fill="{color}">
        {mark}
        <text x="776" y="{y+8}" text-anchor="end">{signed(gap)}</text>
      </g>
    </g>""")
    svg.append("""    <text x="24" y="647" font-size="19" fill="#42576a">The first start is n = 3. Dots mark gaps within 0.01 percentage points of zero.</text>
  </g>
</svg>""")
    return "\n".join(svg) + "\n"


if __name__ == "__main__":
    (HERE / "windows.svg").write_text(render(), encoding="utf-8", newline="\n")
