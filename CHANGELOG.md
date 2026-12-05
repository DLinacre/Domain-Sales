# Changelog

## 2026-12-04 (PR #1 Review Updates)
- Corrected Afternic commissions to 15% (qualifying GoDaddy aftermarket NS), 20% (GoDaddy NS + 5% Boost), 25% (other NS), and 30% (other NS + 5% Boost), and recalculated all net proceeds tables.
- Verified Sedo minimum fees and payout claims using official Sedo/Afternic sources; removed unsupported specific tax-form and date claims.
- Separated Nominet Registrar Transfers (IPS Tag / TAC from 9 Feb 2027, £0 at Fasthosts) from Registrant Ownership Transfers (£10 + VAT = £12, buyer-paid option).
- Removed all unsafe `innerHTML` usage in `index.html` (replaced with safe DOM construction using `textContent`).
- Added Offer, Negotiation, Sale & Payment recording plus JSON Export/Import backups in `index.html`.
- Renamed "Domain Discovery" to "Domain Idea Generator".
- Updated `ev-bot.uk` to `POTENTIAL PROSPECT - LEGAL CHECK NOT COMPLETED`; kept all four OnlyTok domains on HOLD.
- Added automated verification test suite (`tests/test_domain_sales.py`).

## 2026-12-04 (Phase 2)
- Added zero-cost, mobile-friendly local web interface (`index.html`).
- Directly fetched and verified `https://onlytok.uk/` live website evidence in `docs/TRADEMARK-RISKS.md`.
- Added verified 2026 UK seller payout details (Sedo Adyen KYC/bank transfer, Afternic PayPal/W-8) to `docs/MARKETPLACES.md`.
- Pushed branch `arena/0b0c3192-domain-sales` to GitHub and opened Pull Request #1.

## 2026-12-04 (Phase 1)
- Audited repository (`DLinacre/Domain-Sales`), which initially contained only a 15-byte `README.md`.
- Established structured project documentation, data tables, and templates on working branch `arena/0b0c3192-domain-sales`.
- Completed initial real-world market research, trademark/UDRP risk review, and 2026 marketplace fee comparison for all five authorised domains.
- Flagged `onlytok.uk`, `onlytok.co.uk`, `onlytok.info`, and `onlytok.store` as **LEGAL / TRADEMARK REVIEW REQUIRED** (noting live site on `onlytok.uk` referencing TikTok and 18+ content).
- Assessed `ev-bot.uk` as **POSSIBLE PROSPECT** and identified registrar/expiry verification as the first user action.
