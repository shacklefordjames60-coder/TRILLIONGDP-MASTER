# CMIE M0.1650
Producer research, not certified. Read ANALYTIC.md. Python 3.11+; new far-order code uses only the standard library.

    python -m unittest -v test_far_order1650
    python far_order1650.py
    sha256sum -c SHA256SUMS

The inherited numerical boundary and previous finite positivity bands are not new computations. The new sufficient far-order conditions require zero occupancy of [2A,4A]. No actual occupancy threshold is established. Older checkpoints and their code are supplied in the separate cumulative source package, with their evidence in the original checkpoint archives. Source-only copies are not self-contained numerical replays without their corresponding JSON data. No certification, proof of RH or GRH, or production deployment is claimed.

Fresh contour and finite band replay (extract the previous M0.1501 archive alongside this directory):

    python advance1650.py ../CMIE-M1501
    python -m unittest -v test_far_order1650 test_advance1650
    cd contour_attempt && python replay.py slab-102-104.json

The saved fresh slab is conditional numerical evidence; exact replay checks geometry and consistency, not independent enclosure generation.
