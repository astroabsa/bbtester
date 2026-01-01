import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

st.title("🔍 Spreadsheet Connection Tester")

# Instructions for the user
st.info("This script checks if Streamlit can talk to your Google Sheet.")

try:
    # 1. Initialize the connection
    conn = st.connection("gsheets", type=GSheetsConnection)
    
    # 2. Attempt to read the 'Users' worksheet
    # We use ttl=0 to ensure we aren't seeing old cached errors
    df = conn.read(worksheet="Users", ttl=0)
    
    # 3. If successful, show the results
    st.success("✅ Connection Successful!")
    st.write("### Data found in 'Users' tab:")
    st.dataframe(df)

except Exception as e:
    # 4. If it fails, show the exact error message
    st.error("❌ Connection Failed")
    st.exception(e)
    
    st.write("---")
    st.subheader("Troubleshooting Checklist:")
    st.write("1. **Secrets Format**: Does your secret look like `spreadsheet = \"URL\"`?")
    st.write("2. **URL**: Does it end in `/edit#gid=0`?")
    st.write("3. **Permissions**: Is the sheet shared as 'Anyone with the link can view'?")
    st.write("4. **Tab Name**: Is the tab at the bottom of your sheet named exactly 'Users'?")