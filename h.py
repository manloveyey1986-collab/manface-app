import streamlit as st
import pandas as pd

# --- 1. ตั้งค่าพื้นฐาน ---
st.set_page_config(layout="wide", page_title="Manface Super App", page_icon="♾️")

# ระบบจำว่าตอนนี้เราอยู่หน้าไหน (Default คือ หน้าฟีด)
if 'page' not in st.session_state:
    st.session_state.page = "Feed"

# --- 2. ฟังก์ชันสลับหน้า (หัวใจสำคัญ) ---
def go_to(page_name):
    st.session_state.page = page_name

# --- 3. Sidebar: แหล่งรวมทุกปุ่มที่นายต้องการ ---
with st.sidebar:
    st.markdown("<h2 style='color: #ff69b4;'>💗 Manface</h2>", unsafe_allow_html=True)
    
    st.markdown("### 🏠 หลัก")
    if st.button("🏠 ฟีดข่าว (News Feed)"): go_to("Feed")
    if st.button("🤖 Meta AI (แชทกับ AI)"): go_to("MetaAI")
    
    st.markdown("### 🛒 ช้อปปิ้ง & บันเทิง")
    if st.button("🛒 Marketplace"): go_to("Marketplace")
    if st.button("🎮 เล่นเกม (Gaming)"): go_to("Gaming")
    if st.button("🎬 Reels"): go_to("Reels")
    
    st.markdown("### 📊 ธุรกิจ & โฆษณา")
    if st.button("📈 ตัวจัดการโฆษณา"): go_to("Ads")
    if st.button("💼 Meta Business Suite"): go_to("Business")
    
    st.markdown("### ⚙️ อื่นๆ")
    if st.button("🎂 วันเกิด"): go_to("Birthdays")
    if st.button("⏰ ความทรงจำ"): go_to("Memories")

# --- 4. ส่วนแสดงผลตามหน้าที่เลือก (Main Content) ---

# --- [หน้า: ฟีดข่าว] ---
if st.session_state.page == "Feed":
    st.title("🗞️ ฟีดข่าวของคุณ")
    with st.container(border=True):
        st.text_area("คุณกำลังคิดอะไรอยู่?", placeholder="โพสต์อะไรสักอย่าง...")
        if st.button("โพสต์เลย"): st.balloons()
    st.write("---")
    st.info("กำลังโหลดโพสต์ใหม่ๆ จากเพื่อนของคุณ...")

# --- [หน้า: Meta AI] ---
elif st.session_state.page == "MetaAI":
    st.title("🤖 Meta AI (แชทบอทอัจฉริยะ)")
    st.write("สวัสดี! ผมคือ Meta AI มีอะไรให้ช่วยไหม?")
    prompt = st.chat_input("พิมพ์คำถามที่นี่...")
    if prompt:
        st.write(f"คุณถามว่า: {prompt}")
        st.success("AI กำลังคิดคำตอบให้คุณ... (นี่คือระบบจำลอง)")

# --- [หน้า: Marketplace] ---
elif st.session_state.page == "Marketplace":
    st.title("🛒 Marketplace")
    col1, col2 = st.columns(2)
    with col1:
        st.image("https://via.placeholder.com", caption="iPhone 15 มือสอง - 25,000 บาท")
        st.button("สนใจซื้อ (iPhone)")
    with col2:
        st.image("https://via.placeholder.com", caption="รองเท้าวิ่งสภาพนางฟ้า - 1,200 บาท")
        st.button("สนใจซื้อ (รองเท้า)")

# --- [หน้า: เล่นเกม] ---
elif st.session_state.page == "Gaming":
    st.title("🎮 Manface Gaming")
    st.write("เลือกเกมที่ต้องการเล่น:")
    st.button("🕹️ เกมทายตัวเลข")
    st.button("🎴 เกมเปิดไพ่")

# --- [หน้า: ตัวจัดการโฆษณา] ---
elif st.session_state.page == "Ads":
    st.title("📊 Ads Manager")
    st.metric(label="ยอดเข้าชมโฆษณา", value="15,402 คน", delta="+5%")
    st.write("งบประมาณที่ใช้ไป: 500 บาท")
    st.line_chart([10, 20, 15, 30, 45, 50])

# --- [หน้าอื่น ๆ (ใส่ดักไว้เผื่อยังไม่ได้ทำละเอียด)] ---
else:
    st.title(f"📂 หน้า {st.session_state.page}")
    st.warning(f"กำลังพัฒนาระบบ {st.session_state.page} อย่างเต็มรูปแบบ...")
    if st.button("กลับไปหน้าฟีด"): go_to("Feed")
