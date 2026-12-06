"""Neutral-atom IMME b to atomic-mass-derived mirror binding difference (keV)."""


def mirror_delta_b_from_mass_excess(me_positive_tz, me_negative_tz, tz, me_h, me_n):
    """B(Z,N)-B(N,Z), Z<N, Tz=(N-Z)/2; inputs are keV."""
    if tz <= 0:
        raise ValueError("first member must have positive Tz")
    return -2 * tz * (me_h - me_n) - (me_positive_tz - me_negative_tz)


def imme_b_from_extremes(me_positive_tz, me_negative_tz, tz):
    """Coefficient b in ME=a+b*Tz+c*Tz**2 for a symmetric multiplet."""
    if tz <= 0:
        raise ValueError("extreme Tz must be positive")
    return (me_positive_tz - me_negative_tz) / (2 * tz)
