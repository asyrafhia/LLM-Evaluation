**LLM Evaluation — Project**

- **Deskripsi**: Proyek ini berisi kode dan notebook untuk eksperimen dan evaluasi model bahasa (LLM). Ada skrip Python untuk utilitas (`llm_engine.py`) dan notebook Jupyter yang menguraikan metodologi dan eksperimen (`LLM_Evaluation_Using_LLMs.ipynb`).

- **Repository Root**: `llm_engine.py`, `LLM_Evaluation_Using_LLMs.ipynb`.

**File Penting**
- **`llm_engine.py`**: Skrip Python utama berisi fungsi atau utilitas yang digunakan untuk menjalankan/menilai LLM (periksa isi file untuk detail implementasi).
- **`LLM_Evaluation_Using_LLMs.ipynb`**: Notebook Jupyter yang berisi penjelasan, eksperimen, dan contoh eksekusi langkah demi langkah.

**Prasyarat**
- **Python**: Disarankan Python 3.8+.
- **Dependensi**: Tidak ada `requirements.txt` eksplisit di repo. Jika kode atau notebook memerlukan paket tambahan (mis. `transformers`, `torch`, `openai`, `pandas`, `numpy`), silakan pasang sesuai kebutuhan. Contoh memasang paket umum:

```powershell
python -m pip install --upgrade pip
python -m pip install jupyterlab notebook pandas numpy
```

**Cara Menjalankan**

- **Menjalankan skrip Python**:

```powershell
python llm_engine.py
```

- **Membuka notebook**:

```powershell
jupyter notebook "LLM_Evaluation_Using_LLMs.ipynb"
```

- Jika notebook bergantung pada paket tertentu, pasang paket-paket tersebut sebelum membuka notebook.

**Catatan Penggunaan**
- Periksa isi `llm_engine.py` untuk fungsi yang tersedia, parameter konfigurasi, atau variabel lingkungan yang mungkin perlu di-set (API keys, paths, dsb.).
- Jika notebook mengakses API eksternal (mis. OpenAI), pastikan kredensial disimpan di variabel lingkungan yang sesuai atau file konfigurasi lokal yang aman.

**Kontribusi & Langkah Berikutnya**
- Tambahkan `requirements.txt` atau `pyproject.toml` untuk mempermudah setup lingkungan.
- Tambahkan contoh run minimal (script atau notebook cell) yang menunjukkan alur kerja end-to-end.
- Jika ingin, saya dapat membuat `requirements.txt` berdasarkan import di file atau menambahkan contoh perintah menjalankan eksperimen.
