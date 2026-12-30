"""Reconcile exported Power BI tables and rebuild the offline dashboard. Python 3.9+."""
from pathlib import Path
import csv,json,statistics,math
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data'/f'{name}.csv').open(encoding='utf8') as f:
        return list(csv.DictReader(f))
traffic=read('fact_suez_traffic_monthly')
freight=read('fact_freight_rates_weekly')
assert len(set(r['month_date_key'] for r in traffic))==len(traffic)==36
assert len(set(r['week_date_key'] for r in freight))==len(freight)==103
t=[int(r['vessel_transits']) for r in sorted(traffic,key=lambda r:r['month_date_key'])]
assert [sum(t[i:i+12]) for i in (0,12,24)]==[26434,13213,12758]
f=[float(r['europe_rate_usd_per_teu']) for r in sorted(freight,key=lambda r:r['week_date_key'])]
a,b=statistics.mean(f[:51]),statistics.mean(f[51:])
assert (round(a,2),round(b,2))==(843.84,3084.54)
products=[]
impact={r['product_key']:r for r in read('fact_sku_impact')}
for r in read('dim_product'):
    n,c,p,u,s=[float(r[k]) for k in ['monthly_demand_units','unit_purchase_cost_usd','selling_price_usd','units_per_teu','safety_stock_days']]
    products.append([r['sku'],r['product_name'],n,c,p,u,s])
    gap=max(0,12-s)*n/30
    match=impact[r['product_key']]
    for key,value in dict(exposed_units=gap,targeted_buffer_cost_usd=gap*c,unmitigated_revenue_at_risk_usd=gap*p,monthly_extra_freight_usd=n*(b-a)/u,full_protection_working_capital_usd=n*12*c/30).items():
        assert math.isclose(float(match[key]),value,abs_tol=1e-6),key
assert len(products)==len(impact)==10
for row,(capital,risk,extra) in zip(read('fact_scenario_results'),[(0,0,0),(0,6540,11595.78),(1648,0,11595.78),(29784,0,11595.78)]):
    assert [round(float(row[k]),2) for k in ['additional_working_capital_usd','revenue_at_risk_usd','monthly_extra_freight_usd']]==[capital,risk,extra]
assert len(read('fact_scenario_results'))==4
payload=json.dumps(dict(products=products,t=t,f=f,a=a,b=b),ensure_ascii=False)
(root/'index.html').write_text((root/'scripts/template.html').read_text(encoding='utf8').replace('__DATA__',payload),encoding='utf8')
print('Matched 36 months, 103 weeks, 50 product metrics and 4 scenarios')
