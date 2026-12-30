# Power BI and reproducibility

Download [RedSeaSupplyChain.pbix](RedSeaSupplyChain.pbix) and open the saved import in Power BI Desktop. The file contains the original model and report. Start with the imported snapshot before attempting a refresh.

| Report page | Question |
|---|---|
| Executive Overview | What capital is needed and what freight pressure remains? |
| Disruption Evidence | How did Suez transits and Shanghai–Europe rates change? |
| SKU Risk and Financial Impact | Where does safety stock run out? |
| Scenario Comparison | How much cash does each policy require? |
| Methodology and Sources | Which inputs are observed and which are simulated? |

The report contains 34 [DAX measures](measures.dax) and nine [Power Query imports](queries.pq). The web dashboard adds independent delay and rate controls. The PBIX stores the 12-day case.

## Rebuild the local SQL source

1. From the repository root, run `python scripts/restore.py` with Python 3.9 or later. It writes a UTF-8 SQL Server script named `restore.sql` from the nine exported CSV files. No Python packages are needed.
2. In a disposable local SQL Server instance, create an empty database called `RedSeaSupplyChain`. Run the generated script in SQL Server Management Studio. It creates the core schema and nine tables inside a transaction. Use an empty database to avoid conflicts. It never drops existing tables.
3. The M queries point to `localhost` and database `RedSeaSupplyChain`. For a named instance change the server in Power BI data source settings and authenticate locally. Refresh a copy of the PBIX.
4. Clear report filters and run [checks.dax](checks.dax) in DAX Query View. Investigate any FAIL. Compare the 12-day case against the README. The SQL script restores a snapshot. Changing inputs alone will not recompute stored impact tables.

## Inspect the exports

The four dimensions cover 1,096 dates, ten products, four scenarios and seven sources. The fact tables contain 36 monthly transits, 103 weekly freight rates, three delay references, ten product impacts and four scenario results. Join product_key and scenario_key to the corresponding dimensions. Match month_date_key or week_date_key to date_key. Use source_key or model_source_key for provenance.

Run `python scripts/build.py` from the repository root to validate the snapshot and regenerate index.html. Keep data files sorted by key. Only the HTML is needed for offline viewing.

The PBIX archive, report definitions, embedded table data and measure definitions were inspected programmatically. The source PDF hashes matched the stored provenance records. Browser tests covered desktop and mobile widths, all delay positions, the exposure filter, CSV download and reset. SQL Server execution, Power BI Desktop rendering, refresh and DAX Query View execution remain unverified.
