# CMIE M0.1751 — producer research, not certified

This package is the new analytic continuation of M0.1650. Read ANALYTIC.md for the saddle-window proof, its count theorem premise, and the exact negative control. It does not contain the historical numerical slab data.

Python 3.11+, standard library only:

    sha256sum -c SHA256SUMS
    python -m unittest -v test_m1751
    python saddle1751.py
    python negative_control.py

To reproduce parent source audit, obtain CMIE-M0226-M1650-SOURCE.zip, extract into a clean directory and run `sha256sum -c SOURCE-SHA256SUMS`, then in its CMIE-M1650 subdirectory run `python -m unittest -v test_far_order1650`. The inherited GitHub commit is 1f5bf536852baf86c3a5bd9a9e09c5c79102db6c. No new push performed. No actual occupancy threshold is asserted. All example certificates are conditional.
