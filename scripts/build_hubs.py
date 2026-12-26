"""Bearworks Docs の単一カタログ（data/catalog.yml）からハブページを生成・突合検証するスクリプト。

使い方:
  uv run python scripts/build_hubs.py --write   # 4つのハブMarkdownを生成
  uv run python scripts/build_hubs.py --check   # catalog.yml・mkdocs.yml・生成済みハブの整合検証
"""

from __future__ import annotations

import argparse
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.yml"
MKDOCS_PATH = ROOT / "mkdocs.yml"
DOCS_DIR = ROOT / "docs"
SITE_DIR = ROOT / "site"

AUTO_HEADER = "<!-- AUTO-GENERATED FROM data/catalog.yml BY scripts/build_hubs.py. DO NOT EDIT DIRECTLY. -->\n"

HUB_FILES = {
    "home": DOCS_DIR / "index.md",
    "statistics": DOCS_DIR / "statistics" / "index.md",
    "data_science": DOCS_DIR / "data-science" / "index.md",
    "tech_history": DOCS_DIR / "tech-history" / "index.md",
}


def md_to_url(md_file: str, prefix: str = "") -> str:
    """Markdownファイル名から MkDocs (use_directory_urls=true) の相対URLを返す。"""
    if md_file == "index.md":
        return prefix or "./"
    if md_file.endswith("/index.md"):
        return f"{prefix}{md_file[:-len('index.md')]}"
    slug = md_file[:-3] if md_file.endswith(".md") else md_file
    return f"{prefix}{slug}/"


def format_series_count(episodes: int, comics: int) -> str:
    if comics > 0:
        return f"全{episodes}回・コミック{comics}本"
    return f"全{episodes}回"


def pct(year: int, start_year: int, end_year: int) -> float:
    return ((year - start_year) / (end_year - start_year)) * 100.0


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def compute_totals(catalog: dict[str, Any]) -> dict[str, int]:
    stats_count = sum(len(g["items"]) for g in catalog["statistics"]["groups"])
    ds_count = sum(len(g["items"]) for g in catalog["data_science"]["groups"])
    domains = catalog["tech_history"]["domains"]
    series_list = [s for d in domains for s in d["series"]]
    series_count = len(series_list)
    episodes_count = sum(s["episodes"] for s in series_list)
    comics_count = sum(s["comics"] for s in series_list)
    return {
        "stats": stats_count,
        "ds": ds_count,
        "domains": len(domains),
        "series": series_count,
        "episodes": episodes_count,
        "comics": comics_count,
    }


def render_home(catalog: dict[str, Any]) -> str:
    totals = compute_totals(catalog)
    tl = catalog["timeline"]
    start_y, end_y = tl["start_year"], tl["end_year"]

    teaser_rows: list[str] = []
    tint_styles = {
        "amber": ("#3f3626", "var(--bw-amber-fg)", "var(--bw-amber-bg)", "var(--bw-amber-fg)"),
        "rose": ("#422d3f", "var(--bw-rose-fg)", "var(--bw-rose-bg)", "var(--bw-rose-fg)"),
        "mint": ("#1f3c34", "var(--bw-mint-fg)", "var(--bw-mint-bg)", "var(--bw-mint-fg)"),
        "sky": ("#253d5c", "var(--bw-sky-fg)", "var(--bw-sky-bg)", "var(--bw-sky-fg)"),
        "lavender": ("#35334e", "var(--bw-lavender-fg)", "var(--bw-lavender-bg)", "var(--bw-lavender-fg)"),
    }
    for domain in catalog["tech_history"]["domains"]:
        head_bg, head_fg, track_bg, bar_bg = tint_styles[domain["tint"]]
        segs: list[str] = []
        for idx, s in enumerate(domain["series"]):
            left = pct(s["start_year"], start_y, end_y)
            width = max(pct(s["end_year"], start_y, end_y) - left, 14.0)
            opacity = max(0.55, 0.95 - idx * 0.16)
            segs.append(
                f'<span class="bw-teaser__seg" style="left:{left:.2f}%;width:{width:.2f}%;'
                f'background-color:{bar_bg};opacity:{opacity:.2f};"></span>'
            )
        teaser_rows.append(
            f'<a class="bw-teaser__row" href="tech-history/#{esc(domain["id"])}">'
            f'<span class="bw-teaser__label" style="background-color:{head_bg};color:{head_fg};">'
            f'{esc(domain["name"])}</span>'
            f'<span class="bw-teaser__track" style="background-color:{track_bg};">{"".join(segs)}</span>'
            f"</a>"
        )

    return (
        "---\n"
        "title: ホーム\n"
        "hide:\n"
        "  - navigation\n"
        "  - toc\n"
        "---\n\n"
        f"{AUTO_HEADER}\n"
        '<div class="bw-hub">\n'
        '  <section class="bw-hero">\n'
        '    <span class="bw-hero__sun" aria-hidden="true"></span>\n'
        '    <svg class="bw-hero__ridge" viewBox="0 0 400 130" preserveAspectRatio="none" aria-hidden="true">\n'
        '      <path d="M0 130 L90 75 L165 95 L260 40 L340 70 L400 28 L400 130 Z" fill="#74b2ed" opacity="0.45"/>\n'
        '      <path d="M50 130 L150 68 L235 88 L325 45 L400 62 L400 130 Z" fill="#74b2ed" opacity="0.72"/>\n'
        "    </svg>\n"
        '    <div class="bw-hero__body">\n'
        '      <span class="bw-eyebrow" style="color:var(--bw-amber-fg);">KNOWLEDGE BASE</span>\n'
        "      <h1>Bearworks Docs</h1>\n"
        "      <p>統計学・データサイエンスの学習記録や実務の気づきと、1950年代から現代までをたどるコンピュータ技術史をまとめた個人用のナレッジベースです。"
        '一般向けの制作物やまとまったコンテンツは <a href="https://bearworks.uk/" rel="noopener">Bearworks Hub (bearworks.uk)</a> で公開しています。</p>\n'
        "    </div>\n"
        "  </section>\n\n"
        '  <section class="bw-section">\n'
        '    <div class="bw-section__head">\n'
        '      <h2 class="bw-section__title">カテゴリから探す</h2>\n'
        f'      <span class="bw-section__meta">統計・分析 {totals["stats"]}記事 / データサイエンス {totals["ds"]}記事 / コンピュータ技術史 全{totals["series"]}連載（本編{totals["episodes"]}回・コミック{totals["comics"]}本）</span>\n'
        "    </div>\n"
        '    <div class="bw-grid bw-grid--3">\n'
        '      <a id="statistics" class="bw-card bw-card--lavender" href="statistics/">\n'
        "        <div>\n"
        '          <div class="bw-card__top">\n'
        '            <span class="bw-card__eyebrow">LEARN ・ 統計・分析</span>\n'
        f'            <span class="bw-card__badge">{totals["stats"]}記事</span>\n'
        "          </div>\n"
        '          <div class="bw-card__title">統計・分析</div>\n'
        '          <p class="bw-card__desc" id="practice">統計検定2級の学習まとめ・記述統計から、切断効果・シンプソンのパラドックス・効果量、問い合わせ・障害分析（実務応用）まで。</p>\n'
        "        </div>\n"
        '        <div class="bw-card__foot"><span>カード一覧を開く</span><span class="bw-card__arrow" aria-hidden="true">→</span></div>\n'
        "      </a>\n\n"
        '      <a id="data-science" class="bw-card bw-card--mint" href="data-science/">\n'
        "        <div>\n"
        '          <div class="bw-card__top">\n'
        '            <span class="bw-card__eyebrow">MODELS ・ データサイエンス</span>\n'
        f'            <span class="bw-card__badge">{totals["ds"]}記事</span>\n'
        "          </div>\n"
        '          <div class="bw-card__title">データサイエンス</div>\n'
        '          <p class="bw-card__desc">統計検定DS発展の勉強メモ、Kaggleランダムフォレスト・多項ロジスティック回帰、エラー分析、CNN図解・可視化。</p>\n'
        "        </div>\n"
        '        <div class="bw-card__foot"><span>カード一覧を開く</span><span class="bw-card__arrow" aria-hidden="true">→</span></div>\n'
        "      </a>\n\n"
        '      <a id="tech-history" class="bw-card bw-card--sky" href="tech-history/">\n'
        "        <div>\n"
        '          <div class="bw-card__top">\n'
        '            <span class="bw-card__eyebrow">LABS ・ コンピュータ技術史</span>\n'
        f'            <span class="bw-card__badge">全{totals["series"]}連載</span>\n'
        "          </div>\n"
        '          <div class="bw-card__title">コンピュータ技術史</div>\n'
        f'          <p class="bw-card__desc">メインフレーム、DB、半導体・PC、OS、AI・データ分析、シリコンバレー産業史まで5領域・全{totals["series"]}連載（本編{totals["episodes"]}回・コミック{totals["comics"]}本）を年代軸で俯瞰。</p>\n'
        "        </div>\n"
        '        <div class="bw-card__foot"><span>タイムライン＆一覧を開く</span><span class="bw-card__arrow" aria-hidden="true">→</span></div>\n'
        "      </a>\n"
        "    </div>\n"
        "  </section>\n\n"
        '  <section class="bw-teaser">\n'
        '    <div class="bw-teaser__head">\n'
        "      <div>\n"
        '        <span class="bw-eyebrow">COMPUTER HISTORY TIMELINE</span>\n'
        '        <h2 class="bw-section__title">コンピュータ技術史を時代軸から探す</h2>\n'
        "      </div>\n"
        '      <a class="bw-pill-btn" href="tech-history/">タイムライン全体を開く →</a>\n'
        "    </div>\n"
        '    <div class="bw-teaser__rows">\n'
        f'      {"".join(teaser_rows)}\n'
        "    </div>\n"
        "  </section>\n"
        "</div>\n"
    )


def render_article_hub(section_key: str, hero_tint: str, card_accent: str, catalog: dict[str, Any]) -> str:
    sec = catalog[section_key]
    total_count = sum(len(g["items"]) for g in sec["groups"])
    sections_html: list[str] = []

    for group in sec["groups"]:
        grid_cls = "bw-grid" if len(group["items"]) == 1 else "bw-grid bw-grid--2"
        anchor_attr = f' id="{esc(group["anchor"])}"' if group.get("anchor") else f' id="{esc(group["id"])}"'
        cards: list[str] = []
        for item in group["items"]:
            href = md_to_url(item["file"], prefix="../")
            cards.append(
                f'      <a class="bw-card" style="--card-accent:{card_accent};" href="{esc(href)}">\n'
                "        <div>\n"
                '          <div class="bw-card__top">\n'
                f'            <span class="bw-card__badge">{esc(item["tag"])}</span>\n'
                "          </div>\n"
                f'          <div class="bw-card__title">{esc(item["title"])}</div>\n'
                f'          <p class="bw-card__desc">{esc(item["summary"])}</p>\n'
                "        </div>\n"
                '        <div class="bw-card__foot"><span>記事を読む</span><span class="bw-card__arrow" aria-hidden="true">→</span></div>\n'
                "      </a>"
            )
        sections_html.append(
            f'  <section class="bw-section"{anchor_attr}>\n'
            '    <div class="bw-section__head">\n'
            f'      <h2 class="bw-section__title">{esc(group["title"])}</h2>\n'
            f'      <span class="bw-section__meta">{len(group["items"])}記事</span>\n'
            "    </div>\n"
            f'    <div class="{grid_cls}">\n'
            + "\n".join(cards)
            + "\n    </div>\n"
            "  </section>"
        )

    return (
        "---\n"
        f'title: {sec["title"]}\n'
        "hide:\n"
        "  - navigation\n"
        "  - toc\n"
        "---\n\n"
        f"{AUTO_HEADER}\n"
        '<div class="bw-hub">\n'
        f'  <section class="bw-hero bw-hero--{hero_tint}">\n'
        '    <div class="bw-hero__body">\n'
        f'      <span class="bw-eyebrow" style="color:{card_accent};">{esc(sec["eyebrow"])}</span>\n'
        f'      <h1>{esc(sec["title"])}（{total_count}記事）</h1>\n'
        f'      <p>{esc(sec["description"])}</p>\n'
        "    </div>\n"
        "  </section>\n\n"
        + "\n\n".join(sections_html)
        + "\n</div>\n"
    )


def render_tech_history_hub(catalog: dict[str, Any]) -> str:
    th = catalog["tech_history"]
    tl = catalog["timeline"]
    totals = compute_totals(catalog)
    start_y, end_y = tl["start_year"], tl["end_year"]

    milestones_html = "\n".join(
        f'              <div class="bw-tl-milestone" style="left:{pct(m["year"], start_y, end_y):.2f}%;">'
        f'<span class="bw-tl-milestone__name">{esc(m["label"])}</span>'
        f'<span class="bw-tl-milestone__year">{m["year"]}</span>'
        f'<span class="bw-tl-pin" aria-hidden="true"></span>'
        f"</div>"
        for m in tl["milestones"]
    )
    guides_html = "\n".join(
        f'            <span class="bw-tl-guide" style="left:{pct(m["year"], start_y, end_y):.2f}%;"></span>'
        for m in tl["milestones"]
    )
    decades_html = "\n".join(
        f'              <span class="bw-tl-decade" style="left:{pct(d["year"], start_y, end_y):.2f}%;">{esc(d["label"])}</span>'
        for d in tl["decades"]
    )

    lanes_html: list[str] = []
    domain_cards_html: list[str] = []

    for domain in th["domains"]:
        tint = domain["tint"]
        tracks_html: list[str] = []
        cards_html: list[str] = []

        for s in domain["series"]:
            href = md_to_url(s["index_file"], prefix="../")
            count_text = format_series_count(s["episodes"], s["comics"])
            left = pct(s["start_year"], start_y, end_y)
            width = max(pct(s["end_year"], start_y, end_y) - left, 18.0)
            bar_cls = "bw-tl-bar bw-tl-bar--ongoing" if s.get("ongoing") else "bw-tl-bar"

            dots_html = ""
            span = max(s["end_year"] - s["start_year"], 1)
            for dy in s.get("dots", []):
                rel = ((dy - s["start_year"]) / span) * 100.0
                if 7.0 <= rel <= 93.0:
                    dots_html += f'<span class="bw-tl-dot" style="left:{rel:.1f}%;" aria-hidden="true"></span>'

            tracks_html.append(
                '              <div class="bw-tl-track">\n'
                f'                <a class="{bar_cls}" href="{esc(href)}" '
                f'style="left:{left:.2f}%;width:{width:.2f}%;" '
                f'title="{esc(s["title"])}（{esc(s["era_label"])}・{esc(count_text)}）">\n'
                f'                  <span class="bw-tl-bar__name">{esc(s["short_title"])}</span>\n'
                f'                  <span class="bw-tl-bar__meta">{esc(s["era_label"])} / {esc(count_text)}</span>\n'
                f"                  {dots_html}\n"
                "                </a>\n"
                "              </div>"
            )

            cards_html.append(
                f'        <a class="bw-card bw-card--{tint}" href="{esc(href)}">\n'
                "          <div>\n"
                '            <div class="bw-card__top">\n'
                f'              <span class="bw-card__eyebrow">{esc(s["era_label"])}</span>\n'
                f'              <span class="bw-card__badge">{esc(count_text)}</span>\n'
                "            </div>\n"
                f'            <div class="bw-card__title">{esc(s["title"])}</div>\n'
                f'            <p class="bw-card__desc">{esc(s["summary"])}</p>\n'
                "          </div>\n"
                '          <div class="bw-card__foot"><span>連載目次へ</span><span class="bw-card__arrow" aria-hidden="true">→</span></div>\n'
                "        </a>"
            )

        lanes_html.append(
            f'          <div class="bw-tl-lane bw-tl-lane--{tint}">\n'
            '            <div class="bw-tl-lane__head">\n'
            f'              <span class="bw-tl-lane__title">{esc(domain["name"])}</span>\n'
            f'              <span class="bw-tl-lane__count">{len(domain["series"])}連載</span>\n'
            "            </div>\n"
            '            <div class="bw-tl-lane__tracks">\n'
            + "\n".join(tracks_html)
            + "\n            </div>\n"
            "          </div>"
        )

        grid_cls = "bw-grid bw-grid--3" if len(domain["series"]) >= 3 else ("bw-grid bw-grid--2" if len(domain["series"]) == 2 else "bw-grid")
        domain_cards_html.append(
            f'    <div class="bw-section" id="{esc(domain["id"])}">\n'
            '      <div class="bw-domain-head">\n'
            f'        <span class="bw-domain-tag bw-domain-tag--{tint}">{esc(domain["eyebrow"])}</span>\n'
            f'        <h3 class="bw-section__title">{esc(domain["name"])}</h3>\n'
            f'        <span class="bw-section__meta">（{len(domain["series"])}連載）</span>\n'
            "      </div>\n"
            f'      <div class="{grid_cls}">\n'
            + "\n".join(cards_html)
            + "\n      </div>\n"
            "    </div>"
        )

    return (
        "---\n"
        f'title: {th["title"]}\n'
        "hide:\n"
        "  - navigation\n"
        "  - toc\n"
        "---\n\n"
        f"{AUTO_HEADER}\n"
        '<div class="bw-hub bw-history-hub">\n'
        '  <section class="bw-hero bw-hero--sky">\n'
        '    <div class="bw-hero__body">\n'
        f'      <span class="bw-eyebrow" style="color:var(--bw-sky-fg);">{esc(th["eyebrow"])}</span>\n'
        f'      <h1>{esc(th["title"])}（全{totals["series"]}連載・本編{totals["episodes"]}回・コミック{totals["comics"]}本）</h1>\n'
        f'      <p>{esc(th["description"])}</p>\n'
        "    </div>\n"
        "  </section>\n\n"
        '  <section class="bw-section bw-timeline-section" id="timeline">\n'
        '    <div class="bw-timeline-box">\n'
        '      <div class="bw-section__head">\n'
        "        <div>\n"
        '          <span class="bw-eyebrow">TIMELINE CHART</span>\n'
        '          <h2 class="bw-section__title">年代別タイムライン<span class="bw-nowrap">（1950s–現在）</span></h2>\n'
        "        </div>\n"
        '        <span class="bw-timeline-hint">横にスクロールできます →</span>\n'
        "      </div>\n"
        '      <div class="bw-timeline-scroll">\n'
        '        <div class="bw-timeline-canvas">\n'
        '          <div class="bw-tl-header">\n'
        '            <div class="bw-tl-corner">領域 ＼ 年代</div>\n'
        '            <div class="bw-tl-axis-wrap">\n'
        '              <div class="bw-tl-milestones">\n'
        f"{milestones_html}\n"
        "              </div>\n"
        '              <div class="bw-tl-axis">\n'
        f"{decades_html}\n"
        "              </div>\n"
        "            </div>\n"
        "          </div>\n"
        '          <div class="bw-tl-lanes">\n'
        '            <div class="bw-tl-guides" aria-hidden="true">\n'
        f"{guides_html}\n"
        "            </div>\n"
        + "\n".join(lanes_html)
        + "\n          </div>\n"
        "        </div>\n"
        "      </div>\n"
        '      <div class="bw-timeline-legend">\n'
        "        <span>各バーをクリックすると、該当連載の目次ページへ直接移動します。右端が矢印形のバーは現在（2026年時点）まで扱う連載です。</span>\n"
        "      </div>\n"
        "    </div>\n"
        "  </section>\n\n"
        '  <section class="bw-section bw-domains-section" id="domains">\n'
        '    <div class="bw-section__head">\n'
        '      <h2 class="bw-section__title">5つの領域から連載を選ぶ</h2>\n'
        f'      <span class="bw-section__meta">全{totals["series"]}連載（本編{totals["episodes"]}回・コミック{totals["comics"]}本）</span>\n'
        "    </div>\n"
        + "\n\n".join(domain_cards_html)
        + "\n  </section>\n"
        "</div>\n"
    )


def extract_nav_files(node: Any) -> list[str]:
    files: list[str] = []
    if isinstance(node, str):
        if node.endswith(".md"):
            files.append(node)
    elif isinstance(node, list):
        for item in node:
            files.extend(extract_nav_files(item))
    elif isinstance(node, dict):
        for value in node.values():
            files.extend(extract_nav_files(value))
    return files


def extract_series_nav_counts(mkdocs_cfg: dict[str, Any]) -> dict[str, dict[str, int | str]]:
    """mkdocs.yml の「コンピュータ技術史」配下から各連載の実ファイル数（本編・コミック）を集計する。"""
    result: dict[str, dict[str, int | str]] = {}
    for top in mkdocs_cfg.get("nav", []):
        if not isinstance(top, dict) or "コンピュータ技術史" not in top:
            continue
        for domain_entry in top["コンピュータ技術史"]:
            if not isinstance(domain_entry, dict):
                continue
            for _domain_name, series_list in domain_entry.items():
                if not isinstance(series_list, list):
                    continue
                for series_entry in series_list:
                    if not isinstance(series_entry, dict):
                        continue
                    for series_title, items in series_entry.items():
                        files = extract_nav_files(items)
                        if not files:
                            continue
                        index_file = files[0]
                        comics = sum(1 for f in files[1:] if f.endswith("-comic.md"))
                        episodes = len(files) - 1 - comics
                        result[series_title] = {
                            "index_file": index_file,
                            "episodes": episodes,
                            "comics": comics,
                        }
    return result


def generate_all(catalog: dict[str, Any]) -> dict[Path, str]:
    return {
        HUB_FILES["home"]: render_home(catalog),
        HUB_FILES["statistics"]: render_article_hub("statistics", "lavender", "var(--bw-lavender-fg)", catalog),
        HUB_FILES["data_science"]: render_article_hub("data_science", "mint", "var(--bw-mint-fg)", catalog),
        HUB_FILES["tech_history"]: render_tech_history_hub(catalog),
    }


def validate(catalog: dict[str, Any], rendered: dict[Path, str]) -> list[str]:
    errors: list[str] = []
    mkdocs_cfg = yaml.safe_load(MKDOCS_PATH.read_text(encoding="utf-8"))
    nav_files = set(extract_nav_files(mkdocs_cfg.get("nav", [])))

    # 1. カタログ記載ファイルの存在と nav 登録確認
    catalog_non_history: set[str] = set()
    for section_key in ("statistics", "data_science"):
        for group in catalog[section_key]["groups"]:
            for item in group["items"]:
                f = item["file"]
                catalog_non_history.add(f)
                if not (DOCS_DIR / f).exists():
                    errors.append(f"Missing doc file referenced in catalog.yml: docs/{f}")
                if f not in nav_files:
                    errors.append(f"Catalog file missing from mkdocs.yml nav: {f}")

    # 2. 技術史連載の index_file・本編数・コミック数の厳密一致
    nav_series = extract_series_nav_counts(mkdocs_cfg)
    catalog_series_titles: set[str] = set()
    for domain in catalog["tech_history"]["domains"]:
        for s in domain["series"]:
            title = s["nav_title"]
            catalog_series_titles.add(title)
            if not (DOCS_DIR / s["index_file"]).exists():
                errors.append(f"Missing series index file: docs/{s['index_file']}")
            if title not in nav_series:
                errors.append(f"Series missing from mkdocs.yml nav: {title}")
                continue
            actual = nav_series[title]
            if actual["index_file"] != s["index_file"]:
                errors.append(f"Series index mismatch for {title}: catalog={s['index_file']} vs nav={actual['index_file']}")
            if actual["episodes"] != s["episodes"]:
                errors.append(f"Episode count mismatch for {title}: catalog={s['episodes']} vs nav={actual['episodes']}")
            if actual["comics"] != s["comics"]:
                errors.append(f"Comic count mismatch for {title}: catalog={s['comics']} vs nav={actual['comics']}")

    for extra_series in set(nav_series.keys()) - catalog_series_titles:
        errors.append(f"Series in mkdocs.yml nav missing from catalog.yml: {extra_series}")

    # 3. 統計・DS 側の nav 漏れ確認
    hub_rel = {p.relative_to(DOCS_DIR).as_posix() for p in HUB_FILES.values()}
    history_nav_files: set[str] = set()
    for top in mkdocs_cfg.get("nav", []):
        if isinstance(top, dict) and "コンピュータ技術史" in top:
            history_nav_files = set(extract_nav_files(top["コンピュータ技術史"]))
    expected_non_history = nav_files - hub_rel - history_nav_files
    for missing in sorted(expected_non_history - catalog_non_history):
        errors.append(f"Non-history nav page missing from catalog.yml: {missing}")

    # 4. 生成済みハブのドリフト & 表記統一（「漫画」禁止）チェック
    for path, expected_content in rendered.items():
        if "漫画" in expected_content:
            errors.append(f"Disallowed wording '漫画' found in generated output for {path}")
        if not path.exists():
            errors.append(f"Generated hub file does not exist: {path}")
        elif path.read_text(encoding="utf-8") != expected_content:
            errors.append(f"Hub file is out of sync with data/catalog.yml: {path.relative_to(ROOT)}")

    return errors


def verify_built_site() -> list[str]:
    """ビルド済み site/ ディレクトリの全URL・ハブ内リンク・sitemap.xml・レガシーアンカーを検証する。"""
    errors: list[str] = []
    if not SITE_DIR.exists():
        return ["site/ directory does not exist. Run `mkdocs build` first."]

    mkdocs_cfg = yaml.safe_load(MKDOCS_PATH.read_text(encoding="utf-8"))
    nav_files = extract_nav_files(mkdocs_cfg.get("nav", []))

    # 1. 全 nav ページの HTML 出力確認
    expected_urls: set[str] = set()
    site_url = mkdocs_cfg.get("site_url", "").rstrip("/") + "/"
    for md_file in nav_files:
        rel_url = md_to_url(md_file)
        rel_path = "index.html" if rel_url == "./" else f"{rel_url}index.html"
        if not (SITE_DIR / rel_path).exists():
            errors.append(f"Built HTML missing for {md_file}: site/{rel_path}")
        expected_urls.add(site_url if rel_url == "./" else urljoin(site_url, rel_url))

    # 2. sitemap.xml 出力確認
    sitemap_path = SITE_DIR / "sitemap.xml"
    if not sitemap_path.exists():
        errors.append("site/sitemap.xml is missing.")
    else:
        tree = ET.parse(sitemap_path)
        locs = {
            elem.text.strip()
            for elem in tree.iter()
            if elem.tag.endswith("loc") and elem.text
        }
        if not locs:
            errors.append("site/sitemap.xml contains 0 URLs.")
        missing_in_sitemap = expected_urls - locs
        for url in sorted(missing_in_sitemap):
            errors.append(f"URL missing from sitemap.xml: {url}")

    # 3. ホームの既存固定ID保持確認 (#tech-history, #statistics, #data-science, #practice)
    home_html = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    for anchor in ("tech-history", "statistics", "data-science", "practice"):
        if f'id="{anchor}"' not in home_html:
            errors.append(f'Legacy anchor id="{anchor}" missing from site/index.html')

    # 4. 4つのハブ内の相対リンク実在確認 & 「漫画」表記チェック
    hub_pages = [
        ("index.html", ""),
        ("statistics/index.html", "statistics/"),
        ("data-science/index.html", "data-science/"),
        ("tech-history/index.html", "tech-history/"),
    ]
    href_re = re.compile(r'class="bw-(?:card|tl-bar|teaser__row|pill-btn)[^"]*"[^>]*href="([^"]+)"|href="([^"]+)"[^>]*class="bw-(?:card|tl-bar|teaser__row|pill-btn)')
    for html_rel, base_url in hub_pages:
        content = (SITE_DIR / html_rel).read_text(encoding="utf-8")
        if "漫画" in content:
            errors.append(f"Disallowed wording '漫画' found in site/{html_rel}")
        for m in href_re.finditer(content):
            href = m.group(1) or m.group(2)
            if href.startswith(("http://", "https://", "#")):
                continue
            resolved = urljoin(f"https://example.invalid/{base_url}", href)
            path_part = resolved.split("#", 1)[0].removeprefix("https://example.invalid/")
            target_file = SITE_DIR / (f"{path_part}index.html" if path_part.endswith("/") or path_part == "" else path_part)
            if not target_file.exists():
                errors.append(f"Broken hub link in site/{html_rel}: href={href} -> missing {target_file.relative_to(ROOT)}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or validate Bearworks Docs hub pages.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="Write generated hub Markdown files.")
    group.add_argument("--check", action="store_true", help="Validate catalog, mkdocs.yml, and hub files.")
    group.add_argument("--verify-site", action="store_true", help="Validate catalog, hub files, and built site/ output.")
    args = parser.parse_args()

    catalog = yaml.safe_load(CATALOG_PATH.read_text(encoding="utf-8"))
    rendered = generate_all(catalog)

    if args.write:
        for path, content in rendered.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"Wrote {path.relative_to(ROOT)}")

    errors = validate(catalog, rendered)
    if args.verify_site:
        errors.extend(verify_built_site())

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    totals = compute_totals(catalog)
    suffix = " + built site/ & sitemap.xml" if args.verify_site else ""
    print(
        f"OK: catalog verified ({totals['stats']} stats, {totals['ds']} ds, "
        f"{totals['domains']} domains / {totals['series']} series / "
        f"{totals['episodes']} episodes + {totals['comics']} comics{suffix})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
