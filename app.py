import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu giống bài của bạn
tieude = ["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]
nguoi1 = ["Lan", 9, 7, 8]
nguoi2 = ["Hùng", 8, 5, 5]
nguoi3 = ["Giang", 7, 7, 8]
nguoi4 = ["Ngân", 9, 8, 8]
nguoi5 = ["Uyên", 10, 9, 7]
nguoi6 = ["Kim", 8, 7, 7]
nguoi7 = ["My", 6, 4, 5]
nguoi8 = ["Hiếu", 5, 2, 3]
nguoi9 = ["Nhi", 7, 6, 3]
nguoi10 = ["Duy Khánh", 10, 10, 9]

ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

for nguoi in ds:
    dtk = round(0.2 * nguoi[1] + 0.3 * nguoi[2] + 0.5 * nguoi[3], 2)
    nguoi.append(dtk)
    if dtk >= 8.5:
        xl = "Giỏi"
    elif dtk >= 7.0:
        xl = "Khá"
    elif dtk >= 5.0:
        xl = "Trung bình"
    else:
        xl = "Yếu"
    nguoi.append(xl)

# Chuyển thành bảng DataFrame để hiển thị đẹp trên web
df = pd.DataFrame(ds, columns=tieude)

# 1. Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 2. Hiển thị thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Số SV đạt", f"{so_dat}/{len(df)}")
col3.metric("Cao nhất", sv_max["Họ tên"], f"{sv_max['Tổng kết']} điểm")
col4.metric("Thấp nhất", sv_min["Họ tên"], f"{sv_min['Tổng kết']} điểm")

# 3. Danh sách xổ xuống (Selectbox) chọn sinh viên
st.subheader("3. Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Họ tên"])
sv = df[df["Họ tên"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv["Chuyên cần"])
c2.metric("Giữa kỳ", sv["Giữa kỳ"])
c3.metric("Cuối kỳ", sv["Cuối kỳ"])
c4.metric("Tổng kết", sv["Tổng kết"])
c5.metric("Xếp loại", sv["Xếp loại"])

# 4. Biểu đồ cột (tên nằm thẳng ngang)
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(df["Họ tên"], df["Tổng kết"], color="steelblue")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên người")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=0)
st.pyplot(fig)

# 5. Thông tin người tạo ở cuối trang (chữ nhỏ)
st.markdown("---")
st.markdown(
    "<div style='text-align: center; font-size: 12px; color: gray;'>"
    "Người tạo: Nguyễn Thị Mỹ Dung - MSSV: 051308010828"
    "</div>",
    unsafe_allow_html=True
)
