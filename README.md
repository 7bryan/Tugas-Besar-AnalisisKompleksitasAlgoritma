# Algorithm Complexity Analysis: Naive String Matching

An interactive **Streamlit** web application designed to analyze and benchmark the runtime performance and memory efficiency between **Iterative** and **Recursive** approaches of the **Naive String Matching** algorithm with an asymptotic time complexity of $O(n \times m)$.

This project uses a real-world **Healthcare Dataset** as a case study to search for occurrences of medical conditions, diagnosis terms, or medications (e.g., *Cancer*, *Diabetes*, *Asthma*) across concatenated patient medical records.

---

## Key Features

* **Side-by-Side Algorithm Benchmarking:** Execute and compare both **Iterative** and **Recursive** implementations of the Naive String Matching algorithm on identical inputs.
* **Custom Pattern & Case Sensitivity:** Choose from predefined medical keywords or input custom search patterns with optional *Case-Sensitive* matching.
* **Flexible Input Size Selection:** Test performance on a **Single Specific Input Size** or across **Multiple Input Sizes** (number of medical record rows) to observe runtime growth curves.
* **Recursion Limit Handling:** Automatically catches and reports Python `RecursionError` (call stack overflow) when the recursive depth exceeds the stack limit on large text inputs.
* **Interactive Tables & Charts:** Displays execution time metrics (in milliseconds), recursive-to-iterative speed ratios, total pattern matches, and interactive **Plotly** line charts exportable as PNG images.

---

## Algorithm Complexity Overview

Given a medical record text $T$ of length $n$ characters and a search pattern $P$ of length $m$ characters ($1 \le m \le n$):

| Complexity Metric | Iterative Approach | Recursive Approach |
| :--- | :---: | :---: |
| **Best-Case Time Complexity** | $\Theta(n)$ | $\Theta(n)$ |
| **Worst-Case Time Complexity** | $\Theta(n \times m)$ | $\Theta(n \times m)$ |
| **Asymptotic Upper Bound** | $O(n \times m)$ | $O(n \times m)$ |
| **Auxiliary Space Complexity** | $O(1)$ | $O(n + m)$ *(Call Stack)* |

> **Implementation Note:** Although both approaches share the same asymptotic time complexity of $O(n \times m)$, the recursive implementation incurs function-call overhead and requires $O(n + m)$ auxiliary stack space. On larger inputs (beyond ~400 medical record rows or $\approx 48,000$ characters), the recursive version reaches Python's maximum recursion depth (`RecursionError`).

---

## Project Structure

```text
Tugas-Besar-AnalisisKompleksitasAlgoritma/
├── data/
│   └── healthcare_dataset.csv   # Patient medical records dataset
├── .gitignore                   # Git ignore rules (excludes venv & cache files)
├── algorithms.py                # Iterative & Recursive Naive String Matching implementations
├── app.py                       # Streamlit web application interface
├── README.md                    # Project documentation
├── requirements.txt             # Python package dependencies
└── utils.py                     # Dataset preprocessing and runtime benchmarking utilities
```

---

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-github-username>/Tugas-Besar-AnalisisKompleksitasAlgoritma.git
   cd Tugas-Besar-AnalisisKompleksitasAlgoritma
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify dataset placement:**
   Ensure `healthcare_dataset.csv` is located inside the `data/` directory (`data/healthcare_dataset.csv`).

5. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```
   The application will open automatically in your default web browser at `http://localhost:8501`.

---

## Tech Stack

* **Python 3.10+**
* **Streamlit** (`1.40.0`) – Interactive web dashboard[cite: 4]
* **Pandas** (`2.2.3`) – Dataset loading and text aggregation[cite: 4]
* **Plotly** (`5.24.1`) – Interactive runtime comparison charts[cite: 4]