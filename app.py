import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Rice Production Analysis", page_icon="🌾", layout="wide")
st.title("🌾 Rice Production Analysis of Local Farmers")
st.caption("Nueva Era, Veruela, Agusan del Sur")
st.info("This dashboard summarizes the 10 anonymized survey responses currently available. Results are descriptive and should not be generalized to all rice farmers.")

@st.cache_data
def load_data():
    return pd.read_csv("rice_farmers.csv")

df = load_data()
st.subheader("Survey Overview")
c1, c2 = st.columns(2)
c1.metric("Number of respondents", len(df))
c2.metric("Number of survey variables", len(df.columns))

st.subheader("Explore the Responses")
columns = list(df.columns)
selected = st.selectbox("Choose a survey variable", columns)
counts = df[selected].fillna("No response").astype(str).value_counts()
st.bar_chart(counts)

st.subheader("Production Patterns")
chart_columns = [
    "how_many_sacks_of_rice_do_you_usually_harvest_per_cropping_season",
    "how_would_you_describe_your_rice_production_over_the_past_few_cropping_seasons",
    "what_type_of_water_source_do_you_use_for_your_rice_farm",
    "what_is_the_most_common_problem_you_experience_in_rice_farming",
]
for col in chart_columns:
    if col in df.columns:
        st.markdown("**" + col.replace("_", " ").capitalize() + "**")
        st.bar_chart(df[col].fillna("No response").astype(str).value_counts())

with st.expander("View anonymized survey data"):
    st.dataframe(df, use_container_width=True)

st.download_button("Download CSV data", df.to_csv(index=False).encode("utf-8"), "rice_farmers.csv", "text/csv")
