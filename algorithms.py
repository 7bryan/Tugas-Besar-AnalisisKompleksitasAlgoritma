import sys

sys.setrecursionlimit(50000)


def naive_string_matching_iterative(text: str, pattern: str) -> list[int]:
    n = len(text)
    m = len(pattern)
    matches = []

    if m == 0 or m > n:
        return matches

    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1

        if j == m:
            matches.append(i)

    return matches


def _check_match_recursive(
    text: str, pattern: str, text_idx: int, pat_idx: int
) -> bool:
    if pat_idx == len(pattern):
        return True

    if text[text_idx + pat_idx] != pattern[pat_idx]:
        return False

    return _check_match_recursive(text, pattern, text_idx, pat_idx + 1)


def naive_string_matching_recursive(
    text: str, pattern: str, i: int = 0, matches: list[int] | None = None
) -> list[int]:
    """
    O(n * m)
    Args:
            text (str): Teks rekam medis gabungan.
            pattern (str): Kata kunci diagnosis / istilah medis yang dicari.
            i (int): Indeks posisi pengecekan saat ini pada text (default 0).
            matches (list[int]): Akumulator indeks yang cocok.
    """

    if matches is None:
        matches = []

    n = len(text)
    m = len(pattern)

    if m == 0 or m > n:
        return matches

    if i > n - m:
        return matches

    if _check_match_recursive(text, pattern, i, 0):
        matches.append(i)

    return naive_string_matching_recursive(text, pattern, i + 1, matches)


if __name__ == "__main__":
    sample_record = "Patient: Bobby Jackson | Condition: Cancer | Medication: Aspirin | Condition: Cancer"
    keyword = "Cancer"

    res_iter = naive_string_matching_iterative(sample_record, keyword)
    res_rec = naive_string_matching_recursive(sample_record, keyword)

    print(f"Teks   : {sample_record}")
    print(f"Pattern: '{keyword}'")
    print(f"Hasil Iteratif (Indeks): {res_iter} (Jumlah: {len(res_iter)})")
    print(f"Hasil Rekursif (Indeks): {res_rec} (Jumlah: {len(res_rec)})")
    assert res_iter == res_rec, "Hasil iteratif dan rekursif harus identik!"
    print("Status : Validasi sukses! Kedua algoritma menghasilkan output yang sama.")
