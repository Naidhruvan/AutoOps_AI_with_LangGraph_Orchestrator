import streamlit as st
import requests

st.title("AutoOps AI Dashboard")

name = st.text_input("Name", "Rahul Sharma")
role = st.selectbox("Role", ["Backend Engineer", "DevOps"])

if st.button("Start Process"):
    try:
        r = requests.post("http://localhost:8000/run-onboarding", json={"name": name, "role": role})
        if r.status_code == 200:
            data = r.json()
            st.success(f"Final Status: {data['status']}")
            
            st.write("### Audit Logs")
            for log in data['audit_trail']:
                st.text(f"{log.get('agent')}: {log.get('action')}")
                
            st.write("### Results")
            st.json(data['results'])
        else:
            st.error(f"Server Error: {r.text}")
    except Exception as e:
        st.error(f"Connection Failed: {e}")