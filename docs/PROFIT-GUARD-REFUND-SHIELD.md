# PROFIT GUARD MASTER TAB — Refund Shield (Mac, Dec 12, 2026)

Saved per Mac's order "just to save and add to repository." Target repo: apex-unified-omni-engine (local package; GitHub repo not yet created — Mac creates empty private repo, Muse pushes).

## Strategy (The Pot)
- Route Shopify payouts to Shopify Balance Card (the pot).
- Supplier cancels → instantly refund customer from pot → no chargebacks, brand elite, wait for supplier/bank reimbursement.
- Shopify Balance FDIC insured up to $250k (per paste — verify before claiming publicly); instant refunds support Chargeback Protection standing.

## Fallback (pot empty)
- Offer Store Credit + 10% Bonus instead of failing. Saves cash flow, keeps customer.

## Prompt 1 — Build the code (Antigravity)
Build `RefundShieldWidget` React component (buffer balance, pending supplier refunds, risk meter) + `refundShieldService.js` Node service using Shopify Admin GraphQL: `issueInstantRefund(orderId, amount)` checks buffer then refunds; `handleLowBalance(orderId)` returns store-credit+10% payload. Apex Dark Theme #060A13 / #1D6BFF. One-Click Refund button, Auto-Refund-from-Buffer toggle. README for module.

## Prompt 2 — Compliance policies (Antigravity)
Generate `Apex_Legal_Compliance/`: Refund_Return_Policy.md (instant refund on cancel/out-of-stock), Shipping_Policy.md, Terms_of_Service.md, Privacy_Policy.md (CCPA/GDPR). Placeholders [COMPANY NAME] / [YOUR NAME] for Mac review — never publish unreviewed.

## Honest state
- Profit Guard pricing brain built/tested in rahmaanherman-source/apex-profit-guard; automatic app shell/OAuth/server not built. Refund Shield widget/service NOT built yet — this tab is the spec + prompts.
- No refunds, toggles, or policy publishing without Mac's exact approval.
