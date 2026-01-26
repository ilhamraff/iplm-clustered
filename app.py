import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re
import folium
from streamlit_folium import st_folium

# =========================================================
# KONFIGURASI HALAMAN
# =========================================================
st.set_page_config(
    page_title="Hasil Clustering IPLM 2024",
    layout="centered"
)

st.title(
    "Hasil Clustering Daerah Berdasarkan "
    "Indeks Pembangunan Literasi Masyarakat (IPLM) 2024"
)

tab1, tab2, tab3 = st.tabs([
    "📊 Analisis Hasil Clustering",
    "📍 Peta Persebaran Klaster",
    "🏙️ Simulasi Kota Baru"
])

# =========================================================
# DESKRIPSI CLUSTER (BERDASARKAN JURNAL)
# =========================================================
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

# =========================================================
# MAPPING NAMA INDIKATOR
# =========================================================
indikator_nama = {
    "UPLM 1": "Pemerataan Layanan Perpustakaan",
    "UPLM 2": "Ketercukupan Koleksi",
    "UPLM 3": "Ketercukupan Tenaga Perpustakaan",
    "UPLM 4": "Tingkat Kunjungan",
    "UPLM 5": "Perpustakaan Sesuai SNP",
    "UPLM 6": "Keterlibatan Masyarakat",
    "UPLM 7": "Jumlah Anggota",
}

def extract_uplm(col):
    match = re.search(r"(UPLM\s*\d+)", col)
    return match.group(1) if match else col

# =========================================================
# LOAD & CLEAN DATA
# =========================================================
FILE_PATH = "iplm2024-kabkot-clustered-copy.xlsx"

@st.cache_data
def load_and_clean_data(path):
    df = pd.read_excel(path)
    df.columns = (
        df.columns
        .str.replace(r"_x000D_", "", regex=True)
        .str.replace("\n", " ")
        .str.strip()
    )
    df = df.map(
        lambda x: x.replace("_x000D_", "").strip()
        if isinstance(x, str) else x
    )
    return df

try:
    with tab1:
        df = load_and_clean_data(FILE_PATH)
        st.success("Data berhasil dimuat!")

        # =====================================================
        # PREVIEW
        # =====================================================
        with st.expander("🔍 Preview Data"):
            st.dataframe(df.head(10), use_container_width=True)

        # =====================================================
        # FILTER CLUSTER
        # =====================================================
        CLUSTER_COL = "Cluster"
        clusters = ["Semua"] + sorted(df[CLUSTER_COL].unique().tolist())
        selected_cluster = st.selectbox("Pilih Cluster", clusters)

        if selected_cluster == "Semua":
            filtered_df = df.copy()
            st.info("Menampilkan seluruh data dari semua cluster.")
        else:
            filtered_df = df[df[CLUSTER_COL] == selected_cluster]
            st.markdown("### 📌 Karakteristik Cluster")
            st.write(cluster_descriptions.get(int(selected_cluster), "-"))

        # =====================================================
        # FILTER PROVINSI
        # =====================================================
        provinsi_list = ["Semua"] + sorted(df["PROVINSI"].unique().tolist())
        selected_provinsi = st.selectbox("Pilih Provinsi", provinsi_list)

        if selected_provinsi != "Semua":
            filtered_df = filtered_df[
                filtered_df["PROVINSI"] == selected_provinsi
            ]

        # =====================================================
        # SEARCH KAB/KOTA
        # =====================================================
        search_text = st.text_input("Cari Kabupaten/Kota")
        if search_text:
            filtered_df = filtered_df[
                filtered_df["KABUPATEN/KOTA"]
                .str.contains(search_text, case=False, na=False)
            ]

        # =====================================================
        # KOLOM INDIKATOR
        # =====================================================
        indikator_cols = [c for c in df.columns if "(UPLM" in c]

        # =====================================================
        # STATISTIK & VISUALISASI
        # =====================================================
        if selected_cluster != "Semua" and indikator_cols:

            # Statistik
            st.markdown("### 📈 Ringkasan Statistik")
            st.dataframe(filtered_df[indikator_cols].describe().T, use_container_width=True)

            # Mean
            mean_indikator = filtered_df[indikator_cols].mean().to_frame("Rata-rata")
            st.markdown("### 📊 Rata-rata Indikator IPLM")
            st.dataframe(mean_indikator, use_container_width=True)

            # Radar Chart
            st.markdown("### 🕸️ Profil Indikator IPLM")
            labels = [extract_uplm(c) for c in mean_indikator.index]
            values = mean_indikator["Rata-rata"].values
            values = np.append(values, values[0])

            angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False)
            angles = np.append(angles, angles[0])

            fig, ax = plt.subplots(figsize=(6,6), subplot_kw=dict(polar=True))
            ax.plot(angles, values)
            ax.fill(angles, values, alpha=0.25)
            ax.set_thetagrids(angles[:-1]*180/np.pi, labels)
            ax.set_ylim(0,1)
            st.pyplot(fig)

            # Highlight
            max_col = mean_indikator["Rata-rata"].idxmax()
            min_col = mean_indikator["Rata-rata"].idxmin()

            uplm_max = extract_uplm(max_col)
            uplm_min = extract_uplm(min_col)

            st.markdown("### 🚦 Indikator Dominan")
            c1, c2 = st.columns(2)
            with c1:
                st.success(f"🔼 {indikator_nama[uplm_max]} ({uplm_max})")
            with c2:
                st.error(f"🔽 {indikator_nama[uplm_min]} ({uplm_min})")

            # Interpretasi otomatis
            st.markdown("### 🧠 Interpretasi Otomatis")
            st.write(
                f"Cluster ini memiliki kekuatan utama pada **{indikator_nama[uplm_max]}**, "
                f"namun kelemahan utama pada **{indikator_nama[uplm_min]}**."
            )

        # =====================================================
        # TABEL DATA
        # =====================================================
        st.markdown("### 📋 Data Wilayah")
        st.write(f"Jumlah anggota: **{len(filtered_df)}**")
        st.dataframe(filtered_df, use_container_width=True)

    with tab2:
        st.subheader("Peta Persebaran Klaster Pembangunan Literasi Masyarakat")

        # ======================
        # LOAD & PREPROCESS DATA
        # ======================
        df2 = pd.read_csv(
            "iplm2024-kabkot-clustered.csv",
            sep=";",
            engine="python",
            on_bad_lines="skip"
        )

        # Bersihkan nama kolom
        df2.columns = df2.columns.str.strip()

        # Bersihkan data
        df2 = df2.dropna(subset=['Latitude', 'Longtitude', 'Cluster'])
        df2['Cluster'] = df2['Cluster'].astype(int) + 1   # cluster mulai dari 1

        # ======================
        # WARNA CLUSTER
        # ======================
        colors = [
            "red", "blue", "green", "purple", "orange",
            "darkred", "cadetblue", "darkgreen", "pink", "gray"
        ]

        # ======================
        # FILTER CLUSTER
        # ======================
        st.markdown("### Filter Klaster")

        available_clusters = sorted(df2['Cluster'].unique())

        selected_clusters = st.multiselect(
            "Pilih klaster yang ingin ditampilkan:",
            options=available_clusters,
            default=available_clusters
        )

        filtered_df = df2[df2['Cluster'].isin(selected_clusters)]

        # ======================
        # MAP
        # ======================
        if filtered_df.empty:
            st.warning("Tidak ada klaster yang dipilih.")
        else:
            m = folium.Map(location=[-2.5, 118], zoom_start=5)

            for _, row in filtered_df.iterrows():
                folium.CircleMarker(
                    location=[row['Latitude'], row['Longtitude']],
                    radius=5,
                    color=colors[(row['Cluster']-1) % len(colors)],  # FIX warna
                    fill=True,
                    fill_opacity=0.7,
                    popup=f"""
                    Wilayah: {row['KABUPATEN/KOTA']}<br>
                    Provinsi: {row['PROVINSI']}<br>
                    Cluster: {row['Cluster']}
                    """
                ).add_to(m)

            st_folium(m, width=800, height=550)

        # ======================
        # LEGENDA
        # ======================
        st.markdown("### Legenda Klaster")

        legend_clusters = selected_clusters if selected_clusters else available_clusters
        cols = st.columns(len(legend_clusters))

        for col, c in zip(cols, legend_clusters):
            color = colors[(c-1) % len(colors)]
            col.markdown(
                f"<span style='color:{color}; font-weight:bold;'>■</span> Cluster {c}",
                unsafe_allow_html=True
            )

    with tab3:
    # =====================================================
    # ASSIGNMENT KOTA BARU (CENTROID)
    # =====================================================
        st.markdown("## 🏙️ Simulasi Kota Baru (Assignment ke Cluster)")
        st.write(
            "Fitur ini mensimulasikan penempatan suatu kota/kabupaten baru "
            "ke dalam cluster terdekat berdasarkan jarak Euclidean terhadap "
            "centroid masing-masing cluster."
        )

        centroids = df.groupby(CLUSTER_COL)[indikator_cols].mean()

        with st.form("form_kota_baru"):
            st.markdown("### 🧮 Input Nilai Indikator IPLM")
            kota = st.text_input("Nama Kota / Kabupaten")

            c1, c2 = st.columns(2)
            input_vals = {}
            for i, col in enumerate(indikator_cols):
                with c1 if i % 2 == 0 else c2:
                    input_vals[col] = st.number_input(
                        extract_uplm(col),
                        min_value=0.0,
                        max_value=1.0,
                        value=0.5,
                        step=0.01
                    )

            submit = st.form_submit_button("🔍 Tentukan Cluster")

        if submit:
            # ===============================
            # HITUNG JARAK
            # ===============================
            input_vec = np.array(list(input_vals.values()))
            distances = {
                cl: np.linalg.norm(input_vec - centroids.loc[cl].values)
                for cl in centroids.index
            }

            dist_df = (
                pd.DataFrame.from_dict(distances, orient="index", columns=["Jarak"])
                .sort_values("Jarak")
            )

            assigned = dist_df.index[0]

            # ===============================
            # HASIL UTAMA
            # ===============================
            st.success(
                f"🏆 Kota **{kota}** paling dekat dengan **Cluster {assigned}**"
            )

            st.markdown("### 📊 Peringkat Kedekatan ke Cluster")
            st.dataframe(dist_df, use_container_width=True)

            # ===============================
            # BAR CHART JARAK
            # ===============================
            st.markdown("### 📉 Visualisasi Jarak ke Setiap Cluster")
            fig, ax = plt.subplots(figsize=(7, 4))
            ax.bar(dist_df.index.astype(str), dist_df["Jarak"])
            ax.set_xlabel("Cluster")
            ax.set_ylabel("Jarak Euclidean")
            ax.set_title("Jarak Kota Baru ke Centroid Cluster")
            st.pyplot(fig)

            # ===============================
            # RADAR CHART: INPUT vs CENTROID
            # ===============================
            st.markdown("### 🕸️ Perbandingan Profil Indikator")
            labels = [extract_uplm(c) for c in indikator_cols]

            kota_values = np.append(input_vec, input_vec[0])
            centroid_values = np.append(
                centroids.loc[assigned].values,
                centroids.loc[assigned].values[0]
            )

            angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False)
            angles = np.append(angles, angles[0])

            fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
            ax.plot(angles, kota_values, label="Kota Baru", linewidth=2)
            ax.fill(angles, kota_values, alpha=0.25)
            ax.plot(angles, centroid_values, label=f"Centroid Cluster {assigned}", linewidth=2)
            ax.set_thetagrids(angles[:-1] * 180/np.pi, labels)
            ax.set_ylim(0, 1)
            ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
            st.pyplot(fig)

            # ===============================
            # INTERPRETASI OTOMATIS
            # ===============================
            st.markdown("### 🧠 Interpretasi")
            st.write(
                f"Kota **{kota}** memiliki pola indikator yang paling mendekati "
                f"**Cluster {assigned}**, ditunjukkan oleh jarak Euclidean terkecil. "
                "Visualisasi radar menunjukkan kesesuaian pola antar indikator, "
                "yang memperkuat hasil assignment berbasis centroid."
            )

            # ===============================
            # DESKRIPSI CLUSTER
            # ===============================
            st.markdown("### 📌 Karakteristik Cluster Terkait")
            st.write(cluster_descriptions.get(int(assigned), "-"))  


except Exception as e:
    st.error(f"Gagal memuat data: {e}")
