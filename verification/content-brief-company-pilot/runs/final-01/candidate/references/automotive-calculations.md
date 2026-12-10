# Automotive calculations with explicit assumptions

Read this reference **only** for source-bound charging, energy, maintenance, or finance calculations requested in a brief. Arithmetic here illustrates supplied scenarios — it is **not** personalized financial advice, licensed electrical design, or a guarantee of real-world running costs.

**Required inputs per calculation:** Exact vehicle/charger/contract context, source ratings and dates, explicit units (energy, power, distance/time, currency/tariff), loan contract type/principal/rate/term/fees where relevant, and efficiency/loss assumptions (supplied or marked `unknown`). Never substitute hardcoded regional loss or solar multipliers when inputs are missing.

## 1. EV and PHEV charging, energy, and solar

1. **Usable vs gross battery capacity:** Identify usable capacity $E$ (kWh) and the target state-of-charge (SOC) interval. Energy added to the battery is:
   - $B = E \times (\text{end\_soc} - \text{start\_soc})$ (valid only when capacity and SOC linearity are supplied assumptions).
   - Always state whether the source quotes **gross** or **usable** capacity; never silently swap one for the other.
2. **Active bottleneck and charge power:** Separate AC wallbox supply, vehicle onboard charger limit, DC charging curve, charger rating, and site/grid limit. Delivered average power cannot exceed the active bottleneck and tapers at higher SOC; a peak kW rating is not an average charging rate. Use a supplied measured average or explicit scenario — never invent a charging curve or efficiency factor.
3. **Efficiency losses and charging time (do not double-apply $\eta$):**
   - Given battery-added energy $B$ and supplied AC-to-battery efficiency $\eta$ ($0 < \eta \le 1$): **grid energy drawn** is $B / \eta$.
   - If supplied constant power $P$ is **grid-side input power**, estimated time is $B / (\eta P)$.
   - If supplied average power $P$ is **already battery-side power**, estimated time is $B / P$ — **do not apply $\eta$ a second time**.
   - Label constant-power times as simplified estimates; temperature, SOC taper, and auxiliary loads remain limitations.
4. **Minimum charge-current gate and connector region:** Check whether the vehicle/wallbox combination meets the minimum AC pilot/charging current needed to initiate charging (especially in variable-output solar setups) and whether the vehicle's inlet matches the target market's regional connector standard before claiming plug-and-charge compatibility.
5. **Charging and driving energy cost:**
   - Charging cost = $\sum (\text{tariff-period grid kWh} \times \text{currency/kWh}) + \text{documented time, session, or parking fees}$. Keep home and public tariffs separate.
   - Driving energy = $(\text{kWh/100 km}) \times (\text{distance} / 100)$ under stated test conditions. Never invent range figures or treat different test cycles (such as WLTP, EPA, NEDC, or CLTC) as equivalent.
6. **Solar charging limits and PHEV vs BEV framing:**
   - Solar panel peak rating (kW) is **not** daily energy yield (kWh) or sustained vehicle charging power. Estimating daily solar charging requires supplied irradiance/yield, conversion/storage losses, charging hours, and competing household loads. Without supplied daily yield, state the required energy and mark solar daily yield **`unknown`** — never claim a panel array can fully charge the vehicle.
   - Distinguish **PHEV** small-battery daily top-up feasibility from **BEV** large-battery recharge claims; never extrapolate a PHEV solar scenario to a full BEV battery.
   - Flag home wiring, breaker capacity, and charger installation suitability for qualified electrical review.

## 2. Scheduled maintenance intervals

1. **Distance-or-time whichever-comes-first rule:** When calculating scheduled maintenance costs, apply the manufacturer's **distance or time interval, whichever comes first** (low-mileage drivers still incur time-based service visits).
2. Do not extrapolate service costs beyond the published manufacturer schedule table; mark unstated intervals or wear-item prices `unknown`.

## 3. Finance arithmetic

1. **Match the exact contract basis:** Identify whether the supplied quote uses **flat interest**, **nominal annual reducing balance**, **effective annual rate (EAR)**, or another basis. Never apply flat-rate arithmetic to a reducing-balance loan, and never treat nominal and effective annual rates as interchangeable. **If the contract basis is unknown, withhold the monthly installment** instead of guessing one.
2. **Simple flat-rate loan:**
   - $\text{Financed principal} = \text{cash price} - \text{actual down payment} + \text{financed fees}$
   - $\text{Total interest} = \text{principal} \times \text{annual flat rate} \times \text{years}$
   - $\text{Total repayment} = \text{principal} + \text{total interest} + \text{other financed charges not already counted}$
   - $\text{Monthly installment} = \text{total repayment} / \text{actual installment count}$
   - State balloon/residual amounts and nonfinanced upfront fees separately, and reconcile down payment plus financed principal against total price and fees.
3. **Fixed-rate equal-period reducing-balance amortization (no balloon):**
   - $\text{Payment} = P \times r / (1 - (1 + r)^{-n})$, where $r$ is the periodic interest rate and $n$ is the payment count (if $r = 0$, $\text{Payment} = P / n$).
   - **Nominal annual rate** converts to monthly as $r = \text{annual\_rate} / 12$ (or $/ \text{periods\_per\_year}$).
   - **Effective annual rate** converts to monthly as $r = (1 + \text{annual\_rate})^{1/12} - 1$.
4. **Reciprocal verification and limits:** Verify every calculation by multiplying $\text{payment} \times n$ and reconciling principal, interest, fees, and residual against the stated total (noting rounding precision). An actual lender quotation schedule always overrides a simplified scenario where terms differ. Arithmetic never proves loan approval, affordability, guaranteed rates, or legal disclosure compliance.

## 4. Output requirements

Include for every calculation: (1) input/source/unit table, (2) explicit formula and contract basis, (3) result with appropriate precision and rounding note, (4) reciprocal check, and (5) blocked or unknown items. Missing capacity, tariff, efficiency, solar yield, loan basis, or fee terms block only the affected calculation — clearly separate **verified fact**, **scenario estimate**, and **current quotation**.
