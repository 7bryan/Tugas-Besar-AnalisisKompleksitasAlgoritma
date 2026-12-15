import pandas as pd
import plotly.express as px
import streamlit as st

from utils import load_healthcare_data, run_benchmark_series

st.set_page_config(
    page_title="Analisis Kompleksitas Algoritma - Naive String Matching",
    # page_icon="🧬",
    layout="wide",
)


@st.cache_data
def get_cached_data():
    return load_healthcare_data("data/healthcare_dataset.csv")


def main():
    st.title("Analisis Kompleksitas Algoritma: Naive String Matching")
    st.markdown(
        """
        **Studi Kasus:** Pencarian Kemunculan Kode Diagnosis / Istilah Medis pada Catatan Rekam Medis
        **Kompleksitas Waktu Asimtotik:** $O(n \\times m)$ *(dengan $n$ = panjang teks rekam medis, $m$ = panjang kata kunci)*
        """
    )
    st.divider()

    try:
        df = get_cached_data()
    except FileNotFoundError:
        st.error(
            "File `data/healthcare_dataset.csv` tidak ditemukan! "
            "Pastikan file CSV sudah diletakkan di dalam folder `data/`."
        )
        return

    st.sidebar.header("Konfigurasi Pengujian")

    st.sidebar.subheader("1. Pilih Algoritma")
    use_iterative = st.sidebar.checkbox("Algoritma Iteratif", value=True)
    use_recursive = st.sidebar.checkbox("Algoritma Rekursif", value=True)

    if not use_iterative and not use_recursive:
        st.sidebar.warning("Pilih minimal satu algoritma untuk dijalankan")

    st.sidebar.subheader("2. Kata Kunci Diagnosis (Pattern)")
    preset_keywords = [
        "Cancer",
        "Diabetes",
        "Asthma",
        "Obesity",
        "Arthritis",
        "Hypertension",
        "Custom...",
    ]
    selected_preset = st.sidebar.selectbox(
        "Pilih contoh istilah medis:", preset_keywords
    )

    if selected_preset == "Custom...":
        pattern = st.sidebar.text_input(
            "Masukkan kata kunci pencarian:", value="Aspirin"
        )
    else:
        pattern = st.sidebar.text_input("Kata kunci pencarian:", value=selected_preset)

    case_sensitive = st.sidebar.checkbox(
        "Case Sensitive (Huruf Besar/Kecil Berpengaruh)", value=False
    )

    # Fitur 3: User dapat menentukan Input Size
    st.sidebar.subheader("3. Tentukan Input Size (Jumlah Baris)")
    input_mode = st.sidebar.radio(
        "Mode Input Size:",
        ["Beberapa Ukuran (Untuk Grafik Kurva)", "Satu Ukuran Spesifik"],
    )

    if input_mode == "Beberapa Ukuran (Untuk Grafik Kurva)":
        default_sizes = [10, 50, 100, 150, 200, 250, 300]
        selected_sizes = st.sidebar.multiselect(
            "Pilih variasi jumlah baris rekam medis:",
            options=[5, 10, 25, 50, 100, 150, 200, 250, 300, 350, 400, 500, 1000],
            default=default_sizes,
            help="Catatan: 1 baris rekam medis ≈ 120 karakter. Di atas ±400 baris (≈48.000 karakter) versi rekursif dapat mencapai batas stack Python.",
        )
        custom_size = st.sidebar.number_input(
            "Tambah ukuran input lain (opsional, 0 untuk abaikan):",
            min_value=0,
            max_value=len(df),
            value=0,
            step=10,
        )
        if custom_size > 0 and custom_size not in selected_sizes:
            selected_sizes.append(int(custom_size))
    else:
        single_size = st.sidebar.number_input(
            "Masukkan jumlah baris rekam medis (n):",
            min_value=1,
            max_value=len(df),
            value=100,
            step=10,
        )
        selected_sizes = [int(single_size)]

    run_button = st.sidebar.button(
        "🚀 Jalankan Analisis", type="primary", use_container_width=True
    )

    # --- KONTEN UTAMA ---
    with st.expander(
        "📄 Lihat Pratinjau Dataset Rekam Medis (Healthcare Dataset)", expanded=False
    ):
        st.write(f"Total baris tersedia: **{len(df):,}** rekam medis.")
        st.dataframe(
            df[
                [
                    "Name",
                    "Age",
                    "Gender",
                    "Medical Condition",
                    "Medication",
                    "Test Results",
                    "medical_record_text",
                ]
            ].head(5),
            use_container_width=True,
        )

    if run_button:
        if not use_iterative and not use_recursive:
            st.error(
                "Silakan centang minimal satu algoritma (Iteratif atau Rekursif) di sidebar."
            )
            return
        if not pattern.strip():
            st.error("Kata kunci pencarian (pattern) tidak boleh kosong.")
            return
        if not selected_sizes:
            st.error("Pilih minimal satu ukuran input (input size).")
            return

        with st.spinner(
            "Sedang menjalankan algoritma pencocokan string dan mengukur running time..."
        ):
            results = run_benchmark_series(
                df=df,
                record_sizes=selected_sizes,
                pattern=pattern,
                run_iterative=use_iterative,
                run_recursive=use_recursive,
                case_sensitive=case_sensitive,
            )

        # Menyusun DataFrame hasil untuk tabel dan grafik
        rows_for_table = []
        rows_for_chart = []
        has_recursion_error = False

        for r in results:
            iter_ms = r["iterative_time_ms"]
            rec_ms = r["recursive_time_ms"]

            if r["recursive_error"]:
                has_recursion_error = True
                rec_display = r["recursive_error"]
                ratio_display = "-"
            elif rec_ms is not None:
                rec_display = round(rec_ms, 4)
                ratio_display = (
                    f"{(rec_ms / iter_ms):.2f}x" if (iter_ms and iter_ms > 0) else "-"
                )
            else:
                rec_display = "Tidak dijalankan"
                ratio_display = "-"

            rows_for_table.append(
                {
                    "Jumlah Baris": r["num_records"],
                    "Panjang Teks (n karakter)": r["n_chars"],
                    "Panjang Pola (m)": r["m_chars"],
                    "Kecocokan Ditemukan": r["matches_count"],
                    "Waktu Iteratif (ms)": round(iter_ms, 4)
                    if iter_ms is not None
                    else "Tidak dijalankan",
                    "Waktu Rekursif (ms)": rec_display,
                    "Rasio (Rekursif / Iteratif)": ratio_display,
                }
            )

            # Data khusus grafik
            if iter_ms is not None:
                rows_for_chart.append(
                    {
                        "Panjang Teks (n karakter)": r["n_chars"],
                        "Jumlah Baris": r["num_records"],
                        "Algoritma": "Iteratif O(n × m)",
                        "Running Time (ms)": iter_ms,
                    }
                )
            if rec_ms is not None:
                rows_for_chart.append(
                    {
                        "Panjang Teks (n karakter)": r["n_chars"],
                        "Jumlah Baris": r["num_records"],
                        "Algoritma": "Rekursif O(n × m)",
                        "Running Time (ms)": rec_ms,
                    }
                )

        # Ringkasan Metrik Singkat
        last_res = results[-1]
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Kata Kunci (m)", f"'{pattern}' ({last_res['m_chars']} char)")
        col2.metric(
            "Input Maksimum (n)",
            f"{last_res['n_chars']:,} char",
            f"{last_res['num_records']} baris",
        )
        col3.metric(
            "Total Kecocokan (pada n maks)", f"{last_res['matches_count']} kali"
        )
        if last_res["iterative_time_ms"] is not None:
            col4.metric(
                "Waktu Iteratif (n maks)", f"{last_res['iterative_time_ms']:.4f} ms"
            )

        if has_recursion_error:
            st.warning(
                "⚠️ **Catatan Analisis Rekursif:** Pada ukuran input yang sangat besar, algoritma rekursif "
                "mencapai batas kedalaman tumpukan panggilan fungsi (*RecursionError / Stack Overflow*). "
                "Hal ini membuktikan kelemahan efisiensi memori dan overhead pemanggilan fungsi pada pendekatan rekursif dibanding iteratif."
            )

        # --- 4. HASIL BERUPA TABEL PERBANDINGAN ---
        st.subheader("📊 Tabel Perbandingan Running Time (Iteratif vs Rekursif)")
        df_table = pd.DataFrame(rows_for_table)
        st.dataframe(df_table, use_container_width=True, hide_index=True)

        # --- 5. VISUALISASI GRAFIK RUNNING TIME ---
        st.subheader("📈 Visualisasi Grafik Running Time")
        if len(rows_for_chart) > 0:
            df_chart = pd.DataFrame(rows_for_chart)
            fig = px.line(
                df_chart,
                x="Panjang Teks (n karakter)",
                y="Running Time (ms)",
                color="Algoritma",
                markers=True,
                hover_data=["Jumlah Baris"],
                title=f"Perbandingan Pertumbuhan Running Time Naive String Matching (Pattern: '{pattern}')",
            )
            fig.update_layout(
                xaxis_title="Ukuran Input: Panjang Teks n (Karakter)",
                yaxis_title="Running Time (milidetik / ms)",
                legend_title="Pendekatan Algoritma",
                hovermode="x unified",
            )
            st.plotly_chart(fig, use_container_width=True)
            st.caption(
                "💡 Tips Laporan: Arahkan kursor ke pojok kanan atas grafik dan klik ikon kamera (Download plot as a png) untuk menyimpan gambar grafik ke laporan."
            )
        else:
            st.info("Tidak ada data grafik yang dapat ditampilkan.")
    else:
        st.info(
            "👈 Atur parameter pengujian pada panel di sebelah kiri, lalu klik tombol **Jalankan Analisis**."
        )


if __name__ == "__main__":
    main()
