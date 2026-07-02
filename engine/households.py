INCOME_SHARES = {1: 0.04, 2: 0.09, 3: 0.15, 4: 0.23, 5: 0.49}
IR_SHARES = {1: 0.0, 2: 0.02, 3: 0.08, 4: 0.25, 5: 0.65}
MPC_RATES = {1: 0.95, 2: 0.85, 3: 0.70, 4: 0.50, 5: 0.30}


def compute_households(etat, params):
    revenu_brut = etat["revenu_brut_ménages"]
    pib_nom = etat["pib_nominal"]
    gini = etat.get("gini", 0.30)

    # Dynamic income shares based on Gini
    gini_factor = max(0.1, min(0.9, gini * 3))
    dyn_shares = _dynamic_shares(gini_factor)
    ir_total = etat["impot_revenu"]
    cotisations = etat["cotisations_salariales"]
    isf_total = etat["isf_paye"]
    flat_tax_total = params.get("flat_tax_taux", 0.30) * 0.08 * pib_nom if params.get("flat_tax_taux", 0.30) > 0 else 0

    quintiles = {}
    for q in range(1, 6):
        gross = revenu_brut * dyn_shares[q]
        tax_ir = ir_total * IR_SHARES[q]
        tax_cot = cotisations * min(0.35, 0.05 + q * 0.06)
        tax_isf = isf_total if q == 5 else 0
        tax_flat = flat_tax_total if q == 5 else 0
        net = max(0, gross - tax_ir - tax_cot - tax_isf - tax_flat)
        mpc = MPC_RATES[q]
        if gini > 0.35:
            mpc += 0.02
        consumption = mpc * net
        quintiles[q] = {
            "gross": gross,
            "net": net,
            "mpc": mpc,
            "consumption": consumption,
            "share_income": dyn_shares[q],
            "tax_burden": tax_ir + tax_cot + tax_isf + tax_flat,
        }

    total_consumption = sum(q["consumption"] for q in quintiles.values())
    return quintiles, total_consumption


def _dynamic_shares(gini_factor):
    mid = 1.0
    q1 = max(0.01, 0.10 - gini_factor * 0.08)
    q5 = min(0.70, 0.30 + gini_factor * 0.50)
    q2 = max(0.03, 0.12 - gini_factor * 0.05)
    q4 = min(0.30, 0.20 + gini_factor * 0.10)
    q3 = 1.0 - q1 - q2 - q4 - q5
    return {1: q1, 2: q2, 3: q3, 4: q4, 5: q5}
