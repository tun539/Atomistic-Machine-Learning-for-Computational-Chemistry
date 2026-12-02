# Scientific Inspiration & Landscape

**Atomistic & Quantum Studio** synthesizes four foundational directions across universal interatomic potentials, quantum simulation, and distilled edge potentials:

| Pillar | Primary Source | Integrated Studio Capability |
| :--- | :--- | :--- |
| **Curated uMLIP Atlas** | [`Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry`](https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry) | Automated weekly sync of 182 descriptors, models & papers into `data/catalog_sources.md` with SHA256 lineage and O(1) browser + CLI search. |
| **Hardware-Accurate Quantum Chemistry** | [UTokyo UCI Project 00025](https://www.u-tokyo.ac.jp/adm/uci/en/projects/quantum/project_00025.html) | Parameterized VQE ansatz energy error and CNOT circuit scaling solver (`vqe_ansatz`), verified against PySCF + QuTiP. |
| **Laser-Driven Vibronic Dynamics** | [Phys.org / JACS 2025 Driven Chemical Quantum Sim](https://phys.org/news/2025-05-quantum-simulation-captures-driven-chemical.html) | Multi-qubit bosonic (MQB) conical-intersection wavepacket solver (`vibronic_mqb`) using exact SciPy `expm` propagation. |
| **Distilled Universal Potentials** | [npj Computational Materials 2026 (`s41524-026-02023-y`)](https://www.nature.com/articles/s41524-026-02023-y) | Equivariant teacher-to-lightweight student force/memory distillation evaluator (`umlip_distill`) enabling sub-millisecond MD deployment. |

All reduced-order kernels in `src/atomistic_studio/sims.py` run side-by-side with 7 independent CI science engines (`ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, `PyBaMM`) in [`evidence/verify_science.py`](../evidence/verify_science.py).
