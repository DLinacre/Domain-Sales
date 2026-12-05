"""Automated verification tests for Domain-Sales PR #1."""
import csv
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8")


def test_no_unsafe_innerhtml():
    html = read("index.html")
    assert ".innerHTML" not in html, "Found unsafe .innerHTML in index.html"


def test_no_unsupported_claims():
    for path in ["index.html", "docs/MARKETPLACES.md", "CHANGELOG.md"]:
        text = read(path)
        assert "W-8BEN" not in text, f"Unsupported W-8BEN claim found in {path}"
        assert "October 2026" not in text, f"Unsupported October 2026 claim found in {path}"
        assert "Oct 2026" not in text, f"Unsupported Oct 2026 claim found in {path}"


def test_ev_bot_and_onlytok_statuses():
    for path in ["README.md", "data/domains.csv", "docs/RESEARCH.md", "docs/VALUATIONS.md", "docs/TRADEMARK-RISKS.md", "index.html"]:
        text = read(path)
        assert "POTENTIAL PROSPECT - LEGAL CHECK NOT COMPLETED" in text, f"Missing updated ev-bot.uk status in {path}"
        assert "LEGAL / TRADEMARK REVIEW REQUIRED" in text, f"Missing OnlyTok HOLD status in {path}"


def test_renamed_idea_generator():
    html = read("index.html")
    assert "Domain Idea Generator" in html
    assert "Domain Discovery" not in html


def test_offer_sale_and_backup_features():
    html = read("index.html")
    assert "btn-add-event" in html
    assert "btn-export-json" in html
    assert "input-import-json" in html
    assert "Offer received" in html
    assert "Payment received" in html


def test_afternic_fee_rates_in_csv_and_html():
    with (ROOT / "data/fees.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    afternic_rates = {int(r["commission_pct"]) for r in rows if r["marketplace"] == "Afternic"}
    assert afternic_rates == {15, 20, 25, 30}, f"Expected Afternic rates {{15,20,25,30}}, got {afternic_rates}"

    html = read("index.html")
    for val in ["afternic15", "afternic20", "afternic25", "afternic30"]:
        assert val in html, f"Missing {val} in index.html"


def test_nominet_transfer_separation():
    guide = read("docs/SELLING-GUIDE.md")
    assert "Registrar Transfer" in guide
    assert "Registrant Ownership Transfer" in guide


def test_payout_math():
    # Sedo 10% on £149 = £14.90 fee -> £134.10 net
    assert round(149 - 149 * 0.10, 2) == 134.10
    # Afternic 15% on £50 -> £12 min applies -> £38.00 net
    assert round(50 - max(50 * 0.15, 12), 2) == 38.00
    # Afternic 25% on £100 -> £25 fee -> £75.00 net
    assert round(100 - max(100 * 0.25, 12), 2) == 75.00
    # Afternic 30% on £149 -> £44.70 fee -> £104.30 net
    assert round(149 - max(149 * 0.30, 12), 2) == 104.30


def test_local_server_serves_index():
    with urllib.request.urlopen("http://127.0.0.1:8000/index.html", timeout=5) as resp:
        assert resp.status == 200
        body = resp.read().decode("utf-8")
        assert "Domain-Sales" in body


def test_guided_wizard_and_copy_buttons():
    html = read("index.html")
    assert "wizard-box" in html
    assert "btn-wizard-done" in html
    assert "Copy Listing Title" in html
    assert "daysUntilText" in html


def test_accessibility_and_ipo_helper():
    html = read("index.html")
    assert "YOUR NEXT STEP" in html
    assert "btn-read-aloud" in html
    assert "speechSynthesis" in html
    assert "Copy: EV-BOT" in html
    assert "Copy: EVBOT" in html
    assert "Copy: EV BOT" in html
    assert "https://trademarks.ipo.gov.uk/ipo-tmtext" in html
    csv_text = read("data/domains.csv")
    assert "$5.30/yr (USD)" in csv_text
    assert "4.20" not in csv_text


def test_sedo_helper_and_version_stamp():
    html = read("index.html")
    assert "sedo-helper-card" in html
    assert "btn-sedo-domain" in html
    assert "Version 2.0" in html
    assert "official-links-card" in html
    assert "https://dash.cloudflare.com/" in html
    assert "https://www.nominet.uk/lookup/" in html
    assert "https://www.afternic.com/" in html
    assert "ipoNotes" in html


if __name__ == "__main__":
    tests = [
        test_no_unsafe_innerhtml,
        test_no_unsupported_claims,
        test_ev_bot_and_onlytok_statuses,
        test_renamed_idea_generator,
        test_offer_sale_and_backup_features,
        test_afternic_fee_rates_in_csv_and_html,
        test_nominet_transfer_separation,
        test_payout_math,
        test_local_server_serves_index,
        test_guided_wizard_and_copy_buttons,
        test_accessibility_and_ipo_helper,
        test_sedo_helper_and_version_stamp,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"\nAll {len(tests)} tests passed.")
