import streamlit as st
import pandas as pd

st.title("📊 แอปวิเคราะห์ข้อมูลเบื้องต้น")

# --- Upload & read CSV ---
uploaded_file = st.file_uploader("อัปโหลดไฟล์ CSV", type=["csv"])
if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)  # หากมีปัญหา encoding ลองใส่ encoding="utf-8-sig" หรือ errors="ignore"
    except Exception as e:
        st.error(f"อ่านไฟล์ไม่สำเร็จ: {e}")
        df = None

    if df is not None and not df.empty:
        # เก็บ df ไว้ใช้งานภายหลัง (ช่วงที่ 5 ฯลฯ)
        st.session_state["df"] = df
    else:
        st.warning("ไฟล์ว่างหรืออ่านไม่สำเร็จ")
else:
    # กรณีไม่มีไฟล์และยังไม่เคยอัปโหลด
    df = st.session_state.get("df", None)

# --- ใช้ df อย่างปลอดภัยจากนี้ไป ---
if df is not None and not df.empty:
    st.subheader("แสดงข้อมูลตัวอย่าง")
    st.dataframe(df.head())

    st.subheader("ข้อมูลสถิติ (Descriptive Statistics)")
    # เผื่อคอลัมน์ไม่เป็นตัวเลขทั้งหมด ให้ select เฉพาะ numeric ก่อน
    numeric_df = df.select_dtypes(include="number")
    if not numeric_df.empty:
        st.write(numeric_df.describe())
    else:
        st.info("ยังไม่พบคอลัมน์ตัวเลขสำหรับสรุปสถิติ")

    # ===== ช่วงที่ 5: Mini Dashboard =====
    st.subheader("📈 Mini Dashboard")

    # metric พื้นฐาน
    col1, col2 = st.columns(2)
    with col1:
        st.metric("จำนวนแถว (rows)", len(df))
    with col2:
        st.metric("จำนวนคอลัมน์ (cols)", df.shape[1])

    # กราฟสรุปเฉพาะคอลัมน์ตัวเลข
    if not numeric_df.empty:
        st.caption("กราฟเส้นจากคอลัมน์เชิงตัวเลขทั้งหมด")
        st.line_chart(numeric_df)
    else:
        st.warning("ไม่มีคอลัมน์เชิงตัวเลขให้พล็อตกราฟ — โปรดตรวจสอบไฟล์หรือแปลงคอลัมน์เป็นตัวเลขก่อน")

else:
    st.info("โปรดอัปโหลดไฟล์ CSV เพื่อเริ่มวิเคราะห์")
