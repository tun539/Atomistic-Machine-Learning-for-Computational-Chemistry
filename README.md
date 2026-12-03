<p align="center">
  <img src="./docs/assets/studio-banner.svg" alt="Atomistic & Quantum Studio Hero Banner" width="100%" />
</p>

<div align="center">

[![Live Studio](https://img.shields.io/badge/LIVE_STUDIO-Launch_in_Browser-0ea5e9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/)
[![Colab Quickstart](https://img.shields.io/badge/COLAB-60s_Quickstart-f97316?style=for-the-badge&logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/blob/main/notebooks/Atomistic_Studio_Quickstart.ipynb)
[![Offline Bundle](https://img.shields.io/badge/OFFLINE-Static_SPA_%2B_ZIP-10b981?style=for-the-badge)](./PLAY.md)
[![CI Status](https://img.shields.io/github/actions/workflow/status/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/ci-deploy.yml?branch=main&style=for-the-badge&label=7-ORACLE_CI)](https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/actions/workflows/ci-deploy.yml)
[![MCP Ready](https://img.shields.io/badge/AI_%2F_MCP-100x_Token_Cut-6366f1?style=for-the-badge)](./docs/COPILOT_MCP.md)
[![License: MIT](https://img.shields.io/badge/LICENSE-MIT-334155?style=for-the-badge)](./LICENSE)

**Zero-Cold-Start Workbench unifying the `182`-model `Eipgen` MLIP atlas (`2026-10-23`), `8` interactive quantum/MLIP/electrochem labs (`npj 2026`, `JACS 2025`, `UTokyo Q25`, `PyBaMM`), `7` automated CI oracles, and `qas-mcp` / Gemini / Antigravity / Colab / Databricks workflows.**

[Launch Live Workbench](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/) · [60-Second Playbook](./PLAY.md) · [AI & MCP Guide](./docs/COPILOT_MCP.md) · [Architecture](./docs/ARCHITECTURE.md) · [Science Landscape](./docs/LANDSCAPE.md) · [Colab / Databricks](./notebooks/Atomistic_Studio_Quickstart.ipynb) · [Eipgen Archive](./data/catalog_sources.md)  
**Machine & AI Crawler Entry Points:** [llms.txt (repo)](./llms.txt) · [llms.txt (live)](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms.txt) · [llms-full.txt](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/llms-full.txt) · [catalog.json](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/catalog.json) · [sitemap.xml](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/sitemap.xml) · [JSON-LD (`SoftwareApplication`)](./studio/index.html) · [Coding Agent Contract (`<900 B`)](./AGENTS.md)

</div>

---

## Start Here by Audience (30-Second Paths)

| Audience | What You Get | Start Here |
| :--- | :--- | :--- |
| **GSoC 2027 Contributors** | Minimal `numpy`/`scipy` core, `182`-model parser, `7`-oracle PR gate, zero-bundler SPA | [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md) · [`CONTRIBUTING.md`](./CONTRIBUTING.md) · [`evidence/verify_science.py`](./evidence/verify_science.py) |
| **Comp-Chem / Physics / Quantum Drylabs** | `umlip_distill` (*npj* 2026), `vibronic_mqb` (*JACS* 2025), `vqe_ansatz` / `h2_fci` / `smm_spin` (UTokyo Q25), `battery_dfn` (PyBaMM) cross-checked vs `ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, `PyBaMM` | [Live Labs](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims) · [`docs/LANDSCAPE.md`](./docs/LANDSCAPE.md) · [`PLAY.md`](./PLAY.md) |
| **Databricks & Colab Cloud Workflows** | One-line `pip install git+...`, `run_sim()` + `select_records()`, JSON round-trip into Studio `#colab-file` UI | [`notebooks/Atomistic_Studio_Quickstart.ipynb`](./notebooks/Atomistic_Studio_Quickstart.ipynb) · [`docs/COPILOT_MCP.md`](./docs/COPILOT_MCP.md) |
| **Product Reviewers & AI Ecosystems** | `<1s` static SPA + offline ZIP, `O(1)` search, `SHA-256` evidence packets, `qas-mcp` + Gemini API + Antigravity SDK + RDKit/PubChem/Literature workflows, `~100x` LLM token cut | [Live Studio](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/) · [`docs/COPILOT_MCP.md`](./docs/COPILOT_MCP.md) · [`AGENTS.md`](./AGENTS.md) |

## Why Atomistic & Quantum Studio?

| Engineering Pillar | Legacy Fork Baseline | Rebuilt Studio Design | Practical Benefit |
| :--- | :--- | :--- | :--- |
| **Two-Tier AI Access** | Raw `README.md` prose | Web bots: `llms.txt` + `JSON-LD` + `catalog.json`; Coding agents: [`AGENTS.md`](./AGENTS.md) (`<900 B`) + [`qas-mcp`](./docs/COPILOT_MCP.md) | **~100x fewer LLM tokens** + full SEO/GEO |
| **Runtime & Search Speed** | Unindexed client table scan | Inverted token index (`O(1)` lookup) + vectorized NumPy/SciPy | **Sub-ms search**, `<1s` zero-bundler build |
| **8 Interactive Labs** | Catalog viewer only | **8 live simulations** (`npj 2026`, `JACS 2025`, `UTokyo Q25`, `PyBaMM`, `BAOAB`, `Sabatier`) | Explore physics/chemistry in browser, CLI, or cloud |
| **7 Scientific Oracles** | Single smoke check | [`verify_science.py`](./evidence/verify_science.py) cross-checked against `ASE`, `PySCF`, `QuTiP`, `pymatgen`, `RDKit`, `Biopython`, `PyBaMM` | Zero silent physics regressions on PRs |
| **Lineage-Safe Upstream Sync** | Upstream merges overwrite custom UI | [`sync_upstream.sh`](./scripts/sync_upstream.sh) merges `-s ours` → [`data/catalog_sources.md`](./data/catalog_sources.md) | Weekly `Eipgen` updates without clobbering UI |

---

## System Workflow & Verification Pipeline

```mermaid
flowchart LR
    U["Upstream Eipgen (2026-10-23)"] -->|Weekly -s ours Sync| D["data/catalog_sources.md"]
    D -->|Line-Anchored Index + SHA256| C["atomistic_studio.catalog"]
    K["8 Physics & MLIP Kernels"] --> B["scripts/build_site.py"]
    C -->|182 Curated Records| B
    B -->|"Static SPA + JSON-LD + llms.txt + ZIP"| P["GitHub Pages / AI Crawlers"]
    C & K -->|"Stdio JSON-RPC / --agent (<900B)"| A["qas-mcp / Gemini / Antigravity + RDKit, PubChem, Literature"]
    C & K -->|"pip install git+..."| N["Colab & Databricks Notebooks"]
    V["7 Scientific Oracles in CI"] --> P
```

---

## Curated 182-Model Atomistic ML Directory (`Eipgen` 2026-10-23)

All `7` categories, `16` subsections, and `182` curated models from [`data/catalog_sources.md`](./data/catalog_sources.md) are expanded below with clickable section anchors, cleaned studio descriptions, and direct links to interactive Live Labs. **LLM coding agents:** follow [`AGENTS.md`](./AGENTS.md) (`<900 B`) and query [`qas-mcp`](./docs/COPILOT_MCP.md) or `qas --agent` instead of loading this table.

<!-- CATALOG:START -->
**182 models** · **7 categories** (187 listings).

| Category | Subsections | Models | Live |
|---|---|---:|---|
| [**Recently Added**](#recently-added-5) | [Recently Added or Updated (5)](#recently-added-or-updated-5) | 5 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Recently+updated&all=1) |
| [**Quantum Chemistry Method**](#quantum-chemistry-method-40) | [Core (37)](#core-37), [Quantum Monte Carlo (2)](#quantum-monte-carlo-2), [Green Function (1)](#green-function-1) | 40 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Quantum+Chemistry+Method&all=1) |
| [**Force Field Method**](#force-field-method-109) | [Kernel Methods (2)](#kernel-methods-2), [Not based on Graph Models (14)](#not-based-on-graph-models-14), [Graph Domain Models (44)](#graph-domain-models-44), [Transformer Domain Models (5)](#transformer-domain-models-5), [Universal Models (9)](#universal-models-9), [Empirical Force Fields (10)](#empirical-force-fields-10), [Tools & Potentials (25)](#tools--potentials-25) | 109 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&all=1) |
| [**Semi-Empirical Quantum Mechanical Method**](#semi-empirical-quantum-mechanical-method-15) | [With SQM Feature (7)](#with-sqm-feature-7), [Without SQM Feature (8)](#without-sqm-feature-8) | 15 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Semi-Empirical+Quantum+Mechanical+Method&all=1) |
| [**Coarse-Grained Method**](#coarse-grained-method-6) | [Core (6)](#core-6) | 6 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Coarse-Grained+Method&all=1) |
| [**Enhanced Sampling Method**](#enhanced-sampling-method-4) | [Core (4)](#core-4) | 4 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Enhanced+Sampling+Method&all=1) |
| [**QM/MM Model**](#qmmm-model-8) | [Core (8)](#core-8) | 8 | [Explore ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=QM%2FMM+Model&all=1) |
<!-- markdown-link-check-disable -->

### Recently Added (5)
#### Recently Added or Updated (5)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Recently+updated&sec=Recently+Added+or+Updated&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **MACE** | [Code repository](https://github.com/ACEsuit/mace) | Equivariant message-passing architecture for atomistic potentials. Its higher-order body correlations support accurate energy, force, stress, and property… |
| **MatterSim** | [Code repository](https://github.com/microsoft/mattersim) | Pretrained foundation model for materials simulation. It learns atomistic energies and forces from large-scale materials data and can be used for structure… |
| **Orb-V3** | [Code repository](https://github.com/orbital-materials/orb-models) | Transferable equivariant neural network potential trained on the OMol25 dataset. It predicts energies and forces for broad organic and inorganic molecular… |
| **SevenNet** | [Code repository](https://github.com/MDIL-SNU/SevenNet) | E(3)-equivariant graph neural network potential designed for accurate and efficient molecular-dynamics simulations of materials. It provides pretrained… |
| **UMA** | [Model hub](https://huggingface.co/facebook/UMA) | Universal atomistic foundation model for energies, forces, and related properties across molecules, materials, and heterogeneous systems. It is distributed… |

### Quantum Chemistry Method (40)
#### Core (37)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Quantum+Chemistry+Method&sec=Core&all=1) · [Run `h2_fci` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=h2_fci)

| Model | Source | Focus |
|---|---|---|
| **ACE-Kohn-Sham DM** | [Paper or DOI](https://arxiv.org/pdf/2503.08400) | A parameterized representation for learning the mapping from a molecular configuration to its corresponding density matrix using the Atomic Cluster Expansion… |
| **ANN for Schrodinger** | [Paper or DOI](https://doi.org/10.26434/chemrxiv-2024-2qw5x) | Artificial neural networks (NN) are universal function approximators and have shown great ability in computing the ground state energy of the electronic… |
| **aPBE0** | [Code repository](https://github.com/dkhan42/aPBE0) | Adaptive hybrid functionals, generating optimal exact exchange admixture ratios on the fly using data- efficient quantum machine learning models with… |
| **CiderPress** | [Code repository](https://github.com/mir-group/CiderPress) | Tools for training and evaluating CIDER functionals for use in Density Functional Theory calculations. |
| **D4FT** | [Code repository](https://github.com/sail-sg/d4ft) | A deep-learning approach to KS-DFT. First, in contrast to the conventional SCF loop, directly minimizing the total energy by reparameterizing the orthogonal… |
| **DeePDFT** | [Code repository](https://github.com/peterbjorgensen/DeepDFT) | DeepDFT model for charge density prediction. |
| **DeePErwin** | [Code repository](https://github.com/mdsunivie/deeperwin) | DeepErwin is a Python package that implements and optimizes wave function models for numerical solutions to the multi-electron Schrödinger equation. |
| **DeepH-E3** | [Code repository](https://github.com/Xiaoxun-Gong/DeepH-E3) | General framework for E(3)-equivariant neural network representation of density functional theory Hamiltonian |
| **DeepH-pack** | [Code repository](https://github.com/mzjb/DeepH-pack) | Deep neural networks for density functional theory Hamiltonian. |
| **DeePKS, DeePHF** | [Code repository](https://github.com/deepmodeling/deepks-kit) | DeePKS-kit is a program to generate accurate energy functionals for quantum chemistry systems, for both perturbative scheme (DeePHF) and self-consistent scheme… |
| **DFA_recommender** | [Code repository](https://github.com/hjkgrp/dfa_recommender) | System-specific density functional recommender |
| **DM21** | [Code repository](https://github.com/deepmind/deepmind-research/tree/master/density_functional_approximation_dm21) | Pushing the Frontiers of Density Functionals by Solving the Fractional Electron Problem. |
| **EG-XC** | [Paper or DOI](https://arxiv.org/pdf/2410.07972v1) | The accuracy of density functional theory hinges on the approximation of nonlocal contributions to the exchange-correlation (XC) functional. To date,… |
| **equivariant_electron_density** | [Code repository](https://github.com/JoshRackers/equivariant_electron_density) | Generate and predict molecular electron densities with Euclidean Neural Networks |
| **FermiNet** | [Code repository](https://github.com/deepmind/ferminet) | FermiNet is a neural network for learning highly accurate ground state wavefunctions of atoms and molecules using a variational Monte Carlo approach. |
| **GradDFT** | [Code repository](https://github.com/XanaduAI/GradDFT) | GradDFT is a JAX-based library enabling the differentiable design and experimentation of exchange-correlation functionals using machine learning techniques. |
| **Jax-DFT** | [Code repository](https://github.com/google-research/google-research/tree/master/jax_dft) | JAX-DFT implements one-dimensional density functional theory (DFT) in JAX. It uses powerful JAX primitives to enable JIT compilation, automatic… |
| **kdft** | [Code repository](https://gitlab.com/jmargraf/kdf) | The Kernel Density Functional (KDF) code allows generating ML-based DFT functionals. |
| **lapnet** | [Code repository](https://github.com/bytedance/LapNet) | A JAX implementation of the algorithm and calculations described in Forward Laplacian: A New Computational Framework for Neural Network-based Variational Monte… |
| **M-OFDFT** | [Project or other source](https://zenodo.org/records/10616893) | M-OFDFT is a deep-learning implementation of orbital-free density functional theory that achieves DFT-level accuracy on molecular systems but with lower cost… |
| **ML-DFT** | [Code repository](https://github.com/MihailBogojeski/ml-dft) | ML-DFT: Machine learning for density functional approximations This repository contains the implementation for the kernel ridge regression based density… |
| **ML-RPA** | [Paper or DOI](https://pubs.acs.org/doi/10.1021/acs.jctc.3c00848) | This work demonstrates how machine learning can extend the applicability of the RPA to larger system sizes, time scales, and chemical spaces. |
| **MOB-ML** | [Paper or DOI](https://aip.scitation.org/doi/10.1063/5.0032362) | Machine Learning for Molecular Orbital Theory, they offer analytic gradient. |
| **Multi-task-electronic** | [Code repository](https://github.com/htang113/Multi-task-electronic) | A python realization of the multi-task EGNN (equivariant graph neural network) for molecular electronic structure described in the paper "Multi-task learning… |
| **NeuralXC** | [Code repository](https://github.com/semodi/neuralxc) | Implementation of a machine-learned density functional. |
| **NN-GGA, NN-NRA, NN-meta-GGA, NN-LSDA** | [Code repository](https://github.com/ml-electron-project/NNfunctional) | Completing density functional theory by machine-learning hidden messages from molecules. |
| **PairNet** | [Paper or DOI](https://doi.org/10.26434/chemrxiv-2023-n1skn) | A molecular orbital based machine learning model for predicting accurate CCSD(T) correlation energies. The model, named as PairNet, shows excellent… |
| **PauliNet** | [Paper or DOI](https://www.nature.com/articles/s41557-020-0544-y#Bib1) | PauliNet builds upon HF or CASSCF orbitals as a physically meaningful baseline and takes a neural network approach to the SJB wavefunction in order to correct… |
| **physics-informed-DFT** | [Code repository](https://github.com/TheorChemGroup/physics-informed-DFT) | An approach for physics-informed training of flexible empirical density functionals. In this approach, the “physics knowledge” is transferred from PBE, or any… |
| **qmlearn** | [Code repository](https://gitlab.com/pavanello-research-group/qmlearn) | Quantum Machine Learning by learning one-body reduced density matrices in the AO basis. |
| **scdp** | [Code repository](https://github.com/kyonofx/scdp) | Machine learning methods are promising in significantly accelerating charge density prediction, yet existing approaches either lack accuracy or scalability.… |
| **SchOrb** | [Code repository](https://github.com/atomistic-machine-learning/SchNOrb) | Unifying machine learning and quantum chemistry with a deep neural network for molecular wavefunctions |
| **SchrodingerNet** | [Code repository](https://github.com/zhangylch/SchrodingerNet) | SchrödingerNet offers a novel approach to solving the full electronic-nuclear Schrödinger equation (SE) by defining a custom loss function designed to equalize… |
| **Skala** | [Code repository](https://github.com/microsoft/skala) | Skala, a modern deep learning-based XC functional that bypasses expensive hand-designed features by learning representations directly from data. Skala achieves… |
| **sns-mp2** | [Code repository](https://github.com/DEShawResearch/sns-mp2) | Improving the accuracy of Moller-Plesset perturbation theory with neural networks |
| **SPAHM(a,b)** | [Code repository](https://github.com/lcmd-epfl/SPAHM-RHO) | SPAHM(a,b): encoding the density information from guess Hamiltonian in quantum machine learning representations |
| **ΔOF-MLFF** | [Project or other source](https://pubs.aip.org/aip/jcp/article/159/24/244106/2931521/Kohn-Sham-accuracy-from-orbital-free-density) | A Δ-machine learning model for obtaining Kohn–Sham accuracy from orbital-free density functional theory (DFT) calculations |
#### Quantum Monte Carlo (2)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Quantum+Chemistry+Method&sec=Quantum+Monte+Carlo&all=1) · [Run `vqe_ansatz` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=vqe_ansatz)

| Model | Source | Focus |
|---|---|---|
| **DeePQMC** | [Code repository](https://github.com/deepqmc/deepqmc) | DeepQMC implements variational quantum Monte Carlo for electrons in molecules, using deep neural networks written in PyTorch as trial wave functions. |
| **oneqmc** | [Code repository](https://github.com/microsoft/oneqmc) | The Orbformer wave function foundation model. |
#### Green Function (1)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Quantum+Chemistry+Method&sec=Green+Function&all=1) · [Run `h2_fci` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=h2_fci)

| Model | Source | Focus |
|---|---|---|
| **DeepGreen** | [Paper or DOI](https://arxiv.org/abs/2312.14680) | The many-body Green's function provides access to electronic properties beyond density functional theory level in ab initio calculations. Presents… |

### Force Field Method (109)
#### Kernel Methods (2)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Kernel+Methods&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **sGDML** | [Project or other source](http://www.sgdml.org/) | Symmetric Gradient Domain Machine Learning, focusing on kernel-based representations for molecular force fields. |
| **wigner_kernel** | [Code repository](https://github.com/lab-cosmo/wigner_kernels.git) | A novel density-based method which involves computing "Wigner kernels". |
#### Not based on Graph Models (14)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Not+based+on+Graph+Models&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **aenet** | [Code repository](https://github.com/atomisticnet/aenet) | The Atomic Energy NETwork (ænet) package is a collection of tools for the construction and application of atomic interaction potentials based on artificial… |
| **aevmod** | [Code repository](https://github.com/sandialabs/aevmod) | Functionality for computing an atomic environment vector (AEV), as well as its Jacobian and Hessian. |
| **DeePMD** | [Code repository](https://github.com/deepmodeling/deepmd-kit) | A package designed to minimize the effort required to build deep learning based model of interatomic potential energy and force field and to perform molecular… |
| **EANN** | [Code repository](https://github.com/zhangylch/EANN) | Embedded Atomic Neural Network (EANN) is a physically-inspired neural network framework. The EANN package is implemented using the PyTorch framework used to… |
| **FIREANN** | [Code repository](https://github.com/zhangylch/FIREANN) | Field-induced Recursively embedded atom neural network (FIREANN) is a PyTorch-based end-to-end multi-functional Deep Neural Network Package for Molecular,… |
| **GAP** | [Code repository](https://github.com/libAtoms/GAP) | Part of the QUantum mechanics and Interatomic Potentials package, using Gaussian process regression for invariant potentials. |
| **PairNet-OPs/PairFE-Net** | [Paper or DOI](https://doi.org/10.1039/D4SC01109K) | In PairFE-Net, an atomic structure is encoded using pairwise nuclear repulsion forces |
| **PESPIP** | [Code repository](https://github.com/PaulLHouston/PESPIP) | Mathematica programs for choosing the best basis of permutational invariant polynomials for fitting a potential energy surface |
| **QUIP** | [Code repository](https://github.com/libAtoms/QUIP) | The QUIP package is a collection of software tools to carry out molecular dynamics simulations. It implements a variety of interatomic potentials and tight… |
| **REANN** | [Code repository](https://github.com/zhangylch/REANN) | Recursively embedded atom neural network (REANN) is a PyTorch-based end-to-end multi-functional Deep Neural Network Package for Molecular, Reactive and… |
| **RuNNer** | [Project or other source](https://www.uni-goettingen.de/de/software/616512.html) | A program package for constructing high-dimensional neural network potentials,4G-HDNNPs,3G-HDNNPs. |
| **SCFNN** | [Code repository](https://github.com/andy90/SCFNN) | A self consistent field neural network (SCFNN) model. |
| **TensorMol** | [Code repository](https://github.com/jparkhill/TensorMol) | A package of NN model chemistry, contains Behler-Parrinello with electrostatics, Many Body Expansion Bonds in Molecules NN, Atomwise, Forces, Inductive Charges. |
| **Torch-ANI** | [Code repository](https://github.com/aiqm/torchani) | TorchANI is a pytorch implementation of ANI model. |
#### Graph Domain Models (44)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Graph+Domain+Models&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **AirNet** | [Code repository](https://github.com/helloyesterday/AirNet) | A new GNN-based deep molecular model by MindSpore. |
| **alignn** | [Code repository](https://github.com/usnistgov/alignn) | The Atomistic Line Graph Neural Network (https://www.nature.com/articles/s41524-021-00650-1) introduces a new graph convolution layer that explicitly models… |
| **AP-net** | [Code repository](https://github.com/zachglick/AP-Net) | AP-Net: An atomic-pairwise neural network for smooth and transferable interaction potentials |
| **cace** | [Code repository](https://github.com/BingqingCheng/cace) | The Cartesian Atomic Cluster Expansion (CACE) is a new approach for developing machine learning interatomic potentials. This method utilizes Cartesian… |
| **charge_transfer_nnp** | [Code repository](https://github.com/pfnet-research/charge_transfer_nnp) | Graph neural network potential with charge-transfer with nequip model. |
| **CHGNet** | [Code repository](https://github.com/CederGroupHub/chgnet) | A pretrained universal neural network potential for charge-informed atomistic modeling (see publication) |
| **ColfNet** | [Project or other source](https://proceedings.mlr.press/v162/du22e/du22e.pdf) | Inspired by differential geometry and physics, we introduce equivariant local complete frames to graph neural networks, such that tensor information at given… |
| **Cormorant** | [Paper or DOI](https://arxiv.org/abs/1906.04015) | Cormorant, a rotationally covariant neural network architecture for learning the behavior and properties of complex many-body physical systems. |
| **DeePMoleNet** | [Code repository](https://github.com/Frank-LIU-520/DeepMoleNet) | DeepMoleNet is a deep learning package for molecular properties prediction. |
| **DIG** | [Code repository](https://github.com/divelab/DIG) | A library for graph deep learning research. |
| **DimeNet** | [Code repository](https://github.com/gasteigerjo/dimenet) | Directional Message Passing Neural Network. |
| **E3NN** | [Code repository](https://github.com/e3nn/e3nn) | Euclidean neural networks, the aim of this library is to help the development of E(3) equivariant neural networks. It contains fundamental mathematical… |
| **eqgat** | [Code repository](https://github.com/Bayer-Group/eqgat) | Pytorch implementation for the manuscript Representation Learning on Biomolecular Structures using Equivariant Graph Attention |
| **equiformer** | [Code repository](https://github.com/atomicarchitects/equiformer) | Equiformer: Equivariant Graph Attention Transformer for 3D Atomistic Graphs |
| **ForceNet** | [Code repository](https://github.com/Open-Catalyst-Project/ocp) | Force-centric GNN models without any explicit physical constraints are able to predict atomic forces more accurately than state-of-the-art energy centric GNN… |
| **G-SchNet** | [Code repository](https://github.com/atomistic-machine-learning/G-SchNet) | Implementation of G-SchNet - a generative model for 3d molecular structures. |
| **GemNet** | [Code repository](https://github.com/TUM-DAML/gemnet_pytorch) | Universal Directional Graph Neural Networks for Molecules. |
| **GemNet** | [Code repository](https://github.com/TUM-DAML/gemnet_tf) | GemNet: Universal Directional Graph Neural Networks for Molecules |
| **GNN-LF** | [Code repository](https://github.com/GraphPKU/GNN-LF) | Graph Neural Network With Local Frame for Molecular Potential Energy Surface |
| **GPIP** | [Code repository](https://github.com/cuitaoyong/GPIP) | GPIP: Geometry-enhanced Pre-training on Interatomic Potentials. They propose a geometric structure learning framework that leverages the unlabeled… |
| **GPTFF** | [Paper or DOI](https://arxiv.org/abs/2402.19327) | GPTFF(graph-based pre-trained transformer forcefield): A high-accuracy out-of-the-box universal AI force field for arbitrary inorganic materials |
| **ictp** | [Code repository](https://github.com/nec-research/ictp) | "Higher Rank Irreducible Cartesian Tensors for Equivariant Message Passing". It is built upon the ALEBREW repository and implements irreducible Cartesian… |
| **LeftNet** | [Code repository](https://github.com/yuanqidu/LeftNet) | A New Perspective on Building Efficient and Expressive 3D Equivariant Graph Neural Networks |
| **LEIGNN** | [Code repository](https://github.com/guaguabujianle/LEIGNN) | A lightweight equivariant interaction graph neural network (LEIGNN) that can enable accurate and efficient interatomic potential and force predictions in… |
| **LieConv** | [Code repository](https://github.com/mfinzi/LieConv) | Generalizing Convolutional Neural Networks for Equivariance to Lie Groups on Arbitrary Continuous Data |
| **MACE** | [Code repository](https://github.com/ACEsuit/mace) | MACE provides fast and accurate machine learning interatomic potentials with higher order equivariant message passing. |
| **Multi-fidelity GNNs** | [Code repository](https://github.com/davidbuterez/multi-fidelity-gnns-for-drug-discovery-and-quantum-mechanics) | Multi-fidelity GNNs for drug discovery and quantum mechanics |
| **Nequip** | [Code repository](https://github.com/mir-group/nequip) | NequIP is an open-source code for building E(3)-equivariant interatomic potentials. |
| **PhysNet** | [Code repository](https://github.com/MMunibas/PhysNet) | PhysNet: A Neural Network for Predicting Energies, Forces, Dipole Moments and Partial Charges. |
| **sake** | [Code repository](https://github.com/choderalab/sake) | Spatial Attention Kinetic Networks with E(n)-Equivariance |
| **SchNet** | [Code repository](https://github.com/atomistic-machine-learning/SchNet) | SchNet is a deep learning architecture that allows for spatially and chemically resolved insights into quantum-mechanical observables of atomistic systems. |
| **SchNetPack** | [Code repository](https://github.com/atomistic-machine-learning/schnetpack) | SchNetPack aims to provide accessible atomistic neural networks that can be trained and applied out-of-the-box, while still being extensible to custom… |
| **scn** | [Code repository](https://github.com/Open-Catalyst-Project/ocp) | Spherical Channels for Modeling Atomic Interactions |
| **So3krates** | [Code repository](https://github.com/thorben-frank/mlff) | Repository for training, testing and developing machine learned force fields using the So3krates model. |
| **SO3krates with transformer** | [Paper or DOI](https://arxiv.org/abs/2309.15126) | A transformer architecture called SO3krates that combines sparse equivariant representations. |
| **spice-model-five-net** | [Code repository](https://github.com/openmm/spice-models/tree/main/five-et) | Contains the five equivariant transformer models about the spice datasets(https://github.com/openmm/spice-dataset/releases/tag/1.1). |
| **spinconv** | [Code repository](https://github.com/Open-Catalyst-Project/ocp) | Rotation Invariant Graph Neural Networks using Spin Convolutions. |
| **TorchMD-Net** | [Code repository](https://github.com/torchmd/torchmd-net) | TorchMD-NET provides graph neural networks and equivariant transformer neural networks potentials for learning molecular potentials. |
| **torchmd-net/ET** | [Code repository](https://github.com/torchmd/torchmd-net) | Neural network potentials based on graph neural networks and equivariant transformers |
| **torchmd-net/TensorNet+0.1S** | [Code repository](https://github.com/torchmd/torchmd-net) | On the Inclusion of Charge and Spin States in Cartesian Tensor Neural Network Potentials |
| **Unimol+** | [Paper or DOI](https://arxiv.org/pdf/2303.16982.pdf) | Uni-Mol+ first generates a raw 3D molecule conformation from inexpensive methods such as RDKit. Then, the raw conformation is iteratively updated to its target… |
| **VisNet** | [Code repository](https://github.com/microsoft/ViSNet) | A scalable and accurate geometric deep learning potential for molecular dynamics simulation |
| **VisNet-LSRM** | [Paper or DOI](https://arxiv.org/abs/2304.13542) | Inspired by fragmentation-based methods, we propose the Long-Short-Range Message-Passing (LSR-MP) framework as a generalization of the existing equivariant… |
| **XequiNet** | [Code repository](https://github.com/X1X1010/XequiNet) | XequiNet is an equivariant graph neural network for predicting the properties of chemical molecules or periodical systems. |
#### Transformer Domain Models (5)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Transformer+Domain+Models&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **e3x** | [Code repository](https://github.com/google-research/e3x) | E3x is a JAX library for constructing efficient E(3)-equivariant deep learning architectures built on top of Flax. The goal is to provide common neural network… |
| **EScAIP** | [Code repository](https://github.com/ASK-Berkeley/EScAIP) | EScAIP: Efficiently Scaled Attention Interatomic Potential. |
| **graph-free-transformer** | [Code repository](https://github.com/ASK-Berkeley/graph-free-transformer) | Our findings suggest that Transformers can learn many of the graph-based inductive biases typically built into current ML models for chemistry—while doing so… |
| **SpookyNet** | [Code repository](https://github.com/OUnke/SpookyNet) | Spookynet: Learning force fields with electronic degrees of freedom and nonlocal effects. |
| **trip** | [Code repository](https://github.com/dellacortelab/trip) | Transformer Interatomic Potential (TrIP): a chemically sound potential based on the SE(3)-Transformer |
#### Universal Models (9)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Universal+Models&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **AIMNET** | [Code repository](https://github.com/aiqm/aimnet) | Reference AIMNet implementation along with some examples and benchmarks. |
| **AIMNet2** | [Code repository](https://github.com/isayevlab/AIMNet2) | A general-purpose neural network potential for organic and element-organic molecules. AIMNet2 uses learned atomic representations with charge-aware… |
| **egret** | [Code repository](https://github.com/rowansci/egret-public) | The Egret family of neural network potentials, developed by Rowan using the MACE architecture. |
| **eSEN** | [Code repository](https://github.com/facebookresearch/fairchem/tree/be0ea9cdf08ad00ce1d65ba69680129965294320/src/fairchem/core/models/esen) | ESEN, provides state-of-the-art results on a range of physical property prediction tasks |
| **MACE-OFF23** | [Code repository](https://github.com/ACEsuit/mace-off) | Pretrained MACE-OFF23 transferable organic force fields. The models use equivariant message passing to predict energies and forces for organic molecules and… |
| **MatterSim** | [Code repository](https://github.com/microsoft/mattersim) | MatterSim is a pretrained atomistic foundation model for materials simulation. It learns energies and forces from broad materials data and supports structure… |
| **Orb-V3** | [Code repository](https://github.com/orbital-materials/orb-models) | Trained on the Open Molecules 2025 (OMol25) dataset, containing more than 100 million high-accuracy DFT calculations at the ωB97M-V/def2-TZVPD level. Orb-V3 is… |
| **SevenNet** | [Code repository](https://github.com/MDIL-SNU/SevenNet) | SevenNet is an E(3)-equivariant graph neural network potential for efficient materials simulation. It offers pretrained universal potentials as well as tools… |
| **UMA** | [Model hub](https://huggingface.co/facebook/UMA) | UMA (Universal Models for Atoms) is a family of pretrained atomistic foundation models derived from the Fairchem ecosystem. It predicts energies and forces for… |
#### Empirical Force Fields (10)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Empirical+Force+Fields&all=1) · [Run `langevin_md` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=langevin_md)

| Model | Source | Focus |
|---|---|---|
| **AMOEBA+NN** | [Project or other source](https://chemrxiv.org/engage/api-gateway/chemrxiv/assets/orp/resource/item/655532b7dbd7c8b54b56a3a0/original/incorporating-neural-networks-into-the-amoeba-polarizable-force-field.pdf) | Presents an integrated non-reactive hybrid model, AMOEBA+NN, which employs the AMOEBA potential for the short- and long-range non-bonded interactions and an… |
| **ARROW-NN** | [Code repository](https://github.com/freecurve/interx_arrow-nn_suite) | The simulation conda package contains the InterX ARBALEST molecular dynamics simulation software along with all the necessary database files to run ARROW-NN… |
| **bamboo** | [Code repository](https://github.com/bytedance/bamboo) | The source code for creating a machine learning-based force field (MLFF) for molecular dynamics (MD) simulations of lithium battery electrolytes. Whether… |
| **ByteFF** | [Paper or DOI](https://arxiv.org/abs/2408.12817) | We address this issue using a modern data-driven approach, developing ByteFF, an Amber-compatible force field for drug-like molecules. To create ByteFF, we… |
| **espaloma** | [Code repository](https://github.com/choderalab/espaloma) | Extensible Surrogate Potential of Ab initio Learned and Optimized by Message-passing Algorithm. |
| **FeNNol** | [Code repository](https://github.com/thomasple/FeNNol) | FeNNol is a library for building, training and running neural network potentials for molecular simulations. It is based on the JAX library and is designed to… |
| **GB-FFs** | [Code repository](https://github.com/GongCHEN-1995/GB-FFs-Model) | Graph-Based Force Fields Model to parameterize Force Fields by Graph Attention Networks |
| **grappa** | [Code repository](https://github.com/graeter-group/grappa) | A machine-learned molecular mechanics force field using a deep graph attentional network |
| **PAMNet** | [Code repository](https://github.com/XieResearchGroup/Physics-aware-Multiplex-GNN) | PAMNet(Physics-aware Multiplex Graph Neural Network) is an improved version of MXMNet and outperforms state-of-the-art baselines regarding both accuracy and… |
| **ResFF** | [Code repository](https://github.com/Ameki0/ResFF) | ResFF, a hybrid machine learning force field that employs deep residual learning to integrate explicit physics-based bonded terms with residual corrections… |
#### Tools & Potentials (25)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Force+Field+Method&sec=Tools+%26+Potentials&all=1) · [Run `umlip_distill` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill)

| Model | Source | Focus |
|---|---|---|
| **AIRS** | [Code repository](https://github.com/divelab/AIRS) | AIRS is a collection of open-source software tools, datasets, and benchmarks associated with our paper entitled “Artificial Intelligence for Science in… |
| **AlF_dimer** | [Code repository](https://github.com/onewhich/AlF_dimer) | A global potential for AlF-AlF dimer |
| **AMP** | [Project or other source](https://amp.readthedocs.io/en/latest/) | Amp: A modular approach to machine learning in atomistic simulations(<https://github.com/ulissigroup/amptorch>) |
| **AQML** | [Code repository](https://github.com/binghuang2018/aqml) | AQML is a mixed Python/Fortran/C++ package, intends to simulate quantum chemistry problems through the use of the fundamental building blocks of larger systems. |
| **charge3net** | [Code repository](https://github.com/AIforGreatGood/charge3net) | ChargeE3Net, introduced in Higher-Order Equivariant Neural Networks for Charge Density Prediction in Materials. |
| **flare** | [Code repository](https://github.com/mir-group/flare) | FLARE is an open-source Python package for creating fast and accurate interatomic potentials. |
| **GAMD** | [Code repository](https://github.com/BaratiLab/GAMD) | Data and code for Graph neural network Accelerated Molecular Dynamics. |
| **gimlet** | [Code repository](https://github.com/choderalab/gimlet) | Graph Inference on Molecular Topology. A package for modelling, learning, and inference on molecular topological space written in Python and TensorFlow. |
| **HIPPYNN** | [Code repository](https://github.com/lanl/hippynn) | A modular library for atomistic machine learning with pytorch. |
| **jax-md** | [Code repository](https://github.com/google/jax-md) | JAX MD is a functional and data driven library. Data is stored in arrays or tuples of arrays and functions transform data from one state to another. |
| **jax-nb** | [Code repository](https://github.com/reaxnet/jax-nb) | JAX implementation of Polarizable Charge Equilibrium (PQEq) and DFT-D3 dispersion correction. |
| **mdgrad** | [Code repository](https://github.com/torchmd/mdgrad/tree/pair) | Pytorch differentiable molecular dynamics |
| **MDsim** | [Code repository](https://github.com/kyonofx/MDsim) | Training and simulating MD with ML force fields |
| **mlp-train** | [Code repository](https://github.com/duartegroup/mlp-train) | General machine learning potentials (MLP) training for molecular systems in gas phase and solution |
| **n2p2** | [Code repository](https://github.com/CompPhysVienna/n2p2) | Ready-to-use software for high-dimensional neural network potentials in computational physics and chemistry. |
| **NeuralForceField** | [Code repository](https://github.com/learningmatter-mit/NeuralForceField) | The Neural Force Field (NFF) code is an API based on SchNet, DimeNet, PaiNN and DANN. It provides an interface to train and evaluate neural networks for force… |
| **NNP-MM** | [Code repository](https://github.com/RowleyGroup/NNP-MM) | NNP/MM embeds a Neural Network Potential into a conventional molecular mechanical (MM) model. |
| **nnp-pre-training** | [Code repository](https://github.com/jla-gardner/nnp-pre-training) | Synthetic pre-training for neural-network interatomic potentials |
| **NNPOps** | [Code repository](https://github.com/openmm/NNPOps) | The goal of this project is to promote the use of neural network potentials (NNPs) by providing highly optimized, open-source implementations of bottleneck… |
| **PFP** | [Project or other source](https://matlantis.com/) | A development of universal NNP called PreFerred Potential (PFP), which is able to handle any combination of 45 elements. Particular emphasis is placed on the… |
| **phast** | [Code repository](https://github.com/vict0rsch/phast) | PyTorch implementation for PhAST: Physics-Aware, Scalable and Task-specific GNNs for Accelerated Catalyst Design |
| **q-AQUA,q-AQUA-pol** | [Code repository](https://github.com/jmbowma/q-AQUA) | CCSD(T) potential for water, interfaced with TTM3-F |
| **rascaline** | [Code repository](https://github.com/Luthaf/rascaline) | Rascaline is a library for the efficient computing of representations for atomistic machine learning also called "descriptors" or "fingerprints". These… |
| **Schrodinger-ANI** | [Project or other source](http://public-sani.onschrodinger.com/) | A neural network potential energy function for use in drug discovery, with chemical element support extended from 41% to 94% of druglike molecules based on… |
| **TeaNet** | [Project or other source](https://codeocean.com/capsule/4358608/tree) | Universal neural network interatomic potential inspired by iterative electronic relaxations. |

### Semi-Empirical Quantum Mechanical Method (15)
#### With SQM Feature (7)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Semi-Empirical+Quantum+Mechanical+Method&sec=With+SQM+Feature&all=1) · [Run `h2_fci` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=h2_fci)

| Model | Source | Focus |
|---|---|---|
| **DeePaTB** | [Paper or DOI](https://doi.org/10.26434/chemrxiv-2025-554jt) | Deep Atomic Density-Based Tight-Binding (DeePaTB), a novel machine learning-based semi-empirical quantum mechanical (ML-SQM) framework, developed upon our… |
| **DFTBML** | [Code repository](https://github.com/djyaron/DFTBML) | DFTBML provides a systematic way to parameterize the Density Functional-based Tight Binding (DFTB) semiempirical quantum chemical method for different chemical… |
| **EHM-ML** | [Code repository](https://github.com/aiqm/EHM-ML) | Machine Learned Hückel Theory: Interfacing Physics and Deep Neural Networks. The Hückel Hamiltonian is an incredibly simple tight-binding model known for its… |
| **NN-xTB** | [Paper or DOI](https://doi.org/10.26434/chemrxiv-2025-chlcc-v3) | Fast, general, and interpretable quantum accuracy remains a challenge. To address it, we introduce Neural Network Extended Tight-Binding (NN-xTB), a… |
| **OrbNet-Equi** | [Paper or DOI](https://doi.org/10.1073/pnas.2205221119) | Informing geometric deep learning with electronic interactions to accelerate quantum chemistry |
| **OrbNet-Spin,OrbitAll** | [Project or other source](https://ml4physicalsciences.github.io/2024/files/NeurIPS_ML4PS_2024_214.pdf) | OrbNet-Spin incorporates a spin-polarized treatment into the underlying semiempirical quantum mechanics orbital featurization and adjusts the model… |
| **OrbNet; OrbNet Denali** | [Paper or DOI](https://arxiv.org/abs/2107.00299) | OrbNet Denali: A machine learning potential for biological and organic chemistry with semi-empirical cost and DFT accuracy. |
#### Without SQM Feature (8)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Semi-Empirical+Quantum+Mechanical+Method&sec=Without+SQM+Feature&all=1) · [Run `adsorption_kinetics` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=adsorption_kinetics)

| Model | Source | Focus |
|---|---|---|
| **AIQM1, AIQM2** | [Paper or DOI](https://doi.org/10.1038/s41467-021-27340-2) | Artificial intelligence-enhanced quantum chemical method with broad applicability. |
| **BpopNN** | [Paper or DOI](https://doi.org/10.1021/acs.jctc.0c00217) | Incorporating Electronic Information into Machine Learning Potential Energy Surfaces via Approaching the Ground-State Electronic Energy as a Function of… |
| **Delfta** | [Code repository](https://github.com/josejimenezluna/delfta) | The DelFTa application is an easy-to-use, open-source toolbox for predicting quantum-mechanical properties of drug-like molecules. Using either ∆-learning… |
| **hotpp** | [Code repository](https://gitlab.com/bigd4/hotpp) | HotPP is an open-source package designed for constructing message passing network interatomic potentials. It facilitates the utilization of arbitrary order… |
| **LiTEN, LiTEN-FF** | [Paper or DOI](https://arxiv.org/pdf/2507.00884) | LiTEN, a novel equivariant neural network with Tensorized Quadrangle Attention (TQA). TQA efficiently models three- and four-body interactions with linear… |
| **PM6-ML** | [Code repository](https://github.com/Honza-R/mopac-ml) | MOPAC-ML implements the PM6-ML method, a semiempirical quantum-mechanical computational method that augments PM6 with a machine learning (ML) correction. It… |
| **PYSEQM** | [Code repository](https://github.com/lanl/PYSEQM) | PYSEQM is a Semi-Empirical Quantum Mechanics package implemented in PyTorch. |
| **XpaiNN@xTB** | [Code repository](https://github.com/X1X1010/XequiNet) | A model can deal with optimization, and frequency prediction |

### Coarse-Grained Method (6)
#### Core (6)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Coarse-Grained+Method&sec=Core&all=1) · [Run `langevin_md` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=langevin_md)

| Model | Source | Focus |
|---|---|---|
| **AICG** | [Code repository](https://github.com/jasonzzj97/AICG) | Learning coarse-grained force fields for fibrogenesis modeling(https://doi.org/10.1016/j.cpc.2023.108964) |
| **CG-SchNET** | [Paper or DOI](https://arxiv.org/pdf/2310.18278.pdf) | By combining recent deep learning methods with a large and diverse training set of all-atom protein simulations, we here develop a bottom-up CG force field… |
| **cgnet** | [Code repository](https://github.com/coarse-graining/cgnet) | Coarse graining for molecular dynamics |
| **SchNet-CG** | [Paper or DOI](https://arxiv.org/ftp/arxiv/papers/2209/2209.12948.pdf) | The application of SchNet models to obtain a CG potential for liquid benzene, investigating the effect of model architecture and hyperparameters on the… |
| **torchmd-exp** | [Code repository](https://github.com/compsciencelab/torchmd-exp) | A method for training a neural network potential for coarse-grained proteins using unsupervised learning |
| **torchmd-protein-thermodynamics** | [Code repository](https://github.com/torchmd/torchmd-protein-thermodynamics) | Code, data and tutorial for reproducing the paper "Machine Learning Coarse-Grained Potentials of Protein Thermodynamics". https://arxiv.org/abs/2212.07492 |

### Enhanced Sampling Method (4)
#### Core (4)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=Enhanced+Sampling+Method&sec=Core&all=1) · [Run `langevin_md` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=langevin_md)

| Model | Source | Focus |
|---|---|---|
| **Accelerated_sampling_with_autoencoder** | [Code repository](https://github.com/weiHelloWorld/accelerated_sampling_with_autoencoder) | Accelerated sampling framework with autoencoder-based method |
| **Enhanced Sampling with Machine Learning: A Review** | [Paper or DOI](https://arxiv.org/pdf/2306.09111v2.pdf) | Successful strategies like dimensionality reduction, reinforcement learning, and flow-based methods. Finally, we discuss open problems at the exciting… |
| **mlcolvar** | [Code repository](https://github.com/luigibonati/mlcolvar) | mlcolvar is a Python library aimed to help design data-driven collective-variables (CVs) for enhanced sampling simulations. |
| **VES-NN** | [Paper or DOI](https://doi.org/10.1073/pnas.1907975116) | Neural networks-based variationally enhanced sampling |

### QM/MM Model (8)
#### Core (8)

[Filter in Live Studio ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=atlas&cat=QM%2FMM+Model&sec=Core&all=1) · [Run `vibronic_mqb` Lab ↗](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=vibronic_mqb)

| Model | Source | Focus |
|---|---|---|
| **DeeP-HP** | [Code repository](https://github.com/TinkerTools/tinker-hp/blob/master/GPU/Deep-HP.md) | Scalable hybrid deep neural networks/polarizable potentials biomolecular simulations including long-range effects |
| **embedding** | [Code repository](https://github.com/emedio/embedding) | A variant of an electrostatic embedding scheme that allows the embedding of arbitrary machine learned potentials trained on molecular systems in vacuo. |
| **emle** | [Code repository](https://github.com/chemle/emle-engine) | An engine for electrostatic ML embedding for multiscale modelling. |
| **field_schnet** | [Code repository](https://github.com/atomistic-machine-learning/field_schnet) | FieldSchNet provides a deep neural network for modeling the interaction of molecules and external environments as described. |
| **FieldMACE** | [Code repository](https://github.com/rhyan10/FieldMACE/tree/master) | An extension of the message-passing atomic cluster expansion (MACE) architecture that integrates the multipole expansion to model long-range interactions more… |
| **ML/MM** | [Code repository](https://github.com/MALBECC/MLMM-embeddings-assessment-paper) | Data and software regarding the paper submitted to JCIM, entitled "Assessment of embedding schemes in a hybrid machine learning/classical potentials (ML/MM)… |
| **NNP-MM** | [Code repository](https://github.com/RowleyGroup/NNP-MM) | NNP/MM embeds a Neural Network Potential into a conventional molecular mechanical (MM) model. We have implemented this using the Custom QM/MM features of NAMD… |
| **PairF-Net** | [Paper or DOI](https://onlinelibrary.wiley.com/doi/10.1002/jcc.27313) | The PairF-Net model to intrinsically incorporate energy conservation and couple the model to a molecular mechanical (MM) environment within the OpenMM package |
<!-- markdown-link-check-enable -->
<!-- CATALOG:END -->

---

## 8 Live Simulation Labs (Browser · CLI · Colab)

Click any deep link below to launch the parameter-tunable solver in the hosted Studio, or invoke via `qas sim <id> --agent`:

| ID | Lab Domain | Core Physics / ML Method | Direct Live Link |
| :--- | :--- | :--- | :--- |
| `umlip_distill` | Universal Potentials | HT-MD + MSD soft-mode guard + D-optimal active learning | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=umlip_distill) |
| `vibronic_mqb` | Photochemistry | Non-adiabatic conical intersection (`expm` + Lindblad) | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=vibronic_mqb) |
| `vqe_ansatz` | Quantum Computing | Parameterized 2-qubit VQE convergence toward FCI | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=vqe_ansatz) |
| `h2_fci` | Electronic Structure | Contracted STO-3G H2 dissociation curve (RHF vs FCI) | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=h2_fci) |
| `smm_spin` | Molecular Magnetism | Single-molecule magnet Zeeman crossover & entanglement | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=smm_spin) |
| `langevin_md` | Statistical Mechanics | BAOAB Langevin integration over double-well potential | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=langevin_md) |
| `battery_dfn` | Electrochemistry | Single-particle vs Doyle-Fuller-Newman C-rate gap | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=battery_dfn) |
| `adsorption_kinetics` | Heterogeneous Catalysis | Sabatier BEP volcano & microkinetic turnover rate | [Launch](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/?tab=sims&sim=adsorption_kinetics) |

---

## 7 Independent Scientific Oracles (Automated CI)

Every commit and pull request runs [`evidence/verify_science.py`](./evidence/verify_science.py) against external domain libraries:

| Oracle Engine | Verified System | Pass Criterion |
| :--- | :--- | :--- |
| **ASE (`3.30+`)** | Cu FCC (`EMT`) & Ar2 dimer (`LennardJones`) | Force vs finite-difference parity `< 1e-5 eV/A` |
| **PySCF (`RHF`/`FCI`)** | H2 STO-3G at `0.5, 0.74, 1.5, 2.5 A` + VQE | Analytic & FCI residual `< 2e-7 Eh` |
| **QuTiP (`mesolve`)** | Conical intersection open-system Lindblad | State population $L_\infty$ parity `< 2e-3` |
| **pymatgen** | Cu `Fm-3m` & SrTiO3 `Pm-3m` crystals | Spacegroup symmetry & `CN = 12` exact |
| **RDKit (`ETKDGv3`)** | 4 drug & photochromic 3D conformers | 3D embedding + valence constraints (`4/4` pass) |
| **Biopython** | Ubiquitin-motif peptide ProtParam & N-CA bond | Bond geometry parity (`1.458 A`) & MW check |
| **PyBaMM (`Chen2020`)** | 2C vs 0.2C SPM/DFN cell overpotential gap | High-rate vs low-rate gap `> 2.5x` |

---

## 30-Second Quickstart & Legacy `atlas` Parity

```bash
# Install editable package + lint/test dependencies
pip install -e ".[dev]"

# Zero-prose AI / CI commands
qas map --agent
qas search "MACE equiv" --limit 5 --agent
qas sim vibronic_mqb --agent

# Full legacy `atlas` CLI compatibility (exports include readme_sha256)
python -m atlas build --out _site
python -m atlas check
python -m atlas search "MACE"
```

Read [`PLAY.md`](./PLAY.md) for browser interactive checks, Chrome CDP end-to-end verification, and offline bundle downloads.

---

## Upstream Attribution & Scientific Inspirations

This repository stands on the shoulders of:
1. [`Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry`](https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry) — upstream curated catalog of 182 descriptors, interatomic potentials, and datasets, continuously synced into [`data/catalog_sources.md`](./data/catalog_sources.md).
2. [UTokyo UCI Project 00025](https://www.u-tokyo.ac.jp/adm/uci/en/projects/quantum/project_00025.html) — quantum chemical accuracy benchmarks inspiring `vqe_ansatz` and `h2_fci`.
3. [Driven Chemical Quantum Dynamics (Phys.org / JACS 2025)](https://phys.org/news/2025-05-quantum-simulation-captures-driven-chemical.html) — laser-driven non-adiabatic dynamics inspiring `vibronic_mqb`.
4. [Distilled Universal Potentials (*npj Computational Materials* 2026)](https://www.nature.com/articles/s41524-026-02023-y) — hardware-efficient uMLIP distillation inspiring `umlip_distill`.

Details on how each source maps to solver mathematics are cataloged in [`docs/LANDSCAPE.md`](./docs/LANDSCAPE.md).
