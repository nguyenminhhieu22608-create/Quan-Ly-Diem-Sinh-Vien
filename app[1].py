import streamlit as st
import pandas as pd
import plotly.express as px

# ==============================
# CẤU HÌNH TRANG
# ==============================
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📊",
    layout="wide"
)

st.title("🎓 QUẢN LÝ ĐIỂM SINH VIÊN")
st.caption("Ứng dụng quản lý, tra cứu và thống kê kết quả học tập")

# ==============================
# 1. DỮ LIỆU SINH VIÊN
# ==============================
data = {
    "Ho_ten": [
        "Nguyễn Minh Hiếu",
        "Trần Thị Bình",
        "Nguyễn Thị Bạch Mai",
        "Lê Văn Lâm",
        "Phạm Thu Hà",
        "Hoàng Thị Nguyên",
        "Đỗ Thành Tài",
        "Vũ Văn Nam",
        "Bùi Xuân Huấn",
        "Đặng Ngọc Yến"
    ],
    "Chuyen_can": [8, 9, 9.5, 9.5, 8, 7, 9, 6, 8.5, 9.5],
    "Giua_ky": [7.5, 8, 8.5, 9, 7, 5, 8, 4.5, 7.5, 9],
    "Cuoi_ky": [7.8, 8.2, 8.8, 9.2, 6.8, 4.8, 8.6, 4.2, 7.2, 9.4]
}

df = pd.DataFrame(data)

# ==============================
# 2. TÍNH ĐIỂM VÀ XẾP LOẠI
# ==============================
# Công thức: Chuyên cần 20%, Giữa kỳ 30%, Cuối kỳ 50%
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# ==============================
# 3. BẢNG ĐIỂM SINH VIÊN
# ==============================
st.subheader("📋 Bảng điểm sinh viên")

display_df = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Cách tính điểm: Tổng kết = Chuyên cần × 20% "
    "+ Giữa kỳ × 30% + Cuối kỳ × 50%."
)

# Cho phép tải bảng điểm
csv_data = display_df.to_csv(index=False).encode("utf-8-sig")
st.download_button(
    label="⬇️ Tải bảng điểm (CSV)",
    data=csv_data,
    file_name="Bang_diem_sinh_vien.csv",
    mime="text/csv"
)

st.divider()

# ==============================
# 4. THỐNG KÊ KẾT QUẢ HỌC TẬP
# ==============================
st.subheader("📊 Thống kê kết quả học tập")

best = df.loc[df["Tong_ket"].idxmax()]
worst = df.loc[df["Tong_ket"].idxmin()]
passed = int((df["Tong_ket"] >= 5).sum())
average = df["Tong_ket"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{average:.2f}")
c2.metric("Điểm cao nhất", f"{best['Tong_ket']:.2f}", best["Ho_ten"])
c3.metric("Điểm thấp nhất", f"{worst['Tong_ket']:.2f}", worst["Ho_ten"])
c4.metric("Số sinh viên đạt", f"{passed}/{len(df)}")

# Thống kê số lượng theo xếp loại
grade_order = ["Giỏi", "Khá", "Trung bình", "Yếu"]
grade_counts = (
    df["Xep_loai"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
    .rename_axis("Xếp loại")
    .reset_index(name="Số sinh viên")
)

left, right = st.columns(2)
with left:
    st.markdown("**Số sinh viên theo xếp loại**")
    grade_fig = px.pie(
        grade_counts,
        names="Xếp loại",
        values="Số sinh viên",
        hole=0.35
    )
    st.plotly_chart(grade_fig, use_container_width=True)

with right:
    st.markdown("**Điểm trung bình các cột điểm**")
    avg_scores = pd.DataFrame({
        "Loại điểm": ["Chuyên cần", "Giữa kỳ", "Cuối kỳ"],
        "Điểm trung bình": [
            df["Chuyen_can"].mean(),
            df["Giua_ky"].mean(),
            df["Cuoi_ky"].mean()
        ]
    })
    avg_fig = px.bar(
        avg_scores,
        x="Loại điểm",
        y="Điểm trung bình",
        text="Điểm trung bình"
    )
    avg_fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    avg_fig.update_yaxes(range=[0, 10])
    st.plotly_chart(avg_fig, use_container_width=True)

st.divider()

# ==============================
# 5. TRA CỨU SINH VIÊN
# ==============================
st.subheader("🔎 Tra cứu sinh viên")

selected_name = st.selectbox(
    "Chọn sinh viên cần tra cứu:",
    df["Ho_ten"].tolist()
)

student = df[df["Ho_ten"] == selected_name].iloc[0]

st.markdown(f"### Kết quả học tập: {selected_name}")
a, b, c = st.columns(3)
a.metric("Chuyên cần", f"{student['Chuyen_can']:.1f}")
b.metric("Giữa kỳ", f"{student['Giua_ky']:.1f}")
c.metric("Cuối kỳ", f"{student['Cuoi_ky']:.1f}")

d, e = st.columns(2)
d.metric("Điểm tổng kết", f"{student['Tong_ket']:.2f}")
e.metric("Xếp loại", student["Xep_loai"])

st.divider()

# ==============================
# 6. BIỂU ĐỒ ĐIỂM TỔNG KẾT
# ==============================
st.subheader("📈 Biểu đồ điểm tổng kết")

fig = px.bar(
    df,
    x="Ho_ten",
    y="Tong_ket",
    text="Tong_ket",
    title=f"Điểm tổng kết của {len(df)} sinh viên",
    labels={
        "Ho_ten": "Sinh viên",
        "Tong_ket": "Điểm tổng kết"
    }
)

fig.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)
fig.update_layout(
    yaxis=dict(range=[0, 10]),
    xaxis_title="Sinh viên",
    yaxis_title="Điểm tổng kết",
    showlegend=False,
    height=520,
    margin=dict(t=70, b=120, l=35, r=25)
)
fig.update_xaxes(tickangle=-25)

st.plotly_chart(fig, use_container_width=True)

# ==============================
# 7. THÔNG TIN NGƯỜI TẠO
# ==============================
st.divider()
st.caption("Người tạo: Nguyễn Minh Hiếu | MSSV: 044208009396")
