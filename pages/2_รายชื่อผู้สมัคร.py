import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="รายชื่อผู้สมัคร", page_icon="📋")

st.title("📋 รายชื่อผู้สมัครนักกีฬา")

if os.path.exists("athlete_register.csv"):
    df = pd.read_csv("athlete_register.csv", header=None)
    df.columns = [
        "ชื่อ", "นามสกุล", "เพศ", "เบอร์โทรศัพท์", "อีเมล", "วันเกิด",
        "ชนิดกีฬา", "ประเภท/รุ่น", "ตำแหน่ง", "ระดับฝีมือ", "ผลงาน"
    ]
    st.dataframe(df, use_container_width=True)
    st.download_button(
        "📥 ดาวน์โหลดรายชื่อทั้งหมด (CSV)",
        df.to_csv(index=False).encode("utf-8"),
        "athlete_register_all.csv",
        "text/csv"
    )
else:
    st.warning("ยังไม่มีข้อมูลผู้สมัครในระบบ 😅")
