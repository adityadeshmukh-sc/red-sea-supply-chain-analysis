section RedSea;
shared dim_source = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="dim_source"]}[Data]
in
    Data;
shared dim_date = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="dim_date"]}[Data]
in
    Data;
shared dim_product = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="dim_product"]}[Data]
in
    Data;
shared dim_scenario = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="dim_scenario"]}[Data]
in
    Data;
shared fact_suez_traffic_monthly = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="fact_suez_traffic_monthly"]}[Data]
in
    Data;
shared fact_freight_rates_weekly = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="fact_freight_rates_weekly"]}[Data]
in
    Data;
shared fact_transit_delay_evidence = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="fact_transit_delay_evidence"]}[Data]
in
    Data;
shared fact_sku_impact = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="fact_sku_impact"]}[Data]
in
    Data;
shared fact_scenario_results = let
    Source = Sql.Database("localhost", "RedSeaSupplyChain", [CreateNavigationProperties=false]),
    Data = Source{[Schema="core",Item="fact_scenario_results"]}[Data]
in
    Data;