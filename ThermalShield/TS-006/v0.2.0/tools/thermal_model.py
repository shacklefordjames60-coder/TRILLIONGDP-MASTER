"""Idealized steady-state one-dimensional conduction; no food or appliance qualification."""
import math
import json


def resistance(layers, interface=0.0):
    """layers: (thickness in mm, conductivity in W/(m K)); R in m² K/W."""
    if not layers or not math.isfinite(interface) or interface < 0:
        raise ValueError('Invalid stack or interface resistance')
    result = interface
    for t, k in layers:
        if not all(math.isfinite(x) and x > 0 for x in (t, k)):
            raise ValueError('Positive finite thickness and conductivity required')
        result += t / 1000 / k
    if not math.isfinite(result) or result <= 0:
        raise ValueError('Resistance out of range')
    return result


def drop(layers, heat_flux, interface=0.0):
    if not math.isfinite(heat_flux) or heat_flux < 0:
        raise ValueError('Nonnegative finite heat flux required')
    result = heat_flux * resistance(layers, interface)
    if not math.isfinite(result):
        raise ValueError('Temperature drop out of range')
    return result


def sweep():
    rows = []
    for t in (0.15, 0.20, 0.30):
        for k in (0.2, 0.5, 1.0):
            for interface in (0.0, 0.0005):
                for q in (5000, 10000):
                    rows.append(dict(thickness_mm=t, assumed_effective_k=k, assumed_interface_R=interface, assumed_flux_W_m2=q, calculated_drop_K=round(drop([(t,k)],q,interface), 8)))
    return {'status':'SIMULATED_HYPOTHETICAL_INPUTS', 'physical_validation':False, 'rows':rows}

if __name__ == '__main__':
    print(json.dumps(sweep(), indent=2))
