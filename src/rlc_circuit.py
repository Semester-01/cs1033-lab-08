# Exercise L8.E1 - Series and Parallel R-L-C Circuit Analysis
import math
import sys
from pathlib import Path


def analyseSeriesCircuit(R, L, C, V, f):
    """Analyse a series RLC circuit. L is in mH, C in uF. Returns (ZL, ZC, Ztotal, I, phi_deg)."""
    omega = 2.0 * math.pi * f
    l_henry = L * 1e-3
    c_farad = C * 1e-6

    z_l = omega * l_henry
    z_c = 1.0 / (omega * c_farad)
    z_total = math.sqrt(R ** 2 + (z_l - z_c) ** 2)
    current = V / z_total
    phi_deg = math.degrees(math.atan((z_l - z_c) / R))

    return (
        round(z_l, 1),
        round(z_c, 1),
        round(z_total, 1),
        round(current, 1),
        round(phi_deg, 1),
    )


def analyseParallelCircuit(R, L, C, V, f):
    """Analyse a parallel RLC circuit. L is in mH, C in uF. Returns (ZL, ZC, Ztotal, I, phi_deg)."""
    omega = 2.0 * math.pi * f
    l_henry = L * 1e-3
    c_farad = C * 1e-6

    z_l = omega * l_henry
    z_c = 1.0 / (omega * c_farad)
    inv_z_total = math.sqrt((1.0 / R) ** 2 + (1.0 / z_l - 1.0 / z_c) ** 2)
    z_total = 1.0 / inv_z_total
    current = V / z_total
    phi_deg = math.degrees(math.atan((1.0 / z_l - 1.0 / z_c) * R))

    return (
        round(z_l, 1),
        round(z_c, 1),
        round(z_total, 1),
        round(current, 1),
        round(phi_deg, 1),
    )


def process_circuits(input_path, output_path):
    output_lines = []
    with open(input_path, "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            circuit_type = parts[0].lower()
            R, L, C, V, f = map(float, parts[1:6])

            if circuit_type == "series":
                vals = analyseSeriesCircuit(R, L, C, V, f)
            elif circuit_type == "parallel":
                vals = analyseParallelCircuit(R, L, C, V, f)
            else:
                raise ValueError(f"Unknown circuit type: {circuit_type}")

            output_lines.append(" ".join(f"{v:.1f}" for v in vals))

    with open(output_path, "w", encoding="utf-8") as outfile:
        outfile.write("\n".join(output_lines) + ("\n" if output_lines else ""))


def main():
    repo_root = Path(__file__).resolve().parent.parent
    default_input = repo_root / "data" / "input.txt"

    if len(sys.argv) >= 2:
        input_path = Path(sys.argv[1])
        output_path = Path(sys.argv[2]) if len(sys.argv) >= 3 else input_path.parent / "result.txt"
    else:
        entered = input(f"Enter input file name [{default_input}]: ").strip()
        input_path = Path(entered) if entered else default_input
        output_path = input_path.parent / "result.txt"

    process_circuits(input_path, output_path)
    print(f"Results written to {output_path}")


if __name__ == "__main__":
    main()
