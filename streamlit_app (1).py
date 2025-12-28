import streamlit as st
import pandas as pd

st.title("Dashboard Data Diri Pekerja Logistik")


st.header("Nama Debora Venelove,Name badges 052485764 Logistik SMT")

# 3. Subheader
st.subheader("Logistik SMT berperan sebagai penyedia material agar produksi SMT dapat beroprasi dengan schedule yang telah di tetapkan ")

# 4. Caption (opsional)
st.caption(" Di Logistik sendiri terdiri dari 3 team dengan jumlah pekerja 5 orang per teamnya")

# 6. Text (paragraf)
st.text(
    "Dengan 5 orang inilah per teamnya yang bertugas untuk saling bekerja sama menyiapkan preperesion untuk pengoperasian produksion agar berjalan sesuai dengan schedule dan dan mencapai output yang memuaskan. "
)

# Data Diri Pekerja
data_pekerja = pd.DataFrame({
    "Nama": ["Debora Venelove"],
    "Nomor Pekerja": ["052484764"],
    "Posisi": ["Logistik SMT"],
    "Jam Kerja per Hari": [8],
    "Masa Kerja (Tahun)": [2]
})

# Data Diri Pekerja Logistik
data_logistik = pd.DataFrame({
    "Nama": ["Udak arie", "Amalia", "Fajar", "Abie", "bora"],
    "Usia": [35, 21, 24, 25, 20],
    "Posisi": ["leader", "Operator", "PIC R/O", "Operator", "PIC I/C"],
    "Jam Kerja per Hari": [8, 8, 8, 8, 8],
    "Masa Kerja (Tahun)": [35, 3, 2, 2, 2]
})

# 7.a Data Display: Tabel / DataFrame
st.subheader("Tabel Data Pekerja Logistik")
st.dataframe(data_logistik)

# 7.b Data Display: Chart (tanpa matplotlib)
st.subheader("Grafik Jam Kerja Pekerja Logistik")
st.bar_chart(
    data_logistik.set_index("Nama")["Jam Kerja per Hari"]
)

# 5. Code (potongan kode)
st.subheader("Contoh Potongan Kode Streamlit")
st.code(
    """
import streamlit as st
import pandas as pd

st.title("Dashboard Data Pekerja Logistik")
st.bar_chart(data_logistik.set_index("Nama")["Jam Kerja per Hari"])
""",
    language="python"
)

