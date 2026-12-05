import streamlit as st
import pandas as pd, numpy as np
import plotly.express as px

st.set_page_config(page_title="India Equity Momentum",layout="wide")
st.title("🇮🇳 India Equity Momentum & Investment Intelligence")
st.caption("Interactive research prototype | Demo figures are illustrative, not live market data")
cols=["symbol","company","sector","market_cap_cr","ret_1m","ret_3m","ret_6m","ret_12m","rsi","rel_volume","revenue_growth","ebitda_growth","pat_growth","debt_equity","management_input","sector_input"]
demo=[
["BEL","Bharat Electronics","Defence",210000,12.5,17.8,38,72,71,2.4,28.5,31,22,.05,90,86],
["TRENT","Trent","Retail",185000,9.5,14,33,65,68,2.1,32,36,28,.15,86,79],
["HAL","Hindustan Aeronautics","Defence",285000,7,12,28,48,64,1.7,26,29,20,0,83,81],
["KPITTECH","KPIT Technologies","IT",38000,5.5,16,31,42,66,2,24,27,19,.1,80,77],
["COCHINSHIP","Cochin Shipyard","Defence",52000,11,22,55,80,73,2.8,22,25,17,0,88,83],
["PERSISTENT","Persistent Systems","IT",72000,8,20,39,58,69,2,25,29,21,0,84,81],
["RELIANCE","Reliance Industries","Energy",1800000,8.2,18.5,27,62,62,1.8,14.2,16.5,12,.45,72,68],
["HDFCBANK","HDFC Bank","Banking",1250000,3.1,7.2,11,14,54,1.1,16.8,18.2,8.5,.8,70,74],
["SUNPHARMA","Sun Pharmaceutical","Pharma",420000,4,10,20,29,59,1.3,18.5,20,13,.2,80,82],
["TATAMOTORS","Tata Motors","Auto",260000,-2,3,12,18,48,1.6,13,15,8,.7,64,60],
["DIXON","Dixon Technologies","Electronics",65000,6,19,36,50,67,2.2,21,24,18,.2,85,78],
["IRFC","Indian Railway Finance","Finance",185000,-1,4,14,22,51,1.2,13,14,9,.8,63,65],
["ABB","ABB India","Industrials",145000,3,12,26,34,63,1.8,18,21,14,0,82,80],
["CLEAN","Clean Science","Chemicals",12500,-4,-2,8,12,43,.9,15,17,10,0,55,58]]
demo=pd.DataFrame(demo,columns=cols)
def rankpct(s): return s.rank(pct=True).fillna(.5)*100
def calc(d,horizon):
 d=d.copy()
 mom=rankpct(d.ret_1m)*.15+rankpct(d.ret_3m)*.30+rankpct(d.ret_6m)*.30+rankpct(d.ret_12m)*.25
 rsi=np.where((d.rsi>=55)&(d.rsi<=72),100,np.where((d.rsi>=45)&(d.rsi<55),65,np.where(d.rsi>72,45,25)))
 d["technical_score"]=mom*.65+rsi*.2+rankpct(d.rel_volume)*.15
 growth=rankpct(d.revenue_growth)*.25+rankpct(d.ebitda_growth)*.35+rankpct(d.pat_growth)*.4
 lev=np.where(d.debt_equity<=.5,100,np.where(d.debt_equity<=1,75,np.where(d.debt_equity<=2,50,20)))
 d["fundamental_score"]=growth*.8+lev*.2
 d["management_score"]=d.management_input.clip(0,100); d["sector_score"]=d.sector_input.clip(0,100)
 d["risk_score"]=lev*.65+np.where(d.rsi>80,25,np.where(d.rsi<30,35,85))*.35
 w={"Short-term":[.6,.15,.1,.1,.05],"Positional":[.4,.25,.15,.1,.1],"Long-term":[.2,.4,.2,.1,.1]}[horizon]
 d["composite_score"]=sum(x*y for x,y in zip([d.technical_score,d.fundamental_score,d.management_score,d.sector_score,d.risk_score],w))
 d["rank"]=d.composite_score.rank(method="min",ascending=False).astype(int)
 d["signal"]=np.where(d.composite_score>=80,"High-priority research",np.where(d.composite_score>=70,"Positive setup",np.where(d.composite_score>=60,"Watchlist","Low conviction")))
 return d.sort_values("composite_score",ascending=False)
with st.sidebar:
 st.header("Filters")
 file=st.file_uploader("Upload stock metrics CSV",type="csv")
 horizon=st.selectbox("Investment horizon",["Positional","Short-term","Long-term"])
 sectors=st.multiselect("Sector",sorted(demo.sector.unique()))
 floor=st.slider("Minimum score",0,100,0)
if file:
 raw=pd.read_csv(file)
 missing=[c for c in cols if c not in raw.columns]
 if missing: st.error("Missing CSV columns: "+", ".join(missing)); st.stop()
 data=raw[cols]
else: data=demo
r=calc(data,horizon)
if sectors:r=r[r.sector.isin(sectors)]
r=r[r.composite_score>=floor]
a,b,c,d=st.columns(4)
a.metric("Stocks in view",len(r)); b.metric("Average score",f"{r.composite_score.mean():.1f}" if len(r) else "—")
c.metric("Score ≥ 80",int((r.composite_score>=80).sum())); d.metric("Technical ≥ 75",int((r.technical_score>=75).sum()))
t1,t2,t3=st.tabs(["Market & Rankings","Stock Research","Methodology"])
with t1:
 st.warning("DEMO MODE: sample metrics are illustrative only. Upload verified data before using this for research.")
 st.dataframe(r[["rank","symbol","company","sector","market_cap_cr","ret_1m","ret_3m","ret_6m","ret_12m","rsi","technical_score","fundamental_score","management_score","sector_score","risk_score","composite_score","signal"]],use_container_width=True,hide_index=True)
 if len(r):
  st.plotly_chart(px.bar(r.head(10).sort_values("composite_score"),x="composite_score",y="symbol",orientation="h",color="composite_score",range_color=[0,100]),use_container_width=True)
 st.download_button("Download ranking CSV",r.to_csv(index=False).encode(), "momentum_ranking.csv","text/csv")
with t2:
 if len(r):
  sym=st.selectbox("Select stock",r.symbol.tolist()); x=r[r.symbol==sym].iloc[0]
  st.subheader(f"{x.company} ({x.symbol})")
  p,q,u,v=st.columns(4); p.metric("Composite",f"{x.composite_score:.1f}/100"); q.metric("Technical",f"{x.technical_score:.1f}"); u.metric("Fundamental",f"{x.fundamental_score:.1f}"); v.metric("RSI",f"{x.rsi:.1f}")
  st.plotly_chart(px.bar_polar(pd.DataFrame({"Component":["Technical","Fundamental","Management","Sector","Risk"],"Score":[x.technical_score,x.fundamental_score,x.management_score,x.sector_score,x.risk_score]}),r="Score",theta="Component",range_r=[0,100]),use_container_width=True)
  st.write("Growth inputs: revenue",x.revenue_growth,"% | EBITDA",x.ebitda_growth,"% | PAT",x.pat_growth,"% | Debt/equity",x.debt_equity)
  st.info("Management and sector scores are user-supplied inputs; no concall or macro feed is connected in this prototype.")
with t3:
 st.markdown("""### Default weights
- Technical momentum: 40% (short-term 60%, long-term 20%)
- Fundamental strength: 25% (short-term 15%, long-term 40%)
- Management outlook: 15%
- Sector outlook: 10%
- Risk quality: 10%

### CSV columns
`symbol, company, sector, market_cap_cr, ret_1m, ret_3m, ret_6m, ret_12m, rsi, rel_volume, revenue_growth, ebitda_growth, pat_growth, debt_equity, management_input, sector_input`

Scores use percentile ranks within the uploaded universe. Management and sector scores are input placeholders. This version has no live data connection, document extraction, macro feed or backtesting engine.""")
st.caption("Research prototype only; not investment advice. Verify all data and source documents.")
