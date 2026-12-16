# Phase II — analytical sensitivity study (v0.2.0)
The concept dimensions come from the original artwork. Conductivity, interface resistance and imposed heat flux in this study are hypothetical sensitivity inputs, not supplier data or measured grill properties.

For steady one-dimensional conduction, area-normalized resistance is R = sum(t_i/k_i) + R_interface. The temperature difference is q'' × R. The code uses SI units internally, converts millimetres to metres, and models the unknown composite as a single equivalent layer for the sweep. Example: 0.20 mm and assumed k=0.5 W/(m K) at assumed flux 10,000 W/m² gives a 4 K drop; assumed interface resistance 0.0005 m² K/W increases this to 9 K. The added interface resistance may therefore dominate the bulk layer in such a hypothetical case. The model does not predict actual surface or food temperatures, transient warm-up, cooking times, release behavior, migration, or safety. No acceptable temperature drop is established. Require measured material properties, contact resistance, comparator data and qualified lab/OEM review.

The qualification script screens documentation only; even complete textual records are not authenticated approvals. It cannot certify or authorize equipment deployment. All eight real gates remain NOT_RUN. Synthetic unit tests never enter the real evidence log.

Reproduce: `python tools/thermal_model.py`, `python tools/qualification.py`, `python -m unittest discover -s tests -v`. No external dependencies.
