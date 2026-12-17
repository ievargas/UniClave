"""UniClave: Student Housing Market Screener — dashboard: the page you see in the browser.

Run with:  streamlit run app.py
For now this only shows a title, to confirm the setup works.
"""
import streamlit as st

st.set_page_config(page_title="UniClave: Student Housing Market Screener", layout="wide")
st.title("UniClave: Student Housing Market Screener")
st.caption("Ranks university markets for student housing")
st.info("Setup works. Data and scoring come next (see docs/PLAN.md).")
