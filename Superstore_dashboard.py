import streamlit as st
import plotly.express as px
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Superstore Dashboard", page_icon=":bar_chart:", layout="wide")
st.title(" :bar_chart: Sample SuperStore EDA")

fl= st.file_uploader(":file_folder: Upload a file", type=(['csv']))
if fl is not None:
    filename= fl.name
    st.write(filename)
    df=pd.read_csv(filename, encoding="ISO-8859-1")
else:
    os.chdir(r"C:\Users\tanis\OneDrive\Desktop\Streamlit Dashboards\Datasets")
    df=pd.read_excel("Superstore_sampledata.xlsx")

#filtering based on date

col1, col2 = st.columns((2))
df["Order Date"]= pd.to_datetime(df["Order Date"]).min()

startDate= pd.to_datetime(df["Order Date"]).min()
endDate= pd.to_datetime(df["Order Date"]).max()

with col1:
    date1=pd.to_datetime(st.date_input("Start Date", startDate))
with col2:
    date2=pd.to_datetime(st.date_input("End Date", endDate))

df = df[(df["Order Date"]>= date1) & (df["Order Date"]<= date2)].copy()

#filtering based on location

st.sidebar.header("Filters:")
region= st.sidebar.multiselect("Choose Region", df["Region"].unique())

df_region= df[df["Region"].isin(region)] if region else df

state= st.sidebar.multiselect("Choose state", df_region["State"].unique())
df_state= df_region[df_region["State"].isin(state)] if state else df_region

city= st.sidebar.multiselect("Choose city", df_state["City"].unique())
filtered_df = df_state[df_state["City"].isin(city)] if city else df_state

category_df= filtered_df.groupby(by=["Category"],as_index=False)["Sales"].sum()

with col1:
    st.subheader("Category wise Sales")
    fig= px.bar(category_df, x="Category", y="Sales", text=['${:,.2f}'.format(x) for x in category_df["Sales"]],
                template="seaborn")
    st.plotly_chart(fig, use_container_width=True, height=200)
    
with col2:
    st.subheader("Region wise Sales")
    fig=px.pie(filtered_df,values="Sales", names="Region", hole=0.5)
    fig.update_traces(text=filtered_df["Region"], textposition="outside")
    st.plotly_chart(fig,use_container_width=True)
