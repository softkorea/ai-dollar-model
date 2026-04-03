"""
AI-DOLLAR CROSSOVER MODEL v0.4
================================
From Petrodollar to AI-Dollar: Quantitative Transition Model

Author: Sungmoon Ong, MD
Research assistance included language-model-based review and feedback.

v0.4 changes over v0.3:
  1. HHI unified to country level (geopolitical unit) for both oil and AI
  2. Endogenous oil pricing via inverse demand function (no hardcoded prices)
  3. Logistic S-curve for AI growth (replaces unbounded exponential)
  4. Capital stock model linking CapEx -> installed base -> OpEx
  5. AR(1) autocorrelated noise in Monte Carlo (replaces white noise)
  6. All magic numbers replaced with DATA_ANCHORS references
  7. Bidirectional energy-compute feedback acknowledged as limitation
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import warnings, os, json
import pandas as pd

warnings.filterwarnings("ignore")

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "publish")

VALID_SCENARIOS = ("baseline", "prolonged_hormuz", "fragmentation")

# ============================================================
# ACADEMIC FIGURE STYLE
# ============================================================
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 8,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "text.color": "black", "axes.labelcolor": "black",
    "axes.edgecolor": "#333333", "grid.color": "#cccccc",
    "grid.linewidth": 0.5, "axes.grid": True,
    "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.facecolor": "white",
    "pdf.fonttype": 42, "ps.fonttype": 42,
})

C_PETRO_C = "#c0392b"
C_AI_C    = "#2980b9"
C_CAPEX_C = "#27ae60"
C_OPEX_C  = "#8e44ad"
C_ACCENT  = "#cc0000"


# ============================================================
# SECTION 1: VERIFIED DATA ANCHORS (single source of truth)
# ============================================================

DATA_ANCHORS = {
    "oil": {
        "output_2024_mbd": 105.0,
        "output_2026_mbd": 108.6,          # IEA
        "usd_share_2024": 0.80,            # Reuters Jan 2026
        "usd_decline_rate": 0.015,         # %/yr
        # Sovereign fragmentation: faster settlement diversification away from USD
        "fragmentation_extra_usd_decline": 0.010,
        # hormuz_share (0.20, EIA) used in narrative only, not in model equations
        "export_share": 0.63,              # ~63% internationally traded
        "price_2024": 71,                  # EIA (Brent)
        "demand_elasticity": -0.10,        # short-run inelastic
        "medium_run_elasticity": -0.25,    # adaptation under prolonged shock
        "elasticity_adaptation_years": 2,  # 2026 -> 2028 transition window
        "hormuz_gross_disruption": 0.15,   # ~15% gross physical cut
        # Mitigation buffer: OPEC spare capacity (~5 mb/d) + SPR potential
        # + pipeline rerouting. Historically ~6-7% of global demand.
        "mitigation_buffer": 0.07,         # 7% of global supply
        # Two-stage Hormuz tail: after the acute 2026-2028 disruption,
        # residual regional disorder fades gradually rather than disappearing.
        "hormuz_tail_start_year": 2029,
        "hormuz_tail_years": 4,            # taper through 2032
        "hormuz_tail_decay": 0.60,         # residual shock multiplier each year
        "output_decline_rate": 0.005,      # post-peak 0.5%/yr
    },
    "ai": {
        # gross_spend_2026 ($2.52T, Gartner) used in narrative only
        "semiconductor_2025": 200e9,        # Gartner
        "hyperscaler_capex_2026": 635e9,    # Reuters Mar 2026
        "datacenter_invest_2025": 580e9,    # IEA
        # openai_arr_2026 ($25B, Reuters) and anthropic_arr_2025 ($7B, Reuters)
        # used to derive opex_base_2026, not directly in equations
        "opex_base_2026": 150e9,            # derived: OpenAI+Anthropic+others
        "ai_cagr_mean": 0.35,              # Gartner/IDC/GS consensus
        "ai_cagr_sigma": 0.08,
        # capex_cagr_ratio (0.7) superseded by S-curve steepness in v0.4
        "opex_cagr_ratio": 1.2,            # OpEx grows at 1.2x total CAGR
        # IT Load Discount: only ~50% of gross hyperscaler CapEx is tradable
        # IT equipment (chips, servers, networking). The rest is non-tradable
        # domestic infrastructure (land, concrete, construction labor, grid).
        # Source: industry CapEx breakdowns (facilities vs IT load ~50/50)
        "it_load_share": 0.50,
        "capex_xb_start": 0.55,            # cross-border share of IT load
        "capex_xb_growth": 0.01,           # per year
        "capex_xb_cap_years": 8,
        "capex_usd_share": 0.92,           # structural USD invoicing
        # Directional BoP split for tradable hardware:
        # early frontier capex is pulled disproportionately into US hyperscaler
        # buildouts, while the foreign-demand share rises over time as sovereign
        # and enterprise deployment broadens. Fragmentation accelerates that.
        "capex_foreign_demand_start": 0.35,
        "capex_foreign_demand_growth": 0.01,
        "capex_foreign_demand_cap_years": 8,
        "fragmentation_capex_foreign_premium": 0.08,
        # Prolonged Hormuz can evolve into a partial fragmentation dynamic:
        # sovereigns shift more quickly toward externally secured compute access,
        # but less aggressively than under the full fragmentation scenario.
        "prolonged_hormuz_capex_foreign_passthrough": 0.60,
        "prolonged_hormuz_premium_start_year": 2028,
        "prolonged_hormuz_premium_ramp_years": 3,
        "opex_xb_start": 0.30,
        "opex_xb_growth": 0.02,
        "opex_xb_cap_years": 10,
        "opex_usd_start": 0.88,
        "opex_usd_decline": 0.005,
        "opex_usd_cap_years": 8,
        # S-curve parameters
        # CapEx ceiling: ~11% of projected 2030s global GFCF (~$35T).
        # Matches historical GPT peak investment share (telecom/internet boom).
        "capex_ceiling": 4.0e12,
        # Steepness k derived algebraically so that the logistic S-curve's
        # 2026-2028 trajectory matches the 35% analyst consensus CAGR:
        #   L(2028) = 635B * 1.35^2 = 1157B
        #   Solving: k = -ln((M/L1 - 1) / C) / 2 = 0.384
        # Source: Gartner/IDC/Goldman Sachs consensus (~35% CAGR)
        "scurve_steepness_base": 0.384,
        # OpEx ceiling: NOT manually set. Derived endogenously from capital stock:
        #   K_steady = (capex_ceiling * it_load_share) / delta = (4T * 0.5) / 0.25 = $8T
        #   OpEx_steady = gamma * K_steady = 0.25 * 8T = $2T
        # This eliminates a degree of freedom and keeps OpEx tied to the
        # capital-stock steady state used in the manuscript.
        # Capital stock (bottom-up TCO derivation)
        # Depreciation: AI accelerator cycle ~4yr (Ampere 2020 -> Hopper 2022
        # -> Blackwell 2024). Standard hyperscaler 10-K accelerated schedule.
        "depreciation_rate": 0.25,
        # OpEx/Capital: 8x H100 node ~$300k CapEx, annual OpEx ~$75k.
        # Rounded bottom-up TCO including power, networking, software, and maintenance,
        # consistent with the paper's 25% OpEx-to-capital assumption.
        # Source: Uptime Institute / Lenovo enterprise AI TCO reports.
        "opex_per_capital": 0.25,
        "initial_capital_2024": 300e9,     # existing DC infrastructure (IEA)
    },
    "energy": {
        # Share of oil-price shock that passes through to broader data-center energy costs.
        # Electricity is not oil, but oil shocks proxy wider energy/logistics stress.
        "oil_to_energy_passthrough": 0.50,
        "capex_energy_lambda": 0.15,       # CapEx drag per unit energy index
        "opex_energy_lambda": 0.10,        # OpEx inflation / relief sensitivity
        "energy_drag_floor_capex": 0.6,
        "energy_drag_floor_opex": 0.85,
    },
    "mc": {
        "usd_decline_sigma": 0.005,
        "usd_decline_clip": (0.005, 0.035),
        "ai_cagr_clip": (0.15, 0.55),
        "petro_noise_sigma": 0.03,
        "ai_noise_sigma": 0.05,
        "energy_noise_sigma": 0.05,
        "ar1_rho": 0.7,                   # AR(1) persistence
    },
}

A = DATA_ANCHORS  # shorthand


# ============================================================
# SECTION 2: HHI — COUNTRY-LEVEL (geopolitical unit)
# ============================================================

def compute_hhi(shares):
    """HHI from market shares (fractions summing to ~1). Scale 0-10000."""
    return np.sum(np.array(shares) ** 2) * 10000

# Oil: country-level production shares (~100 mb/d total)
OIL_MAJOR_PRODUCTION_SHARES = {
    "United States": 13.2/100, "Saudi Arabia": 10.5/100, "Russia": 9.5/100,
    "Canada": 5.5/100, "Iraq": 4.5/100, "China": 4.1/100, "Brazil": 3.5/100,
    "UAE": 3.2/100, "Iran": 3.2/100, "Kuwait": 2.7/100, "Norway": 2.0/100,
    "Kazakhstan": 1.9/100, "Mexico": 1.9/100, "Nigeria": 1.4/100,
    "Libya": 1.2/100, "Angola": 1.1/100, "Algeria": 1.0/100,
    "Colombia": 0.8/100, "Oman": 0.8/100, "UK": 0.8/100,
    "Venezuela": 0.9/100, "Indonesia": 0.7/100, "India": 0.7/100,
    "Argentina": 0.7/100, "Egypt": 0.6/100, "Malaysia": 0.6/100,
    "Ecuador": 0.5/100, "Australia": 0.4/100, "Thailand": 0.4/100,
    "Vietnam": 0.3/100,
}
OIL_OTHER_COUNTRIES_COUNT = 50
OIL_OTHER_TOTAL_SHARE = 20.5 / 100
OIL_OTHER_SHARE = OIL_OTHER_TOTAL_SHARE / OIL_OTHER_COUNTRIES_COUNT
OIL_FRAGMENTED_OTHER_SHARES = {
    f"Other Producer {i+1}": OIL_OTHER_SHARE for i in range(OIL_OTHER_COUNTRIES_COUNT)
}
OIL_PRODUCTION_SHARES = {
    **OIL_MAJOR_PRODUCTION_SHARES,
    **OIL_FRAGMENTED_OTHER_SHARES,
}

# AI: COUNTRY-level (geopolitical control, not corporate)
AI_CHIP_DESIGN_COUNTRY = {
    "United States": 0.95,   # NVIDIA, AMD, Intel, Qualcomm, Google TPU, Apple
    "China": 0.03,           # Huawei HiSilicon (restricted)
    "Others": 0.02,
}

HBM_COUNTRY = {
    "South Korea": 0.79,    # SK hynix 57% + Samsung 22%
    "United States": 0.21,  # Micron
}

FOUNDRY_COUNTRY = {
    "Taiwan": 0.70,          # TSMC
    "South Korea": 0.12,     # Samsung Foundry
    "United States": 0.08,   # Intel Foundry
    "China": 0.06,           # SMIC (trailing edge)
    "Others": 0.04,
}

HHI_DATA = {
    "Global Oil Production": {
        "shares": list(OIL_PRODUCTION_SHARES.values()),
        "labels": list(OIL_MAJOR_PRODUCTION_SHARES.keys()) + [
            f"Other producers ({OIL_OTHER_COUNTRIES_COUNT} countries, {OIL_OTHER_TOTAL_SHARE*100:.1f}% total)"
        ],
        "hhi": compute_hhi(list(OIL_PRODUCTION_SHARES.values())),
    },
    "AI Chip Design (Country)": {
        "shares": list(AI_CHIP_DESIGN_COUNTRY.values()),
        "labels": list(AI_CHIP_DESIGN_COUNTRY.keys()),
        "hhi": compute_hhi(list(AI_CHIP_DESIGN_COUNTRY.values())),
    },
    "HBM Memory (Country)": {
        "shares": list(HBM_COUNTRY.values()),
        "labels": list(HBM_COUNTRY.keys()),
        "hhi": compute_hhi(list(HBM_COUNTRY.values())),
    },
    "Advanced Foundry (Country)": {
        "shares": list(FOUNDRY_COUNTRY.values()),
        "labels": list(FOUNDRY_COUNTRY.keys()),
        "hhi": compute_hhi(list(FOUNDRY_COUNTRY.values())),
    },
}


# ============================================================
# SECTION 3: PETRODOLLAR FLOW — ENDOGENOUS PRICING
# ============================================================

def oil_output(year, scenario="baseline"):
    """Global oil output in mb/d with scenario-dependent disruption."""
    if scenario not in VALID_SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}'. Valid: {VALID_SCENARIOS}")
    base = (A["oil"]["output_2024_mbd"] +
            (A["oil"]["output_2026_mbd"] - A["oil"]["output_2024_mbd"]) / 2
            * min(year - 2024, 2))
    if year > 2026:
        base = A["oil"]["output_2026_mbd"] * (
            1 - A["oil"]["output_decline_rate"] * (year - 2026))
    # Hormuz disruption: acute shock in 2026-2028, followed by a residual
    # regional-disorder tail that decays into the early 2030s.
    if scenario == "prolonged_hormuz":
        net_shock = max(0, A["oil"]["hormuz_gross_disruption"] - A["oil"]["mitigation_buffer"])
        if 2026 <= year <= 2028:
            shock = net_shock
        elif year >= A["oil"]["hormuz_tail_start_year"]:
            years_after = year - A["oil"]["hormuz_tail_start_year"] + 1
            if years_after <= A["oil"]["hormuz_tail_years"]:
                shock = net_shock * (A["oil"]["hormuz_tail_decay"] ** years_after)
            else:
                shock = 0.0
        else:
            shock = 0.0
        base *= (1 - shock)
    return max(base, 50)  # floor


def reference_oil_price(year):
    """Reference oil price path before scenario-specific quantity shocks."""
    p_ref = A["oil"]["price_2024"]
    if year > 2024:
        # Mild upward pressure into 2027, then structural transition decline.
        p_ref *= (1 + 0.03 * min(year - 2024, 3))
        if year > 2027:
            p_ref *= (1 - 0.02 * (year - 2027))
    return p_ref


def scenario_usd_decline_rate(scenario, usd_decline_rate):
    """Scenario-specific USD settlement erosion path."""
    if scenario == "fragmentation":
        return usd_decline_rate + A["oil"]["fragmentation_extra_usd_decline"]
    return usd_decline_rate


def capex_foreign_demand_share(year, scenario="baseline"):
    """Share of cross-border AI hardware flow that reflects foreign USD demand."""
    t = max(0, year - 2024)
    share = A["ai"]["capex_foreign_demand_start"] + \
        A["ai"]["capex_foreign_demand_growth"] * min(t, A["ai"]["capex_foreign_demand_cap_years"])
    if scenario == "fragmentation":
        share += A["ai"]["fragmentation_capex_foreign_premium"]
    elif scenario == "prolonged_hormuz":
        start = A["ai"]["prolonged_hormuz_premium_start_year"]
        ramp = A["ai"]["prolonged_hormuz_premium_ramp_years"]
        if year >= start:
            frac = min(year - start + 1, ramp) / ramp
            share += frac * A["ai"]["fragmentation_capex_foreign_premium"] \
                * A["ai"]["prolonged_hormuz_capex_foreign_passthrough"]
    return float(np.clip(share, 0.05, 0.95))


def prolonged_hormuz_fragmentation_premium(year):
    """Lagged geopolitical premium for prolonged Hormuz after the acute shock."""
    start = A["ai"]["prolonged_hormuz_premium_start_year"]
    ramp = A["ai"]["prolonged_hormuz_premium_ramp_years"]
    if year < start:
        return 0.0
    frac = min(year - start + 1, ramp) / ramp
    return frac * A["oil"]["fragmentation_extra_usd_decline"] \
        * A["ai"]["prolonged_hormuz_capex_foreign_passthrough"]


def directional_ai_flow_split(year, scenario, a_capex, a_opex):
    """
    Split AI flow into:
      - foreign USD demand for AI trade
      - US outbound USD via hardware imports
      - net USD capture by the US-centered compute stack
    Inputs/outputs are in USD trillions.
    """
    foreign_capex = a_capex * capex_foreign_demand_share(year, scenario)
    us_outbound = a_capex - foreign_capex
    foreign_opex = a_opex  # x-border OpEx is modeled as foreign demand for US-led services
    foreign_demand = foreign_capex + foreign_opex
    net_capture = foreign_demand - us_outbound
    return foreign_demand, us_outbound, foreign_capex, foreign_opex, net_capture


def oil_price_endogenous(year, scenario="baseline", q_actual=None):
    """
    Endogenous oil price via inverse demand function.
    P = P_ref * (Q_actual / Q_ref)^(1/epsilon)
    When supply drops, price rises per demand elasticity.
    """
    if scenario not in VALID_SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}'. Valid: {VALID_SCENARIOS}")
    # Reference: undisrupted output for that year
    q_ref = (A["oil"]["output_2024_mbd"] +
             (A["oil"]["output_2026_mbd"] - A["oil"]["output_2024_mbd"]) / 2
             * min(year - 2024, 2))
    if year > 2026:
        q_ref = A["oil"]["output_2026_mbd"] * (
            1 - A["oil"]["output_decline_rate"] * (year - 2026))

    if q_actual is None:
        q_actual = oil_output(year, scenario)

    p_ref = reference_oil_price(year)

    # Inverse demand function: P = P_ref * (Q_actual / Q_ref)^(1/epsilon)
    # The net supply shock already accounts for mitigation (spare capacity,
    # SPR, rerouting) via the mitigation_buffer parameter in oil_output().
    # No ad-hoc dampening needed — the buffer IS the dampening mechanism.
    epsilon = A["oil"]["demand_elasticity"]
    if scenario == "prolonged_hormuz" and year >= 2026:
        frac = min(max(year - 2026, 0), A["oil"]["elasticity_adaptation_years"]) \
            / A["oil"]["elasticity_adaptation_years"]
        epsilon = epsilon + frac * (A["oil"]["medium_run_elasticity"] - epsilon)
    if q_ref > 0 and q_actual > 0:
        price = p_ref * (q_actual / q_ref) ** (1.0 / epsilon)
    else:
        price = p_ref

    return max(price, 10)  # floor


def petrodollar_flow(year, scenario="baseline", usd_decline_rate=None):
    """P(t) = Q(t) * Price(t) * ExportShare * USDShare. Price is endogenous."""
    if scenario not in VALID_SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}'. Valid: {VALID_SCENARIOS}")
    if usd_decline_rate is None:
        usd_decline_rate = A["oil"]["usd_decline_rate"]
    usd_decline_rate = scenario_usd_decline_rate(scenario, usd_decline_rate)
    if scenario == "prolonged_hormuz":
        usd_decline_rate += prolonged_hormuz_fragmentation_premium(year)

    q = oil_output(year, scenario)
    price = oil_price_endogenous(year, scenario, q)
    export_share = A["oil"]["export_share"]
    usd_share = max(0.55, A["oil"]["usd_share_2024"]
                    - usd_decline_rate * max(0, year - 2024))

    annual_barrels = q * 1e6 * 365
    return annual_barrels * price * export_share * usd_share / 1e12


# ============================================================
# SECTION 4: AI-DOLLAR FLOW — S-CURVE + CAPITAL STOCK
# ============================================================

def logistic_from_anchor(year, anchor_val, anchor_year, ceiling, steepness):
    """
    Logistic S-curve anchored so that value at anchor_year = anchor_val.
    Grows from anchor_val toward ceiling with rate steepness.
    """
    # Solve for midpoint so that L(anchor_year) = anchor_val
    # L(t) = ceiling / (1 + C * exp(-k*t)), where t = year - midpoint
    # At anchor: anchor_val = ceiling / (1 + C), so C = ceiling/anchor_val - 1
    C = ceiling / anchor_val - 1
    t = (year - anchor_year) * steepness
    return ceiling / (1 + C * np.exp(-t))


def energy_cost_index(year, scenario="baseline", oil_price=None):
    """Energy cost index (1.0 = 2024 baseline), partially derived from oil prices."""
    if scenario not in VALID_SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}'. Valid: {VALID_SCENARIOS}")
    if oil_price is None:
        oil_price = oil_price_endogenous(year, scenario, oil_output(year, scenario))

    passthrough = A["energy"]["oil_to_energy_passthrough"]
    baseline_price = A["oil"]["price_2024"]
    idx = 1.0 + passthrough * ((oil_price / baseline_price) - 1.0)
    return max(0.8, idx)


def ai_dollar_flow(year, scenario="baseline", ai_cagr=None, energy_cost_val=1.0,
                   capital_stock=None, xb_adjust=0.0):
    """
    Dual-flow AI-Dollar model with:
    - Logistic S-curve (ceiling-bounded growth)
    - Capital stock: OpEx = f(installed base)
    - Energy drag from Hormuz crisis
    """
    if scenario not in VALID_SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}'. Valid: {VALID_SCENARIOS}")
    if ai_cagr is None:
        ai_cagr = A["ai"]["ai_cagr_mean"]

    t = year - 2024

    # Steepness scales with ai_cagr: higher CAGR → faster S-curve
    k = A["ai"]["scurve_steepness_base"] * (ai_cagr / A["ai"]["ai_cagr_mean"])

    # --- CapEx with S-curve ---
    if year <= 2025:
        capex_gross = A["ai"]["semiconductor_2025"] + \
                      (A["ai"]["datacenter_invest_2025"] - A["ai"]["semiconductor_2025"]) * (year - 2024)
    elif year == 2026:
        capex_gross = A["ai"]["hyperscaler_capex_2026"]
    else:
        capex_gross = logistic_from_anchor(
            year,
            anchor_val=A["ai"]["hyperscaler_capex_2026"],
            anchor_year=2026,
            ceiling=A["ai"]["capex_ceiling"],
            steepness=k,
        )

    # Energy drag
    lam_c = A["energy"]["capex_energy_lambda"]
    floor_c = A["energy"]["energy_drag_floor_capex"]
    energy_drag = max(floor_c, 1.0 - lam_c * (energy_cost_val - 1.0))
    capex_gross *= energy_drag

    # IT Load Discount: only tradable IT equipment crosses borders
    tradable_capex = capex_gross * A["ai"]["it_load_share"]

    # Cross-border and USD shares (xb_adjust adds pp to cross-border shares)
    xb_cap = A["ai"]["capex_xb_start"] + A["ai"]["capex_xb_growth"] * min(t, A["ai"]["capex_xb_cap_years"]) + xb_adjust
    a_capex = tradable_capex * xb_cap * A["ai"]["capex_usd_share"]

    # --- OpEx via Capital Stock ---
    if capital_stock is not None and capital_stock > 0:
        # OpEx proportional to installed capital base
        opex_gross = A["ai"]["opex_per_capital"] * capital_stock
    else:
        # Fallback: logistic growth from 2026 anchor
        if year <= 2025:
            opex_gross = 50e9 * (1 + 0.8) ** t
        elif year == 2026:
            opex_gross = A["ai"]["opex_base_2026"]
        else:
            opex_gross = logistic_from_anchor(
                year,
                anchor_val=A["ai"]["opex_base_2026"],
                anchor_year=2026,
                ceiling=(A["ai"]["opex_per_capital"] * A["ai"]["capex_ceiling"]
                         * A["ai"]["it_load_share"] / A["ai"]["depreciation_rate"]),  # gamma * K_steady with IT load
                steepness=k * A["ai"]["opex_cagr_ratio"],  # OpEx grows faster
            )

    # OpEx reacts differently from CapEx: higher power/cooling costs inflate
    # the nominal USD flow required to operate the installed capital base.
    lam_o = A["energy"]["opex_energy_lambda"]
    floor_o = A["energy"]["energy_drag_floor_opex"]
    energy_uplift_o = max(floor_o, 1.0 + lam_o * (energy_cost_val - 1.0))
    opex_gross *= energy_uplift_o

    xb_op = A["ai"]["opex_xb_start"] + A["ai"]["opex_xb_growth"] * min(t, A["ai"]["opex_xb_cap_years"]) + xb_adjust
    usd_op = A["ai"]["opex_usd_start"] - A["ai"]["opex_usd_decline"] * min(t, A["ai"]["opex_usd_cap_years"])
    a_opex = opex_gross * xb_op * usd_op

    return (a_capex + a_opex) / 1e12, a_capex / 1e12, a_opex / 1e12, capex_gross


def compute_trajectory_details(years, scenario="baseline", ai_cagr=None,
                               usd_decline=None, energy_mult=1.0):
    """
    Run full trajectory with capital stock accumulation.
    K(t) = K(t-1) * (1-delta) + CapEx(t)
    OpEx(t) = gamma * K(t)
    """
    if ai_cagr is None:
        ai_cagr = A["ai"]["ai_cagr_mean"]
    if usd_decline is None:
        usd_decline = A["oil"]["usd_decline_rate"]

    delta = A["ai"]["depreciation_rate"]
    K = A["ai"]["initial_capital_2024"]

    petro_vals, ai_vals, capex_vals, opex_vals = [], [], [], []
    capital_vals, energy_vals = [], []
    foreign_vals, outbound_vals = [], []
    foreign_capex_vals, foreign_opex_vals, net_capture_vals = [], [], []

    for year in years:
        q = oil_output(year, scenario)
        oil_price = oil_price_endogenous(year, scenario, q)
        e_cost = energy_cost_index(year, scenario, oil_price) * energy_mult
        p = petrodollar_flow(year, scenario, usd_decline)

        # Two-pass: get capex first, update K, then compute OpEx on K(t)
        _, a_cap, _, capex_gross = ai_dollar_flow(
            year, scenario, ai_cagr, e_cost, capital_stock=None)  # capex only
        K = K * (1 - delta) + capex_gross * A["ai"]["it_load_share"]  # only IT load enters capital stock
        a_total, a_cap, a_op, _ = ai_dollar_flow(
            year, scenario, ai_cagr, e_cost, capital_stock=K)  # OpEx from K(t)
        foreign_demand, us_outbound, foreign_capex, foreign_opex, net_capture = \
            directional_ai_flow_split(year, scenario, a_cap, a_op)

        petro_vals.append(p)
        ai_vals.append(a_total)
        capex_vals.append(a_cap)
        opex_vals.append(a_op)
        capital_vals.append(K)
        energy_vals.append(e_cost)
        foreign_vals.append(foreign_demand)
        outbound_vals.append(us_outbound)
        foreign_capex_vals.append(foreign_capex)
        foreign_opex_vals.append(foreign_opex)
        net_capture_vals.append(net_capture)

    return (petro_vals, ai_vals, capex_vals, opex_vals, capital_vals, energy_vals,
            foreign_vals, outbound_vals, foreign_capex_vals, foreign_opex_vals,
            net_capture_vals)


def compute_trajectory(years, scenario="baseline", ai_cagr=None,
                       usd_decline=None, energy_mult=1.0):
    """Compatibility wrapper returning the original four series."""
    petro_vals, ai_vals, capex_vals, opex_vals, _, _, _, _, _, _, _ = compute_trajectory_details(
        years, scenario, ai_cagr, usd_decline, energy_mult)
    return petro_vals, ai_vals, capex_vals, opex_vals


# ============================================================
# SECTION 5: 1970s BACKTESTING
# ============================================================

def petrodollar_backtest_1970s():
    """Apply structural equation to 1970s historical data."""
    prices = {1970:1.80, 1971:2.24, 1972:2.48, 1973:3.29, 1974:11.58,
              1975:11.53, 1976:12.80, 1977:13.92, 1978:14.02, 1979:31.61,
              1980:36.83, 1981:35.93, 1982:32.97, 1983:29.55, 1984:28.78, 1985:27.56}
    opec_out = {1970:23.4, 1971:25.2, 1972:27.0, 1973:30.9, 1974:30.7,
                1975:27.2, 1976:30.7, 1977:31.3, 1978:30.0, 1979:31.0,
                1980:27.0, 1981:23.0, 1982:19.0, 1983:17.5, 1984:17.4, 1985:16.2}
    world_out = {1970:48.0, 1971:50.3, 1972:53.1, 1973:58.3, 1974:58.9,
                 1975:55.7, 1976:59.7, 1977:62.6, 1978:63.9, 1979:65.9,
                 1980:63.0, 1981:59.5, 1982:57.3, 1983:56.6, 1984:57.7, 1985:57.5}

    years = sorted(prices.keys())
    model_world, model_opec, opec_rev = [], [], []

    for yr in years:
        price = prices[yr]
        exp_share = 0.50 + 0.005 * (yr - 1970)
        if yr < 1974:
            usd_share = 0.70 + 0.02 * (yr - 1970)
        else:
            usd_share = min(0.95, 0.90 + 0.005 * (yr - 1974))

        model_world.append(world_out[yr] * 1e6 * 365 * price * exp_share * usd_share / 1e9)
        model_opec.append(opec_out[yr] * 1e6 * 365 * price * exp_share * usd_share / 1e9)
        opec_rev.append(opec_out[yr] * 1e6 * 365 * price / 1e9)

    return years, model_world, model_opec, opec_rev


# ============================================================
# SECTION 6: MONTE CARLO WITH AR(1) NOISE
# ============================================================

N_SIMULATIONS = 10000
YEARS = np.arange(2024, 2036)

SCENARIOS = {
    "baseline": "Baseline Transition",
    "prolonged_hormuz": "Prolonged Hormuz Closure",
    "fragmentation": "Sovereign AI Fragmentation",
}


def run_monte_carlo(scenario, n_sims=N_SIMULATIONS):
    """MC with AR(1) autocorrelated noise and capital stock accumulation."""
    rho = A["mc"]["ar1_rho"]
    sigma_p = A["mc"]["petro_noise_sigma"]
    sigma_a = A["mc"]["ai_noise_sigma"]
    sigma_e = A["mc"]["energy_noise_sigma"]
    delta = A["ai"]["depreciation_rate"]

    crossover_years = []
    directional_crossover_years = []
    petro_traj = np.zeros((n_sims, len(YEARS)))
    ai_traj = np.zeros((n_sims, len(YEARS)))
    capex_traj = np.zeros((n_sims, len(YEARS)))
    opex_traj = np.zeros((n_sims, len(YEARS)))
    foreign_traj = np.zeros((n_sims, len(YEARS)))
    outbound_traj = np.zeros((n_sims, len(YEARS)))
    net_capture_traj = np.zeros((n_sims, len(YEARS)))

    for sim in range(n_sims):
        usd_d = np.clip(
            np.random.normal(A["oil"]["usd_decline_rate"], A["mc"]["usd_decline_sigma"]),
            *A["mc"]["usd_decline_clip"])
        ai_cagr = np.clip(
            np.random.normal(A["ai"]["ai_cagr_mean"], A["ai"]["ai_cagr_sigma"]),
            *A["mc"]["ai_cagr_clip"])

        # AR(1) noise state
        z_petro, z_ai, z_energy = 0.0, 0.0, 0.0
        K = A["ai"]["initial_capital_2024"]
        crossover_found = False
        directional_found = False

        for i, year in enumerate(YEARS):
            # AR(1) noise: z(t) = rho * z(t-1) + eps
            z_petro = rho * z_petro + np.random.normal(0, sigma_p * np.sqrt(1 - rho**2))
            z_ai    = rho * z_ai    + np.random.normal(0, sigma_a * np.sqrt(1 - rho**2))
            z_energy= rho * z_energy+ np.random.normal(0, sigma_e * np.sqrt(1 - rho**2))

            q = oil_output(year, scenario)
            oil_price = oil_price_endogenous(year, scenario, q)
            e_cost = energy_cost_index(year, scenario, oil_price) * np.exp(z_energy)
            p = petrodollar_flow(year, scenario, usd_d) * np.exp(z_petro)

            # Two-pass: get capex, update K(t), then compute OpEx from K(t)
            _, _, _, capex_gross = ai_dollar_flow(
                year, scenario, ai_cagr, e_cost, capital_stock=None)
            capex_noised = capex_gross * np.exp(z_ai)
            K = K * (1 - delta) + capex_noised * A["ai"]["it_load_share"]  # only IT load

            a_total, a_cap, a_op, _ = ai_dollar_flow(
                year, scenario, ai_cagr, e_cost, capital_stock=K)
            a_cap *= np.exp(z_ai)
            a_total = a_cap + a_op
            foreign_demand, us_outbound, _, _, net_capture = directional_ai_flow_split(
                year, scenario, a_cap, a_op)

            petro_traj[sim, i] = p
            ai_traj[sim, i] = a_total
            capex_traj[sim, i] = a_cap
            opex_traj[sim, i] = a_op
            foreign_traj[sim, i] = foreign_demand
            outbound_traj[sim, i] = us_outbound
            net_capture_traj[sim, i] = net_capture

            if not crossover_found and i > 0 and a_total >= p:
                prev_gap = ai_traj[sim, i - 1] - petro_traj[sim, i - 1]
                curr_gap = a_total - p
                if curr_gap != prev_gap:
                    frac = -prev_gap / (curr_gap - prev_gap)
                    crossover_years.append((year - 1) + frac)
                else:
                    crossover_years.append(float(year))
                crossover_found = True
            if not directional_found and i > 0 and foreign_demand >= p:
                prev_gap = foreign_traj[sim, i - 1] - petro_traj[sim, i - 1]
                curr_gap = foreign_demand - p
                if curr_gap != prev_gap:
                    frac = -prev_gap / (curr_gap - prev_gap)
                    directional_crossover_years.append((year - 1) + frac)
                else:
                    directional_crossover_years.append(float(year))
                directional_found = True

        if not crossover_found:
            crossover_years.append(np.nan)
        if not directional_found:
            directional_crossover_years.append(np.nan)

    return {
        "crossover_years": np.array(crossover_years),
        "directional_crossover_years": np.array(directional_crossover_years),
        "petro": petro_traj, "ai": ai_traj,
        "ai_capex": capex_traj, "ai_opex": opex_traj,
        "ai_foreign_demand": foreign_traj,
        "ai_us_outbound": outbound_traj,
        "ai_net_capture": net_capture_traj,
    }


# ============================================================
# SECTION 7: MC CONVERGENCE DIAGNOSTICS
# ============================================================

def mc_convergence_diagnostic(scenario, n_values=(100, 500, 1000, 5000, 10000)):
    """Run MC at increasing N. Saves/restores global RNG state."""
    saved_state = np.random.get_state()
    medians, p10s, p90s = [], [], []
    for i, n in enumerate(n_values):
        np.random.seed(1000 + i)
        res = run_monte_carlo(scenario, n_sims=n)
        cy = res["crossover_years"]
        cv = cy[~np.isnan(cy)]
        if len(cv) > 0:
            medians.append(np.median(cv))
            p10s.append(np.percentile(cv, 10))
            p90s.append(np.percentile(cv, 90))
        else:
            medians.append(np.nan); p10s.append(np.nan); p90s.append(np.nan)
    np.random.set_state(saved_state)
    return n_values, medians, p10s, p90s


# ============================================================
# SECTION 8: SENSITIVITY WITH INTERPOLATION
# ============================================================

def find_crossover_deterministic(scenario, ai_cagr=None, usd_decline=None,
                                  xb_adjust=0.0, energy_mult=1.0, price_adjust=0,
                                  metric="gross"):
    """Find crossover year with linear interpolation. Returns float or NaN."""
    if ai_cagr is None:
        ai_cagr = A["ai"]["ai_cagr_mean"]
    if usd_decline is None:
        usd_decline = A["oil"]["usd_decline_rate"]

    prev_gap = None
    delta = A["ai"]["depreciation_rate"]
    K = A["ai"]["initial_capital_2024"]

    for i, year in enumerate(YEARS):
        q = oil_output(year, scenario)
        oil_price = oil_price_endogenous(year, scenario, q)
        e_cost = energy_cost_index(year, scenario, oil_price) * energy_mult
        p = petrodollar_flow(year, scenario, usd_decline)
        # Two-pass: capex → K(t) → OpEx from K(t)
        _, _, _, capex_gross = ai_dollar_flow(year, scenario, ai_cagr, e_cost,
                                              capital_stock=None, xb_adjust=xb_adjust)
        K = K * (1 - delta) + capex_gross * A["ai"]["it_load_share"]  # only IT load
        a, a_cap, a_op, _ = ai_dollar_flow(year, scenario, ai_cagr, e_cost,
                                           capital_stock=K, xb_adjust=xb_adjust)
        foreign_demand, _, _, _, net_capture = directional_ai_flow_split(
            year, scenario, a_cap, a_op)
        if year >= 2027 and price_adjust != 0:
            p *= (1 + price_adjust / 100)
        if metric == "gross":
            flow_metric = a
        elif metric == "foreign_demand":
            flow_metric = foreign_demand
        elif metric == "net_capture":
            flow_metric = net_capture
        else:
            raise ValueError(f"Unknown metric '{metric}'")
        gap = flow_metric - p
        if i > 0 and gap >= 0:
            if prev_gap is not None and prev_gap < 0:
                frac = -prev_gap / (gap - prev_gap)
                return (year - 1) + frac
            return float(year)
        prev_gap = gap
    return np.nan


# ============================================================
# SECTION 9: MAIN EXECUTION
# ============================================================

def save_fig(fig, name):
    png = os.path.join(OUTPUT_DIR, f"{name}.png")
    pdf = os.path.join(OUTPUT_DIR, f"{name}.pdf")
    fig.savefig(png, dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(pdf, bbox_inches="tight", facecolor="white")
    print(f"  Saved: {name}.png + .pdf")
    plt.close(fig)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    np.random.seed(42)

    print("=" * 60)
    print("AI-DOLLAR CROSSOVER MODEL v0.4")
    print("=" * 60)

    # --- HHI ---
    print("\nHHI Durability Index (Country-Level):")
    for name, data in HHI_DATA.items():
        hhi = data["hhi"]
        label = ("Highly Concentrated" if hhi > 2500
                 else "Moderately Concentrated" if hhi > 1500
                 else "Competitive")
        print(f"  {name:30s}: HHI = {hhi:,.0f}  ({label})")

    # --- Endogenous price check ---
    print("\nEndogenous Oil Price Check:")
    for sc in VALID_SCENARIOS:
        for yr in [2024, 2026, 2027, 2028, 2030]:
            q = oil_output(yr, sc)
            p = oil_price_endogenous(yr, sc, q)
            print(f"  {sc:20s} {yr}: Q={q:.1f} mb/d, P=${p:.0f}/bbl")

    # --- Monte Carlo ---
    print("\nRunning Monte Carlo simulations...")
    results = {}
    for sc_key, sc_name in SCENARIOS.items():
        print(f"  {sc_name} ({N_SIMULATIONS} sims)...", end=" ", flush=True)
        results[sc_key] = run_monte_carlo(sc_key)
        cy = results[sc_key]["crossover_years"]
        cv = cy[~np.isnan(cy)]
        if len(cv) > 0:
            print(f"P10={np.percentile(cv,10):.0f}  P50={np.percentile(cv,50):.0f}  "
                  f"P90={np.percentile(cv,90):.0f}  ({len(cv)/len(cy)*100:.0f}% cross)")
        else:
            print("No crossover")

    # --- Deterministic traces ---
    det_p, det_a, det_c, det_o, det_k, det_e, det_fd, det_out, det_fc, det_fo, det_net = \
        compute_trajectory_details(YEARS, "prolonged_hormuz")
    _, _, _, _, base_k, _, _, _, _, _, _ = compute_trajectory_details(YEARS, "baseline")

    print("\nGenerating figures...")

    # ─── FIGURE 1: CROSSOVER FAN CHART ───
    fig1, axes1 = plt.subplots(1, 3, figsize=(7, 2.8), sharey=True)
    for idx, (sk, sn) in enumerate(SCENARIOS.items()):
        ax = axes1[idx]
        res = results[sk]
        for label, arr, color, ls in [
            ("Petrodollar", res["petro"], C_PETRO_C, "-"),
            ("AI-Dollar", res["ai"], C_AI_C, "--")]:
            for pct, alpha in [(10,0.08),(25,0.18)]:
                lo = np.percentile(arr, pct, axis=0)
                hi = np.percentile(arr, 100-pct, axis=0)
                ax.fill_between(YEARS, lo, hi, alpha=alpha, color=color)
            p50 = np.percentile(arr, 50, axis=0)
            ax.plot(YEARS, p50, color=color, linewidth=1.8, linestyle=ls,
                    label=f"{label} (P50)")
        cy = res["crossover_years"]
        cv = cy[~np.isnan(cy)]
        if len(cv) > 0:
            mc = np.percentile(cv, 50)
            ax.axvline(x=mc, color="#333", linestyle=":", alpha=0.6, linewidth=1)
            ci = np.argmin(np.abs(YEARS - mc))
            yc = np.percentile(res["petro"], 50, axis=0)[ci]
            ax.annotate(f"~{mc:.0f}", xy=(mc, yc), xytext=(mc+0.3, yc+0.3),
                        fontsize=7, fontweight="bold", color="#333",
                        arrowprops=dict(arrowstyle="->", color="#333", lw=0.8))
        ax.axvline(x=2026, color=C_ACCENT, linestyle="--", alpha=0.3, linewidth=0.8)
        ax.set_title(sn, fontsize=8, fontweight="bold")
        ax.set_xlabel("Year", fontsize=8)
        if idx == 0: ax.set_ylabel("USD Trillions (Annual)", fontsize=8)
        ax.legend(fontsize=6, loc="upper left", framealpha=0.7, edgecolor="none")
        ax.set_xlim(2024, 2035); ax.tick_params(labelsize=7)
    fig1.suptitle("Figure 1: Petrodollar vs. AI-Dollar Crossover -- Fan Chart",
                  fontsize=10, fontweight="bold", y=1.04)
    fig1.tight_layout(); save_fig(fig1, "figure1_crossover")

    # ─── FIGURE 2: DUAL-FLOW DECOMPOSITION ───
    fig2, ax2 = plt.subplots(figsize=(7, 3.5))
    ax2.fill_between(YEARS, 0, det_c, alpha=0.3, color=C_CAPEX_C,
                      label="AI CapEx (chips, servers)", linewidth=0)
    ax2.fill_between(YEARS, det_c, [c+o for c,o in zip(det_c, det_o)],
                      alpha=0.3, color=C_OPEX_C,
                      label="AI OpEx (inference, API)", linewidth=0)
    ax2.plot(YEARS, det_a, color=C_AI_C, linewidth=2, label="AI-Dollar Total")
    ax2.plot(YEARS, det_p, color=C_PETRO_C, linewidth=2, label="Petrodollar")
    for i in range(1, len(YEARS)):
        if det_a[i] >= det_p[i]:
            ax2.axvline(x=YEARS[i], color="#333", linestyle=":", alpha=0.5)
            ax2.annotate(f"Crossover ~{YEARS[i]}", xy=(YEARS[i], det_p[i]),
                        xytext=(YEARS[i]+0.5, det_p[i]+0.3), fontsize=8,
                        fontweight="bold", color="#333",
                        arrowprops=dict(arrowstyle="->", color="#333", lw=1))
            break
    ax2.set_xlabel("Year"); ax2.set_ylabel("USD Trillions (Annual)")
    ax2.set_title("Figure 2: AI-Dollar Dual-Flow Decomposition\n(Prolonged Hormuz Closure)",
                  fontsize=10, fontweight="bold")
    ax2.legend(fontsize=8, loc="upper left", framealpha=0.7, edgecolor="none")
    ax2.set_xlim(2024, 2035); fig2.tight_layout(); save_fig(fig2, "figure2_dual_flow")

    # ─── FIGURE 3: CROSSOVER DISTRIBUTION ───
    fig3, axes3 = plt.subplots(1, 3, figsize=(7, 2.5), sharey=True)
    hatches = ["/", "\\", "x"]; grays = ["#444", "#777", "#aaa"]
    for idx, (sk, sn) in enumerate(SCENARIOS.items()):
        ax = axes3[idx]
        cy = results[sk]["crossover_years"]
        cv = cy[~np.isnan(cy)]
        if len(cv) > 0:
            bins = np.arange(2025.0, 2036.25, 0.25)
            ax.hist(cv, bins=bins, color=grays[idx], alpha=0.7, edgecolor="black",
                    linewidth=0.5, density=True, hatch=hatches[idx])
            p50 = np.percentile(cv, 50)
            ax.axvline(x=p50, color="black", linestyle="--", linewidth=1.5)
            ax.text(p50+0.2, ax.get_ylim()[1]*0.85, f"Median: {p50:.0f}",
                    fontsize=7, fontweight="bold")
            pct = len(cv)/len(cy)*100
            ax.set_title(f"{sn}\n({pct:.0f}% cross by 2035)", fontsize=7, fontweight="bold")
        ax.set_xlabel("Crossover Year", fontsize=8)
        if idx == 0: ax.set_ylabel("Density", fontsize=8)
        ax.set_xlim(2025, 2036); ax.tick_params(labelsize=7)
    fig3.suptitle("Figure 3: Crossover Year Distribution (N=10,000)",
                  fontsize=10, fontweight="bold", y=1.04)
    fig3.tight_layout(); save_fig(fig3, "figure3_distribution")

    # ─── FIGURE 4: TRANSITION VALLEY ───
    fig4, ax4 = plt.subplots(figsize=(7, 3.5))
    ax4r = ax4.twinx()
    quarters = np.arange(0, 48)
    ql = [f"{2024 + q // 4}Q{int((q % 4) + 1)}" for q in quarters]
    annual_quarters = np.array([(y - 2024) * 4 for y in YEARS])
    ei = np.interp(quarters, annual_quarters, np.array(det_e) * 100)
    hormuz_k = np.interp(quarters, annual_quarters, np.array(det_k))
    baseline_k = np.interp(quarters, annual_quarters, np.array(base_k))
    ai_idx = 100 * hormuz_k / baseline_k
    strain_ratio = ai_idx / ei
    ax4.plot(quarters, ei, color=C_PETRO_C, linewidth=1.8, label="Energy Cost Index")
    ax4r.plot(quarters, ai_idx, color=C_AI_C, linewidth=1.8,
              label="AI Infrastructure Index (Baseline=100)")
    ax4.axvline(x=8, color=C_ACCENT, linestyle="--", alpha=0.4)
    ax4.annotate("War Start\n2026Q1", xy=(8, max(ei)*0.92), fontsize=7, color=C_ACCENT, ha="center")
    ax4.axvline(x=24, color=C_AI_C, linestyle="--", alpha=0.3)
    ax4.annotate("SMR ~2030", xy=(24, max(ei)*0.92), fontsize=7, color=C_AI_C, ha="center")
    min_q = int(np.argmin(strain_ratio)); min_ratio = float(strain_ratio[min_q])
    ax4.axvspan(8, min_q, alpha=0.08, color=C_PETRO_C)
    ax4r.annotate(f"Max Divergence\n{ql[min_q]}", xy=(min_q, ai_idx[min_q]), fontsize=7,
                 fontweight="bold", color=C_ACCENT, xytext=(min_q+4, ai_idx[min_q]-8),
                 arrowprops=dict(arrowstyle="->", color=C_ACCENT, lw=0.8))
    ax4.set_xlabel("Quarter"); ax4.set_ylabel("Energy Cost Index (100 = Q1 2024)")
    ax4r.set_ylabel("AI Infrastructure Index (100 = Q1 2024)")
    ax4.set_title("Figure 4: Transition Valley (Prolonged Hormuz Closure)",
                  fontsize=10, fontweight="bold")
    h1, l1 = ax4.get_legend_handles_labels()
    h2, l2 = ax4r.get_legend_handles_labels()
    ax4.legend(h1 + h2, l1 + l2, fontsize=7, loc="upper left", framealpha=0.7, edgecolor="none")
    tp = list(range(0, 48, 4))
    ax4.set_xticks(tp); ax4.set_xticklabels([ql[i] for i in tp], rotation=45, fontsize=7)
    fig4.tight_layout(); save_fig(fig4, "figure4_valley")

    # ─── FIGURE 5: SENSITIVITY TORNADO ───
    fig5, ax5 = plt.subplots(figsize=(7, 3.5))
    params = {
        "AI CAGR ($\\pm$8pp)": ("ai_cagr", 0.27, 0.43),
        "USD Oil Decline ($\\pm$0.5pp/yr)": ("usd_decline", 0.010, 0.020),
        "Cross-border Share ($\\pm$5pp)": ("xb_share", -0.05, +0.05),
        "Energy Drag ($\\pm$20%)": ("energy_drag", 0.8, 1.2),
        "Oil Price ($\\pm$20%)": ("oil_price", -20, +20),
        "AI CAGR Low + Hormuz Long": ("interaction", None, None),
    }
    base_cross = find_crossover_deterministic("prolonged_hormuz", metric="gross")
    sensitivities, labels_sens = [], []
    for pn, (pk, lv, hv) in params.items():
        if pk == "ai_cagr":
            lc = find_crossover_deterministic("prolonged_hormuz", ai_cagr=lv)
            hc = find_crossover_deterministic("prolonged_hormuz", ai_cagr=hv)
        elif pk == "usd_decline":
            lc = find_crossover_deterministic("prolonged_hormuz", usd_decline=lv)
            hc = find_crossover_deterministic("prolonged_hormuz", usd_decline=hv)
        elif pk == "xb_share":
            lc = find_crossover_deterministic("prolonged_hormuz", xb_adjust=lv)
            hc = find_crossover_deterministic("prolonged_hormuz", xb_adjust=hv)
        elif pk == "energy_drag":
            lc = find_crossover_deterministic("prolonged_hormuz", energy_mult=lv)
            hc = find_crossover_deterministic("prolonged_hormuz", energy_mult=hv)
        elif pk == "oil_price":
            lc = find_crossover_deterministic("prolonged_hormuz", price_adjust=lv)
            hc = find_crossover_deterministic("prolonged_hormuz", price_adjust=hv)
        elif pk == "interaction":
            lc = find_crossover_deterministic("prolonged_hormuz", ai_cagr=0.27, energy_mult=1.2)
            hc = find_crossover_deterministic("prolonged_hormuz", ai_cagr=0.43, energy_mult=0.8)
        ld = lc - base_cross if np.isfinite(lc) else np.nan
        hd = hc - base_cross if np.isfinite(hc) else np.nan
        sensitivities.append((ld, hd)); labels_sens.append(pn)

    total_r = [abs(s[0] if np.isfinite(s[0]) else 99) + abs(s[1] if np.isfinite(s[1]) else 99)
               for s in sensitivities]
    si = np.argsort(total_r)
    for i, ix in enumerate(si):
        ld, hd = sensitivities[ix]
        lf, hf = np.isfinite(ld), np.isfinite(hd)
        if lf: ax5.barh(i, ld, color="#888", alpha=0.8, height=0.6, edgecolor="black", linewidth=0.5,
                         label="Adverse" if i==len(si)-1 else "")
        if hf: ax5.barh(i, hd, color="#ccc", alpha=0.8, height=0.6, edgecolor="black", linewidth=0.5,
                         label="Favorable" if i==len(si)-1 else "")
        if lf and abs(ld)>0.01: ax5.text(ld-0.05, i, f"{ld:+.1f}", va="center", ha="right", fontsize=7)
        if hf and abs(hd)>0.01: ax5.text(hd+0.05, i, f"{hd:+.1f}", va="center", ha="left", fontsize=7)
    ax5.set_yticks(range(len(labels_sens)))
    ax5.set_yticklabels([labels_sens[ix] for ix in si], fontsize=8)
    ax5.axvline(x=0, color="black", linewidth=1)
    ax5.set_xlabel("Change in Crossover Year (years)")
    ax5.annotate(f"Base: {base_cross:.1f}", xy=(0, -0.8), fontsize=8, fontweight="bold", ha="center")
    ax5.legend(fontsize=7, loc="lower right", framealpha=0.7, edgecolor="none")
    ax5.set_title("Figure 5: Sensitivity Tornado (Prolonged Hormuz Closure)",
                  fontsize=10, fontweight="bold")
    fig5.tight_layout(); save_fig(fig5, "figure5_sensitivity")

    # ─── FIGURE 6: HHI BAR CHART ───
    fig6, ax6 = plt.subplots(figsize=(7, 3.5))
    names = list(HHI_DATA.keys())
    vals = [HHI_DATA[n]["hhi"] for n in names]
    colors6 = ["#aaa", "#666", "#444", "#222"]
    hatches6 = ["", "//", "\\\\", "xx"]
    bars = ax6.barh(range(len(names)), vals, color=colors6, edgecolor="black", linewidth=0.8, height=0.6)
    for b, h in zip(bars, hatches6): b.set_hatch(h)
    ax6.axvline(x=1500, color=C_ACCENT, linestyle="--", linewidth=1, alpha=0.6)
    ax6.axvline(x=2500, color=C_ACCENT, linestyle="-", linewidth=1, alpha=0.6)
    ax6.text(1500, len(names)-0.3, "  Moderate\n  (1500)", fontsize=6, color=C_ACCENT, va="top")
    ax6.text(2500, len(names)-0.3, "  Highly Conc.\n  (2500)", fontsize=6, color=C_ACCENT, va="top")
    for i, (n, v) in enumerate(zip(names, vals)):
        ax6.text(v+50, i, f"{v:,.0f}", va="center", fontsize=8, fontweight="bold")
    ax6.set_yticks(range(len(names))); ax6.set_yticklabels(names, fontsize=9)
    ax6.set_xlabel("Herfindahl-Hirschman Index (HHI)")
    ax6.set_title("Figure 6: Market Concentration -- Country-Level\n(Oil vs. AI Supply Chain)",
                  fontsize=10, fontweight="bold")
    ax6.set_xlim(0, max(vals)*1.2); fig6.tight_layout(); save_fig(fig6, "figure6_hhi")

    # ─── FIGURE 7: 1970s BACKTEST ───
    print("  Running 1970s backtest...")
    yrs70, mw70, mo70, or70 = petrodollar_backtest_1970s()
    fig7, (a7a, a7b) = plt.subplots(1, 2, figsize=(7, 3))
    a7a.bar(yrs70, or70, color="#ccc", edgecolor="black", linewidth=0.5, width=0.7,
            label="OPEC Gross Revenue", zorder=1)
    a7a.bar(yrs70, mo70, color="#888", edgecolor="black", linewidth=0.5, width=0.5,
            label="Model: OPEC USD Flow", zorder=2)
    a7a.set_xlabel("Year"); a7a.set_ylabel("USD Billions")
    a7a.set_title("OPEC: Model vs. Benchmark", fontsize=9, fontweight="bold")
    a7a.legend(fontsize=5); a7a.tick_params(labelsize=7)
    a7a.axvline(x=1973.5, color=C_ACCENT, linestyle="--", alpha=0.4)
    a7a.annotate("Embargo", xy=(1973.5, max(or70)*0.8), fontsize=6, color=C_ACCENT, ha="center")
    a7b.bar(yrs70, mw70, color="#555", edgecolor="black", linewidth=0.5, width=0.7,
            label="Model: World USD Oil Flow")
    a7b.set_xlabel("Year"); a7b.set_ylabel("USD Billions")
    a7b.set_title("World Total", fontsize=9, fontweight="bold")
    a7b.legend(fontsize=5); a7b.tick_params(labelsize=7)
    fig7.suptitle("Figure 7: 1970s Backtesting", fontsize=10, fontweight="bold", y=1.04)
    fig7.tight_layout(); save_fig(fig7, "figure7_backtest_1970s")

    # ─── FIGURE 8: MC CONVERGENCE ───
    print("  Running MC convergence diagnostics...")
    nv, cm, cp10, cp90 = mc_convergence_diagnostic("prolonged_hormuz")
    fig8, ax8 = plt.subplots(figsize=(3.5, 3))
    ax8.plot(nv, cm, "ko-", markersize=5, linewidth=1.5, label="Median")
    ax8.fill_between(nv, cp10, cp90, alpha=0.15, color="#888", label="P10-P90")
    ax8.set_xlabel("N"); ax8.set_ylabel("Crossover Year"); ax8.set_xscale("log")
    ax8.set_xticks(list(nv)); ax8.set_xticklabels([str(n) for n in nv], fontsize=7)
    ax8.set_title("Figure 8: MC Convergence", fontsize=9, fontweight="bold")
    ax8.legend(fontsize=6); fig8.tight_layout(); save_fig(fig8, "figure8_mc_convergence")

    # ─── FIGURE 9: INELASTICITY PARADOX ───
    fig9, ax9 = plt.subplots(figsize=(7, 3.5))
    pb = [petrodollar_flow(y, "baseline") for y in YEARS]
    ph = [petrodollar_flow(y, "prolonged_hormuz") for y in YEARS]
    ax9.plot(YEARS, pb, color="#888", linewidth=1.8, linestyle="--", label="Petrodollar (Baseline)")
    ax9.plot(YEARS, ph, color=C_PETRO_C, linewidth=2, label="Petrodollar (Prolonged Hormuz)")
    # Shade bump
    bump_start = None
    for i in range(len(YEARS)):
        if ph[i] > pb[i]:
            bump_start = i; break
    if bump_start is not None:
        bump_end = len(YEARS) - 1
        for i in range(bump_start, len(YEARS)):
            if ph[i] < pb[i]: bump_end = i; break
        ax9.fill_between(YEARS[bump_start:bump_end+1], pb[bump_start:bump_end+1],
                          ph[bump_start:bump_end+1], alpha=0.2, color=C_PETRO_C,
                          label="Inelasticity premium")
    # AI ref — two-pass (consistent with compute_trajectory)
    ar = []
    delta_k = A["ai"]["depreciation_rate"]
    K_ref = A["ai"]["initial_capital_2024"]
    for y in YEARS:
        e = energy_cost_index(y, "prolonged_hormuz")
        _, _, _, cg = ai_dollar_flow(y, "prolonged_hormuz", energy_cost_val=e, capital_stock=None)
        K_ref = K_ref * (1 - delta_k) + cg * A["ai"]["it_load_share"]
        a, _, _, _ = ai_dollar_flow(y, "prolonged_hormuz", energy_cost_val=e, capital_stock=K_ref)
        ar.append(a)
    ax9.plot(YEARS, ar, color=C_AI_C, linewidth=1.8, linestyle="-.", label="AI-Dollar")
    peak_i = np.argmax(ph)
    ax9.annotate("Inelasticity peak", xy=(YEARS[peak_i], ph[peak_i]),
                 xytext=(YEARS[peak_i]+2, ph[peak_i]+0.15), fontsize=7, fontweight="bold",
                 color=C_ACCENT, arrowprops=dict(arrowstyle="->", color=C_ACCENT, lw=0.8))
    ax9.set_xlabel("Year"); ax9.set_ylabel("USD Trillions (Annual)")
    ax9.set_title("Figure 9: The Inelasticity Paradox\n(Endogenous Pricing)",
                  fontsize=10, fontweight="bold")
    ax9.legend(fontsize=7, loc="upper left", framealpha=0.7, edgecolor="none")
    ax9.set_xlim(2024, 2035); fig9.tight_layout(); save_fig(fig9, "figure9_inelasticity")

    # ─── SUMMARY ───
    print("\n" + "=" * 60)
    print("SUMMARY RESULTS -- v0.4")
    print("=" * 60)
    print("\nCROSSOVER YEAR ESTIMATES (P10 / P50 / P90)")
    for sk, sn in SCENARIOS.items():
        cy = results[sk]["crossover_years"]
        cv = cy[~np.isnan(cy)]
        if len(cv) > 0:
            print(f"  {sn:40s}: {np.percentile(cv,10):.0f} / {np.percentile(cv,50):.0f} / "
                  f"{np.percentile(cv,90):.0f}  ({len(cv)/len(cy)*100:.0f}% cross)")
    print("\nDIRECTIONAL FOREIGN-DEMAND CROSSOVER (P10 / P50 / P90)")
    for sk, sn in SCENARIOS.items():
        cy = results[sk]["directional_crossover_years"]
        cv = cy[~np.isnan(cy)]
        if len(cv) > 0:
            print(f"  {sn:40s}: {np.percentile(cv,10):.0f} / {np.percentile(cv,50):.0f} / "
                  f"{np.percentile(cv,90):.0f}  ({len(cv)/len(cy)*100:.0f}% cross)")
        else:
            print(f"  {sn:40s}: no crossover by 2035")
    print(f"\nDeterministic gross crossover (prolonged_hormuz): {base_cross:.1f}")
    dir_cross = find_crossover_deterministic("prolonged_hormuz", metric="foreign_demand")
    print(f"Deterministic foreign-demand crossover (prolonged_hormuz): {dir_cross:.1f}"
          if np.isfinite(dir_cross) else
          "Deterministic foreign-demand crossover (prolonged_hormuz): no crossover by 2035")
    print(f"\nHHI: Oil={HHI_DATA['Global Oil Production']['hhi']:.0f}  "
          f"Chip={HHI_DATA['AI Chip Design (Country)']['hhi']:.0f}  "
          f"HBM={HHI_DATA['HBM Memory (Country)']['hhi']:.0f}  "
          f"Foundry={HHI_DATA['Advanced Foundry (Country)']['hhi']:.0f}")
    print(f"\n1970s: OPEC model {mo70[-1]/mo70[0]:.0f}x, revenue {or70[-1]/or70[0]:.0f}x, "
          f"ratio@1980 {mo70[10]/or70[10]:.0%}")
    print(f"\nMC Convergence: {[f'N={n}:{m:.1f}' for n,m in zip(nv, cm)]}")

    # ─── STRICT BOP ROBUSTNESS CHECK ───
    print("\n--- Strict BOP Tradability Robustness Check ---")
    print("(OpEx xb = 12.5%, CapEx with IT Load Discount already applied)")
    for sc in VALID_SCENARIOS:
        # Extreme: OpEx cross-border share at 12.5% (avg of 10-15%)
        strict_cross = find_crossover_deterministic(sc, xb_adjust=-0.175, metric="gross")
        strict_dir_cross = find_crossover_deterministic(
            sc, xb_adjust=-0.175, metric="foreign_demand")
        # -0.175 shifts opex_xb from 0.30 to 0.125, capex_xb from 0.55 to 0.375
        print(f"  {SCENARIOS[sc]:40s}: crossover = {strict_cross:.1f}"
              if np.isfinite(strict_cross) else
              f"  {SCENARIOS[sc]:40s}: no crossover by 2035")
        print(f"    foreign-demand crossover = {strict_dir_cross:.1f}"
              if np.isfinite(strict_dir_cross) else
              "    foreign-demand crossover = no crossover by 2035")

    # ─── DATA EXPORT ───
    print("\nExporting raw data...")
    DATA_DIR = os.path.join(OUTPUT_DIR, "data")
    os.makedirs(DATA_DIR, exist_ok=True)

    for sk in SCENARIOS:
        res = results[sk]
        df = pd.DataFrame({"year": YEARS})
        for lbl, arr in [("petro", res["petro"]), ("ai", res["ai"]),
                         ("ai_foreign_demand", res["ai_foreign_demand"]),
                         ("ai_us_outbound", res["ai_us_outbound"])]:
            for pct in [10, 25, 50, 75, 90]:
                df[f"{lbl}_P{pct}"] = np.percentile(arr, pct, axis=0)
        df.to_csv(os.path.join(DATA_DIR, f"fig1_crossover_{sk}.csv"), index=False)

    pd.DataFrame({"year": YEARS, "petrodollar_T": det_p, "ai_total_T": det_a,
                   "ai_capex_T": det_c, "ai_opex_T": det_o,
                   "ai_foreign_demand_T": det_fd, "us_outbound_hardware_T": det_out,
                   "foreign_capex_demand_T": det_fc, "foreign_opex_demand_T": det_fo,
                   "ai_net_capture_T": det_net}).to_csv(
        os.path.join(DATA_DIR, "fig2_dual_flow.csv"), index=False)

    for sk in SCENARIOS:
        pd.DataFrame({
            "gross_crossover_year": results[sk]["crossover_years"],
            "foreign_demand_crossover_year": results[sk]["directional_crossover_years"],
        }).to_csv(
            os.path.join(DATA_DIR, f"fig3_crossover_years_{sk}.csv"), index=False)

    pd.DataFrame({"quarter": list(quarters), "label": ql, "energy": ei,
                   "ai_infrastructure": ai_idx, "strain_ratio": strain_ratio}).to_csv(
        os.path.join(DATA_DIR, "fig4_transition_valley.csv"), index=False)

    rows5 = []
    for i, ix in enumerate(si):
        ld, hd = sensitivities[ix]
        rows5.append({"parameter": labels_sens[ix], "base": base_cross,
                       "adverse_delta": ld, "favorable_delta": hd})
    pd.DataFrame(rows5).to_csv(os.path.join(DATA_DIR, "fig5_sensitivity.csv"), index=False)

    rows6 = []
    for nm, d in HHI_DATA.items():
        for player, share in zip(d["labels"], d["shares"]):
            rows6.append({"market": nm, "hhi": d["hhi"], "player": player, "share": share})
    pd.DataFrame(rows6).to_csv(os.path.join(DATA_DIR, "fig6_hhi.csv"), index=False)

    pd.DataFrame({"year": yrs70, "model_world_bn": mw70, "model_opec_bn": mo70,
                   "opec_revenue_bn": or70}).to_csv(
        os.path.join(DATA_DIR, "fig7_backtest_1970s.csv"), index=False)

    pd.DataFrame({"n": list(nv), "median": cm, "p10": cp10, "p90": cp90}).to_csv(
        os.path.join(DATA_DIR, "fig8_mc_convergence.csv"), index=False)

    pd.DataFrame({"year": YEARS, "petro_baseline_T": pb, "petro_hormuz_T": ph,
                   "ai_hormuz_T": ar}).to_csv(
        os.path.join(DATA_DIR, "fig9_inelasticity.csv"), index=False)

    params_out = {
        "model_version": "0.4",
        "data_anchors": {k: {kk: float(vv) if isinstance(vv, (int, float)) else vv
                             for kk, vv in v.items()} for k, v in DATA_ANCHORS.items()},
        "hhi": {n: {"hhi": d["hhi"], "shares": dict(zip(d["labels"],
                [float(s) for s in d["shares"]]))} for n, d in HHI_DATA.items()},
        "results_summary": {},
    }
    for sk, sn in SCENARIOS.items():
        cy = results[sk]["crossover_years"]
        cv = cy[~np.isnan(cy)]
        dcy = results[sk]["directional_crossover_years"]
        dcv = dcy[~np.isnan(dcy)]
        if len(cv) > 0:
            params_out["results_summary"][sk] = {
                "name": sn, "p10": float(np.percentile(cv, 10)),
                "p50": float(np.percentile(cv, 50)),
                "p90": float(np.percentile(cv, 90)),
                "pct_cross": float(len(cv)/len(cy)*100),
                "directional_p10": float(np.percentile(dcv, 10)) if len(dcv) > 0 else None,
                "directional_p50": float(np.percentile(dcv, 50)) if len(dcv) > 0 else None,
                "directional_p90": float(np.percentile(dcv, 90)) if len(dcv) > 0 else None,
                "directional_pct_cross": float(len(dcv)/len(dcy)*100)}
        else:
            params_out["results_summary"][sk] = {
                "name": sn, "p10": None, "p50": None, "p90": None, "pct_cross": 0.0,
                "directional_p10": float(np.percentile(dcv, 10)) if len(dcv) > 0 else None,
                "directional_p50": float(np.percentile(dcv, 50)) if len(dcv) > 0 else None,
                "directional_p90": float(np.percentile(dcv, 90)) if len(dcv) > 0 else None,
                "directional_pct_cross": float(len(dcv)/len(dcy)*100)}
    with open(os.path.join(DATA_DIR, "model_parameters.json"), "w") as f:
        json.dump(params_out, f, indent=2)

    print(f"All data saved to: {DATA_DIR}/")
    print(f"All figures saved to: {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
