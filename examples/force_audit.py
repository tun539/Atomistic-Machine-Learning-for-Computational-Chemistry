"""Check energy units and the force sign with an offline ASE reference calculator."""

import argparse
import json
import platform
from pathlib import Path
from time import perf_counter

import ase
import numpy as np
from ase.build import bulk
from ase.calculators.emt import EMT


def audit():
    started = perf_counter()
    atoms = bulk("Cu", "fcc", a=3.6, cubic=True).repeat((2, 2, 2))
    atoms.positions[0, 0] += 0.08
    atoms.calc = EMT()
    energy = atoms.get_potential_energy()
    analytic = float(atoms.get_forces()[0, 0])
    coordinate = atoms.positions[0, 0]
    estimates = []
    for step in (0.01, 0.001, 0.0001):
        atoms.positions[0, 0] = coordinate + step
        plus = atoms.get_potential_energy()
        atoms.positions[0, 0] = coordinate - step
        minus = atoms.get_potential_energy()
        atoms.positions[0, 0] = coordinate
        force = float(-(plus - minus) / (2 * step))
        estimates.append({"step_angstrom": step, "force_ev_per_angstrom": force,
                          "absolute_error_ev_per_angstrom": abs(analytic - force)})
    tolerance = 1e-5
    return {
        "calculator": "ASE EMT", "system": "periodic fcc Cu", "atoms": len(atoms),
        "lattice_constant_angstrom": 3.6, "displacement_atom0_x_angstrom": 0.08,
        "energy_ev": float(energy), "analytic_force_x_ev_per_angstrom": analytic,
        "central_differences": estimates, "tolerance_ev_per_angstrom": tolerance,
        "passed": estimates[-1]["absolute_error_ev_per_angstrom"] < tolerance,
        "elapsed_seconds": perf_counter() - started, "ase": ase.__version__,
        "numpy": np.__version__, "python": platform.python_version(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("atlas-audit.json"))
    args = parser.parse_args()
    result = audit()
    output = json.dumps(result, indent=2, allow_nan=False)
    args.out.write_text(output + "\n", encoding="utf-8")
    print(output)
    raise SystemExit(0 if result["passed"] else 1)
