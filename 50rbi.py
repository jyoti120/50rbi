import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(page_title="RBI Dashboard")

# Title
st.title("RBI Monetary Policy & Financial Market Dashboard")
st.write("Graph-based dashboard project (No research)")

# Sample Data
data = {
    "Year": ["2019", "2020", "2021", "2022", "2023", "2024"],
    "Repo Rate": [6.25, 4.00, 4.00, 6.50, 6.50, 6.50],
    "GSec Yield": [7.4, 6.0, 6.2, 7.3, 7.2, 7.1],
    "Equity Index": [36000, 38000, 52000, 61000, 65000, 72000]
}

df = pd.DataFrame(data)

# Show data
st.subheader("Data Overview")
st.dataframe(df)

# Repo Rate Chart
st.subheader("Repo Rate Trend")
fig1, ax1 = plt.subplots()
ax1.plot(df["Year"], df["Repo Rate"], marker="o")
ax1.set_xlabel("Year")
ax1.set_ylabel("Repo Rate (%)")
st.pyplot(fig1)

st.write("Repo rate shows RBI monetary policy stance.")

# G-Sec Yield Chart
st.subheader("Government Bond Yield Trend")
fig2, ax2 = plt.subplots()
ax2.plot(df["Year"], df["GSec Yield"], marker="o")
ax2.set_xlabel("Year")
ax2.set_ylabel("Yield (%)")
st.pyplot(fig2)

st.write("Bond yields react quickly to RBI policy changes.")

# Equity Market Chart
st.subheader("Equity Market Movement")
fig3, ax3 = plt.subplots()
ax3.plot(df["Year"], df["Equity Index"], marker="o")
ax3.set_xlabel("Year")
ax3.set_ylabel("Index Level")
st.pyplot(fig3)

st.write("Equity markets respond to liquidity and interest rate expectations.")

# Key Insights
st.subheader("Key Insights")
st.write("- Repo rate impacts bond yields directly")
st.write("- Debt market reacts faster than equity market")
st.write("- Stable policy improves investor confidence")

# Footer
st.caption("Dashboard Project | RBI Summer Internship | MMS (GFM)")
