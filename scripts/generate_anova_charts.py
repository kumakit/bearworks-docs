"""一元配置分散分析の図を再生成する。uv run python scripts/generate_anova_charts.py"""

from html import escape
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "docs" / "images"
INK = "#182230"
BLUE = "#175b95"
ORANGE = "#a43c10"
BETWEEN, WITHIN = 200, 9800
TOTAL = BETWEEN + WITHIN
ETA = BETWEEN / TOTAL
DF1, DF2 = 3 - 1, 300 - 3
F = (BETWEEN / DF1) / (WITHIN / DF2)
# 分子自由度が2のとき、右側確率はこの形に簡約できる。
P = (1 + 2 * F / DF2) ** (-DF2 / 2)


def label(x, y, value, size=18, color=INK, anchor="middle", weight=600):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
        f'font-weight="{weight}" fill="{color}">{escape(value)}</text>'
    )


def box(x, y, width, height, color, radius=0):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'rx="{radius}" fill="{color}"/>'
    )


def path(d, color, width=2, fill="none"):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"/>'


def save(name, height, title, description, elements):
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="{height}" '
        f'viewBox="0 0 400 {height}" role="img" aria-labelledby="title desc">',
        f'  <title id="title">{escape(title)}</title>',
        f'  <desc id="desc">{escape(description)}</desc>',
        '  ' + box(0, 0, 400, height, "#fff", 12),
        """  <g font-family="Arial, 'Noto Sans JP', sans-serif">""",
        '    ' + label(200, 32, title, 20, weight=700),
        *('    ' + item for item in elements),
        '  </g>',
        '</svg>',
    ]
    (OUTPUT / f"anova-{name}.svg").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def composition():
    save("ss", 250, "全体SSの内訳（群間と群内の割合）", "全体SS（10,000）を100%積み上げ棒グラフで表し、群間SSが200（2%）、群内SSが9,800（98%）を占めることと、この2%は平均閲覧時間の増加率ではないことを示す図", [
        label(200, 67, f"全体SS = {TOTAL:,}  (100%)"),
        label(24, 105, f"群間SS  {BETWEEN}  ({ETA:.0%})", 18, ORANGE, "start"),
        path("M24 111 V126", ORANGE),
        box(20, 126, 360, 46, "#dceeff"),
        box(20, 126, 360 * ETA, 46, ORANGE),
        label(210, 156, f"群内SS  {WITHIN:,}  ({1 - ETA:.0%})", 19, BLUE),
        label(200, 205, "2%は平方和の構成比であり、", 18),
        label(200, 230, "平均閲覧時間の増加率ではない", 18, ORANGE),
    ])


def paths():
    save("paths", 405, "平方和から効果量とF値を求める2経路", "群間SS（200）と群内SS（9,800）から、SS同士を足して全体SS（10,000）に対する構成比η²=2%を求める経路と、それぞれの自由度dfで割って群間MS（100）と群内MS（約33.0）の比F≈3.03を求める経路に分かれ、MS同士は足さないことを示す図", [
        label(106, 72, f"群間SS = {BETWEEN}", 18, ORANGE),
        label(293, 72, f"群内SS = {WITHIN:,}", 18, BLUE),
        path("M368 85 H16 V272 H28 M21 265 L28 272 L21 279", ORANGE),
        path("M16 153 H28 M21 146 L28 153 L21 160", BLUE),
        box(31, 105, 361, 100, "#e6f2ff", 10),
        label(200, 130, "SSを足して構成比を算出", 18, BLUE),
        label(200, 161, f"{BETWEEN} + {WITHIN:,} = {TOTAL:,}"),
        label(200, 189, f"η² = {BETWEEN} / {TOTAL:,} = {ETA:.0%}", 20, BLUE),
        box(31, 216, 361, 112, "#fff1e7", 10),
        label(200, 243, "自由度で割りMSの比を算出", 18, ORANGE),
        label(113, 274, f"{BETWEEN} / {DF1} = {BETWEEN / DF1:g}", 17),
        label(289, 274, f"{WITHIN:,} / {DF2} ≈ {WITHIN / DF2:.1f}", 17),
        label(211, 310, f"F = ({BETWEEN} / {DF1}) / ({WITHIN:,} / {DF2}) ≈ {F:.2f}", 18, ORANGE),
        label(200, 358, "自由度で割った平均平方同士", 18, ORANGE),
        label(200, 383, "（群間MSと群内MS）は加算しない", 18, ORANGE),
    ])


def distribution():
    # 横軸は0から8。境界を丸めずに、曲線と着色を同じ点列から描く。
    def point(x):
        density = (1 + 2 * x / DF2) ** (-DF2 / 2 - 1)
        return f"{48 + 41 * x:.2f},{254 - 174 * density:.3f}"

    cut = 48 + 41 * F
    left = [point(F * i / 80) for i in range(80)]
    right = [point(F + (8 - F) * i / 100) for i in range(101)]
    save("f", 375, "F分布の右側確率（p値）と有意水準", "自由度(2, 297)のF分布の確率密度曲線において、観測されたF≈3.03から右側の裾の面積p≈0.0498を着色し、有意水準0.05（5%）と比較して棄却域にわずかに含まれることを示す図", [
        label(374, 62, f"F({DF1}, {DF2})", 17, BLUE, "end"),
        label(18, 62, "確率密度", 16, INK, "start"),
        path("M48 80 H376 M48 167 H376", "#d7dee8", 1),
        label(38, 86, "1", 15, INK, "end"),
        label(38, 172, "0.5", 15, INK, "end"),
        path(f"M{cut:.2f},254 L{' '.join(right)} V254 Z", "#dc5620", 1, "#dc5620"),
        path("M" + " ".join(left + right), BLUE, 2.5),
        path("M48 80 V254 H380", INK, 1.5),
        *[label(48 + 41 * x, 275, str(x), 16) for x in range(0, 9, 2)],
        label(369, 300, "F値", 16),
        path(f"M{cut:.2f} 224 V255", ORANGE, 2),
        label(round(cut), 213, f"F ≈ {F:.2f}", 17, ORANGE),
        label(264, 104, "右側確率（p値）", 17, ORANGE),
        label(264, 133, f"p ≈ {P:.4f} < 0.05", 21, ORANGE),
        path("M264 145 L189 250 M189 240 L189 250 L199 246", ORANGE),
        label(200, 326, "右側確率が0.05をわずかに下回るため、", 17),
        label(200, 352, "5%水準で有意", 19, ORANGE),
    ])


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    composition()
    paths()
    distribution()
