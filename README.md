PHÂN LOẠI VĂN BẢN KHOA HỌC THEO CÁC CHUYÊN NGÀNH CON THUỘC LĨNH VỰC KHOA HỌC MÁY TÍNH

1. Giới thiệu

Đề tài nghiên cứu ứng dụng các thuật toán học máy vào bài toán phân loại văn bản khoa học theo các chuyên ngành con thuộc lĩnh vực Khoa học máy tính.

2. Dữ liệu thực nghiệm

Tổng số bản ghi sau tiền xử lý: 199.770.

Số lượng nhãn phân loại: 40.

Nhãn mục tiêu: primary_category.

Văn bản đầu vào: title và abstract.

3. Phương pháp thực nghiệm

Sử dụng TF-IDF để trích xuất đặc trưng văn bản và tiến hành huấn luyện, đánh giá 4 mô hình:

Multinomial Naive Bayes.

Logistic Regression.

Linear Support Vector Machine.

Random Forest.

4. Cấu trúc thư mục

code/: Mã nguồn thực nghiệm Google Colab.

data/: Thông tin và hướng dẫn truy cập dữ liệu.

results/: Kết quả thực nghiệm và biểu đồ.

requirements.txt: Các thư viện cần thiết.

5. Công nghệ sử dụng

Python

Google Colab

Pandas, NumPy

Scikit-learn

Matplotlib, Seaborn

TF-IDF
