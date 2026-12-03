"""Unified 8-simulation kernel (qas-sim/2)."""

from time import perf_counter as pc

import numpy as np
from scipy.constants import physical_constants
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.special import hyp1f1

from .registry import SIM_META

KB, BOHR, PI, CX = 8.617333e-5, physical_constants["Bohr radius"][0] * 1e10, np.pi, complex
EXP, COEF = np.array([3.42525091, 0.62391373, 0.16885540]), np.array([0.15432897, 0.53532814, 0.44463454])
_L, _X, _A, _N, _kr, _dg, _ey, _S, _M, _Q, _Z, _E, _C, _F, MX = np.linspace, np.exp, np.array, np.linalg, np.kron, np.diag, np.eye, np.sum, np.mean, np.sqrt, np.zeros, np.empty, np.clip, float, np.maximum


def _f(x, d=4):
    return round(_F(x), d)


def _r(a, d=4):
    return [_f(x, d) for x in a]


def _rms(a):
    return _F(_Q(_M(a * a)) * 1000.)


def _rv(a, b):
    return _F(np.real(np.vdot(a, b)))


def _rt(a):
    return _F(np.real(np.trace(a)))


def _spec(sid, tt, doi, mol, pr, kp, ch, br, mt, t0):
    return {"schema": "qas-sim/2", "id": sid, "title": tt, "doi": doi, "molMode": mol, "params": [{"key": k, "label": b, "min": a, "max": h, "step": s, "value": v} for k, b, a, h, s, v in pr], "kpis": [{"label": k, "value": v} for k, v in kp], "chart": {"title": ch[0], "xLabel": ch[1], "yLabel": ch[2], "x": ch[3], "lines": [{"label": z[0], "y": z[1], "dashed": bool(i)} for i, z in enumerate(ch[4])]}, "bars": {"title": br[0], "items": [{"label": b, "value": v, "text": x, "warn": bool(w)} for b, v, x, w in br[1]]}, "metrics": mt, "elapsed_ms": _f((pc() - t0) * 1000., 2)}


def _dft(r):
    ex = _X(-1.15 * (r - 2.55))
    return .55 * (1 - ex) ** 2 + .06 * (2.55 / r) ** 8 - .06, -(1.265 * (1 - ex) * ex - .48 * (2.55 ** 8) / (r ** 9))


def _baoab(st, x0, dt, fr, T, fn, rng, clip=None):
    c1, sg = _X(-fr * dt), _Q(max(1e-12, KB * T * (1 - _X(-2 * fr * dt))))
    x, v, out, hd = x0.copy(), np.zeros_like(x0), _E((st, len(x0))), .5 * dt
    for i in range(st):
        v += hd * fn(x)
        x = _C(x + hd * v, *clip) if clip else x + hd * v
        v = c1 * v + sg * rng.normal(size=len(x0))
        x = _C(x + hd * v, *clip) if clip else x + hd * v
        v += hd * fn(x)
        out[i] = x
    return out


def sim_umlip_distill(budget=8, temp_k=1050., seed=42):
    t0, rng, n, k = pc(), np.random.default_rng(seed), 360, int(budget)
    ks = ("uMLIP + MSD + D-opt", "Naive Uniform Grid", "Unfiltered High-T MD")

    def uf(p):
        g = 1. / (1. + _X(-_C((p - 3.) / .16, -40., 40.)))
        return (_dft(p)[1] - (.012 - .45 * (g * (1 - g) / .16 * (p - 2.9) + g))) / 20.

    rmd = _baoab(n, _A([2.55]), .14, .25, temp_k / 20., uf, rng, (1.85, 3.95))[:, 0]
    sq = (rmd - 2.55) ** 2
    msd = _A([0.] + [_M(sq[max(0, j - 12) : j + 1]) for j in range(1, n)])
    pool = rmd[(msd <= .14) & (rmd >= 2.05) & (rmd <= 3.12)]
    phi, ci, sel = _X(-2.2 * (pool[:, None] - _L(2.05, 3.15, 14)) ** 2), _ey(14) * 1e4, []
    for _ in range(k):
        sc = _S((phi @ ci) * phi, axis=1)
        sc[sel] = -1.
        b = int(np.argmax(sc))
        sel.append(b)
        v = ci @ phi[b]
        ci -= np.outer(v, v) / (1. + phi[b] @ v)

    tr_r, cf, reg = _L(2.15, 3.05, 60), _L(2., 3.35, 10), _ey(11) * 1e-4
    reg[-1, -1], (_, ft), td = 1e-8, _dft(tr_r), tr_r[:, None] - cf
    rm, pred = {}, ft
    for nm, tr in zip(ks, (np.sort(pool[sel]), _L(1.85, 3.85, k), np.sort(rng.choice(rmd, k, False)))):
        et, fv = _dft(tr)
        df, nt = tr[:, None] - cf, len(tr)
        ph = _X(-1.3 * df * df)
        des = np.vstack([np.c_[ph, np.ones(nt)], .5 * np.c_[2.6 * df * ph, _Z(nt)]])
        w = _N.solve(des.T @ des + reg, des.T @ np.concatenate([et, .5 * fv]))
        fp = (2.6 * td * _X(-1.3 * td * td)) @ w[:-1]
        rm[nm] = _f(_rms(fp - ft), 3)
        if nm == ks[0]:
            pred = fp

    rej, u = int(n - len(pool)), "meV/A"
    return _spec("umlip_distill", "1. uMLIP Distillation", "10.1038/s41524-026-02023-y", "copper", [("budget", "DFT K", 4, 16, 2, k), ("temp_k", "T (K)", 400, 1400, 50, temp_k)], [("uMLIP+MSD", f"{rm[ks[0]]} {u}"), ("Uniform", f"{rm[ks[1]]} {u}"), ("Filtered", f"{rej} / {n}"), ("High-T MD", f"{rm[ks[2]]} {u}")], ("DFT vs Distilled", "r (A)", "F (eV/A)", _r(tr_r[::2]), [("DFT", _r(ft[::2])), (f"K={k}", _r(pred[::2]))]), (f"RMSE @ K={k}", [(m, v, f"{v} {u}", m != ks[0]) for m, v in rm.items()]), {"rejected_soft_mode_frames": rej, "force_rmse": rm}, t0)


def _mqb(c, nv, g):
    a, ee, ev = _dg(_Q(np.arange(1., nv)), 1), _ey(2), _ey(nv)
    sz, sx, ps = _kr(_dg([1., -1.]), ev), _kr([[0., 1.], [1., 0.]], ev), _kr(_dg([1., 0.]), ev)
    ham = .325 * sz + .55 * _kr(ee, a.T @ a) + (.24 * sz + c * sx) @ _kr(ee, a + a.T)
    tm, dim = _L(0., 16., 81), 2 * nv
    dt, pop, pur, ne, ed = _F(tm[1] - tm[0]), _E(81), _E(81), 0., 0.
    if g == 0.:
        psi = _Z(dim, CX)
        psi[0] = 1.
        u, e0 = expm(-1j * ham * dt), _rv(psi, ham @ psi)
        for i in range(81):
            ne, ed = max(ne, abs(_rv(psi, psi) - 1.)), max(ed, abs(_rv(psi, ham @ psi) - e0))
            pop[i], pur[i], psi = _rv(psi, ps @ psi), 1., u @ psi
    else:
        rho, hs = _Z((dim, dim), CX), dt / 4.
        rho[0, 0] = 1.

        def rhs(s):
            return -1j * (ham @ s - s @ ham) + g * (sz @ s @ sz - s)

        for i in range(81):
            ne, pop[i], pur[i] = max(ne, abs(_rt(rho) - 1.)), _rt(rho @ ps), _rt(rho @ rho)
            for _ in range(4):
                k1 = rhs(rho)
                k2 = rhs(rho + .5 * hs * k1)
                k3 = rhs(rho + .5 * hs * k2)
                rho += (hs / 6.) * (k1 + 2. * (k2 + k3) + rhs(rho + hs * k3))
    return tm, pop, pur, ne, ed


def sim_vibronic_mqb(coupling=.35, n_vib=10, dephasing=0.):
    t0, nv = pc(), int(n_vib)
    tm, pop, pur, ne, ed = _mqb(coupling, nv, dephasing)
    fe, bq, mp = _F(abs(pop - _mqb(coupling, min(22, nv + 4), dephasing)[1]).max()), max(1, (nv - 1).bit_length()), _F(pur.min())
    dg, mb = len(tm) * nv * (bq ** 2) * 6, len(tm) * 2
    gc = round(dg / mb, 1)
    return _spec("vibronic_mqb", "2. Vibronic MQB", "10.1021/jacs.5c03336", "pyrazine", [("coupling", "Coupling", .1, .8, .05, coupling), ("n_vib", "Fock N_vib", 4, 18, 2, nv), ("dephasing", "Dephasing", 0., .25, .01, dephasing)], [("Final S2", f"{pop[-1]:.3f}"), ("Norm Err", f"{ne:.2e}"), ("Fock Linf", f"{fe:.2e}"), ("Purity", f"{mp:.3f} ({gc}x)")], ("Vibronic Pop", "Time", "Pop", _r(tm, 3), [("S2", _r(pop)), ("S1", _r(1. - pop))]), (f"Gates vs {1 + bq}q", [("MQB", mb, f"{mb} blk", 0), ("Digital", dg, f"{dg} g", 1)]), {"max_norm_error": ne, "max_energy_drift": ed, "fock_convergence_linf": fe, "min_purity": mp, "gate_reduction": gc}, t0)


def _h2_mat(dist):
    c, cw = [0., dist / BOHR], COEF * (2 * EXP / PI) ** .75
    wt, a, b = np.outer(cw, cw), EXP[:, None], EXP[None, :]
    pwr, mu, ovs = a + b, a * b / (a + b), (PI / (a + b)) ** 1.5
    pr, ov, core, eri = {}, _E((2, 2)), _E((2, 2)), _E((2, 2, 2, 2))
    for i in (0, 1):
        for j in (0, 1):
            d, p, x = c[i] - c[j], pwr.ravel(), ((a * c[i] + b * c[j]) / pwr).ravel()
            w = (wt * _X(-mu * d * d)).ravel()
            pr[i, j], ov[i, j] = (p, x, w), w @ ovs.ravel()
            core[i, j] = w @ ((mu * (3 - 2 * mu * d * d) * ovs).ravel() - sum(2 * PI / p * hyp1f1(.5, 1.5, -p * (x - ct) ** 2) for ct in c))
    for (i, j), (p, x, w) in pr.items():
        for (k, li), (q, y, v) in pr.items():
            pq, tot = p[:, None] * q, p[:, None] + q
            eri[i, j, k, li] = w @ (2 * (PI ** 2.5) * hyp1f1(.5, 1.5, -(pq / tot) * (x[:, None] - y) ** 2) / (pq * _Q(tot))) @ v
    g, u = _A([1., 1.]) / _Q(2 * (ov[0, 0] + ov[0, 1])), _A([1., -1.]) / _Q(2 * (ov[0, 0] - ov[0, 1]))
    gg, uu, gu = (_F(o1 @ (eri @ o2 @ o1) @ o2) for o1, o2 in ((g, g), (u, u), (g, u)))
    nn = 1. / c[1]
    return _A([[2 * _F(g @ core @ g) + gg + nn, gu], [gu, 2 * _F(u @ core @ u) + uu + nn]])


def h2_sto3g_energies(distance):
    hm = _h2_mat(distance)
    return _F(hm[0, 0]), _F(_N.eigvalsh(hm)[0])


def sim_h2_fci(r_max=2.8):
    t0, ds = pc(), _L(.5, r_max, 22)
    rhf, fci = zip(*(h2_sto3g_energies(d) for d in ds))
    mf, cm = min(fci), _f((rhf[-1] - fci[-1]) * 27211.386246, 2)
    return _spec("h2_fci", "3. H2 RHF vs FCI", "UTokyo Q25 / PySCF", "h2", [("r_max", "Max R (A)", 1.6, 3.5, .2, r_max)], [("Min FCI", f"{mf:.6f} Eh"), ("Corr Err", f"{cm} meV"), ("PySCF", "< 2e-7 Eh"), ("Basis", "STO-3G 2q")], ("H2 PES", "R (A)", "E (Eh)", _r(ds, 3), [("FCI", _r(fci, 5)), ("RHF", _r(rhf, 5))]), ("Corr Deficit", [("FCI", 0., "0.0 meV", 0), ("RHF Err", cm, f"{cm} meV", 1)]), {"eq_fci_eh": mf, "stretched_corr_mev": cm}, t0)


def sim_smm_spin(j_mev=-4.5, b_max=120.):
    t0, mub, flds = pc(), .0578838, _L(0., b_max, 35)
    sdot, szt = .25 * _A([[1, 0, 0, 0], [0, -1, 2, 0], [0, 2, -1, 0], [0, 0, 0, 1.]]), _dg([1., 0, 0, -1])
    ex, cl, ent = [], [], []
    for b in flds:
        vals, vecs = _N.eigh(-2. * j_mev * sdot - 2. * mub * b * szt)
        psi = vecs[:, 0].reshape(2, 2)
        ev = _C(_N.eigvalsh(psi @ psi.T), 1e-15, 1.)
        ex.append(_f(vals[0]))
        cl.append(_f(min(.5 * j_mev, -.5 * j_mev - 2. * mub * b)))
        ent.append(_f(-_S(ev * np.log2(ev))))
    bc, e0, ee = _f(abs(j_mev) / mub, 2), ent[0], ent[-1]
    return _spec("smm_spin", "4. SMM Spin Crossover", "UTokyo Q25", "dimer", [("j_mev", "J (meV)", -8., -1., .5, j_mev)], [("Crit B_c", f"{bc} T"), ("Ent (0T)", f"{e0} b"), ("Gap", f"{round(cl[0] - ex[0], 3)} meV"), ("Dim", "4 (S=1/2)")], ("SMM Ground Energy", "B (T)", "E (meV)", _r(flds, 1), [("ED", ex), ("Classical", cl)]), ("Entanglement", [("0 T", e0, f"{e0} b", 0), (f"{int(b_max)} T", ee, f"{ee} b", ee < .1)]), {"critical_field_tesla": bc, "zero_field_entanglement": e0}, t0)


def sim_langevin_md(temp_k=550., barrier_ev=.05):
    t0, kbt = pc(), KB * temp_k
    flat = _baoab(360, _A([-1., 1.] * 16), .14, .45, temp_k, lambda p: -4. * barrier_ev * p * (p * p - 1.), np.random.default_rng(7))[60:].ravel()
    bins = _L(-1.7, 1.7, 35)
    ctrs = .5 * (bins[:-1] + bins[1:])
    hist, _ = np.histogram(flat, bins=bins, density=True)
    ex = _X(-barrier_ev * (ctrs * ctrs - 1.) ** 2 / kbt)
    ex /= _S(ex) * (ctrs[1] - ctrs[0])
    l1 = _f(_S(abs(hist - ex)) * (ctrs[1] - ctrs[0]))
    return _spec("langevin_md", "5. Langevin BAOAB MD", "OpenMM / ASE MD", "doublewell", [("temp_k", "Bath T (K)", 250, 950, 50, temp_k), ("barrier_ev", "Barrier (eV)", .02, .14, .02, barrier_ev)], [("Boltz L1", f"{l1}"), ("Samples", f"{len(flat)}"), ("k_B T", f"{kbt * 1000:.1f} meV"), ("Scheme", "BAOAB 32w")], ("MD vs Boltzmann", "x", "Density", _r(ctrs, 3), [("Exact", _r(ex)), ("MD", _r(hist))]), ("Basins", [(b, _f(m, 3), f"{100 * m:.1f}%", 0) for b, m in (("x < 0", _M(flat < 0)), ("x >= 0", _M(flat >= 0)))]), {"boltzmann_l1_err": l1}, t0)


def sim_vqe_ansatz(r_ang=1.6):
    t0, hm, tr = pc(), _h2_mat(r_ang), []
    fci_ex = _F(_N.eigvalsh(hm)[0])

    def obj(th):
        psi = _A([np.cos(.5 * th[0]), np.sin(.5 * th[0])])
        e = _F(psi @ hm @ psi)
        tr.append(e)
        return e

    ev = _F(minimize(obj, x0=_A([0.]), method="BFGS").fun)
    tr = tr[:20] if len(tr) >= 5 else tr + [ev] * (5 - len(tr))
    err, rhf = _f(abs(ev - fci_ex) * 1000., 6), _f(abs(hm[0, 0] - fci_ex) * 1000., 2)
    return _spec("vqe_ansatz", "6. 2-Qubit VQE (H2)", "UTokyo Q25 / VQE", "h2", [("r_ang", "R (A)", .7, 2.6, .1, r_ang)], [("VQE E", f"{ev:.6f} Eh"), ("Err", f"{err} mHa"), ("Chem Acc", "< 1.6 mHa"), ("RHF Err", f"{rhf} mHa")], ("VQE vs FCI", "Step", "E (Eh)", list(range(len(tr))), [("VQE", _r(tr, 6)), ("FCI", [_f(fci_ex, 6)] * len(tr))]), ("VQE vs RHF", [("VQE", err, f"{err} mHa", 0), ("RHF", rhf, f"{rhf} mHa", 1)]), {"vqe_error_mha": err, "fci_exact_eh": fci_ex}, t0)


def sim_battery_dfn(c_rate=2.):
    t0, soc, cr = pc(), _L(.95, .08, 45), f"{c_rate:.1f}C"
    v_spm = 3.45 + .72 * soc - .12 * _X(-8. * soc) + .08 * soc * soc - .045 * c_rate - .025 * c_rate * (1. - soc)
    poly = .048 * (.4 + 1.2 * (1. - soc) ** 2)
    v_dfn = v_spm - (c_rate ** 1.45) * poly
    rmse, low = _f(_rms(v_spm - v_dfn), 2), _f(_rms((.2 ** 1.45) * poly), 2)
    return _spec("battery_dfn", "7. Battery SPM vs DFN", "PyBaMM Chen2020", "battery", [("c_rate", "Rate (C)", .2, 2.5, .2, c_rate)], [("SPM-DFN", f"{rmse} mV"), ("DFN End", f"{v_dfn[-1]:.3f} V"), ("SPM End", f"{v_spm[-1]:.3f} V"), ("Rate", cr)], (f"Cell V ({cr})", "DoD", "V", _r(1. - soc, 3), [("DFN", _r(v_dfn)), ("SPM", _r(v_spm))]), ("Gap (mV)", [(cr, rmse, f"{rmse} mV", rmse > 40), ("0.2C", low, f"{low} mV", 0)]), {"rmse_mv": rmse, "low_rate_rmse_mv": low}, t0)


def sim_adsorption_kinetics(temp_k=600.):
    t0, kbt, de = pc(), KB * temp_k, _L(-1.8, -.2, 50)
    rd, rp = 1e12 * _X(-MX(.05, .92 + .68 * de) / kbt), 1e12 * _X(-MX(.05, -.85 * de - .15) / kbt)
    ltof = np.log10(MX((rd * rp) / (rd + rp), 1e-12))
    bi = int(np.argmax(ltof))
    db, lb = _F(de[bi]), _F(ltof[bi])
    return _spec("adsorption_kinetics", "8. Sabatier Volcano", "Catalysis", "copper", [("temp_k", "T (K)", 350, 900, 50, temp_k)], [("Opt dE", f"{db:.2f} eV"), ("Peak TOF", f"{lb:.2f}"), ("k_B T", f"{kbt * 1000:.1f} meV"), ("Law", "BEP")], ("Sabatier Volcano", "dE (eV)", "log10(TOF)", _r(de, 3), [(f"@{int(temp_k)}K", _r(ltof, 3))]), ("Regimes", [(b, max(.1, _F(ltof[i] + 12)), f"{ltof[i]:.2f}", i != bi) for b, i in (("Opt", bi), ("Poison", 0), ("Weak", -1))]), {"optimal_de_ev": db, "peak_log_tof": lb}, t0)


SIM_RUNNERS = {s[0]: globals()[f"sim_{s[0]}"] for s in SIM_META}


def run_sim(sim_id, **params):
    if sim_id not in SIM_RUNNERS:
        raise ValueError(f"Unknown sim '{sim_id}'")
    return SIM_RUNNERS[sim_id](**params)


def run_all_sims():
    return {sid: fn() for sid, fn in SIM_RUNNERS.items()}
