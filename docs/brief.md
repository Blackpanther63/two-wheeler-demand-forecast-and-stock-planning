# India | Two-wheeler demand and dealer stock

Personal portfolio project using public data. No company affiliation.

**Decision** · Plan dealer replenishment for three months. Excess stock ties up cash. Shortages put sales at risk.

## Questions for the planning review

1. What are the low, central and high monthly demand estimates for India and the ten largest states?
2. How much higher or lower are registrations around Diwali after allowing for the date shift?
3. Where should dealers increase, hold or reduce stock? Does the decision change across scenarios?

## Measures

| KPI | Calculation and interpretation |
|---|---|
| Monthly registrations | Sum two-wheeler units by state and month. Sum states once for India. |
| Year-on-year growth | 100 × (units ÷ units 12 months earlier − 1) for comparable coverage. |
| Festival uplift | 100 × (Oct–Nov monthly mean ÷ Aug–Sep monthly mean − 1) in the same year. |
| EV share | 100 × battery-electric registrations ÷ all two-wheeler registrations in India. |
| WAPE | 100 × Σ abs(forecast − actual) ÷ Σ actual. Lower means less error. |
| Forecast bias | 100 × Σ (forecast − actual) ÷ Σ actual. Positive means overforecasting. |
| Suggested stock | Round up daily company sales × (delivery days + safety days) to whole units. |

**Dealer calculation** · Daily company sales = monthly state forecast × company share ÷ calendar days.
Compare target with opening stock. A positive gap means increase, zero means hold and a negative gap means reduce future receipts. Suggested shipment = max(0, gap), assuming no inbound stock.

**USER INPUT** · Share, opening stock, delivery days and safety days. Start with 21 days of total cover including delivery time. This is a scenario assumption for two-wheelers. Test other values.

## Evidence and limits

- Use [VAHAN](https://vahan.parivahan.gov.in/vahan4dashboard/) from Jan 2019 through the latest complete month. Rank states by the last 12 complete months at each forecast date. Report history for all states.
- Registrations approximate retail sales. Dispatches, orders and lost sales are unobserved. Check Telangana coverage and late entries. Investigate gaps above 2% against [FADA](https://fada.in/) before proceeding.
- Compare October and November separately and together. Use verified Diwali dates in the model. Screen reference months for disruptions. Prices, tax changes, launches and weather can affect uplift.
- Compare rolling three-month forecasts with last year’s baseline on the same non-lockdown test months. Report undefined ratios as N/A. Use past test errors to show uncertainty.
