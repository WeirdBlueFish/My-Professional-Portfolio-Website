import streamlit as st
import requests
from streamlit_lottie import st_lottie
from PIL import Image

# --- تنظیمات صفحه ---
st.set_page_config(page_title="Farbod Mehrgan | AI Portfolio", page_icon="🚀", layout="wide")

# --- تابع برای لود کردن انیمیشن ---
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# --- لود کردن استایل‌های CSS (برای حذف حاشیه‌های اضافی) ---
st.markdown("""
<style>
    .css-1d391kg {padding-top: 1rem;} /* فاصله از بالا */
    footer {visibility: hidden;} /* حذف فوتر استریم‌لیت */
    .stProgress > div > div > div > div { background-color: #4CAF50; } /* رنگ نوار پیشرفت */
</style>
""", unsafe_allow_html=True)

# --- دریافت انیمیشن (Coding Animation) ---
lottie_coding = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")

# --- سایدبار ---
with st.sidebar:
    # عکس پروفایل (با هندل کردن ارور)
    try:
        st.image("profile.png", width=150)
    except:
        st.header("👨‍💻") # اگر عکس نبود

    st.title("Farbod Mehrgan")
    st.markdown("**AI Engineer | Data Analyst**")
    st.write("📍 Ahvaz, Iran")
    
    st.write("---")
    # دکمه دانلود رزومه
    try:
        with open("Farbod_Mehrgan_CV_Full_Portfolio.pdf", "rb") as pdf_file:
            st.download_button(
                label="📄 Download Resume (PDF)",
                data=pdf_file,
                file_name="Farbod_Mehrgan_Resume.pdf",
                mime="application/pdf",
                key="resume_download_btn"
            )
    except:
        st.warning("⚠️ Resume file not found.")

    st.write("---")
    st.write("📧 mehrganfarbod@gmail.com")
    st.write("[LinkedIn](https://linkedin.com) | [GitHub](https://github.com/WeirdBlueFish)")

# --- بخش هدر (Header Section) ---
with st.container():
    col1, col2 = st.columns([2, 1]) # ستون چپ متن، ستون راست انیمیشن
    
    with col1:
        st.title("Hi, I am Farbod! 👋")
        st.subheader("Bridging the gap between Industrial Data & AI")
        st.write(
            """
            I am a Computer Engineering student specializing in **Python Automation**, **Computer Vision (YOLO)**, and **Industrial Management**.
            I build tools that solve real-world problems, from managing steel warehouse inventories to analyzing fashion trends.
            """
        )
        st.write("[Check out my GitHub >](https://github.com/WeirdBlueFish)")

    with col2:
        # نمایش انیمیشن
        st_lottie(lottie_coding, height=200, key="coding")

st.write("---")

# --- بخش مهارت‌ها (Skills Section) ---
with st.container():
    st.header("🛠 My Tech Stack")
    
    skill_col1, skill_col2, skill_col3 = st.columns(3)
    
    with skill_col1:
        st.markdown("### 🤖 AI & Vision")
        st.write("Python")
        st.progress(90)
        st.write("YOLOv8 & OpenCV")
        st.progress(75)
        st.write("Tesseract OCR")
        st.progress(80)

    with skill_col2:
        st.markdown("### 📊 Data Science")
        st.write("Pandas & NumPy")
        st.progress(95)
        st.write("Streamlit & Plotly")
        st.progress(100)
        st.write("SQL")
        st.progress(95)
    
    with skill_col3:
        st.markdown("### 🛡️ Core & Security")
        st.write("Automation Scripting")
        st.progress(90)
        st.write("Cryptography")
        st.progress(80)
        st.write("Git & GitHub")
        st.progress(85)

st.write("---")

# --- بخش پروژه‌ها (Projects with Tabs) ---
st.header("💻 Featured Projects")
st.write("Select a category to explore:")

# ساخت تب‌ها برای دسته‌بندی
tab1, tab2, tab3 = st.tabs(["🚀 AI & Engineering", "📊 Data Analysis", "🔐 Security & Tools"])

with tab1:
    st.subheader("Artificial Intelligence & Automation")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 👁️ Real-time Object Detection (YOLOv8)")
        st.write("Optimized AI system for macOS to detect 80+ objects in real-time.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/Real-time-Object-Detection)")
    with c2:
        st.markdown("#### 📄 Smart Document Scanner (OCR)")
        st.write("Automated tool to digitize invoices using Tesseract and OpenCV.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/OCR-Scanner)")

with tab2:
    st.subheader("Data Visualization & Dashboards")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 📈 Crypto Market Dashboard")
        st.write("Live financial dashboard using Streamlit and Yahoo Finance.")
        st.markdown("[🔗 Live App](https://crypto-dashboard-yrd3sxlibygfqfwavjvunx.streamlit.app/)")
    with c2:
        st.markdown("#### 🌍 Geospatial Sales Intelligence")
        st.write("Interactive Folium maps for analyzing customer hotspots in Ahvaz.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/Geospatial-Analysis-Heatmap)")

    c3, c4 = st.columns(2)
    with c3:
        st.markdown("#### 🌡️ Weather Analysis & Visualization")
        st.write("This project focuses on analyzing weather patterns in Ahvaz, known for its extreme temperatures.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/Weather-Data)")
    with c4:
        st.markdown("#### 📌 Weather Telegram Bot")
        st.write("Give any city name to Bot and get the weather informations.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/WeatherTBot)")

with tab3:
    st.subheader("Cybersecurity & Utilities")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 🔐 Secure Password Manager")
        st.write("CLI tool with Fernet Encryption and SHA-256 Hashing.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/Password-Manager)")
    with c2:
        st.markdown("#### 📊 Animated Bar Chart Race")
        st.write("This project visualizes sales trends over time using a dynamic Bar Chart Race.")
        st.markdown("[🔗 GitHub Repo](https://github.com/WeirdBlueFish/Bar-Chart-Race)")

st.write("---")

# --- فرم تماس (Contact) ---
with st.container():
    st.header("📬 Get In Touch")
    st.write("Have a project in mind? Let's talk!")
    
    contact_form = """
    <form action="https://formsubmit.co/mehrganfarbod@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your Name" required style="width: 100%; padding: 10px; margin: 5px 0; border: 1px solid #ccc; border-radius: 5px;">
        <input type="email" name="email" placeholder="Your Email" required style="width: 100%; padding: 10px; margin: 5px 0; border: 1px solid #ccc; border-radius: 5px;">
        <textarea name="message" placeholder="Your Message" required style="width: 100%; padding: 10px; margin: 5px 0; border: 1px solid #ccc; border-radius: 5px;"></textarea>
        <button type="submit" style="background-color: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer;">Send Message</button>
    </form>
    """
    left_column, right_column = st.columns(2)
    with left_column:
        st.markdown(contact_form, unsafe_allow_html=True)
    with right_column:
        st.empty()