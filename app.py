import streamlit as st
import pandas as pd
import json
from pathlib import Path
from datetime import date, datetime

st.set_page_config(
    page_title="Deapril Task Space",
    page_icon="🌷",
    layout="wide"
)

# DAFTAR MATA KULIAH
MATA_KULIAH = [
    "Ekonomi Publik Lanjutan",
    "Bisnis dan Komunitas",
    "Ekonomi Internasional II",
    "Inovasi Keuangan",
    "Ekonomi Regional",
    "ESDA dan Lingkungan",
    "Perekonomian Indonesia",
    "Ekonomi Pembangunan II",
    "Ekonomi Industri"
]

FILE = Path("tugas_deapril.json")

# LOAD DATA
def load_data():
    if FILE.exists():
        try:
            return json.loads(FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_data():
    FILE.write_text(
        json.dumps(st.session_state.tasks, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

if "tasks" not in st.session_state:
    st.session_state.tasks = load_data()

# DESAIN CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg,#FBF7FF,#FFF5F8);
}

[data-testid="stSidebar"] {
    background-color: #EEE7FA;
}

.hero {
    background: linear-gradient(120deg,#E8DDF9,#F9DDEB);
    padding: 35px;
    border-radius: 25px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #574477;
    font-size: 36px;
    font-weight: 800;
}

.hero p {
    color: #79698F;
}

.metric {
    background: white;
    padding: 22px;
    border-radius: 20px;
    border: 1px solid #EDE4F5;
    box-shadow: 0 5px 15px #DCD2E633;
}

.metric h2 {
    color: #8068A8;
    font-size: 30px;
}

.metric p {
    color: #8B819A;
    font-size: 13px;
}

div.stButton > button {
    border-radius: 12px;
    background: #E9DDF8;
    color: #594477;
    border: none;
    font-weight: 600;
}

h1, h2, h3 {
    color: #594477;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("# 🌷 DEAPRIL")
    st.caption("My Personal Academic Planner")
    st.divider()

    menu = st.radio(
        "MENU",
        [
            "🏠 Dashboard",
            "📝 Tambah Tugas",
            "📚 Semua Tugas",
            "📊 Statistik"
        ]
    )

    st.divider()
    st.markdown("### 📖 Mata Kuliah")

    for mk in MATA_KULIAH:
        st.write("✿", mk)

    st.divider()
    st.caption("Made with ♡ for Dea Aprilia")

# HEADER
st.markdown("""
<div class="hero">
    <h1>Deapril Task Space ✨</h1>
    <p>Organize your tasks, manage your deadlines, achieve your dreams.</p>
</div>
""", unsafe_allow_html=True)

tasks = st.session_state.tasks
today = date.today()

# DASHBOARD
if menu == "🏠 Dashboard":

    total = len(tasks)
    selesai = sum(t["status"] == "Selesai" for t in tasks)
    belum = total - selesai
    terlambat = sum(
        t["status"] != "Selesai"
        and date.fromisoformat(t["deadline"]) < today
        for t in tasks
    )

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("📚 Total Tugas", total),
        ("📝 Belum Selesai", belum),
        ("🌟 Selesai", selesai),
        ("⏰ Terlambat", terlambat)
    ]

    for col, (label, value) in zip(
        [col1, col2, col3, col4], metrics
    ):
        with col:
            st.markdown(
                f"""
                <div class="metric">
                    <p>{label}</p>
                    <h2>{value}</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    st.subheader("🌸 Progress Akademik")

    progress = selesai / total if total else 0
    st.progress(progress)
    st.write(f"{progress*100:.0f}% tugas telah diselesaikan")

    st.divider()
    st.subheader("📌 Deadline Terdekat")

    aktif = [
        t for t in tasks
        if t["status"] != "Selesai"
    ]

    aktif.sort(key=lambda x: x["deadline"])

    if aktif:
        for t in aktif[:5]:
            st.info(
                f"📚 {t['matkul']} | {t['judul']} "
                f"| Deadline: {t['deadline']}"
            )
    else:
        st.success("Belum ada tugas aktif. Good job! 💗")

# TAMBAH TUGAS
elif menu == "📝 Tambah Tugas":

    st.subheader("📝 Tambahkan Tugas Baru")
    st.write("Jangan sampai ada tugas yang terlewat!")

    with st.form("form_tugas"):

        judul = st.text_input(
            "Nama Tugas",
            placeholder="Masukkan nama tugas..."
        )

        matkul = st.selectbox(
            "Mata Kuliah",
            MATA_KULIAH
        )

        jenis = st.selectbox(
            "Jenis Tugas",
            [
                "Individu",
                "Kelompok",
                "Makalah",
                "Presentasi",
                "Review Jurnal",
                "Lainnya"
            ]
        )

        deadline = st.date_input(
            "Deadline",
            value=today
        )

        status = st.selectbox(
            "Status",
            [
                "Belum dikerjakan",
                "Sedang dikerjakan",
                "Selesai"
            ]
        )

        catatan = st.text_area("Catatan tambahan")

        simpan = st.form_submit_button(
            "💗 SIMPAN TUGAS",
            use_container_width=True
        )

        if simpan:
            if not judul.strip():
                st.error("Nama tugas wajib diisi!")
            else:
                tasks.append({
                    "judul": judul,
                    "matkul": matkul,
                    "jenis": jenis,
                    "deadline": deadline.isoformat(),
                    "status": status,
                    "catatan": catatan
                })

                save_data()
                st.success("Tugas berhasil disimpan! 🌷")
                st.rerun()

# SEMUA TUGAS
elif menu == "📚 Semua Tugas":

    st.subheader("📚 Semua Daftar Tugas")

    filter_mk = st.selectbox(
        "Filter Mata Kuliah",
        ["Semua"] + MATA_KULIAH
    )

    cari = st.text_input("🔎 Cari nama tugas")

    filtered = tasks.copy()

    if filter_mk != "Semua":
        filtered = [
            t for t in filtered
            if t["matkul"] == filter_mk
        ]

    if cari:
        filtered = [
            t for t in filtered
            if cari.lower() in t["judul"].lower()
        ]

    if not filtered:
        st.info("Belum ada tugas yang ditemukan.")

    for i, t in enumerate(filtered):
        with st.expander(f"📌 {t['judul']}"):

            st.write("Mata Kuliah:", t["matkul"])
            st.write("Jenis:", t["jenis"])
            st.write("Deadline:", t["deadline"])
            st.write("Catatan:", t["catatan"])

            status_baru = st.selectbox(
                "Status pengerjaan",
                [
                    "Belum dikerjakan",
                    "Sedang dikerjakan",
                    "Selesai"
                ],
                index=[
                    "Belum dikerjakan",
                    "Sedang dikerjakan",
                    "Selesai"
                ].index(t["status"]),
                key=f"status_{i}"
            )

            c1, c2 = st.columns(2)

            with c1:
                if st.button("Update Status", key=f"update_{i}"):
                    t["status"] = status_baru
                    save_data()
                    st.rerun()

            with c2:
                if st.button("🗑️ Hapus", key=f"hapus_{i}"):
                    tasks.remove(t)
                    save_data()
                    st.rerun()

    if tasks:
        st.divider()
        df = pd.DataFrame(tasks)
        st.download_button(
            "⬇️ Download Rekap CSV",
            df.to_csv(index=False).encode("utf-8-sig"),
            "rekap_tugas_deapril.csv",
            "text/csv"
        )

# STATISTIK
elif menu == "📊 Statistik":

    st.subheader("📊 Statistik Tugas Kuliah")

    if tasks:
        df = pd.DataFrame(tasks)

        st.markdown("### Jumlah Tugas per Mata Kuliah")
        jumlah = df.groupby("matkul").size()
        st.bar_chart(jumlah)

        st.markdown("### Status Pengerjaan")
        status = df["status"].value_counts()
        st.bar_chart(status)

        st.markdown("### Rekap Seluruh Tugas")
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Tambahkan tugas untuk melihat statistik.")

# FOOTER
st.markdown("""
<br>
<center>
    <p style="color:#9B8EAC;font-size:12px;">
    DEAPRIL TASK SPACE 🌷<br>
    Made with love for Dea Aprilia ♡
    </p>
</center>
""", unsafe_allow_html=True) 