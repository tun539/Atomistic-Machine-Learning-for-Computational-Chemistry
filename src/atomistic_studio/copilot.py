"""Low-token AI Copilot across all 16 Atomistic ML sections."""

import re

from .catalog import agent_compact, select_records
from .registry import ORACLES, SIM_META, TAXONOMY

_TG, _K = ("forces", "periodic", "quantum-hardware", "dynamics", "uMLIP", "QM/MM"), tuple(TAXONOMY)
_T = "0:4:recent,recently updated:uma orb-v3 mattersim sevennet mace|1:0:kernel:sgdml wigner|2:0:non_graph:deepmd gap quip torchani|3:4:graph:mace nequip chgnet schnet|4:0:transformer:spookynet escaip trip e3x|5:4:universal,universal_mlip:uma orb-v3 mattersim sevennet mace chgnet|6:0:tools:pfp rascaline jax-md flare|7:2:quantum_chemistry,dft,wavefunction:deepks dm21 skala deeph|8:2:green_function:deepgreen|9:2:qmc:ferminet paulinet deepqmc oneqmc|10:0:empirical:bamboo espaloma byteff grappa|11:2:sqm,semi_empirical:orbnet deepatb nn-xtb dftbml|12:2:no_sqm,without sqm fearure,without sqm feature:aiqm1 delfta pyseqm|13:3:coarse_grained:cgnet cg-schnet torchmd-exp|14:3:enhanced_sampling:ves-nn mlcolvar sampling|15:5:qmmm,qm/mm:nnp-mm fieldmace emle deep-hp"
_E = "0:0:04:molecule:orb-v3 aimnet mace|1:0:03:crystal:mattersim sevennet mace chgnet uma|2:1:2:excited_state,vibronic:vibronic excited schrodinger|2:3:2:spin_magnet,magnetism:spin tensornet zeeman|3:6:64:battery,electrolyte:bamboo electrolyte espaloma|0:7:03:catalysis:cataly phast mace"
RULES = {**{a: (_TG[int(t)], kw.split(), *TAXONOMY[_K[int(s)]][:1], _K[int(s)], TAXONOMY[_K[int(s)]][1]) for r in _T.split("|") for s, t, ks, kw in (r.split(":"),) for a in ks.split(",")}, **{a: (_TG[int(t)], kw.split(), SIM_META[int(s)][0], "", tuple(ORACLES[int(i)] for i in o)) for r in _E.split("|") for t, s, o, ks, kw in (r.split(":"),) for a in ks.split(",")}}


def recommend_workflow(records, index, system_type="crystal", query="", dft_budget="minimal", limit=5):
    q = system_type.strip().casefold()
    k = q if q in RULES else next((dk for dk, v in RULES.items() if v[3].casefold() == q), re.sub(r"[- /]", "_", q))
    tag, kws, sid, sc, orc = RULES.get(k, RULES["crystal"])
    hits = select_records(records, qs, inverted_index=index) if (qs := query.strip()) else []
    if len(hits) < limit:
        seen = {r["id"] for r in hits}

        def score(r):
            nm = r["name"].casefold()
            tx = f"{nm} {r['description']} {r['url']}".casefold()
            return (-(8 * (sc in (*r["categories"], *r.get("sections", ()))) + sum(7 if w == nm else 4 for w in kws if w == nm or (len(w) > 4 and w in tx)) + 3 * (tag in r["tags"]) + 2 * (dft_budget == "minimal" and sid == "umlip_distill" and "uMLIP" in r["tags"])), nm)

        hits += [r for r in sorted(records, key=score) if r["id"] not in seen][: limit - len(hits)]
    return {"schema": "qas-copilot/2", "system_type": system_type, "recommended_sim": sid, "oracles": list(orc), "cmd": f"qas sim {sid} --agent", "verifier": "python evidence/verify_science.py", "models": agent_compact(hits, limit)["items"]}
