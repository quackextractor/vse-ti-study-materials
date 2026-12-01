"""Standalone wrapper for the merged-theory checks."""
from check_calc_pdf import check_merged

if __name__ == "__main__":
    pages, toc, bad, problems = check_merged()
    print("PDF2", pages, toc, bad)
    if problems:
        for p in problems[:40]:
            print("-", p)
        raise SystemExit(1)
    print("OK merged theory PDF")
