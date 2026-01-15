import streamlit as st
import pandas as pd

cluster_descriptions = {
    1: "Cluster 1 merupakan kelompok daerah dengan nilai tinggi hampir pada semua indikator (IPLM ≥ 0.6) dengan anggota terbanyak (159 daerah). Indikator seperti IPLM3 (Ketercukupan Tenaga), IPLM5 (Perpustakaan Sesuai SNP), IPLM6 (Keterlibatan Masyarakat), dan IPLM7 (Jumlah Anggota) berada pada kisaran mendekati maksimum (≥ 0.934). Cluster ini dapat dianggap sebagai kelompok daerah dengan pembangunan literasi yang komprehensif dan stabil.",
    2: "Cluster 2 (52 anggota) menunjukkan nilai yang cukup tinggi pada IPLM3 (Tenaga Perpustakaan), IPLM5 (Perpustakaan Sesuai SNP), dan IPLM7 (Jumlah Anggota). Namun, klaster ini memiliki skor rendah pada IPLM4 (Tingkat Kunjungan) dan IPLM6 (Keterlibatan Masyarakat). Hal ini mengindikasikan bahwa infrastruktur dan layanan dasar (termasuk tenaga dan keanggotaan) sudah cukup baik, tetapi aktivitas partisipatif (kunjungan dan sosialisasi/keterlibatan) masyarakat masih perlu ditingkatkan.",
    3: "Cluster 3 (151 anggota, kelompok terbesar kedua) memiliki nilai rendah pada IPLM1 hingga IPLM4, yang mengindikasikan masalah pada pemerataan layanan, koleksi, tenaga, dan kunjungan. Namun, klaster ini sangat tinggi pada IPLM5 (Perpustakaan Sesuai SNP), IPLM6 (Keterlibatan Masyarakat), dan IPLM7 (Jumlah Anggota). Karakteristik ini menunjukkan daerah yang cenderung fokus pada pemenuhan standar (SNP) dan rekrutmen anggota, serta memiliki keterlibatan masyarakat yang baik, namun kualitas dan aksesibilitas infrastruktur dasarnya masih lemah.",
    4: "Cluster 4 merupakan kelompok daerah dengan kondisi pembangunan literasi yang secara umum rendah dan kurang merata. Klaster ini menunjukkan nilai yang rendah pada sebagian besar indikator IPLM, khususnya pada aspek pemerataan layanan, koleksi, tenaga perpustakaan, dan tingkat kunjungan. Meskipun demikian, Cluster 4 memiliki nilai yang relatif lebih baik pada IPLM5 (Perpustakaan Sesuai SNP) dan IPLM6 (Keterlibatan Masyarakat) dibandingkan Cluster 5. Hal ini mengindikasikan bahwa upaya pemenuhan standar dan sosialisasi sudah mulai dilakukan, namun belum cukup efektif untuk meningkatkan kualitas layanan inti seperti pemerataan akses, ketersediaan koleksi, dan intensitas kunjungan masyarakat.",
    5: "Cluster 5 merupakan kelompok daerah dengan kondisi pembangunan literasi yang tergolong paling kritis. Klaster ini menunjukkan nilai yang rendah pada hampir seluruh indikator IPLM, dengan skor terendah terutama pada IPLM6 (Keterlibatan Masyarakat) dan IPLM7 (Jumlah Anggota). Karakteristik ini mengindikasikan bahwa daerah dalam klaster ini tidak hanya mengalami keterbatasan pada aspek infrastruktur dan layanan dasar, tetapi juga menghadapi permasalahan serius dalam hal partisipasi masyarakat dan basis pengguna perpustakaan. Kondisi tersebut menunjukkan perlunya intervensi yang lebih intensif, baik dalam bentuk peningkatan fasilitas, sosialisasi, maupun strategi peningkatan minat baca dan keanggotaan.",
    6: "Cluster 6 merupakan outlier dengan hanya satu anggota, yaitu Kabupaten Pakpak Bharat. Pola ekstrem ditunjukkan dengan nilai maksimum (1.000) pada IPLM2, IPLM4, IPLM6, dan IPLM7. Hanya IPLM3 (Tenaga Perpustakaan) dan IPLM5 (Perpustakaan Sesuai SNP) yang bernilai sangat rendah bahkan mencapai 0. Cluster ini dapat diinterpretasikan sebagai daerah dengan tingkat aktivitas dan pemanfaatan yang sangat tinggi (koleksi, kunjungan, keterlibatan, dan anggota), tetapi memiliki masalah serius pada ketersediaan tenaga dan pemenuhan standar institusi.",
    7: "Cluster 7 (52 anggota) menunjukkan nilai tinggi pada IPLM5 (Perpustakaan Sesuai SNP) dan IPLM7 (Jumlah Anggota). Namun, skor IPLM2 (Koleksi), IPLM3 (Tenaga), IPLM4 (Kunjungan), dan IPLM6 (Keterlibatan) semuanya sangat rendah (berkisar antara 0.121 hingga 0.260). Ini menunjukkan bahwa daerah ini memiliki basis keanggotaan dan kepatuhan standar yang baik, tetapi kualitas layanan inti (koleksi dan tenaga) serta tingkat kunjungan dan sosialisasi sangat kurang.",
    8: "Cluster 8 (17 anggota) memiliki skor sangat tinggi pada IPLM4 (Tingkat Kunjungan), IPLM5 (Perpustakaan Sesuai SNP), dan IPLM7 (Jumlah Anggota).  Sebaliknya, nilai IPLM3 (Tenaga Perpustakaan) dan IPLM6 (Keterlibatan Masyarakat) sangat rendah. Karakteristik ini menunjukkan daerah dengan tingkat pemanfaatan layanan (kunjungan) yang sangat baik, namun kapasitas operasional (tenaga) dan upaya keterlibatan masyarakat dalam sosialisasi masih kurang.",
    9: "Cluster 9 terdiri dari 5 anggota, dengan nilai IPLM terendah secara umum dan hanya unggul pada IPLM3...",
    10: "Cluster 10 dengan 4 anggota terdiri dari Kota Sabang, Kabupaten Mahakam Ulu, Kabupaten Halmahera Barat, dan Kabupaten Supiori. Daerah pada cluster ini menunjukkan nilai sangat tinggi pada IPLM3 (Tenaga Perpustakaan), IPLM4 (Tingkat Kunjungan) dan IPLM5 (Perpustakaan sesuai SNP). Sementara itu, nilai IPLM6 (Keterlibatan Masyarakat) dan IPLM7 (Jumlah Anggota) sangat rendah. Cluster ini mengindikasikan daerah yang sukses dalam menarik kunjungan dan memiliki tenaga perpustakaan yang cukup, namun perlu perbaikan signifikan dalam hal keterlibatan/sosialisasi masyarakat dan registrasi keanggotaan."
}

st.set_page_config(page_title="Hasil Clustering IPLM 2024", layout="centered")

st.title("Hasil Clustering Daerah Berdasarkan Indeks Pembangunan Literasi Masyarakat 2024")

# Load file langsung dari folder
file_path = "iplm2024-kabkot-clustered-copy.xlsx"

@st.cache_data
def load_data(path):
    return pd.read_excel(path)

try:
    df = load_data(file_path)
    # Bersihkan nama kolom
    df.columns = (
        df.columns
        .str.replace(r"_x000D_", "", regex=True)
        .str.replace("\n", " ")
        .str.strip()
    )

# Bersihkan semua isi sel bertipe string
    df = df.applymap(lambda x: x.replace("_x000D_", "").strip() if isinstance(x, str) else x)
    
    st.success("Data berhasil dimuat!")

    # Preview
    st.subheader("Preview Data")
    st.dataframe(df.head(10))

    # Pastikan nama kolom cluster sesuai
    cluster_col = "Cluster"  # ganti kalau beda

    clusters = ["Semua"] + sorted(df[cluster_col].unique().tolist())
    selected_cluster = st.selectbox("Pilih Cluster", clusters)

    if selected_cluster == "Semua":
        filtered_df = df.copy()
    else:
        filtered_df = df[df[cluster_col] == selected_cluster]

    # === DESKRIPSI CLUSTER ===
    if selected_cluster == "Semua":
        st.info("Menampilkan seluruh data dari semua cluster. Silakan pilih cluster tertentu untuk melihat karakteristik wilayahnya.")
    else:
        cluster_num = int(selected_cluster)
        if cluster_num in cluster_descriptions:
            st.markdown("### 📌 Karakteristik Cluster")
            st.write(cluster_descriptions[cluster_num])

    search_text = st.text_input("Cari Kabupaten/Kota")

    if search_text:
        filtered_df = filtered_df[
            filtered_df["KABUPATEN/KOTA"].str.contains(search_text, case=False, na=False)
        ]

    provinsi_list = ["Semua"] + sorted(df["PROVINSI"].unique().tolist())
    selected_provinsi = st.selectbox("Pilih Provinsi", provinsi_list)

    if selected_provinsi != "Semua":
        filtered_df = filtered_df[filtered_df["PROVINSI"] == selected_provinsi]


    if selected_cluster == "Semua":
        st.subheader("Semua Anggota Cluster")
    else:
        st.subheader(f"Anggota Cluster {selected_cluster}")

    st.write(f"Jumlah anggota: {len(filtered_df)}")

    st.dataframe(filtered_df, use_container_width=True)

    # Download CSV
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download data cluster ini",
        data=csv,
        file_name=f"cluster_{selected_cluster}.csv",
        mime="text/csv",
    )

except Exception as e:
    st.error(f"Gagal memuat data: {e}")
