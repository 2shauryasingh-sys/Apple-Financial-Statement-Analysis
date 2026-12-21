"""Generate the local three-page Power BI project from the recalculated Excel snapshot."""
import json
import argparse
from pathlib import Path
from math import isclose
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--run-folder", type=Path)
folder = parser.parse_args().run_folder
manifest = json.loads((folder/"manifest.json").read_text()) if folder else {}
date = manifest.get("quote_date", "2026-12-16")
OUT = (folder or ROOT) / "powerbi"
REPORT = OUT / "Apple.Report"
MODEL = OUT / "Apple.SemanticModel"
DEF = REPORT / "definition"
BASE = "https://developer.microsoft.com/json-schemas/fabric/item/"
wb = load_workbook((folder or ROOT/"models") / "Apple_Investment_Analysis.xlsx", data_only=True)
inc, bal, _, cash, ratios, inputs, dcf = wb.worksheets
money = '#,0.0'
pct = '0.0%'
multiple = '0.00"x"'
def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf8')

def schema(part):
    return BASE + 'report/definition/' + part + '/schema.json'

save(OUT/'Apple.pbip', {'$schema':'https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json','version':'1.0','artifacts':[{'report':{'path':'Apple.Report'}}],'settings':{'enableAutoRecovery':True}})
save(MODEL/'definition.pbism',{'$schema':BASE+'semanticModel/definitionProperties/1.0.0/schema.json','version':'1.0','settings':{}})
save(REPORT/'definition.pbir',{'$schema':BASE+'report/definitionProperties/2.0.0/schema.json','version':'4.0','datasetReference':{'byPath':{'path':'../Apple.SemanticModel'}}})
save(DEF/'version.json',{'$schema':schema('versionMetadata/1.0.0'),'version':'2.0.0'})
save(DEF/'report.json',{'$schema':schema('report/2.1.0'),'themeCollection':{'baseTheme':{'name':'CY24SU06','reportVersionAtImport':'5.55','type':'SharedResources'}}})

tables=[]
def table(name,fields,rows):
    assert len(set(r[0] for r in rows))==len(rows)
    cols=[dict(name='Period',dataType='string',sourceColumn='Period',summarizeBy='none')]
    measures=[]
    for label,fmt in fields:
        key=label+' input'
        cols.append(dict(name=key,dataType='double',sourceColumn=key,isHidden=True,summarizeBy='none'))
        measures.append(dict(name=label,expression=f"SELECTEDVALUE('{name}'[{key}])",formatString=fmt))
    typ=', '.join('#"'+c['name']+'" = '+('text' if i==0 else 'nullable number') for i,c in enumerate(cols))
    data=',\n'.join('    {'+', '.join(json.dumps(v,allow_nan=False) for v in row)+'}' for row in rows)
    expr='#table(type table ['+typ+'], {\n'+data+'\n})'
    tables.append(dict(name=name,columns=cols,measures=measures,partitions=[dict(name=name,mode='import',source=dict(type='m',expression=expr.splitlines()))]))

def val(sheet,r,c):
    x=sheet.cell(r,c).value
    if not isinstance(x,(int,float)):
        raise ValueError((sheet.title,r,c,x))
    return x

actual=[]
future=[]
for c in range(2,7):
    year=val(inc,4,c)
    assert year==val(bal,4,c)==val(cash,4,c)==val(ratios,4,c)
    assert val(bal,35,c)==val(bal,17,c)
    actual.append(['FY'+str(year)]+[val(s,r,c)/1000 for s,r in [(inc,5),(inc,17),(cash,5),(bal,35)]]+
                  [None if c==2 and r in (6,7) else val(ratios,r,c) for r in range(5,10)])
    future.append(['FY'+str(val(dcf,4,c))]+[val(dcf,r,c)/1000 for r in (5,13,24)])
table('History',[(k,money) for k in ['Revenue','Net income','Operating cash flow','Total assets']]+
      [('Net margin',pct),('Asset turnover',multiple),('Return on equity',pct),('Current ratio',multiple),('Borrowing to equity',multiple)],actual)
table('Outlook',[(k,money) for k in ['Forecast revenue','Operating income','Free cash flow']],future)
price=val(inputs,22,2)
value=val(dcf,43,2)
gap=value/price-1
expected = manifest["indicative_dcf"]["intrinsic_value"] if folder else 137.82905711
if not isclose(value, expected, abs_tol=1e-6) or actual[-1][0] != "FY2026" or (not folder and price != 326.57):
    raise ValueError("Review dated narrative before rebuilding a changed snapshot")
if folder and (not isclose(price,manifest["quote"]) or not isclose(val(dcf,33,2),manifest["indicative_wacc"])):
    raise ValueError("Market inputs differ")
table('Valuation',[('Market price','$0.00'),('Intrinsic value','$0.00'),('Valuation gap','0.00%'),('WACC','0.00%'),('Terminal growth','0.00%')],
      [[date,price,value,gap,val(dcf,33,2),val(inputs,20,2)]])
save(MODEL/'model.bim',dict(name='Apple',compatibilityLevel=1601,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',sourceQueryCulture='en-US',tables=tables)))

def lit(x):
    v=("'" + x.replace("'","''") + "'") if isinstance(x,str) else str(x).lower() if isinstance(x,bool) else str(x)+'D'
    return {'expr':{'Literal':{'Value':v}}}
def color(x):
    return {'solid':{'color':lit(x)}}
def prop(**p):
    return [{'properties':p}]
def field(t,k):
    kind='Column' if k=='Period' else 'Measure'
    return {'field':{kind:{'Expression':{'SourceRef':{'Entity':t}},'Property':k}},'queryRef':t+'.'+k,'nativeQueryRef':k}
def visual(x,y,w,h,v):
    global idx
    idx+=1
    key=f'{page_no:02x}{idx:018x}'
    save(page/'visuals'/key/'visual.json',{'$schema':schema('visualContainer/2.1.0'),'name':key,'position':dict(x=x,y=y,width=w,height=h,z=idx*1000,tabOrder=idx*1000),'visual':v})
def textbox(x,y,w,h,lines):
    ps=[]
    for body,size,ink,bold in lines:
        style=dict(fontFamily='Segoe UI',fontSize=str(size)+'pt',color=ink,fontWeight='bold' if bold else 'normal')
        ps.append({'textRuns':[dict(value=body,textStyle=style)]})
    visual(x,y,w,h,dict(visualType='textbox',objects={'general':prop(paragraphs=ps)},visualContainerObjects={'background':prop(show=lit(False))}))
navy='#17334D'
teal='#007E79'
slate='#425D70'
def chart(x,y,w,h,t,keys,title,kind='clusteredColumnChart'):
    roles={'Y':dict(projections=[field(t,k) for k in keys])}
    q={'queryState':roles}
    obj={}
    if kind!='card':
        axis=field(t,'Period')
        roles['Category']=dict(projections=[axis])
        q['sortDefinition']={'sort':[{'field':axis['field'],'direction':'Ascending'}]}
        obj={'categoryAxis':prop(showAxisTitle=lit(False)),'valueAxis':prop(showAxisTitle=lit(False)),
             'legend':prop(show=lit(len(keys)>1),position=lit('Top'))}
        if len(keys)==1:
            obj['dataPoint']=prop(defaultColor=color(teal if kind=='lineChart' else '#29648B'))
            obj['labels']=prop(show=lit(True),fontSize=lit(11))
    else:
        obj={'categoryLabels':prop(show=lit(False)),'labels':prop(fontSize=lit(25),color=color(teal),labelDisplayUnits=lit(1))}
    frame={'title':prop(show=lit(True),text=lit(title),fontSize=lit(14),fontColor=color(navy),bold=lit(True)),
           'background':prop(show=lit(True),color=color('#F4F8FA'),transparency=lit(0))}
    visual(x,y,w,h,dict(visualType=kind,query=q,objects=obj,visualContainerObjects=frame,drillFilterOtherVisuals=True))
names=['Historical Financial Performance','Financial Ratio Analysis','Valuation and Investment Analysis']
ids=[f'{i:020x}' for i in range(1,4)]
save(DEF/'pages'/'pages.json',{'$schema':schema('pagesMetadata/1.0.0'),'pageOrder':ids,'activePageName':ids[0]})
for page_no,(pid,title) in enumerate(zip(ids,names),1):
    page=DEF/'pages'/pid
    idx=0
    save(page/'page.json',{'$schema':schema('page/2.0.0'),'name':pid,'displayName':title,'displayOption':'FitToPage','width':1280,'height':720})
    sub=['FY2022 - FY2026    /    USD billions','FY2022 - FY2026    /    Profitability, liquidity and leverage',date+'    /    Preliminary valuation'][page_no-1]
    textbox(20,6,1240,87,[(f'AAPL     /     0{page_no}     /     '+sub,12,teal,True),(title,24,navy,True)])
    if page_no==1:
        for i,key in enumerate(['Revenue','Net income','Operating cash flow','Total assets']):
            chart(28+620*(i%2),98+254*(i//2),604,238,'History',[key],key,'lineChart' if i in (1,2) else 'clusteredColumnChart')
        text='FY2026 sales reached $478.8B. Operating cash flow rose to $145.1B after declining in FY2025.'
        detail='Compare cash generation with earnings before extrapolating the latest rebound.'
    elif page_no==2:
        for i,key in enumerate(['Net margin','Return on equity','Asset turnover','Current ratio','Borrowing to equity']):
            chart(28+(620*(i%2) if i<2 else 414*(i-2)),98 if i<2 else 352,604 if i<2 else 396,238,'History',[key],key+(' (x)' if i>=2 else ''),'lineChart')
        text='ROE fell from 171.4% to 142.3% as equity grew. Buybacks can magnify returns on a smaller equity base.'
        detail='Turnover and ROE start in FY2023 because both require average opening and closing balances.'
    else:
        for i,key in enumerate(['Market price','Intrinsic value','Valuation gap','WACC']):
            chart(28+310*i,98,294,126,'Valuation',[key],key,'card')
        chart(28,240,604,304,'Outlook',['Free cash flow'],'Forecast FCFF ($ billions)')
        chart(648,240,604,304,'Outlook',['Forecast revenue','Operating income'],'Operating forecast ($ billions)','lineChart')
        text='Preliminary SELL   /   The valuation gap exceeds the 15% downside threshold.'
        detail='At 9.71% WACC, the price implies 7.0% perpetual growth versus 2.0% modeled. Financing and securities review pending.'
        if folder:
            text = f"Preliminary {manifest['signal']['recommendation']}   /   Valuation gap {gap:+.2%} against the quoted price."
            detail = f"Decision thresholds +/-15%. Terminal growth {val(inputs,20,2):.2%}. September balances predate November financing."
    textbox(20,601 if page_no<3 else 564,1240,113 if page_no<3 else 148,[(text,15,navy,True),(detail,13,slate,False)])
print('Built three pages from', len(actual), 'actual years and',len(future),'forecast years.',value,price,gap)
