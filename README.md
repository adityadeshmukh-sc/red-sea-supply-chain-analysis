# Red Sea disruption | Which products need extra stock?

**Aditya Deshmukh · Supply chain analytics · Power BI, SQL Server and Python**

A fictional UK homeware importer buys ten products from China. If a voyage takes 12 extra days, should the buyer increase inventory across the range?

**Buy 500 extra units across three products.** Under steady demand, this covers the simulated shortfall with **$1,648** of working capital. Buying 12 extra days for every product would tie up **$29,784**. Both plans still face approximately **$11,596 in extra freight each month**.

[Interactive dashboard · select Download raw file](index.html) · [Power BI report](powerbi/RedSeaSupplyChain.pbix) · [Data and sources](data/dim_source.csv) · [Reproduction guide](powerbi/README.md)

Open the downloaded HTML in a browser. Select **2023 baseline** for zero extra days at the 2023 rate or **2024 disruption** for an assumed 12 extra days at the 2024 rate. The years identify observed rates. Delay settings are model assumptions. Editing either input switches to **Custom**. Reset returns to the 2024 case. The dashboard runs offline. The image below shows the 12-day case.

![Dashboard showing the four responses, inventory capital and exposed products](docs/dashboard.png)

## What the buyer should check first

| Product | Existing cover | Gap | Extra units | Purchase cost | Revenue exposed |
|---|---:|---:|---:|---:|---:|
| NSH-009 · Vacuum Storage Bag Set | 8 days | 4 days | 240 | $744 | $3,120 |
| NSH-008 · Microfiber Towel Set | 10 days | 2 days | 100 | $520 | $1,900 |
| NSH-001 · Ceramic Mug Set | 10 days | 2 days | 160 | $384 | $1,520 |
| **Total** | | | **500** | **$1,648** | **$6,540** |

Confirm arrival dates and usable stock before raising orders. At 13 extra days, the cutlery set and frying pan also run short. If the next shipment arrives after stock runs out, a normal replenishment order cannot prevent the immediate gap.

## Four responses at the default settings

| Response | Additional capital | Revenue exposed | Monthly extra freight |
|---|---:|---:|---:|
| Normal route, 2023 rates | $0 | $0 | $0 |
| Reroute with existing stock | $0 | $6,540 | $11,595.78 |
| Cover only shortfalls | $1,648 | $0 | $11,595.78 |
| Buy the full delay for every product | $29,784 | $0 | $11,595.78 |

The targeted plan ties up $28,136 less capital (94.5%) than full cover. This is a difference in inventory investment. It is neither a recurring saving nor realised profit. Revenue exposure values unmet units at selling price and assumes no backorders.

## Evidence and assumptions

- **Observed traffic.** Suez Canal Authority annual statistics for 2024 and 2025 show 26,434 vessel transits in 2023, 13,213 in 2024 and 12,758 in 2025. [Monthly observations](data/fact_suez_traffic_monthly.csv)
- **Observed prices.** DB Schenker’s SCFI Overview 2025, Europe base port, shows a mean of $843.84 per TEU for 51 supplied weeks in 2023 and $3,084.54 for 52 weeks in 2024 (+265.5%). The comparison includes other market effects. A TEU is a twenty-foot equivalent unit. [Weekly observations](data/fact_freight_rates_weekly.csv)
- **Timing assumption.** The model uses 12 extra days from a [Shanghai–Rotterdam route example](https://unctad.org/news/red-sea-crisis-and-implications-trade-facilitation-africa) as a proxy for a UK shipment. The [delay register](data/fact_transit_delay_evidence.csv) preserves the original citation verification status.
- **Synthetic company data.** NorthStar Homeware Ltd, its products, volumes, cover, prices and shipment densities are simulated. No customer records or live freight quotes are used.

Daily demand equals monthly demand divided by 30. Exposed units equal daily demand times the positive gap between delay and existing cover. Multiply by purchase cost for targeted capital or selling price for revenue exposure. Full cover funds every extra day for all products. Monthly incremental freight equals the rate difference times the sum of monthly units divided by units per TEU for each product.

Assumptions include steady demand, fractional container utilisation and timely buffer availability. The model excludes order minimums, insurance, financing costs and variability in arrivals. Fractional sensitivity results are planning estimates.

## Validation and authorship

Built with AI assistance. Automated checks matched the product inputs, 36 months and 103 weekly observations to the workbook, then recalculated five measures per SKU and checked all four scenarios. The author’s personal review of the new dashboard and native Power BI checks are pending.
