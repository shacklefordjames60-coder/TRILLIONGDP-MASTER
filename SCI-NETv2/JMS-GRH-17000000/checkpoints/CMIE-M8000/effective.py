"""Exact arithmetic checks of constants in README; not a formal proof assistant."""
from fractions import Fraction as Q

def checks():
    r=Q(1,16)
    return {
        'geometric_sum': (1+4*r+r*r)/(1-r)**4<2,
        'local_y_ratio': Q(5,18)>Q(4,15),
        'local_lower': Q(15,16)**2*Q(3,4)>Q(1,2),
        'local_upper': Q(16,15)*Q(4,3)/4+2*Q(16,15)**2*Q(4,3)<4,
        'mode_threshold': 1024*3**1024<4**1024,
        'tail_radius': 2**1023>64,
        'second_derivative': Q(2,3)-Q(72,1024)>Q(1,2),
        'third_derivative': Q(6912,65536)+Q(1,64)<Q(1,8),
        'gamma_third_bound': 2**2048>=192**2,
        'cubic_variation': (1+Q(3,16))**3<4,
    }

if __name__=='__main__':
    import json
    out=checks(); print(json.dumps(out,indent=2)); assert all(out.values())
