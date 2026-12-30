"""Generate a SQL Server import for an empty RedSeaSupplyChain database."""
import csv,re
from pathlib import Path
def kind(key,values):
    if key.startswith('is_'):return 'bit'
    if key in ('publication_date','date_value','month_start','iso_week_start','local_access_date'):return 'date'
    if all(re.fullmatch(r'-?\d+',v) for v in values if v):return 'int'
    if all(re.fullmatch(r'-?\d+(\.\d+)?([Ee][+-]?\d+)?',v) for v in values if v):return 'float'
    return 'nvarchar(max)'
def literal(v,t):
    if not v:return 'NULL'
    if t=='bit':return {'True':'1','False':'0'}[v]
    if t in ('float','int'):return v
    return "N'"+v.replace("'","''")+"'"
sql=["USE [RedSeaSupplyChain];","SET XACT_ABORT ON;","BEGIN TRANSACTION;","IF SCHEMA_ID('core') IS NULL EXEC('CREATE SCHEMA core');"]
for path in sorted((Path(__file__).resolve().parents[1]/'data').glob('*.csv')):
    with path.open(encoding='utf8') as f:
        head,*rows=csv.reader(f)
    assert all(re.fullmatch('[a-z0-9_]+',x) for x in head+[path.stem])
    types=[kind(k,col) for k,col in zip(head,zip(*rows))]
    table='[core].['+path.stem+']'
    sql.append('CREATE TABLE '+table+' ('+', '.join('['+k+'] '+t for k,t in zip(head,types))+');')
    for i in range(0,len(rows),500):
        sql.append('INSERT INTO '+table+' VALUES\n'+',\n'.join('('+','.join(literal(v,t) for v,t in zip(row,types))+')' for row in rows[i:i+500])+';')
sql.append('COMMIT TRANSACTION;')
Path('restore.sql').write_text('\n'.join(sql),encoding='utf-8-sig')
