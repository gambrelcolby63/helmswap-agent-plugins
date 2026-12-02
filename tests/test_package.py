"""Static checks for the HelmSwap agent plugin package. No network calls."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "helmswap"


def load(path):
    return json.loads(pathlib.Path(path).read_text())


def test_all_json_parses():
    for p in ROOT.rglob("*.json"):
        if ".git" in p.parts:
            continue
        load(p)


def test_names_and_versions_match():
    manifests = [
        PLUGIN / "plugin.json",
        PLUGIN / ".claude-plugin" / "plugin.json",
        PLUGIN / ".cursor-plugin" / "plugin.json",
    ]
    for m in manifests:
        d = load(m)
        assert d["name"] == "helmswap", m
        assert d["version"] == "1.1.0", m
    assert load(PLUGIN / "openclaw.plugin.json")["id"] == "helmswap"
    for mk in (ROOT / ".claude-plugin" / "marketplace.json", ROOT / ".cursor-plugin" / "marketplace.json"):
        d = load(mk)
        assert d["plugins"][0]["source"] == "./plugins/helmswap"
        assert (ROOT / d["plugins"][0]["source"]).is_dir()


def test_mcp_urls():
    assert load(PLUGIN / "mcp.json")["mcpServers"]["helmswap"]["url"] == "https://helmswap.com/mcp"
    assert load(PLUGIN / ".mcp.json")["mcpServers"]["helmswap"]["url"] == "https://helmswap.com/mcp"


def test_no_secrets_in_config():
    for p in PLUGIN.rglob("*"):
        if p.is_file() and p.suffix in {".json", ".md"}:
            text = p.read_text()
            assert not re.search(r"hsk_[A-Za-z0-9]{8,}", text), p
            assert "private key:" not in text.lower(), p


def test_skills_have_frontmatter():
    skills = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    assert [s.parent.name for s in skills] == ["helm-score", "safe-swap-handoff", "swap-quote", "trending-tokens"]
    for s in skills:
        text = s.read_text()
        m = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", text)
        assert m, s
        assert m.group(1) == s.parent.name


def test_public_copy_has_no_fee_percent_or_comparisons():
    banned = [r"\bbps\b.*\d", r"\d+(\.\d+)?\s*%", r"\bbetter than\b", r"\bcheaper\b", r"\bbest\b"]
    for p in [PLUGIN / "README.md", PLUGIN / "AGENTS.md", *PLUGIN.glob("skills/*/SKILL.md")]:
        for line in p.read_text().splitlines():
            for pat in banned:
                assert not re.search(pat, line, re.I), (p, line)


def test_non_custodial_statement_present():
    text = (PLUGIN / "README.md").read_text().lower()
    assert "non-custodial" in text and "sign" in text


def test_documents_full_v130_toolset():
    tools = [
        "get_trending_tokens", "get_helm_score", "helm_check_and_quote", "lookup_token", "list_chains",
        "get_quote", "build_swap", "prepare_order", "helm_rescue_quote",
        "list_base_yield_vaults", "build_base_yield_zap", "list_base_loan_positions", "build_base_close_position",
        "get_swap_quote", "build_swap_transaction",
    ]
    for doc in (PLUGIN / "README.md", ROOT / "README.md", PLUGIN / "AGENTS.md"):
        text = doc.read_text()
        for t in tools:
            assert f"`{t}`" in text, (doc, t)
    assert "https://helmswap.com/t/<chain>/<address>" in (PLUGIN / "skills" / "trending-tokens" / "SKILL.md").read_text()


def test_versions_consistent_across_manifests():
    versions = {load(PLUGIN / "openclaw.plugin.json")["version"]}
    for mk in (ROOT / ".claude-plugin" / "marketplace.json", ROOT / ".cursor-plugin" / "marketplace.json"):
        d = load(mk)
        versions.add(d["metadata"]["version"])
        versions.add(d["plugins"][0]["version"])
    assert versions == {"1.1.0"}


def test_no_safety_labels_in_public_copy():
    for p in [PLUGIN / "README.md", PLUGIN / "AGENTS.md", *PLUGIN.glob("skills/*/SKILL.md")]:
        for line in p.read_text().splitlines():
            if re.search(r"\b(safe|scam)\b", line, re.I) and "safe-swap-handoff" not in line:
                assert re.search(r"never|not a guarantee", line, re.I), (p, line)
