import streamlit as st

st.set_page_config(page_title="ระบบรับสมัครนักกีฬา", page_icon="🏅", layout="centered")

st.title("🏅 ระบบรับสมัครนักกีฬา")
st.markdown("---")

st.header("🏠 หน้าแรก (Home)")
st.write("""
ยินดีต้อนรับสู่ระบบรับสมัครนักกีฬาออนไลน์  
คุณสามารถเลือกเมนูด้านซ้ายเพื่อ:
- 📝 กรอกแบบฟอร์มสมัครใหม่  
- 📋 ดูรายชื่อผู้สมัครทั้งหมด
""")

st.image("https://cdn-icons-png.flaticon.com/512/2965/2965567.png", width=200)

st.success("เลือกเมนูด้านซ้ายเพื่อเริ่มต้นใช้งาน 🧭")
