"""Cinematica direta e inversa de braco robotico de 2 juntas (2DOF).
Estudo preparatorio para Engenharia Mecatronica (UNICID, fev/2027).
"""
import math

L1, L2 = 30.0, 25.0  # comprimentos dos elos (cm)


def cinematica_direta(teta1_graus, teta2_graus):
    """Angulos das juntas -> posicao (x, y) da garra."""
    t1 = math.radians(teta1_graus)
    t2 = math.radians(teta2_graus)
    x = L1 * math.cos(t1) + L2 * math.cos(t1 + t2)
    y = L1 * math.sin(t1) + L2 * math.sin(t1 + t2)
    return x, y


def cinematica_inversa(x, y):
    """Posicao desejada -> angulos (teta1, teta2), solucao cotovelo para baixo."""
    distancia = math.hypot(x, y)
    if distancia > L1 + L2:
        raise ValueError("Ponto fora do alcance do braco")
    cos_t2 = (x**2 + y**2 - L1**2 - L2**2) / (2 * L1 * L2)
    t2 = math.acos(max(-1.0, min(1.0, cos_t2)))
    t1 = math.atan2(y, x) - math.atan2(L2 * math.sin(t2), L1 + L2 * math.cos(t2))
    return math.degrees(t1), math.degrees(t2)


if __name__ == "__main__":
    print("=== Cinematica direta ===")
    for a1, a2 in [(0, 0), (45, 30), (90, -45)]:
        x, y = cinematica_direta(a1, a2)
        print(f"juntas ({a1:>3}, {a2:>3}) graus -> garra em ({x:.1f}, {y:.1f}) cm")

    print("\n=== Cinematica inversa (com verificacao) ===")
    for x, y in [(40, 20), (10, 45), (50, 0)]:
        a1, a2 = cinematica_inversa(x, y)
        vx, vy = cinematica_direta(a1, a2)
        print(f"alvo ({x}, {y}) -> juntas ({a1:.1f}, {a2:.1f}) graus "
              f"-> volta para ({vx:.1f}, {vy:.1f}) cm")
