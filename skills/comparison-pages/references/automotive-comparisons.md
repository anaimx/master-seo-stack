# Automotive comparisons and calculation safeguards

Read this reference **only** when comparing vehicles, trims, model years, powertrains, regional vehicle availability, or automotive charging and finance estimates.

**Minimum evidence required:** Exact target comparison market and date, buyer job, candidate models/model years/variants/powertrains, official national/regional model index and current spec/price captures, media/source rights, optional demand or registration data, and attributed test/reviewer claims if used.

## 1. Verify regional availability from official national listings

1. **Start from the official national distributor or brand site for the target market.** A global brand hub, press announcement, export catalog, or private import listing cannot establish current local availability or local trim specs.
2. **Separate five availability states explicitly:** `announced`, `currently sold`, `discontinued/archive`, `export only`, and `privately imported`.
3. **Guard against SPA shells and stale sitemaps:**
   - **Generic-title HTTP 200 SPA shell trap:** A vehicle URL returning HTTP 200 with a generic corporate `<title>` (such as `"AeroCar Global"`) is **`unverified / NOT CHECKED`** — it neither confirms local availability nor proves absence until verified against the official regional model index, live pricelist, or configurator.
   - **Sitemap retention trap:** Brand sitemaps frequently retain discontinued or archived model URLs; confirm active local sale against the live official regional pricelist or model index.
4. **Missing current regional evidence:** Block current-availability claims cleanly; when the user explicitly requests a historical comparison, a **clearly dated historical comparison** remains permitted if dated historical specs are supplied.

## 2. Normalize badges, powertrains, and registration records

1. **Normalize names through a reviewed alias ledger — never fuzzy name matching.** Classify cross-market models into four explicit buckets:
   - **True gap:** Model/powertrain genuinely absent from the target market's official lineup.
   - **Same name / different car:** Identical badge across markets or years with a different engine code, platform, body class, battery, or equipment — never assume spec parity from the badge alone.
   - **Different name / same car:** Rebadged vehicle sharing the same underlying platform/spec, mapped explicitly in the alias ledger.
   - **Body or series variant only:** Sedan/hatchback/trim suffix within the same model line.
2. **Apply strict registration-data guards (when registration counts are supplied):**
   - **Keep combined rows combined:** Ambiguous grouped registration rows (for example, `"Model Z / Z-Hybrid: 400"`) stay grouped — never allocate counts to an individual variant.
   - **Separate commercial fleet from retail proxies:** Do not treat commercial fleet registrations as private retail demand.
   - **Leave unreleased or future models unattributed (`null`):** Never assign historical registration rows to an unreleased or upcoming model.

## 3. Build comparable buyer-job columns and keep evidence classes separate

1. **Match every column on units, trim, powertrain, model year, market, date, source, and status.**
2. **State complete price qualifiers:** Currency, tax/fees/region (for example, on-the-road excluding insurance), and offer validity dates where supplied.
3. **Keep four evidence classes separate:** Official OEM specification, measured test result, reviewer ergonomic opinion, and current dealer claim. Any unsupported feature stays **`Unknown (not verified)`**, never absent.
4. **Compare the buyer's actual job** (seating/cargo space, charging access, operating assumptions, and evidenced constraints) with conditional best-for choices and tradeoffs — never a universal winner or unsupported safety, reliability, resale, or financial superiority. Query demand measures search interest within its provider/window only, not which vehicle is objectively better.

## 4. Charging and finance arithmetic safeguards (standalone)

Use these rules **only** for requested source-bound calculations — **never** as personalized financial advice, electrical engineering design, or guaranteed running costs.

**Inputs required:** Exact vehicle/charger/model context, source ratings and dates, energy/distance/time/tariff units, loan type/principal/rate/term/fees if relevant, and efficiency/loss assumptions supplied or explicitly stated `unknown`. Missing capacity, tariff, efficiency, loan basis, or fees **blocks the affected calculation** rather than permitting guesses.

### Charging, driving energy, and solar checks
1. **Usable vs gross battery capacity:** Identify usable battery capacity `E` (in kWh) and the state-of-charge window (`start_fraction` to `target_fraction`). Battery-added energy is `B = E × (target_fraction − start_fraction)` only when capacity and SOC linearity are suitable supplied assumptions. Always state whether quoted capacity is **gross** or **usable** — never silently substitute one for the other.
2. **Active power bottleneck and taper:** Distinguish AC supply input, vehicle onboard charger limit, DC charging curve, charger rating, and site/grid limit. Delivered average battery power cannot exceed the lowest active bottleneck and may taper; a peak kW rating is not average charge power. Use measured averages or declared scenario assumptions — never invent efficiency or charging curves.
3. **Grid energy and no double-loss:** With battery-added energy `B` and supplied AC-to-battery efficiency `η` (`0 < η <= 1`), required **grid energy** is `B / η`.
   - When `P` is constant **grid-side** power, estimated charge time is `B / (η × P)`.
   - When `P` is already average **battery-side** power, estimated charge time is `B / P` — **never apply efficiency loss `η` twice**, and explicitly state which `P` basis is used.
   - Label constant-power time as a simplified scenario estimate; cold/heat, SOC taper, and auxiliary loads remain limitations.
4. **Charging cost and driving energy:** Charging cost = sum of actual tariff-period grid kWh × currency/kWh plus documented time, session, or parking fees (separating home vs public tariffs and windows). For driving energy, use actual `kWh/100 km × distance/100` with source conditions — never invent range or treat different test cycles (such as WLTP, CLTC, and EPA) as equivalent.
5. **Solar peak rating is not daily yield:** A solar panel's peak kW rating (for example, `5 kW peak`) is **neither** daily kWh **nor** sustained EV charging power. Estimating daily available solar energy requires actual irradiance/yield/time, conversion and storage losses, and competing household loads. Without those inputs, state the vehicle's required energy and mark available solar yield **`unknown`** rather than claiming panels can charge the car. Note explicitly that electrical installation, wiring, and safety suitability require **qualified electrical review**.

### Finance arithmetic checks
6. **Identify the exact contract basis first:** Confirm whether the supplied offer uses **flat interest**, **reducing balance**, **effective annual rate**, or another contract. Never apply flat-rate math to a reducing-balance quote, and never present nominal and effective annual rates as equivalent.
7. **Simple flat-rate scenario:**
   - `financed principal = cash price − actual down payment + financed fees`
   - `interest = financed principal × annual flat rate × years`
   - `total repayment = financed principal + interest + any other financed charges`
   - `monthly installment = total repayment / installment count`
   State any **residual/balloon payment** and **non-financed fees** separately, and **reconcile `down payment + financed principal`** against the stated price and fees.
8. **Fixed-rate equal-period reducing-balance amortization (no balloon):**
   - `payment = P × r / (1 − (1 + r)^(−n))` (or `P / n` when `r = 0`), where `r` is the actual periodic rate and `n` is the payment count.
   - Converting an **effective annual rate** `r_a` to monthly uses `(1 + r_a)^(1/12) − 1`, which is distinct from dividing a **nominal annual rate** by `12` (`r_a / 12`).
   - **If the contract interest basis is unknown, withhold the monthly installment rather than guessing one.**
9. **Reciprocal check and lender-schedule override:** Verify arithmetic by multiplying `payment × installment count` and reconciling principal, interest, fees, and residual against the stated total (within disclosed rounding). A **quoted lender schedule overrides simplified math** wherever contract terms differ. Never claim loan approval, buyer affordability, guaranteed rates, or legal disclosure compliance from arithmetic alone.
10. **Calculation output format:** Return an input/source/unit table, explicit formula, suitably rounded result, reciprocal check, and sensitivity/unknowns — clearly labeling **verified fact**, **scenario estimate**, and **current quotation**.

## 5. Vehicle imagery, media rights, and implementation handoff

1. **No AI image generation for real vehicles:** Do not generate AI images of real car models or trims (generative models hallucinate grilles, badges, headlights, and trim details).
2. **Public access is not reuse permission:** Viewing an OEM press photo or configurator image online does **not** grant permission to reuse, copy, cutout, or recolor it. Verify media rights and exact variant identity separately before authorized publication.
3. **Handoff notes for downstream build:** Recommend semantic HTML `<table>` markup with mobile horizontal-overflow QA for spec tables, and keep media production, hosting, and indexing/submission as separately approved tasks. A published comparison is never proven indexed until checked separately.

## Automotive exit checks

- [ ] Regional availability verified from official national listings (global hub, stale sitemap, and generic-title HTTP 200 SPA shells kept `unverified / NOT CHECKED`, never certified available or falsely proven absent).
- [ ] Badges/powertrains normalized via alias ledger (checking the 4 buckets, especially same-name/different-car traps); combined registration rows stay combined, commercial fleet stays separate from retail, and future models stay `null`.
- [ ] All charging/finance calculations use explicit units, usable-vs-gross distinction, no double-loss, no peak-solar-as-daily-yield claims, withheld installment on unknown loan basis, reciprocal check, and verified-fact vs estimate vs quotation labels.
- [ ] No AI-generated vehicle imagery proposed; OEM media rights, semantic `<table>`/mobile QA, and publishing/indexing boundaries remain separate.
