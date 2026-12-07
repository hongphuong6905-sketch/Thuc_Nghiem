# PHÂN LOẠI VĂN BẢN KHOA HỌC

## 1. Giới thiệu

Đề tài nghiên cứu ứng dụng các thuật toán học máy vào bài toán phân loại văn bản khoa học theo các chuyên ngành con thuộc lĩnh vực Khoa học máy tính.

## 2. Dữ liệu thực nghiệm

- Tổng số bản ghi sau tiền xử lý: **199.770**.
- Số lượng nhãn phân loại: **40**.
- Nhãn mục tiêu: `primary_category`.
- Văn bản đầu vào: `title` và `abstract`.

**Dữ liệu thực nghiệm:** [https://drive.google.com/drive/folders/1zEcQ-UGTTo7kMclUjeFtVdQdrw8i0QXg]

## 3. Phương pháp thực nghiệm

Sử dụng TF-IDF để trích xuất đặc trưng văn bản và huấn luyện, đánh giá 4 mô hình học máy:

1. Multinomial Naive Bayes.
2. Logistic Regression.
3. Linear Support Vector Machine.
4. Random Forest.

## 4. Công nghệ sử dụng

- Python
- Google Colab
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- TF-IDF
