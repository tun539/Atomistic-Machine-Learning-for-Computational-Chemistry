"""Central low-token registry for Atomistic & Quantum Studio."""

_R = "Atomistic-Machine-Learning-for-Computational-Chemistry"
_P = "src/atomistic_studio/"
REPO_SLUG, REPO_URL, LIVE_URL = f"tun539/{_R}", f"https://github.com/tun539/{_R}", f"https://tun539.github.io/{_R}/"
ORACLES = ("ASE", "PySCF", "QuTiP", "pymatgen", "RDKit", "Biopython", "PyBaMM")
SOURCES = tuple({"id": i, "pillar": p, "url": u} for i, p, u in (("atlas", "Atomistic ML Catalogue", f"https://github.com/Eipgen/{_R}"), ("umlip-2026", "uMLIP Distillation", "https://www.nature.com/articles/s41524-026-02023-y"), ("vibronic-2025", "Vibronic MQB", "https://phys.org/news/2025-05-quantum-simulation-captures-driven-chemical.html"), ("utokyo-q25", "Quantum Chem QC", "https://www.u-tokyo.ac.jp/adm/uci/en/projects/quantum/project_00025.html")))
SIM_META = (("umlip_distill", "uMLIP Distillation", "HT-MD + MSD guard + D-opt DFT"), ("vibronic_mqb", "Vibronic MQB", "Photoexcited Schrödinger/Lindblad + gates"), ("h2_fci", "H2 RHF vs FCI", "Contracted STO-3G vs PySCF"), ("smm_spin", "SMM Spin Crossover", "Zeeman crossover & entanglement"), ("langevin_md", "Langevin BAOAB MD", "Double-well Boltzmann parity"), ("vqe_ansatz", "2-Qubit VQE", "Variational quantum eigensolver -> FCI"), ("battery_dfn", "Battery SPM vs DFN", "C-rate polarization vs PyBaMM"), ("adsorption_kinetics", "Sabatier Catalysis", "BEP volcano turnover frequency"))
_RAW = "0:03:Recently Added or Updated|0:03:Kernel Methods|0:03:Not based on Graph Models|0:03:Graph Domain Models|0:03:Transformer Domain Models|0:03:Universal Models|0:03:Tools & Potentials|2:1:Quantum Chemistry Method|2:1:Green Function|5:1:Quantum Monte Carlo|4:045:Empirical Force Fields|2:41:With SQM Feature|7:41:Without SQM Feature|4:05:Coarse-Grained Method|4:05:Enhanced Sampling Method|1:145:QM/MM Model"
TAXONOMY = {k: (SIM_META[int(s)][0], tuple(ORACLES[int(i)] for i in o)) for r in _RAW.split("|") for s, o, k in (r.split(":"),)}


def repo_map():
    return {"schema": "qas-repo-map/2", "repo": REPO_SLUG, "live": LIVE_URL, "sims": [s[0] for s in SIM_META], "oracles": list(ORACLES), "cmds": {"cli": "qas sim <id> --agent | qas search <q> --agent", "mcp": "qas-mcp", "test": "ruff check . && pytest -q && node tests/test_web.cjs", "science": "python evidence/verify_science.py"}, "files": {"sims": f"{_P}sims.py", "catalog": f"{_P}catalog.py", "mcp": f"{_P}mcp_server.py", "studio": "studio/app.js", "verifiers": "evidence/verify_science.py"}}
