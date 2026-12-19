"""Tests for shared page assets, lazy-loaded panels, and template uniformity (#20632)."""

import shutil
import subprocess
from pathlib import Path

import yaml

from dismech.page_assets import TEMPLATE_ASSETS, write_page_assets
from dismech.render import (
    DEEP_RESEARCH_PROVIDERS,
    _compact_html_whitespace,
    _get_shared_env,
    render_comorbidity,
    render_disorder,
    render_grouping,
)

TEMPLATE_DIR = Path(__file__).resolve().parents[1] / "src" / "dismech" / "templates"


def _write_disorder(path: Path, data: dict) -> None:
    path.write_text(yaml.safe_dump(data, sort_keys=False))


def test_render_disorder_writes_shared_external_assets(tmp_path: Path) -> None:
    """Standard pages/disorders outputs share pages/assets/{css,js} files."""
    disorder_path = tmp_path / "Example_Disorder.yaml"
    output_path = tmp_path / "pages" / "disorders" / "Example_Disorder.html"
    _write_disorder(
        disorder_path,
        {
            "name": "Example Disorder",
            "pathophysiology": [
                {"name": "Initial Injury", "downstream": [{"target": "Inflammation"}]}
            ],
            "phenotypes": [{"name": "Inflammation"}],
        },
    )

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()
    assets_dir = tmp_path / "pages" / "assets"

    for name in ("disorder.css", "pathograph.js", "disorder.js"):
        asset_path = assets_dir / name
        assert asset_path.is_file(), f"missing shared asset {name}"
        assert asset_path.stat().st_size > 1000
        assert f"../assets/{name}?v=" in html

    # Shared CSS/JS should not be duplicated inline inside the disorder page.
    assert "var NODE_SHAPES =" not in html
    assert "function toggleYaml()" not in html
    assert "function hashQuestion(" not in html


def test_render_disorder_outside_disorders_dir_uses_sibling_assets(
    tmp_path: Path,
) -> None:
    """Standalone renders place assets in a sibling folder rather than escaping."""
    disorder_path = tmp_path / "Standalone.yaml"
    output_path = tmp_path / "Standalone.html"
    _write_disorder(disorder_path, {"name": "Standalone Disorder"})

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()

    assert 'href="assets/disorder.css?v=' in html
    assert 'src="assets/pathograph.js?v=' in html
    assert 'src="assets/disorder.js?v=' in html
    assert (tmp_path / "assets" / "disorder.css").is_file()
    assert (tmp_path / "assets" / "pathograph.js").is_file()
    assert (tmp_path / "assets" / "disorder.js").is_file()


def test_source_yaml_is_lazy_loaded_and_keeps_revision_and_loinc_notice(
    tmp_path: Path,
) -> None:
    """Source YAML is fetched on click while preserving revision stamp and LOINC notice."""
    disorder_path = tmp_path / "Loinc_Test.yaml"
    output_path = tmp_path / "pages" / "disorders" / "Loinc_Test.html"
    sentinel = "unique-yaml-comment-sentinel-never-inlined"
    disorder_path.write_text(
        f"# {sentinel}\n"
        + yaml.safe_dump(
            {
                "name": "LOINC Test Disorder",
                "biochemical": [
                    {
                        "name": "Serum Potassium",
                        "biomarker_term": {
                            "preferred_term": "Potassium",
                            "term": {"id": "LOINC:2823-3", "label": "Potassium"},
                        },
                    }
                ],
            },
            sort_keys=False,
        )
    )

    render_disorder(disorder_path, output_path=output_path)
    html = output_path.read_text()

    assert sentinel not in html
    assert 'id="yamlContent"' in html
    assert 'data-yaml-url="../../kb/disorders/Loinc_Test.yaml"' in html
    assert (
        'data-yaml-fallback-url="https://raw.githubusercontent.com/'
        'monarch-initiative/dismech/main/kb/disorders/Loinc_Test.yaml"'
    ) in html
    assert '"yamlRevision":' in html
    assert "Regenstrief Institute" in html


def test_compact_html_whitespace_preserves_pre_script_and_preline_text() -> None:
    """Tag indentation and blank lines collapse without touching raw or pre-line text."""
    raw = (
        "<div>\n"
        "\n\n"
        "        <p class=\"research-review-text\">First paragraph.\n"
        "\n"
        "Second paragraph.</p>\n"
        "\n\n"
        "        <pre>  keep\n\n  indent  </pre>\n"
        "        <script>\n"
        "            var x = 1;\n"
        "\n"
        "            var y = 2;\n"
        "        </script>\n"
        "</div>\n"
    )
    compacted = _compact_html_whitespace(raw)

    assert "First paragraph.\n\nSecond paragraph." in compacted
    assert "<pre>  keep\n\n  indent  </pre>" in compacted
    assert "            var x = 1;\n\n            var y = 2;" in compacted
    assert "        <p " not in compacted
    assert "<div>\n\n" not in compacted


def test_every_full_page_template_uses_external_assets_without_inline_style_or_yaml() -> (
    None
):
    """All full-page templates follow the same external-asset and lazy-YAML contract."""
    full_page_templates = sorted(
        p.name for p in TEMPLATE_DIR.glob("*.html.j2") if not p.name.startswith("_")
    )
    assert set(full_page_templates) == set(TEMPLATE_ASSETS), (
        "TEMPLATE_ASSETS must cover every full-page template in src/dismech/templates/"
    )

    for name in full_page_templates:
        text = (TEMPLATE_DIR / name).read_text(encoding="utf-8")
        assert "<style" not in text, (
            f"{name} contains an inline <style> block; move styles to _{name.removesuffix('.html.j2')}.css.j2"
        )
        assert "{{ yaml_content }}" not in text, (
            f"{name} inlines raw yaml_content; lazy-load YAML via data-yaml-url instead"
        )
        for asset_filename, asset_template in TEMPLATE_ASSETS[name]:
            assert (TEMPLATE_DIR / asset_template).is_file(), (
                f"missing asset template {asset_template} for {name}"
            )
            assert asset_filename in text, (
                f"{name} does not reference its registered asset {asset_filename}"
            )


def test_all_registered_page_assets_render_and_js_parses_cleanly(
    tmp_path: Path,
) -> None:
    """Every registered CSS/JS asset template renders cleanly and all JS parses."""
    env = _get_shared_env(str(TEMPLATE_DIR))
    out_page = tmp_path / "pages" / "disorders" / "probe.html"
    all_specs = [
        spec for specs in TEMPLATE_ASSETS.values() for spec in specs
    ]
    _, versions = write_page_assets(
        out_page,
        all_specs,
        env=env,
        context={"provider_registry": DEEP_RESEARCH_PROVIDERS},
    )
    assets_dir = tmp_path / "pages" / "assets"
    assert len(versions) == len(all_specs)
    node = shutil.which("node")
    for filename, _ in all_specs:
        asset_path = assets_dir / filename
        assert asset_path.is_file()
        assert asset_path.stat().st_size > 100
        if filename.endswith(".js") and node:
            subprocess.run([node, "--check", str(asset_path)], check=True)


def test_comorbidity_and_grouping_pages_lazy_load_yaml(tmp_path: Path) -> None:
    """Comorbidity and grouping pages lazy-load source YAML like disorder pages."""
    com_sentinel = "unique-comorbidity-yaml-sentinel"
    com_path = tmp_path / "kb" / "comorbidities" / "Example_Pair.yaml"
    com_path.parent.mkdir(parents=True)
    com_path.write_text(
        f"# {com_sentinel}\n"
        + yaml.safe_dump(
            {
                "name": "Example Pair",
                "disease_a": {"slug": "Asthma"},
                "disease_b": {"slug": "Eczema"},
                "directionality": "BIDIRECTIONAL",
                "mechanisms": [],
            },
            sort_keys=False,
        )
    )
    com_out = tmp_path / "pages" / "comorbidities" / "Example_Pair.html"
    render_comorbidity(com_path, output_path=com_out)
    com_html = com_out.read_text()
    assert com_sentinel not in com_html
    assert 'data-yaml-url="../../kb/comorbidities/Example_Pair.yaml"' in com_html
    assert "../assets/comorbidity.css?v=" in com_html
    assert "../assets/comorbidity.js?v=" in com_html

    grp_sentinel = "unique-grouping-yaml-sentinel"
    grp_path = tmp_path / "kb" / "groupings" / "Example_Group.yaml"
    grp_path.parent.mkdir(parents=True)
    grp_path.write_text(
        f"# {grp_sentinel}\n"
        + yaml.safe_dump(
            {
                "name": "Example Group",
                "description": "Test grouping.",
                "grouping_basis": "MECHANISTIC",
                "members": [],
            },
            sort_keys=False,
        )
    )
    grp_out = tmp_path / "pages" / "groupings" / "Example_Group.html"
    render_grouping(grp_path, output_path=grp_out, disorders_dir=tmp_path / "kb" / "disorders")
    grp_html = grp_out.read_text()
    assert grp_sentinel not in grp_html
    assert 'data-yaml-url="../../kb/groupings/Example_Group.yaml"' in grp_html
    assert "../assets/grouping.css?v=" in grp_html
    assert "../assets/grouping.js?v=" in grp_html
