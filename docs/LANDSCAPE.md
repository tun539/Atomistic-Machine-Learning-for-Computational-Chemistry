# Scientific Inspiration & Landscape

**Atomistic & Quantum Studio** synthesizes four foundational directions across universal interatomic potentials, quantum simulation, and distilled edge potentials:

| Pillar | Primary Source | Integrated Studio Capability |
| :--- | :--- | :--- |
| **Curated uMLIP Atlas** | [`Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry`](https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry) | Automated sync of 182 models across 7 categories & 16 subsections into `data/catalog_sources.md` with `SHA256` lineage and O(1) browser + CLI search. |
| **Hardware-Accurate Quantum Chemistry** | [UTokyo UCI Project 00025](https://www.u-tokyo.ac.jp/adm/uci/en/projects/quantum/project_00025.html) | Exact STO-3G H2 RHF vs FCI (`h2_fci`), 2-qubit VQE (`vqe_ansatz`), and Heisenberg SMM spin crossover (`smm_spin`), verified against PySCF + QuTiP. |
| **Laser-Driven Vibronic Dynamics** | [Phys.org / JACS 2025 Driven Chemical Quantum Sim](https://phys.org/news/2025-05-quantum-simulation-captures-driven-chemical.html) | Multi-qubit bosonic (MQB) conical-intersection wavepacket & Lindblad solver (`vibronic_mqb`) using exact SciPy `expm` & RK4 propagation. |
| **Distilled Universal Potentials & Electrochemistry / MD** | [npj Computational Materials 2026 (`s41524-026-02023-y`)](https://www.nature.com/articles/s41524-026-02023-y) | Equivariant teacher-to-student distillation (`umlip_distill`), plus `langevin_md` (BAOAB), `battery_dfn` (PyBaMM Chen2020), and `adsorption_kinetics` (Sabatier BEP). |

All 8 reduced-order kernels in `src/atomistic_studio/sims.py` run cleanly with `numpy` + `scipy` and cross-validate against 7 independent CI science engines (`ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, `PyBaMM`) in [`evidence/verify_science.py`](../evidence/verify_science.py).
