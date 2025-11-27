import streamlit as st

# إعداد الصفحة
st.set_page_config(page_title="Math AI", layout="centered")

# إضافة خلفية صورة أرقام عبر CSS
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1050&q=80");
        background-size: cover;
        background-attachment: fixed;
        color: white;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        height: 3em;
        width: 100%;
        border-radius: 8px;
        border: none;
        font-weight: bold;
    }
    .stSlider>div>div>div>div {
        background: rgba(255,255,255,0.3);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# عنوان البرنامج
st.title("🧮 برنامج Math AI التفاعلي")

# تعليمات قصيرة
st.markdown("مرحبًا! أدخل الرقمين واختر العملية، ثم اضغط على **احسب** للحصول على النتيجة.")

# إدخال الأرقام باستخدام sliders
col1, col2 = st.columns(2)
num1 = col1.slider("الرقم الأول:", min_value=-1000, max_value=1000, value=0)
num2 = col2.slider("الرقم الثاني:", min_value=-1000, max_value=1000, value=0)

# اختيار العملية
operation = st.radio("اختر العملية الحسابية:", ["جمع", "طرح", "ضرب", "قسمة"], horizontal=True)

# سجل النتائج في الجلسة
if 'history' not in st.session_state:
    st.session_state.history = []

# زر الحساب
if st.button("احسب"):
    result = None
    if operation == "جمع":
        result = num1 + num2
        symbol = "+"
    elif operation == "طرح":
        result = num1 - num2
        symbol = "-"
    elif operation == "ضرب":
        result = num1 * num2
        symbol = "×"
    elif operation == "قسمة":
        if num2 != 0:
            result = num1 / num2
            symbol = "÷"
        else:
            st.error("❌ لا يمكن القسمة على صفر")

    if result is not None:
        st.success(f"✅ {num1} {symbol} {num2} = {result}")
        st.session_state.history.append(f"{num1} {symbol} {num2} = {result}")

# عرض سجل النتائج بشكل جذاب
if st.session_state.history:
    st.subheader("📜 سجل العمليات السابقة")
    for idx, item in enumerate(reversed(st.session_state.history), 1):
        st.write(f"{idx}. {item}")

# أزرار إضافية للتفاعل
col_reset, col_clear = st.columns(2)
if col_reset.button("🔄 إعادة تعيين الأرقام"):
    st.experimental_rerun()
if col_clear.button("🗑️ مسح سجل النتائج"):
    st.session_state.history = []
    st.experimental_rerun()

# نص توضيحي إضافي
st.info("يمكنك تعديل الأرقام باستخدام الشرائح، اختيار العملية، ومتابعة سجل العمليات في نفس الصفحة.")
