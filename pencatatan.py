import streamlit as st

def status_pengeluaran(total, budget):
    if total <= budget * 0.7:
        return "Aman & Hemat"
    elif total <= budget:
        return "Mendekati Batas"
    else:
        return "Overbudget"

def hitung_total(daftar_item):
    total = 0
    for item in daftar_item:
        total += item["nominal"]
    return total

st.title(" Kalkulator Pencatatan Pengeluaran kel-18")
st.write("Catat dan hitung pengeluaran harian/bulananmu dengan mudah.")

nama_user = st.text_input("Nama pengguna", value="kelompok 18")
budget = st.number_input("Target budget bulanan (Rp)", min_value=100000, max_value=50000000, value=1500000, step=50000)
kategori = st.selectbox("Kategori pengeluaran", ["Makan & Minum", "Transportasi", "Kebutuhan / Belanja", "Hiburan"])
nominal = st.slider("Nominal pengeluaran (Rp)", min_value=5000, max_value=2000000, value=50000, step=5000)

if "riwayat" not in st.session_state:
    st.session_state.riwayat = [
        {"kategori": "Makan & Minum", "nominal": 150000},
        {"kategori": "Transportasi", "nominal": 100000},
        {"kategori": "Kebutuhan / Belanja", "nominal": 200000}
    ]

if st.button("Catat & Hitung"):
    st.session_state.riwayat.append({
        "kategori": kategori,
        "nominal": nominal
    })

total_keluar = hitung_total(st.session_state.riwayat)
sisa_budget = budget - total_keluar
status = status_pengeluaran(total_keluar, budget)

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.metric(
        label="Total Pengeluaran",
        value=f"Rp {total_keluar:,.0f}",
        delta=f"Sisa: Rp {sisa_budget:,.0f}" if sisa_budget >= 0 else f"Lebih: Rp {abs(sisa_budget):,.0f}",
        delta_color="normal" if sisa_budget >= 0 else "inverse"
    )
with col2:
    st.metric(label="Status Budget", value=status)

if total_keluar <= budget:
    st.success(f"{nama_user}, pengeluaranmu masih dalam status: {status}.")
else:
    st.error(f"{nama_user}, hati-hati! Pengeluaranmu sudah {status}.")

rekap = {
    "Makan & Minum": 0,
    "Transportasi": 0,
    "Kebutuhan / Belanja": 0,
    "Hiburan": 0
}

for item in st.session_state.riwayat:
    kat = item["kategori"]
    if kat in rekap:
        rekap[kat] += item["nominal"]

st.subheader("Daftar Pengeluaran")
st.table(st.session_state.riwayat)

st.subheader("Grafik Pengeluaran per Kategori")
grafik = {
    "kategori": list(rekap.keys()),
    "total": list(rekap.values())
}
st.bar_chart(grafik, x="kategori", y="total")