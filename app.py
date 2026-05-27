import streamlit as st
import psutil

st.title("DevOps Monitoring Dashboard")

cpu = psutil.cpu_percent()
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

st.write(f"CPU Usage: {cpu}%")
st.write(f"Memory Usage: {memory}%")
st.write(f"Disk Usage: {disk}%")