# src/dashboard.py
import streamlit as st
import sqlite3
import pandas as pd
import json

DB_PATH = "db/emails.db"

st.set_page_config(layout="wide", page_title="AI Email Assistant")

st.title("📩 AI-Powered Communication Assistant")

def load_df():
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query("SELECT * FROM emails", conn)
    except Exception:
        df = pd.DataFrame()
    conn.close()
    return df

df = load_df()

if df.empty:
    st.info("No emails yet. Run main.py to ingest/process emails.")
else:
    st.subheader("Email List")
    st.dataframe(df[["id","sender","subject","sentiment","priority_label","status"]])

    st.subheader("Analytics")
    col1, col2 = st.columns(2)
    with col1:
        st.write("Sentiment distribution")
        st.bar_chart(df["sentiment"].value_counts())
    with col2:
        st.write("Priority distribution")
        st.bar_chart(df["priority_label"].value_counts())

    st.subheader("Details & Drafts")
    for _, row in df.iterrows():
        with st.expander(f"{row['subject']} — {row['sender']}"):
            st.markdown(f"**Received:** {row['date']}")
            st.markdown("**Body:**")
            st.code(row["body"])
            st.markdown("**Extracted:**")
            try:
                st.json(json.loads(row["extracted"]))
            except Exception:
                st.write(row["extracted"])
            draft = st.text_area("Draft reply", value=row["draft"], height=180, key=row["id"])
            cols = st.columns(2)
            if cols[0].button("Regenerate draft", key=f"regen_{row['id']}"):
                st.info("Regenerate feature placeholder.")
            if cols[1].button("Mark resolved", key=f"resolve_{row['id']}"):
                conn = sqlite3.connect(DB_PATH)
                cur = conn.cursor()
                cur.execute("UPDATE emails SET status=? WHERE id=?", ("Resolved", row["id"]))
                conn.commit()
                conn.close()
                st.success("Marked resolved. Refresh page.")
