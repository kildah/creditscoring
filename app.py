
# ============================================================
# APLIKASI CREDIT SCORING CLASSIFICATION
# ============================================================

import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
from io import BytesIO


# ============================================================
# 1. KONFIGURASI APLIKASI
# ============================================================

st.set_page_config(
    page_title="Credit Scoring Classification",
    page_icon="🏦",
    layout="wide"
)


# ============================================================
# 2. MEMUAT MODEL
# ============================================================

MODEL_PATH = (
    Path(__file__).parent
    / "hasil_credit_scoring"
    / "credit_scoring_model.joblib"
)


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


model = load_model()


# Fitur yang digunakan dalam model
FEATURES = [
    "pendapatan_setahun_juta",
    "kpr_aktif",
    "durasi_pinjaman_bulan",
    "jumlah_tanggungan"
]


# Pilihan durasi pinjaman
DURASI_OPTIONS = [12, 24, 36, 48]


# Pilihan jumlah tanggungan
TANGGUNGAN_OPTIONS = [0, 1, 2, 3, 4, 5, 6]


# Warna kategori risk rating
RISK_COLORS = {
    1: "#2ECC71",
    2: "#A3CB38",
    3: "#F1C40F",
    4: "#E67E22",
    5: "#E74C3C"
}


# Keterangan kategori
RISK_LABELS = {
    1: "RISIKO SANGAT RENDAH",
    2: "RISIKO RENDAH",
    3: "RISIKO SEDANG",
    4: "RISIKO TINGGI",
    5: "RISIKO SANGAT TINGGI"
}


# ============================================================
# 3. FUNGSI PENDUKUNG
# ============================================================

def tampilkan_hasil_prediksi(prediction):

    kategori = int(prediction)

    warna = RISK_COLORS.get(kategori, "#808080")

    label = RISK_LABELS.get(
        kategori,
        "KATEGORI TIDAK DIKETAHUI"
    )

    st.markdown("### Hasil Klasifikasi Risiko Kredit")

    # Kartu hasil
    with st.container(border=True):

        col1, col2 = st.columns([1, 2])

        with col1:

            st.metric(
                label="RISK RATING",
                value=f"KATEGORI {kategori}"
            )

        with col2:

            st.markdown("#### Tingkat Risiko")

            if kategori == 1:
                st.success(label)

            elif kategori == 2:
                st.success(label)

            elif kategori == 3:
                st.warning(label)

            elif kategori == 4:
                st.warning(label)

            elif kategori == 5:
                st.error(label)

        st.divider()

        st.markdown("**Skala Kategori Risk Rating**")

        # Indikator kategori 1 sampai 5
        indikator = st.columns(5)

        for i, kolom in enumerate(indikator, start=1):

            with kolom:

                if i == kategori:

                    st.markdown(
                        f"### :green[● {i}]"
                        if i == 1 else
                        f"### :green[● {i}]"
                        if i == 2 else
                        f"### :orange[● {i}]"
                        if i == 3 else
                        f"### :orange[● {i}]"
                        if i == 4 else
                        f"### :red[● {i}]"
                    )

                else:

                    st.markdown(
                        f"### :gray[○ {i}]"
                    )

        st.caption(
            "Kategori ditentukan berdasarkan hasil "
            "prediksi model Random Forest."
        )


def buat_excel(dataframe):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        dataframe.to_excel(
            writer,
            index=False,
            sheet_name="Hasil Prediksi"
        )

    return output.getvalue()


# ============================================================
# 4. JUDUL APLIKASI
# ============================================================

st.title("🏦 Credit Scoring Classification")

st.write(
    "Aplikasi prediksi tingkat risiko kredit "
    "menggunakan algoritma Random Forest."
)

st.divider()


# ============================================================
# 5. PILIH METODE INPUT
# ============================================================

tab1, tab2 = st.tabs([
    "Input Manual",
    "Upload Excel"
])


# ============================================================
# 6. INPUT MANUAL
# ============================================================

with tab1:

    st.subheader("Data Pemohon Kredit")

    col1, col2 = st.columns(2)

    with col1:

        pendapatan = st.number_input(
            "Pendapatan Setahun (Juta Rupiah)",
            min_value=70.0,
            max_value=300.0,
            value=150.0,
            step=1.0
        )

        kpr = st.selectbox(
            "Status KPR Aktif",
            ["TIDAK", "YA"]
        )

    with col2:

        durasi = st.selectbox(
            "Durasi Pinjaman (Bulan)",
            options=DURASI_OPTIONS,
            index=1
        )

        tanggungan = st.selectbox(
            "Jumlah Tanggungan",
            options=TANGGUNGAN_OPTIONS,
            index=2
        )

    st.write("")

    if st.button(
        "Prediksi Risiko Kredit",
        type="primary",
        use_container_width=True
    ):

        # Menyiapkan data input
        input_data = pd.DataFrame({
            "pendapatan_setahun_juta": [pendapatan],
            "kpr_aktif": [
                1 if kpr == "YA" else 0
            ],
            "durasi_pinjaman_bulan": [durasi],
            "jumlah_tanggungan": [tanggungan]
        })

        # Prediksi model
        prediction = model.predict(input_data)[0]

        st.divider()

        # Menampilkan hasil prediksi
        tampilkan_hasil_prediksi(prediction)


# ============================================================
# 7. UPLOAD DATA EXCEL
# ============================================================

with tab2:

    st.subheader("Upload Data Pemohon Kredit")

    st.write(
        "Unggah file Excel (.xlsx) untuk melakukan "
        "prediksi risiko kredit secara massal."
    )


    # --------------------------------------------------------
    # 7.1 TEMPLATE EXCEL
    # --------------------------------------------------------

    template = pd.DataFrame({

        "kode_kontrak": [
            "K001", "K002", "K003"
        ],

        "pendapatan_setahun_juta": [
            150, 200, 100
        ],

        "kpr_aktif": [
            "TIDAK", "YA", "TIDAK"
        ],

        "durasi_pinjaman_bulan": [
            24, 36, 48
        ],

        "jumlah_tanggungan": [
            2, 3, 4
        ]

    })


    template_buffer = BytesIO()

    with pd.ExcelWriter(
        template_buffer,
        engine="openpyxl"
    ) as writer:

        template.to_excel(
            writer,
            index=False,
            sheet_name="Data Pemohon"
        )


    st.download_button(
        label="Unduh Template Excel",
        data=template_buffer.getvalue(),
        file_name="template_credit_scoring.xlsx",
        mime=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )


    st.divider()


    # --------------------------------------------------------
    # 7.2 UPLOAD FILE
    # --------------------------------------------------------

    uploaded_file = st.file_uploader(
        "Pilih file Excel",
        type=["xlsx"]
    )


    if uploaded_file is not None:

        try:

            df_upload = pd.read_excel(uploaded_file)

        except Exception as e:

            st.error(
                f"Gagal membaca file Excel: {e}"
            )

            st.stop()


        if df_upload.empty:

            st.error(
                "File Excel tidak berisi data."
            )

            st.stop()


        st.subheader("Data yang Diunggah")

        st.dataframe(
            df_upload,
            use_container_width=True
        )

        st.write(
            f"Jumlah data: {len(df_upload)} pemohon"
        )


        # ----------------------------------------------------
        # 7.3 VALIDASI KOLOM
        # ----------------------------------------------------

        missing_columns = [
            col for col in FEATURES
            if col not in df_upload.columns
        ]

        if missing_columns:

            st.error(
                "Kolom wajib tidak ditemukan: "
                f"{missing_columns}"
            )

            st.stop()


        # Salinan data untuk preprocessing
        X_upload = df_upload[FEATURES].copy()


        # ----------------------------------------------------
        # 7.4 KONVERSI KPR AKTIF
        # ----------------------------------------------------

        X_upload["kpr_aktif"] = (
            X_upload["kpr_aktif"]
            .astype(str)
            .str.strip()
            .str.upper()
            .map({
                "YA": 1,
                "TIDAK": 0,
                "1": 1,
                "0": 0,
                "1.0": 1,
                "0.0": 0
            })
        )


        if X_upload["kpr_aktif"].isna().any():

            st.error(
                "Kolom kpr_aktif hanya boleh berisi "
                "YA, TIDAK, 1, atau 0."
            )

            st.stop()


        # ----------------------------------------------------
        # 7.5 VALIDASI DATA NUMERIK
        # ----------------------------------------------------

        numeric_columns = [
            "pendapatan_setahun_juta",
            "durasi_pinjaman_bulan",
            "jumlah_tanggungan"
        ]

        for col in numeric_columns:

            X_upload[col] = pd.to_numeric(
                X_upload[col],
                errors="coerce"
            )


        if X_upload.isna().any().any():

            st.error(
                "Terdapat data kosong atau format "
                "numerik yang tidak valid."
            )

            st.stop()


        # Validasi rentang pendapatan
        if not X_upload[
            "pendapatan_setahun_juta"
        ].between(70, 300).all():

            st.error(
                "Pendapatan setahun harus berada "
                "pada rentang 70 sampai 300 juta rupiah."
            )

            st.stop()


        # Validasi pilihan durasi
        if not X_upload[
            "durasi_pinjaman_bulan"
        ].isin(DURASI_OPTIONS).all():

            st.error(
                "Durasi pinjaman hanya boleh "
                "12, 24, 36, atau 48 bulan."
            )

            st.stop()


        # Validasi jumlah tanggungan
        if not X_upload[
            "jumlah_tanggungan"
        ].isin(TANGGUNGAN_OPTIONS).all():

            st.error(
                "Jumlah tanggungan harus berada "
                "pada rentang 0 sampai 6."
            )

            st.stop()


        # ----------------------------------------------------
        # 7.6 PROSES PREDIKSI MASSAL
        # ----------------------------------------------------

        if st.button(
            "Prediksi Seluruh Data",
            type="primary",
            use_container_width=True
        ):

            predictions = model.predict(X_upload)

            # Salin data asli
            df_result = df_upload.copy()

            # Tambahkan hasil prediksi
            df_result["prediksi_risk_rating"] = (
                predictions
            )

            st.divider()

            st.success(
                "Prediksi berhasil dilakukan."
            )


            # ------------------------------------------------
            # 7.7 TABEL HASIL PREDIKSI
            # ------------------------------------------------

            st.subheader("Hasil Prediksi")

            st.dataframe(
                df_result,
                use_container_width=True
            )


            # ------------------------------------------------
            # 7.8 DISTRIBUSI RISK RATING
            # ------------------------------------------------

            st.subheader("Distribusi Risk Rating")

            # Menghitung jumlah prediksi setiap kategori
            distribusi = (
                df_result["prediksi_risk_rating"]
                .value_counts()
                .reindex([1, 2, 3, 4, 5], fill_value=0)
                .sort_index()
            )

            # Membuat grafik distribusi
            fig, ax = plt.subplots(figsize=(10, 5))

            bars = ax.bar(
                [f"Kategori {i}" for i in distribusi.index],
                distribusi.values,
                color=[
                    RISK_COLORS[i]
                    for i in distribusi.index
                ],
                width=0.6
            )

            # Label jumlah di atas batang
            for bar in bars:

                tinggi = bar.get_height()

                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    tinggi,
                    f"{int(tinggi)}",
                    ha="center",
                    va="bottom",
                    fontsize=11,
                    fontweight="bold"
                )

            ax.set_xlabel(
                "Kategori Risk Rating",
                fontsize=11
            )

            ax.set_ylabel(
                "Jumlah Pemohon",
                fontsize=11
            )

            ax.set_title(
                "Distribusi Hasil Prediksi Risk Rating",
                fontsize=13,
                fontweight="bold"
            )

            ax.set_ylim(
                0,
                max(distribusi.max() * 1.15, 1)
            )

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            ax.grid(
                axis="y",
                linestyle="--",
                alpha=0.3
            )

            ax.set_axisbelow(True)

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)


            # ------------------------------------------------
            # 7.9 UNDUH HASIL PREDIKSI
            # ------------------------------------------------

            st.subheader("Unduh Hasil Prediksi")

            output_excel = buat_excel(df_result)

            st.download_button(
                label="Unduh Hasil Prediksi Excel",
                data=output_excel,
                file_name="hasil_prediksi_credit_scoring.xlsx",
                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "spreadsheetml.sheet"
                ),
                use_container_width=True
            )
