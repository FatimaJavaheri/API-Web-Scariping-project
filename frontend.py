import streamlit as st 
import requests

API_BASE = "https://localhost:8000"

with st.sidebar:
    st.title("NEWS")
    st.image("pic.png")

#save all data button
if st.button("get and save data"):
    try :
        r = requests.post(f"{API_BASE}/post_to_sql", timeout=60)
        r.raise_for_status()
        st.success("got the data and saved to sql")
        st.write(r.json())
    except Exception as e:
        st.error(f"Request failed{e}")
 
#button get all news 
if st.button("Show All News"):
    try :
        r = requests.get(f"{API_BASE}/show_all_news", timeout=60)
        r.raise_for_status()
        st.write(r.json())
    except Exception as e :
        st.write(f"Request failed: {e}")