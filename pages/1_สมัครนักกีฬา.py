import streamlit as st
import pandas as pd

st.set_page_config(page_title="สมัครนักกีฬา", page_icon="📝")

st.title("📝 สมัครนักกีฬา")
st.write("กรอกข้อมูลให้ครบถ้วน แล้วกดบันทึกข้อมูล")

if "page" not in st.session_state:
    st.session_state.page = 1
if "data" not in st.session_state:
    st.session_state.data = {}

# ----------------------------
# หน้าที่ 1: ข้อมูลส่วนตัว
# ----------------------------
if st.session_state.page == 1:
    st.subheader("1️⃣ ข้อมูลส่วนตัว")
    first = st.text_input("ชื่อ")
    last = st.text_input("นามสกุล")
    gender = st.selectbox("เพศ", ["", "ชาย", "หญิง", "อื่น ๆ"])
    phone = st.text_input("เบอร์โทรศัพท์")
    email = st.text_input("อีเมล (ถ้ามี)")
    birth = st.date_input("วันเกิด")

    if st.button("ถัดไป ➡️"):
        st.session_state.data["personal"] = {
            "first": first,
            "last": last,
            "gender": gender,
            "phone": phone,
            "email": email,
            "birth": str(birth),
        }
        st.session_state.page = 2
        st.rerun()

# ----------------------------
# หน้าที่ 2: ข้อมูลกีฬา
# ----------------------------
elif st.session_state.page == 2:
    st.subheader("2️⃣ ข้อมูลกีฬา")
    sport = st.text_input("ชนิดกีฬา")
    category = st.text_input("ประเภท/รุ่น")
    position = st.text_input("ตำแหน่ง")
    level = st.selectbox("ระดับฝีมือ", ["", "ระดับโรงเรียน", "ระดับอำเภอ/จังหวัด", "ระดับชาติ", "บุคคลทั่วไป"])
    achievement = st.text_area("ผลงาน/เหรียญ (สั้น ๆ)")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ ย้อนกลับ"):
            st.session_state.page = 1
            st.rerun()
    with col2:
        if st.button("ถัดไป ➡️"):
            st.session_state.data["sport"] = {
                "sport": sport,
                "category": category,
                "position": position,
                "level": level,
                "achievement": achievement,
            }
            st.session_state.page = 3
            st.rerun()

# ----------------------------
# หน้าที่ 3: ตรวจสอบและยืนยัน
# ----------------------------
elif st.session_state.page == 3:
    st.subheader("3️⃣ ตรวจสอบข้อมูลก่อนยืนยัน")

    st.write("**ข้อมูลส่วนตัว:**")
    st.json(st.session_state.data.get("personal", {}))

    st.write("**ข้อมูลกีฬา:**")
    st.json(st.session_state.data.get("sport", {}))

    if st.button("⬅️ แก้ไขข้อมูลกีฬา"):
        st.session_state.page = 2
        st.rerun()

    if st.button("✅ ยืนยันการสมัคร"):
        df = pd.DataFrame([{
            **st.session_state.data.get("personal", {}),
            **st.session_state.data.get("sport", {})
        }])
        df.to_csv("athlete_register.csv", mode="a", header=False, index=False)
        st.success("บันทึกข้อมูลสำเร็จ ✅")
        st.session_state.page = 1
        st.session_state.data = {}
