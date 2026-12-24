

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# 1. CAU HINH GIAO DIEN
# ==================================

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #111111;
    color: #f2f2f2;
}
h1, h2, h3, p, label {
    color: #f2f2f2 !important;
}
div[data-testid="stMetric"] {
    background-color: #1d1d1d;
    border: 1px solid #333333;
    padding: 16px;
    border-radius: 12px;
}
div[data-testid="stMetricValue"] {
    color: #ffffff;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ==================================
# 2. TAO DU LIEU 10 SINH VIEN
# ==================================

data = {
    "Ho_ten": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Nguyễn Thị Phương Chi",
        "Lê Minh Dũng",
        "Phạm Thu Hà",
        "Hoàng Thị Lan",
        "Đỗ Quang Minh",
        "Vũ Hải Nam",
        "Bùi Hoàng Phúc",
        "Đặng Thùy Trang"
    ],

    "Chuyên cần": [8, 9, 9.5, 9.5, 8, 7, 9, 6, 8.5, 9.5],

    "Giữa kỳ": [7.5, 8, 8.5, 9, 7, 5, 8, 4.5, 7.5, 9],

    "Cuối kỳ": [7.8, 8.2, 8.8, 9.2, 6.8, 4.8, 8.6, 4.2, 7.2, 9.4]
}

df = pd.DataFrame(data)


# ==================================
# 3. TINH DIEM VA XEP LOAI
# ==================================

df["Tổng kết"] = (
    df["Chuyên cần"] * 0.2
    + df["Giữa kỳ"] * 0.3
    + df["Cuối kỳ"] * 0.5
).round(2)


def xep_loai(diem):

    if diem >= 8.5:
        return "Giỏi"

    elif diem >= 7:
        return "Khá"

    elif diem >= 5:
        return "Trung bình"

    else:
        return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)


# ==================================
# 4. BANG DIEM VA THONG KE
# ==================================

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.header("Bảng điểm sinh viên")

bang = df.rename(columns={"Ho_ten": "Họ tên"})

st.dataframe(
    bang,
    use_container_width=True,
    hide_index=True
)


# Tinh thong ke

diem_tb = df["Tổng kết"].mean()

sv_cao = df.loc[df["Tổng kết"].idxmax()]

sv_thap = df.loc[df["Tổng kết"].idxmin()]

so_sv_dat = int((df["Tổng kết"] >= 5).sum())


# Hien thi thong ke

st.subheader("Thống kê kết quả học tập")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")

c2.metric(
    "Cao nhất",
    f"{sv_cao['Tổng kết']:.2f}",
    sv_cao["Ho_ten"]
)

c3.metric(
    "Thấp nhất",
    f"{sv_thap['Tổng kết']:.2f}",
    sv_thap["Ho_ten"]
)

c4.metric("Số SV đạt", f"{so_sv_dat}/10")


# ==================================
# 5. TRA CUU SINH VIEN
# ==================================

st.header("Tra cứu sinh viên")

ten_chon = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"].tolist()
)

sv = df[df["Ho_ten"] == ten_chon].iloc[0]

st.markdown(
    f"**Chuyên cần:** {sv['Chuyên cần']:.1f} | "
    f"**Giữa kỳ:** {sv['Giữa kỳ']:.1f} | "
    f"**Cuối kỳ:** {sv['Cuối kỳ']:.1f} | "
    f"**Tổng kết:** {sv['Tổng kết']:.2f} | "
    f"**Xếp loại:** {sv['Xếp loại']}"
)


# ==================================
# 6. BIEU DO DIEM TONG KET
# ==================================

st.header("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(11, 5.5))

bars = ax.bar(
    df["Ho_ten"].str.split().str[-1],
    df["Tổng kết"],
    color="#5B8FD9",
    width=0.72
)

ax.set_title("Điểm tổng kết 10 sinh viên")

ax.set_xlabel("Sinh viên")

ax.set_ylabel("Điểm tổng kết")

ax.set_ylim(0, 10)

ax.set_yticks(range(0, 11, 2))

ax.grid(axis="y", linestyle="--", alpha=0.25)

ax.set_axisbelow(True)


# Hien thi diem tren tung cot

for bar, score in zip(bars, df["Tổng kết"]):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.12,
        f"{score:.2f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

st.pyplot(fig, use_container_width=True)

plt.close(fig)


# ==================================
# 7. THONG TIN NGUOI TAO
# ==================================

st.markdown("---")

st.caption(
    "Người tạo: Nguyễn Minh Hiếu - MSSV: 044208009396"
)
