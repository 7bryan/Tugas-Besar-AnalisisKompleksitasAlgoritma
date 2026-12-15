import time

import pandas as pd

from algorithms import (
    naive_string_matching_iterative,
    naive_string_matching_recursive,
)


def load_healthcare_data(csv_path: str = "data/healthcare_dataset.csv") -> pd.DataFrame:
    df = pd.read_csv(csv_path)

    text_columns = [
        "Name",
        "Gender",
        "Blood Type",
        "Medical Condition",
        "Doctor",
        "Hospital",
        "Insurance Provider",
        "Admission Type",
        "Medication",
        "Test Results",
    ]

    avaiable_cols = [col for col in text_columns if col in df.columns]

    df["medical_record_text"] = df[avaiable_cols].astype(str).agg(" | ".join, axis=1)
    return df


def prepare_text_by_size(df: pd.DataFrame, num_records: int) -> str:
    subset = df["medical_record_text"].head(num_records)
    return "\n".join(subset.tolist())


def measure_single_run(
    text: str,
    pattern: str,
    run_iterative: bool = False,
    run_recursive: bool = False,
    case_sensitive: bool = False,
) -> dict:
    search_text = text if case_sensitive else text.lower()
    search_pattern = pattern if case_sensitive else pattern.lower()

    result = {
        "n_chars": len(search_text),
        "m_chars": len(search_pattern),
        "iterative_time_ms": None,
        "recursive_time_ms": None,
        "matches_count": 0,
        "recursive_error": None,
    }

    if run_iterative:
        start_iter = time.perf_counter()
        matches_iter = naive_string_matching_iterative(search_text, search_pattern)
        end_iter = time.perf_counter()

        result["iterative_time_ms"] = (end_iter - start_iter) * 1000.0
        result["matches_count"] = len(matches_iter)

    if run_recursive:
        try:
            start_rec = time.perf_counter()
            matches_rec = naive_string_matching_recursive(search_text, search_pattern)
            end_rec = time.perf_counter()

            result["recursive_time_ms"] = (end_rec - start_rec) * 1000.0
            if not run_iterative:
                result["matches_count"] = len(matches_rec)
        except RecursionError:
            result["recursive_error"] = "RecursionError (stack limit exceeded)"

    return result


def run_benchmark_series(
    df: pd.DataFrame,
    record_sizes: list[int],
    pattern: str,
    run_iterative: bool = True,
    run_recursive: bool = True,
    case_sensitive: bool = False,
) -> list[dict]:
    benchmark_results = []

    for size in sorted(record_sizes):
        combined_text = prepare_text_by_size(df, size)
        metrics = measure_single_run(
            text=combined_text,
            pattern=pattern,
            run_iterative=run_iterative,
            run_recursive=run_recursive,
            case_sensitive=case_sensitive,
        )
        metrics["num_records"] = size
        benchmark_results.append(metrics)

    return benchmark_results


if __name__ == "__main__":
    print("Loading dataset...")
    data = load_healthcare_data("data/healthcare_dataset.csv")
    print(f"Total baris dataset: {len(data)}")

    test_sizes = [10, 50, 100, 200]
    results = run_benchmark_series(data, test_sizes, pattern="Cancer")

    for r in results:
        print(
            f"Baris: {r['num_records']:>4} | Karakter (n): {r['n_chars']:>6} | "
            f"Cocok: {r['matches_count']:>3} | "
            f"Iteratif: {r['iterative_time_ms']:.4f} ms | "
            f"Rekursif: {r['recursive_time_ms']:.4f} ms"
        )
