import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Starbucks | Case Study by Rathod Raj",layout="wide")
st.title("Starbucks · Global Retail & Revenue Analytics")
st.caption("Case Study by Rathod Raj | Independent, AI-assisted analysis of a third-party dataset")
st.info("Public edition: aggregate findings only. Not official Starbucks financial data.")
include=st.toggle("Include pending transactions",value=True)
a,b,c,d=st.columns(4)
a.metric("Recorded net amount" if include else "Net excluding pending", "$216,415.10" if include else "$200,095.40")
b.metric("Orders","10,000")
c.metric("Refunds","$40,194.72")
d.metric("Missing payment records","507")
st.caption("9,493 orders have payment records. Recorded net per such order: $22.80. Missing record rate: 5.07%.")
st.subheader("Recorded net amount by segment (includes pending)")
data={"Country":(["China","USA","Germany","Japan","UK","Canada"],[38052.17,37657.96,36035.61,35431.68,34779.17,34458.51]),"Loyalty":(["Non-member","Rewards","Rewards Gold","Unknown"],[72019.35,67376.11,66259.57,10760.07]),"Payment method":(["Cash","Starbucks Card","Mobile App","Credit Card"],[55967.23,55408.23,54293.76,50745.88])}
segment=st.radio("Breakdown",list(data),horizontal=True)
names,values=data[segment]
df=pd.DataFrame({"Segment":names,"Recorded net (USD)":values})
fig=px.bar(df,x="Recorded net (USD)",y="Segment",orientation="h",color_discrete_sequence=["#00754A"])
fig.update_layout(yaxis={"autorange":"reversed"},plot_bgcolor="white",paper_bgcolor="white")
st.plotly_chart(fig,use_container_width=True)
st.download_button("Download aggregate results",df.to_csv(index=False),file_name="summary.csv")
st.subheader("Payment status")
status=pd.DataFrame({"Status":["Paid","Pending","Refunded"],"Recorded net (USD)":[163694.54,16319.70,36400.86]})
st.dataframe(status,hide_index=True,use_container_width=True)
st.subheader("Business implications")
st.write("China and the USA lead recorded net amounts. Credit cards have the highest missing payment record rate (5.89%). Investigate reconciliation gaps before interpreting missing records as losses.")
st.caption("Segment charts retain the recorded basis; the pending toggle changes only the headline net metric. Raw records are not published. Native PostgreSQL and Power BI validation pending.")
