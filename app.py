import streamlit as st #streamlit frontend framework
import pandas as pd #data wranging libary in python
import plotly.express as px #dynamic visualization libary in python



st.title("E-commerce Sales Analysis Dashboard")
#streamlit run app.py

#data=pd.read_csv("supermarket_sales - supermarket_sales.csv")


#st.dataframe(data)

def load_data(file_path):
    data=pd.read_csv(file_path)
    data["Date"]=pd.to_datetime(data["Date"],errors="coerce")
    data=data.dropna(subset=["Date"]) #remove with invalid dates
    data["Branch"]=data["Branch"].replace("A","Gulshan")
    data["Branch"]=data["Branch"].replace("B","Johar")
    data["Branch"]=data["Branch"].replace("C","Saddar")
    return data

data_path="./supermarket_sales.csv"

data=load_data(data_path)
st.sidebar.header("Filters")

#data=pd.read_csv("supermarket_sales - supermarket_sales.csv")

#st.dataframe(data)


select_branch=st.sidebar.multiselect("Select Branch",options=data["Branch"].unique())
select_product=st.sidebar.multiselect("Select Product",options=data["Product line"].unique())
select_customer=st.sidebar.multiselect("Select Customer",options=data["Customer type"].unique())
select_gender=st.sidebar.multiselect("Select Gender",options=data["Gender"].unique())

filtered_data= data[(data["Branch"].isin(select_branch)) & (data["Product line"].isin(select_product)) & (data["Customer type"].isin(select_customer)) & (data["Gender"].isin(select_gender))] 

st.dataframe(filtered_data)

#Key metrics in dashboard/KPI

total_sales=filtered_data["Total"].sum().round(2) #round(2) point k bd sirf 2
gross_income=filtered_data["gross income"].sum().round(2)
total_cogs=filtered_data["cogs"].sum().round(2)
average_rating=filtered_data["Rating"].mean()#sab ki mean value nikal k dega
total_quantity=filtered_data["Quantity"].sum().round(2)
cust_count=filtered_data["Invoice ID"].nunique()


st.subheader("KEY METRICS")

col1,col2,col3,col4,col5,col6=st.columns(6) #6 grds me langy k lie (horizontally)

with col1:
    st.metric(label="Customer Count",value=cust_count)#label ek method hai
with col2:
    st.metric(label="Total Quantity",value=total_quantity)
with col3:
    st.metric(label="Average Rating",value=average_rating)
with col4:
    st.metric(label="Gross Income",value=gross_income)
with col5:
    st.metric(label="Total Sales",value=total_sales)
with col6:
    st.metric(label="Total Cost On Goods",value=total_cogs)

#(":::::::::::::::TOTAL SALES BY GENDER::::::::::::::::")

sales_by_gender=filtered_data.groupby("Gender")["Total"].sum().sort_values().reset_index()
col7,col8,col9=st.columns(3)

with col7:
    fig_gender= px.bar(
        sales_by_gender,
        x="Gender",
        y="Total",
        title="TOTAL SALES BY GENDER",
        text="Total",
        color="Gender"
    )

    st.plotly_chart(fig_gender)

#st.subheader(":::::::::::::::TOTAL SALES BY BRANCH::::::::::::::::")

sales_by_branch=filtered_data.groupby("Branch")["Total"].sum().sort_values().reset_index()

with col8:
    fig_branch= px.bar(
        sales_by_branch,
        x="Branch",
        y="Total",
        title="TOTAL SALES BY BRANCH",
        text="Total",
        color="Branch"
    )

    st.plotly_chart(fig_branch)


#st.subheader(":::::::::::::::TOTAL SALES BY CITY::::::::::::::::")

sales_by_city=filtered_data.groupby("City")["Total"].sum().sort_values().reset_index()

with col9:
    fig_city= px.pie(
        sales_by_city,
        names="City",
        values="Total",
        title="TOTAL SALES BY CITY",
    )

    st.plotly_chart(fig_city)
