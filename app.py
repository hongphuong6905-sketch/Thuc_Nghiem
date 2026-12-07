import os
import re
import joblib
import pandas as pd
import plotly.express as px
import streamlit as st

# =========================
# CẤU HÌNH TRANG
# =========================
st.set_page_config(
    page_title="Scientific AI | Phân loại văn bản khoa học",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# BẢNG ÁNH XẠ 40 CHUYÊN NGÀNH cs.*
# =========================
CS_CATEGORIES = {
    "cs.AI": "Artificial Intelligence (Trí tuệ nhân tạo)",
    "cs.AR": "Hardware Architecture (Kiến trúc phần cứng)",
    "cs.CC": "Computational Complexity (Độ phức tạp tính toán)",
    "cs.CE": "Computational Engineering, Finance, and Science",
    "cs.CG": "Computational Geometry (Hình học tính toán)",
    "cs.CL": "Computation and Language (Xử lý ngôn ngữ tự nhiên)",
    "cs.CR": "Cryptography and Security (Mật mã và An toàn thông tin)",
    "cs.CV": "Computer Vision and Pattern Recognition (Thị giác máy tính)",
    "cs.CY": "Computers and Society (Máy tính và Xã hội)",
    "cs.DB": "Databases (Cơ sở dữ liệu)",
    "cs.DC": "Distributed, Parallel, and Cluster Computing (Tính toán phân tán)",
    "cs.DL": "Digital Libraries (Thư viện số)",
    "cs.DM": "Discrete Mathematics (Toán rời rạc)",
    "cs.DS": "Data Structures and Algorithms (Cấu trúc dữ liệu và Giải thuật)",
    "cs.ET": "Emerging Technologies (Công nghệ mới nổi)",
    "cs.FL": "Formal Languages and Automata Theory (Ngôn ngữ hình thức)",
    "cs.GL": "General Literature (Tài liệu tổng quát)",
    "cs.GR": "Graphics (Đồ họa máy tính)",
    "cs.GT": "Computer Science and Game Theory (Lý thuyết trò chơi)",
    "cs.HC": "Human-Computer Interaction (Tương tác người - máy)",
    "cs.IR": "Information Retrieval (Truy xuất thông tin)",
    "cs.IT": "Information Theory (Lý thuyết thông tin)",
    "cs.LG": "Machine Learning (Học máy)",
    "cs.LO": "Logic in Computer Science (Logic trong Khoa học máy tính)",
    "cs.MA": "Multiagent Systems (Hệ đa tác tử)",
    "cs.MM": "Multimedia (Đa phương tiện)",
    "cs.MS": "Mathematical Software (Phần mềm toán học)",
    "cs.NA": "Numerical Analysis (Giải tích số)",
    "cs.NE": "Neural and Evolutionary Computing (Tính toán nơ-ron và tiến hóa)",
    "cs.NI": "Networking and Internet Architecture (Mạng máy tính)",
    "cs.OH": "Other Computer Science (Khoa học máy tính khác)",
    "cs.OS": "Operating Systems (Hệ điều hành)",
    "cs.PF": "Performance (Hiệu năng hệ thống)",
    "cs.PL": "Programming Languages (Ngôn ngữ lập trình)",
    "cs.RO": "Robotics (Robot học)",
    "cs.SC": "Symbolic Computation (Tính toán ký hiệu)",
    "cs.SD": "Sound (Âm thanh)",
    "cs.SE": "Software Engineering (Kỹ thuật phần mềm)",
    "cs.SI": "Social and Information Networks (Mạng xã hội và thông tin)",
    "cs.SY": "Systems and Control (Hệ thống và Điều khiển)"
}

# =========================
# CSS GIAO DIỆN
# =========================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Be Vietnam Pro', sans-serif;
}

.stApp {
    background: #F4F7FB;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10243A 0%, #183B55 100%);
}

[data-testid="stSidebar"] > div > div > *:not([data-testid="stAlert"]):not(.status-badge),
[data-testid="stSidebar"] [data-testid="stRadio"] label,
[data-testid="stSidebar"] [data-testid="stRadio"] p {
    color: #F4F8FC !important;
}

.sidebar-title {
    font-size: 23px;
    font-weight: 800;
    color: #FFFFFF !important;
    padding: 12px 0 4px 0;
}

.sidebar-sub {
    color: #B9D4E5 !important;
    font-size: 12px;
    margin-bottom: 22px;
}

.status-ready {
    background: #D1FAE5;
    color: #065F46 !important;
    border: 1px solid #6EE7B7;
    border-radius: 10px;
    padding: 11px 14px;
    font-size: 13.5px;
    font-weight: 700;
}

.status-error {
    background: #FEE2E2;
    color: #991B1B !important;
    border: 1px solid #FCA5A5;
    border-radius: 10px;
    padding: 11px 14px;
    font-size: 13.5px;
    font-weight: 700;
}

.hero {
    background: linear-gradient(120deg, #10243A, #176D78);
    padding: 36px;
    border-radius: 22px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 10px 30px rgba(16,36,58,.12);
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
    line-height: 1.3;
    margin-bottom: 10px;
}

.hero p {
    color: #D9EDF1;
    font-size: 15px;
    margin-bottom: 0;
}

.section-title {
    color: #17344D;
    font-size: 22px;
    font-weight: 800;
    margin: 22px 0 14px 0;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #E3EAF1;
    box-shadow: 0 5px 18px rgba(20,45,70,.045);
}

.metric-label {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
    margin-top: 6px;
}

.metric-value {
    color: #17344D;
    font-size: 31px;
    font-weight: 800;
    margin-top: 6px;
}

.info-card {
    background: white;
    border: 1px solid #E3EAF1;
    border-radius: 17px;
    padding: 22px;
    height: 100%;
}

.info-card h3 {
    color: #176D78;
    font-size: 18px;
    margin-top: 8px;
}

.info-card p {
    color: #627387;
    font-size: 14px;
    line-height: 1.7;
}

.result-card {
    background: linear-gradient(120deg, #E5F7F3, #EFF5FF);
    border: 1px solid #B9E4DA;
    padding: 26px;
    border-radius: 18px;
    text-align: center;
    margin-top: 18px;
}

.result-label {
    color: #52716D;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 0.6px;
}

.result-code {
    color: #087D70;
    font-size: 40px;
    font-weight: 800;
    margin: 8px 0;
}

.result-sub {
    color: #17344D;
    font-size: 15px;
    font-weight: 600;
}

div.stButton > button {
    background: linear-gradient(100deg, #147D85, #20A994);
    color: white;
    border: none;
    border-radius: 11px;
    padding: 12px 24px;
    font-weight: 700;
    min-height: 46px;
}

div.stButton > button:hover {
    background: linear-gradient(100deg, #105E69, #168C7E);
    color: white;
    border: none;
}

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E3EAF1;
}

.footer {
    text-align: center;
    color: #8A99A8;
    font-size: 12px;
    padding: 25px 0 10px 0;
}
</style>
""", unsafe_allow_html=True)

# =========================
# ĐƯỜNG DẪN VÀ TẢI MÔ HÌNH
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARTIFACT_DIR = os.path.join(BASE_DIR, "artifacts")


@st.cache_resource
def load_models():
    vectorizer = joblib.load(os.path.join(ARTIFACT_DIR, "tfidf_vectorizer.joblib"))
    models = joblib.load(os.path.join(ARTIFACT_DIR, "models.joblib"))
    return vectorizer, models


@st.cache_data
def load_results():
    path = os.path.join(ARTIFACT_DIR, "results.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()


try:
    tfidf, models = load_models()
    model_loaded = True
    load_error = ""
except Exception as e:
    model_loaded = False
    tfidf, models = None, {}
    load_error = str(e)

results_df = load_results()

# =========================
# THANH ĐIỀU HƯỚNG
# =========================
with st.sidebar:
    st.markdown('<div class="sidebar-title">📚 Scientific AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">HỆ THỐNG PHÂN LOẠI VĂN BẢN KHOA HỌC</div>', unsafe_allow_html=True)

    page = st.radio(
        "ĐIỀU HƯỚNG",
        [
            "🏠  Trang chủ",
            "🔍  Phân loại bài báo",
            "📊  Kết quả thực nghiệm",
            "ℹ️  Thông tin đề tài"
        ],
        label_visibility="visible"
    )

    st.markdown("---")
    if model_loaded:
        st.markdown('<div class="status-badge status-ready">✅ Hệ thống đã sẵn sàng</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-badge status-error">❌ Chưa tải được mô hình</div>', unsafe_allow_html=True)

    st.markdown(
        '<div style="color:#B9D4E5 !important;font-size:11px;margin-top:32px;">'
        'MACHINE LEARNING PROJECT<br>TF-IDF · TEXT CLASSIFICATION'
        '</div>',
        unsafe_allow_html=True
    )

# =========================
# TRANG CHỦ
# =========================
if page == "🏠  Trang chủ":
    st.markdown("""
    <div class="hero">
        <div style="font-size:13px;font-weight:700;letter-spacing:2px;color:#8FE3D0;">
            ARTIFICIAL INTELLIGENCE · MACHINE LEARNING
        </div>
        <h1>HỆ THỐNG PHÂN LOẠI<br>VĂN BẢN KHOA HỌC</h1>
        <p>
            Ứng dụng học máy vào phân loại bài báo khoa học theo các chuyên ngành con thuộc lĩnh vực Khoa học máy tính.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Tổng quan hệ thống</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    metrics = [
        ("📄", "Số bản ghi sạch", "199.770"),
        ("🧠", "Số chuyên ngành (cs.*)", "40"),
        ("⚙️", "Số mô hình khảo sát", "4")
    ]

    for col, (icon, label, val) in zip([c1, c2, c3], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size:25px;">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{val}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Các chức năng chính</div>', unsafe_allow_html=True)

    a, b, c = st.columns(3)
    cards = [
        (a, "🔍", "Phân loại bài báo", "Nhập tiêu đề và nội dung tóm tắt để hệ thống dự đoán mã chuyên ngành con thuộc nhóm cs.*."),
        (b, "📊", "Đánh giá mô hình", "Theo dõi và so sánh kết quả thực nghiệm của bốn thuật toán học máy trên cùng tập kiểm tra."),
        (c, "🧠", "Biểu diễn TF-IDF", "Chuyển đổi văn bản thành vector thưa 100.000 chiều (unigram & bigram) trước khi suy luận.")
    ]

    for col, icon, title, desc in cards:
        with col:
            st.markdown(f"""
            <div class="info-card">
                <div style="font-size:30px;">{icon}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="footer">SCIENTIFIC AI CLASSIFICATION SYSTEM · MACHINE LEARNING PROJECT</div>', unsafe_allow_html=True)

# =========================
# TRANG PHÂN LOẠI
# =========================
elif page == "🔍  Phân loại bài báo":
    st.markdown("""
    <div class="hero">
        <h1>PHÂN LOẠI BÀI BÁO KHOA HỌC</h1>
        <p>Nhập tiêu đề và phần tóm tắt để mô hình dự đoán chuyên ngành con thuộc lĩnh vực Khoa học máy tính.</p>
    </div>
    """, unsafe_allow_html=True)

    if not model_loaded:
        st.error("Không thể tải mô hình. Hãy kiểm tra thư mục artifacts.")
        st.code(load_error)
    else:
        st.markdown('<div class="section-title">Thông tin bài báo</div>', unsafe_allow_html=True)

        model_keys = list(models.keys())
        default_idx = model_keys.index("Linear SVM") if "Linear SVM" in model_keys else 0

        with st.form("prediction_form"):
            title = st.text_input(
                "📌 Tiêu đề bài báo (Title)",
                placeholder="Ví dụ: Attention Is All You Need"
            )
            abstract = st.text_area(
                "📝 Nội dung tóm tắt (Abstract)",
                placeholder="Nhập nội dung tóm tắt của bài báo...",
                height=220
            )
            model_name = st.selectbox(
                "⚙️ Lựa chọn mô hình",
                model_keys,
                index=default_idx
            )
            submitted = st.form_submit_button(
                "✦  PHÂN LOẠI CHUYÊN NGÀNH",
                use_container_width=True
            )

        if submitted:
            if not title.strip() or not abstract.strip():
                st.warning("Vui lòng nhập đầy đủ cả tiêu đề và nội dung tóm tắt.")
            else:
                with st.spinner("Hệ thống đang phân tích văn bản..."):
                    text = re.sub(r"\s+", " ", (title.strip() + " " + abstract.strip()).lower()).strip()
                    X_input = tfidf.transform([text])
                    prediction = models[model_name].predict(X_input)[0]
                    full_category = CS_CATEGORIES.get(prediction, "")

                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">CHUYÊN NGÀNH DỰ ĐOÁN</div>
                    <div class="result-code">{prediction}</div>
                    <div class="result-sub">{full_category}</div>
                    <div style="color:#52716D;font-size:13px;margin-top:6px;">
                        Mô hình sử dụng: {model_name}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                st.success("Đã hoàn thành quá trình phân loại.")

# =========================
# TRANG KẾT QUẢ
# =========================
elif page == "📊  Kết quả thực nghiệm":
    st.markdown("""
    <div class="hero">
        <h1>KẾT QUẢ THỰC NGHIỆM</h1>
        <p>So sánh hiệu quả phân loại và thời gian huấn luyện của bốn mô hình trên 39.954 mẫu kiểm tra.</p>
    </div>
    """, unsafe_allow_html=True)

    if results_df.empty:
        st.warning("Chưa tìm thấy results.csv trong thư mục artifacts.")
    else:
        model_col = "Model" if "Model" in results_df.columns else ("Mô hình" if "Mô hình" in results_df.columns else None)
        time_col = "Training Time (s)" if "Training Time (s)" in results_df.columns else ("Thời gian (giây)" if "Thời gian (giây)" in results_df.columns else None)

        st.markdown('<div class="section-title">Bảng so sánh mô hình</div>', unsafe_allow_html=True)

        fmt_dict = {}
        for col in ["Accuracy", "Macro Precision", "Macro Recall", "Macro F1-score"]:
            if col in results_df.columns:
                fmt_dict[col] = "{:.2%}"
        if time_col:
            fmt_dict[time_col] = "{:.2f}"

        st.dataframe(
            results_df.style.format(fmt_dict, na_rep="-"),
            use_container_width=True,
            hide_index=True
        )

        metric_options = [
            m for m in ["Macro F1-score", "Accuracy", "Macro Precision", "Macro Recall"]
            if m in results_df.columns
        ]

        if metric_options and model_col:
            st.markdown('<div class="section-title">Biểu đồ đánh giá</div>', unsafe_allow_html=True)
            selected_metric = st.selectbox("Chọn chỉ số đánh giá", metric_options, index=0)

            fig = px.bar(
                results_df,
                x=model_col,
                y=selected_metric,
                color=model_col,
                text=results_df[selected_metric].apply(lambda x: f"{x:.2%}"),
                title=f"So sánh {selected_metric} giữa các mô hình",
                template="plotly_white"
            )

            fig.update_layout(
                showlegend=False,
                plot_bgcolor="white",
                paper_bgcolor="white",
                font=dict(family="Be Vietnam Pro", color="#17344D"),
                yaxis=dict(tickformat=".0%", range=[0, 1]),
                margin=dict(l=20, r=20, t=60, b=30)
            )

            fig.update_traces(
                textposition="outside",
                cliponaxis=False
            )

            st.plotly_chart(fig, use_container_width=True)

# =========================
# TRANG THÔNG TIN
# =========================
elif page == "ℹ️  Thông tin đề tài":
    st.markdown("""
    <div class="hero">
        <h1>THÔNG TIN ĐỀ TÀI</h1>
        <p>Giới thiệu phạm vi nghiên cứu, bộ dữ liệu và quy trình thực nghiệm.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Tên đề tài</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-card">
        <h3>Ứng dụng học máy vào phân loại văn bản khoa học</h3>
        <p>
            Đề tài nghiên cứu và so sánh bốn thuật toán học máy có giám sát để phân loại đơn nhãn bài báo khoa học
            vào 40 chuyên ngành con thuộc nhóm Khoa học máy tính (cs.*) dựa trên tiêu đề (title) và tóm tắt (abstract).
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Phương pháp thực hiện</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>01. Làm sạch và tiền xử lý dữ liệu</h3>
            <p>Khử trùng lặp hoàn toàn, loại bỏ các nhóm trùng nội dung nhưng xung đột nhãn, giữ lại 199.770 bản ghi và chuẩn hóa văn bản.</p>
            <h3>02. Biểu diễn đặc trưng TF-IDF</h3>
            <p>Trích xuất tối đa 100.000 đặc trưng (unigram &amp; bigram), chỉ fit trên tập huấn luyện (80%) để tránh rò rỉ dữ liệu.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>03. Huấn luyện 4 mô hình</h3>
            <p>Multinomial Naïve Bayes, Logistic Regression, Linear SVM (LinearSVC) và Random Forest.</p>
            <h3>04. Đánh giá và so sánh</h3>
            <p>Đánh giá trên 39.954 mẫu kiểm tra bằng Accuracy, Macro Precision, Macro Recall, Macro F1-score và thời gian huấn luyện.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="footer">SCIENTIFIC AI CLASSIFICATION SYSTEM</div>', unsafe_allow_html=True)
