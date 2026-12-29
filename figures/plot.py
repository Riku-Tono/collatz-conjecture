"""Regenerate cancellation.svg from the strict 103 crossing tables."""
import csv
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "cancellation103"
N = 10**10


def snapshot(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as source:
        return [row for row in csv.DictReader(source) if int(row["N"]) == N]


def signed(value):
    return f"{value:+.6f}".replace("-", "−")


def render():
    totals = {row["root"]: row for row in snapshot("parts.csv") if row["child"] == "total"}
    summary, = snapshot("summary.csv")
    gaps = [Decimal(totals[root]["delta_pp"]) for root in ("47", "143")]
    net = Decimal(summary["delta_pp"])
    observed = Decimal(summary["pctA"])
    model = observed - net
    assert sum(int(row["count"]) for row in totals.values()) == int(summary["A"])
    assert abs(sum(gaps) - net) < Decimal("1e-9")

    # All three rows use the same linear scale. Mark the subpixel net with a dot.
    zero, step = 370, 33
    svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="352"
     viewBox="0 0 800 352" role="img" aria-labelledby="title desc">
  <title id="title">At 103, the two branch errors nearly cancel</title>
  <desc id="desc">For starts from 3 through {N:,} crossing the specified boundary via 103,
  the observed share minus the mod 9 estimate is {signed(gaps[0])} percentage points
  for branch 47 and {signed(gaps[1])} for branch 143. The combined difference is
  {signed(net)} percentage points, marked by a dot near zero.</desc>
  <rect width="800" height="352" fill="#fff"/>
  <g font-family="Arial, Liberation Sans, sans-serif" fill="#132e42">
    <text x="24" y="41" font-size="30" font-weight="bold">At 103, the two branch errors nearly cancel</text>
    <text x="24" y="73" font-size="20" fill="#42576a">Observed minus modeled share in percentage points  ·  N = 10¹⁰</text>
    <rect x="12" y="246" width="776" height="56" rx="6" fill="#edf3f6"/>"""]
    for tick in (-6, -3, 0, 3, 6):
        x = zero + tick * step
        label = f"{tick:+d}".replace("-", "−") if tick else "0"
        stroke = "#c5d2db" if tick else "#63798b"
        svg.append(f"""    <path d="M{x} 118V293" stroke="{stroke}" stroke-width="{1 if tick else 2}"/>
    <text x="{x}" y="109" text-anchor="middle" font-size="19" fill="#42576a">{label}</text>""")
    for label, y, gap, color in [
        ("Branch 47", 148, gaps[0], "#b7411b"),
        ("Branch 143", 211, gaps[1], "#00766b"),
        ("Combined", 274, net, "#132e42"),
    ]:
        x = zero + step * gap
        if label == "Combined":
            mark = f'<circle cx="{x:.3f}" cy="{y}" r="6"/>'
        else:
            mark = f'<rect x="{min(x, zero):.3f}" y="{y-17}" width="{abs(x-zero):.3f}" height="34"/>'
        svg.append(f"""    <g fill="{color}" font-weight="bold">
      <text x="24" y="{y+8}" font-size="22">{label}</text>
      {mark}
      <text x="775" y="{y+9}" font-size="26" text-anchor="end">{signed(gap)}</text>
    </g>""")
    svg.append(f"""    <text x="24" y="334" font-size="20">Observed A rate <tspan font-weight="bold">{observed:.6f}%</tspan></text>
    <text x="775" y="334" text-anchor="end" font-size="20">Mod 9 estimate <tspan font-weight="bold">{model:.6f}%</tspan></text>
  </g>
</svg>""")
    return "\n".join(svg) + "\n"


if __name__ == "__main__":
    (HERE / "cancellation.svg").write_text(render(), encoding="utf-8", newline="\n")
