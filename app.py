"""
Rabobank Finance & Risk Track | Case End Selection Day
Interactive companion to the pitch by Yasemin Efe.

Simplified, illustrative model anchored to Rabobank's public H1 2026 figures.
Not Rabobank's internal methodology.
"""

import streamlit as st
import plotly.graph_objects as go

# ---------------------------------------------------------------------------
# Brand palette (Rabobank inspired)
# ---------------------------------------------------------------------------
BLUE = "#000099"
ORANGE = "#FD6400"
LIGHT_BLUE = "#E6E6F5"
SOFT_BG = "#F5F6FB"
GREEN = "#2E8B57"
RED = "#C8102E"
GREY = "#6B6B80"

st.set_page_config(
    page_title="Rabobank Risk & Finance Case | Yasemin Efe",
    page_icon="🟧",
    layout="wide",
)

st.markdown(
    f"""
    <style>
    html, body, [class*="css"] {{ font-family: "Inter", "Helvetica Neue", Arial, sans-serif; }}
    .block-container {{ padding-top: 1.2rem; max-width: 1250px; }}
    .rabo-banner {{
        background: {BLUE}; color: white; padding: 22px 28px; border-radius: 14px;
        border-bottom: 6px solid {ORANGE}; margin-bottom: 18px;
    }}
    .rabo-banner h1 {{ color: white; font-size: 1.9rem; margin: 0 0 4px 0; font-weight: 700; }}
    .rabo-banner p {{ color: #DADAF5; margin: 0; font-size: 1rem; }}
    .rabo-banner .tag {{ color: {ORANGE}; font-weight: 700; }}
    .kpi {{
        background: white; border: 1px solid {LIGHT_BLUE}; border-left: 6px solid {BLUE};
        border-radius: 12px; padding: 14px 16px; height: 100%;
    }}
    .kpi .label {{ color: {GREY}; font-size: 0.82rem; text-transform: uppercase; letter-spacing: .04em; }}
    .kpi .value {{ color: {BLUE}; font-size: 1.5rem; font-weight: 700; line-height: 1.2; }}
    .kpi .sub {{ color: {GREY}; font-size: 0.85rem; }}
    .kpi.good {{ border-left-color: {GREEN}; }} .kpi.good .value {{ color: {GREEN}; }}
    .kpi.bad {{ border-left-color: {RED}; }} .kpi.bad .value {{ color: {RED}; }}
    .kpi.warn {{ border-left-color: {ORANGE}; }} .kpi.warn .value {{ color: {ORANGE}; }}
    .card {{
        background: {SOFT_BG}; border-radius: 12px; padding: 16px 18px; margin-bottom: 10px;
        border: 1px solid {LIGHT_BLUE};
    }}
    .card h4 {{ color: {BLUE}; margin: 0 0 6px 0; }}
    .chain {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: stretch; margin: 6px 0 14px 0; }}
    .step {{
        flex: 1 1 150px; background: white; border: 2px solid {BLUE}; border-radius: 10px;
        padding: 10px 12px; color: {BLUE}; font-weight: 600; font-size: 0.92rem; text-align: center;
    }}
    .step.end {{ background: {BLUE}; color: white; }}
    .arrow {{ color: {ORANGE}; font-size: 1.6rem; font-weight: 700; align-self: center; }}
    .pill {{
        display: inline-block; background: {ORANGE}; color: white; border-radius: 999px;
        padding: 2px 12px; font-size: 0.8rem; font-weight: 700; margin-bottom: 6px;
    }}
    div[data-testid="stTabs"] [role="tablist"] {{ gap: 8px; border-bottom: 2px solid {LIGHT_BLUE}; }}
    div[data-testid="stTabs"] [role="tab"] {{
        background: {SOFT_BG} !important; border-radius: 10px 10px 0 0 !important;
        padding: 10px 22px !important; height: auto !important; color: {BLUE} !important;
    }}
    div[data-testid="stTabs"] [role="tab"] p {{ font-size: 1rem !important; font-weight: 600 !important; }}
    div[data-testid="stTabs"] [role="tab"][aria-selected="true"] {{ background: {BLUE} !important; }}
    div[data-testid="stTabs"] [role="tab"][aria-selected="true"] p {{ color: white !important; }}
    div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {{ background: {ORANGE} !important; }}
    div.stButton > button {{
        border: 2px solid {BLUE}; color: {BLUE}; background: white; border-radius: 999px;
        font-weight: 600; width: 100%;
    }}
    div.stButton > button:hover {{ background: {ORANGE}; border-color: {ORANGE}; color: white; }}
    .foot {{ color: {GREY}; font-size: 0.8rem; margin-top: 18px; }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Anchors from public Rabobank figures (H1 2026 unless stated)
# ---------------------------------------------------------------------------
CET1_RATIO_0 = 20.2          # % June 2026
REQ_CET1 = 11.2              # % overall CET1 requirement from 1 Jan 2026
AMBITION_CET1 = 14.0         # % Rabobank's own CET1 ambition (at least 14%)
NET_PROFIT_ANNUAL = 5.4      # EUR bn, H1 2026 net profit of 2.694bn annualised
ROE_0 = 9.5                  # % H1 2026
H1_IMPAIRMENTS = 0.562       # EUR bn, H1 2026 impairment charges
WR_LOANS = 142.7             # EUR bn, Wholesale & Rural loans June 2026
FA_SHARE = 0.59              # Food & Agri share of W&R lending (FY 2025)


def kpi(label, value, sub="", tone=""):
    st.markdown(
        f'<div class="kpi {tone}"><div class="label">{label}</div>'
        f'<div class="value">{value}</div><div class="sub">{sub}</div></div>',
        unsafe_allow_html=True,
    )


def base_layout(fig, height=360):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=40, b=10),
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter, Helvetica Neue, Arial", color=BLUE, size=13),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
    )
    fig.update_yaxes(gridcolor="#ECECF4", zeroline=False)
    fig.update_xaxes(showgrid=False)
    return fig


# ---------------------------------------------------------------------------
# Sidebar: balance sheet anchors (kept out of the way while presenting)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"<h3 style='color:{BLUE}'>Model anchors</h3>", unsafe_allow_html=True)
    st.caption("Starting point of the bank. Public figures where available, approximations where not.")
    RWA_0 = st.number_input("Risk weighted assets, June 2026 (EUR bn, approx.)", 150.0, 350.0, 230.0, 5.0)
    EQUITY_0 = st.number_input("Equity base for RoE (EUR bn, approx.)", 30.0, 90.0, 57.0, 1.0)
    RETENTION = st.slider("Share of profit retained (%)", 50, 100, 70, help="After certificate distributions, AT1 coupons and cooperative contributions.") / 100
    st.markdown("---")
    st.caption(
        f"CET1 capital implied: EUR {CET1_RATIO_0 / 100 * RWA_0:.1f}bn "
        f"({CET1_RATIO_0}% × EUR {RWA_0:.0f}bn RWA)."
    )

CET1_CAP_0 = CET1_RATIO_0 / 100 * RWA_0

# ---------------------------------------------------------------------------
# Banner
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="rabo-banner">
      <h1>Navigating risk, growing responsibly</h1>
      <p>Rabobank Finance &amp; Risk Track · Case End Selection Day · Yasemin Efe</p>
      <p class="tag">Growing a better world together</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_overview, tab_q1, tab_q2, tab_method = st.tabs(
    ["Overview", "Q1 · Strategic risk", "Q2 · Sustainable lending", "Methodology"]
)

# ===========================================================================
# OVERVIEW
# ===========================================================================
with tab_overview:
    st.markdown(f"<h3 style='color:{BLUE}'>Where Rabobank stands, H1 2026</h3>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi("Net profit", "EUR 2,694m", "Flat versus H1 2025")
    with c2:
        kpi("Impairment charges", "EUR 562m", "Up from EUR 136m", "warn")
    with c3:
        kpi("CET1 ratio", "20.2%", f"Requirement {REQ_CET1}%, ambition ≥{AMBITION_CET1:.0f}%", "good")
    with c4:
        kpi("Return on equity", "9.5%", "Cost/income ratio 50.2%")

    st.write("")
    a, b = st.columns(2)
    with a:
        st.markdown(
            f"""<div class="card"><span class="pill">Question 1</span>
            <h4>Strategic risk: Economical &amp; geopolitical</h4>
            For a bank where 59% of Wholesale &amp; Rural lending is Food &amp; Agri, geopolitics travels
            through energy, fertiliser and trade routes into client margins. It shows up in
            <b>Credit Risk</b> (financial) and <b>Financial Economic Crime</b> (non financial).
            </div>""",
            unsafe_allow_html=True,
        )
    with b:
        st.markdown(
            f"""<div class="card"><span class="pill">Question 2</span>
            <h4>Growing sustainable lending, as CFO</h4>
            We map the strategic, financial and non financial risks of the expansion, then test it through the
            three CFO roles: <b>Internal Performance Management</b> (priced right), <b>Balance Sheet Management</b>
            (funded right) and <b>External Accountability &amp; Stakeholder Management</b> (reported right).
            </div>""",
            unsafe_allow_html=True,
        )

# ===========================================================================
# Q1: GEOPOLITICAL SHOCK TO THE FOOD & AGRI BOOK
# ===========================================================================
with tab_q1:
    st.markdown(
        f"<h3 style='color:{BLUE}'>Q1 · Strategic risk: Economical &amp; geopolitical</h3>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "**Thesis:** geopolitics is not abstract for Rabobank. It reaches the bank through its Food & Agri "
        "clients, and it is already visible in the H1 2026 numbers."
    )
    st.markdown(
        """
        <div class="chain">
          <div class="step">Conflict &amp; trade disruption</div><div class="arrow">›</div>
          <div class="step">Energy &amp; fertiliser prices up</div><div class="arrow">›</div>
          <div class="step">Farm &amp; processor margins squeezed</div><div class="arrow">›</div>
          <div class="step">Higher PD, lower collateral values</div><div class="arrow">›</div>
          <div class="step end">Provisions ↑ · RWA ↑ · CET1 &amp; RoE ↓</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"<span class='pill'>Financial risk</span> <b style='color:{BLUE}'>Credit Risk: stress test on the Food &amp; Agri book</b>",
                unsafe_allow_html=True)

    left, right = st.columns([1, 2])
    with left:
        shock = st.slider("Input cost shock: energy & fertiliser (%)", 0, 60, 30, 5)
        elasticity = st.slider("PD sensitivity to the shock", 0.5, 3.0, 2.0, 0.25,
                               help="How strongly default probability reacts to the cost shock.")
        coll_drop = st.slider("Fall in collateral values: land, stock (%)", 0, 30, 10, 5)
        exposure = st.number_input("Food & Agri exposure (EUR bn)", 20.0, 150.0,
                                   round(WR_LOANS * FA_SHARE, 1), 1.0,
                                   help="59% of EUR 142.7bn Wholesale & Rural loans.")

    PD_B, LGD_B, RW_B, LIFETIME, TAX = 1.2, 25.0, 70.0, 2.5, 0.25
    pd_s = PD_B * (1 + elasticity * shock / 100)
    lgd_s = LGD_B + 0.5 * coll_drop
    el_b = PD_B / 100 * LGD_B / 100
    el_s = pd_s / 100 * lgd_s / 100
    extra_prov = exposure * (el_s - el_b) * LIFETIME                     # EUR bn
    rw_mult = (pd_s / PD_B) ** 0.5 * (1 + 0.5 * (lgd_s / LGD_B - 1))
    rwa_base_fa = exposure * RW_B / 100
    extra_rwa = rwa_base_fa * (rw_mult - 1)                              # EUR bn
    cet1_after = CET1_CAP_0 - extra_prov * (1 - TAX)
    rwa_after = RWA_0 + extra_rwa
    ratio_after = cet1_after / rwa_after * 100
    profit_after = NET_PROFIT_ANNUAL - extra_prov * (1 - TAX)
    roe_after = profit_after / EQUITY_0 * 100

    with right:
        k1, k2, k3 = st.columns(3)
        with k1:
            kpi("Extra provisions", f"€{extra_prov * 1000:,.0f}m",
                f"{extra_prov / H1_IMPAIRMENTS:.1f}× the H1 2026 charge", "warn")
        with k2:
            tone = "good" if ratio_after >= AMBITION_CET1 else ("warn" if ratio_after >= REQ_CET1 else "bad")
            kpi("CET1 ratio after shock", f"{ratio_after:.1f}%",
                f"{(ratio_after - CET1_RATIO_0) * 100:+.0f} bps versus 20.2%", tone)
        with k3:
            kpi("RoE after shock", f"{roe_after:.1f}%", f"{roe_after - ROE_0:+.1f} pts versus 9.5%",
                "warn" if roe_after < ROE_0 else "")

        prov_effect = -(extra_prov * (1 - TAX)) / RWA_0 * 100
        rwa_effect = ratio_after - CET1_RATIO_0 - prov_effect
        fig = go.Figure(go.Waterfall(
            orientation="v",
            measure=["absolute", "relative", "relative", "total"],
            x=["Today", "Provisions", "RWA inflation", "After shock"],
            y=[CET1_RATIO_0, prov_effect, rwa_effect, 0],
            text=[f"{CET1_RATIO_0:.1f}%", f"{prov_effect:+.2f}", f"{rwa_effect:+.2f}", f"{ratio_after:.1f}%"],
            textposition="outside",
            connector=dict(line=dict(color=LIGHT_BLUE)),
            decreasing=dict(marker=dict(color=ORANGE)),
            increasing=dict(marker=dict(color=GREEN)),
            totals=dict(marker=dict(color=BLUE)),
        ))
        fig.add_hline(y=AMBITION_CET1, line_dash="dot", line_color=GREY,
                      annotation_text=f"Own ambition {AMBITION_CET1:.0f}%", annotation_position="right")
        fig.add_hline(y=REQ_CET1, line_dash="dash", line_color=RED,
                      annotation_text=f"Requirement {REQ_CET1}%", annotation_position="right")
        fig.update_yaxes(range=[8, 22], title="CET1 ratio (%)")
        fig.update_layout(title="What the shock does to CET1")
        base_layout(fig).update_layout(margin=dict(l=10, r=130, t=40, b=10))
        st.plotly_chart(fig, width="stretch")

    st.info(
        f"Insight: a {shock}% input cost shock adds roughly EUR {extra_prov * 1000:,.0f}m of provisions, but most of "
        f"the capital hit comes from **RWA inflation**, not losses. Clients become riskier before they default. "
        f"Rabobank's buffer absorbs it, so the real cost is profitability: RoE falls to about {roe_after:.1f}%."
    )

    st.markdown(f"<span class='pill'>Non financial risk</span> <b style='color:{BLUE}'>Financial Economic Crime: sanctions</b>",
                unsafe_allow_html=True)
    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("<div class='card'><h4>How it is hit</h4>Fast moving sanctions lists, rerouted trade flows and "
                    "transshipment through third countries. Trade &amp; commodity finance is where sanctioned goods, "
                    "parties or vessels can slip in.</div>", unsafe_allow_html=True)
    with f2:
        st.markdown("<div class='card'><h4>Impact on financial health</h4>Fines and remediation costs, business "
                    "restrictions, and reputational damage that can raise funding costs for a bank whose strength "
                    "is trust.</div>", unsafe_allow_html=True)
    with f3:
        st.markdown("<div class='card'><h4>How we manage it</h4>Real time screening, trade based money laundering "
                    "red flags, vessel and route tracking on commodity deals, clear escalation to the FEC domain.</div>",
                    unsafe_allow_html=True)

# ===========================================================================
# Q2: SUSTAINABLE LENDING EXPANSION, THROUGH THE THREE CFO LENSES
# ===========================================================================
PRESETS = {
    "base": dict(g_growth=10, g_discount=0, g_pdmult=1.0, g_srt=0, g_greenium=5, g_carbon=0,
                 g_floor=True, g_hedge=50, g_verified=90),
    "under": dict(g_growth=10, g_discount=50, g_pdmult=1.5, g_srt=0, g_greenium=5, g_carbon=0,
                  g_floor=True, g_hedge=0, g_verified=60),
    "managed": dict(g_growth=10, g_discount=20, g_pdmult=1.5, g_srt=30, g_greenium=5, g_carbon=0,
                    g_floor=True, g_hedge=80, g_verified=95),
}


def apply_preset(name):
    for k, v in PRESETS[name].items():
        st.session_state[k] = v


for k, v in PRESETS["base"].items():
    st.session_state.setdefault(k, v)


def risk_card(dimension, colour, items):
    rows = ""
    for name, why, lens, quantified in items:
        badge = f"<span class='lens'>{lens}</span>"
        q = "<span class='quant'>◆ in simulator</span>" if quantified else ""
        rows += (f"<div class='risk'><div class='rname'>{name} {badge} {q}</div>"
                 f"<div class='rwhy'>{why}</div></div>")
    return (f"<div class='rcol' style='border-top:6px solid {colour}'>"
            f"<div class='rdim' style='color:{colour}'>{dimension}</div>{rows}</div>")


with tab_q2:
    st.markdown(
        f"""
        <style>
        .rcol {{ background:{SOFT_BG}; border-radius:12px; padding:14px 16px; height:100%;
                 border:1px solid {LIGHT_BLUE}; }}
        .rdim {{ font-weight:800; font-size:1.05rem; margin-bottom:8px; }}
        .risk {{ background:white; border-radius:10px; padding:9px 11px; margin-bottom:8px;
                 border:1px solid {LIGHT_BLUE}; }}
        .rname {{ color:{BLUE}; font-weight:700; font-size:0.95rem; }}
        .rwhy {{ color:#33334d; font-size:0.86rem; margin-top:3px; }}
        .lens {{ background:{BLUE}; color:white; border-radius:6px; padding:1px 6px; font-size:0.7rem;
                 font-weight:700; margin-left:4px; }}
        .quant {{ color:{ORANGE}; font-size:0.72rem; font-weight:700; margin-left:4px; }}
        .score {{ border-radius:12px; padding:12px 14px; color:white; font-weight:700; text-align:center; }}
        div[data-testid="stTabs"] div[data-testid="stTabs"] [role="tab"] {{ padding: 8px 14px !important; }}
        div[data-testid="stTabs"] div[data-testid="stTabs"] [role="tab"] p {{ font-size: 0.92rem !important; }}
        .score small {{ display:block; font-weight:500; opacity:.9; margin-top:2px; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(f"<h3 style='color:{BLUE}'>Q2 · Expanding the sustainable lending portfolio</h3>",
                unsafe_allow_html=True)
    st.markdown(
        "Rabobank plans to grow its sustainable lending book significantly over three years. "
        "**Step 1:** which risks come with that expansion? **Step 2:** how does the CFO domain make sure "
        "they are managed, through its three roles?"
    )

    # ---------------- STEP 1: RISK MAP (risk names taken from the case slides) ----------------
    st.markdown(f"<span class='pill'>Step 1</span> <b style='color:{BLUE}'>Risk map, using Rabobank's own risk taxonomy</b>",
                unsafe_allow_html=True)
    st.caption("Lens tags show which CFO role manages each risk: IPM = Internal Performance Management, "
               "BSM = Balance Sheet Management, EASM = External Accountability & Stakeholder Management. "
               "Strategic risks drive the financial and non financial ones.")
    r1, r2, r3 = st.columns(3)
    with r1:
        st.markdown(risk_card("Strategic risks", ORANGE, [
            ("Climate-related and ESG",
             "Transition pace and policy can shift: nitrogen rules, subsidies and energy policy decide whether "
             "green projects stay viable.", "IPM", False),
            ("Societal and regulations",
             "CSRD, EU Taxonomy and ECB climate expectations keep tightening what may be called sustainable.",
             "EASM", False),
            ("Economical & geopolitical",
             "Energy and power prices drive renewable cash flows; every bank chases the same green assets, "
             "so margins compress.", "IPM", False),
        ]), unsafe_allow_html=True)
    with r2:
        st.markdown(risk_card("Financial risks", BLUE, [
            ("Credit Risk",
             "New farm models and renewables have little loss history; growth concentrates in the same agri "
             "regions as Q1.", "IPM · BSM", True),
            ("Business risk",
             "Green discounts and competition lower margins and can dilute the 9.5% RoE.", "IPM", True),
            ("Interest Rate & Credit Spread Risk in the banking book",
             "Solar, wind and farm loans often carry 10 to 20 year fixed rates, funded by short dated deposits.",
             "BSM", True),
            ("Liquidity Risk",
             "Long tenor assets and reliance on green bond markets for part of the funding.", "BSM", True),
        ]), unsafe_allow_html=True)
    with r3:
        st.markdown(risk_card("Non financial risks", RED, [
            ("Reputational risk & Conduct",
             "A loan labelled green that does not meet the criteria means greenwashing claims and supervisor "
             "attention.", "EASM", True),
            ("Data management",
             "ESG data from farmers and SMEs is patchy; financed emissions are often estimated.", "EASM", True),
            ("Model",
             "PD and LGD models lack history for new business models; ESG scoring models are young.", "IPM", False),
            ("Statutory Reporting & Tax",
             "CSRD (double materiality), Taxonomy and Pillar 3 ESG disclosures must be audit proof.",
             "EASM", False),
        ]), unsafe_allow_html=True)

    st.write("")
    # ---------------- STEP 2: THE CFO VIEW ----------------
    st.markdown(f"<span class='pill'>Step 2</span> <b style='color:{BLUE}'>The CFO view: one expansion, three lenses</b>",
                unsafe_allow_html=True)
    p1, p2, p3, _ = st.columns([1, 1, 1, 1.4])
    p1.button("① Base case", on_click=apply_preset, args=("base",))
    p2.button("② Underpriced growth", on_click=apply_preset, args=("under",))
    p3.button("③ Managed growth", on_click=apply_preset, args=("managed",))

    ctrl, out = st.columns([1, 2.1])
    with ctrl:
        st.markdown(f"<b style='color:{BLUE}'>Internal Performance Management</b>", unsafe_allow_html=True)
        growth = st.slider("New green lending per year (EUR bn)", 0, 30, key="g_growth")
        discount = st.slider("Green pricing discount (bps)", 0, 100, step=5, key="g_discount")
        pd_mult = st.slider("PD stress on new business models (×)", 1.0, 2.5, step=0.1, key="g_pdmult",
                            help="Less loss history on new farm models and renewables, so we stress the default rate.")
        st.markdown(f"<b style='color:{BLUE}'>Balance Sheet Management</b>", unsafe_allow_html=True)
        srt = st.slider("Credit risk transferred via risk sharing (%)", 0, 50, step=5, key="g_srt",
                        help="Credit risk sharing, like the Rabobank and PGGM transaction on Dutch CRE loans.")
        hedge = st.slider("Interest rate risk hedged with swaps (%)", 0, 100, step=10, key="g_hedge")
        greenium = st.slider("Green bond funding advantage (bps)", 0, 15, key="g_greenium",
                             help="Only loans that pass verification can back green bonds.")
        carbon = st.slider("Internal shadow carbon price on existing book (EUR/t)", 0, 200, step=25, key="g_carbon")
        floor = st.toggle("Include CRR3 output floor phase in", key="g_floor")
        st.markdown(f"<b style='color:{BLUE}'>External Accountability & Stakeholders</b>", unsafe_allow_html=True)
        verified = st.slider("Green loans verified against the green standard (%)", 30, 100, step=5,
                             key="g_verified",
                             help="Share of loans labelled green that are independently checked against the EU "
                                  "Taxonomy or Rabobank's own criteria, with audit grade data.")

    # --- per EUR 100 economics of the green book (annual, % of notional) ---
    MARGIN, OPEX, PD, LGD, RW, HURDLE, ALLOC_CET1, SRT_FEE, TAX = 2.20, 0.70, 1.0, 25.0, 60.0, 10.0, 14.0, 0.40, 0.25
    HEDGE_COST = 0.05
    greenium_eff = greenium / 100 * verified / 100
    revenue = MARGIN - discount / 100 + greenium_eff
    exp_loss = PD * pd_mult * LGD / 100
    srt_cost = srt / 100 * SRT_FEE
    hedge_cost = hedge / 100 * HEDGE_COST
    pretax = revenue - OPEX - exp_loss - srt_cost - hedge_cost
    after_tax = pretax * (1 - TAX)
    capital_pct = RW / 100 * (1 - srt / 100) * ALLOC_CET1
    raroc = after_tax / capital_pct * 100 if capital_pct > 0 else 0.0

    # --- three year capital projection ---
    ORGANIC_RWA_GROWTH = 0.04
    FLOOR_DRIFT = 0.02 if floor else 0.0
    BROWN_EXPOSURE, BROWN_RW, CARBON_SENS = 25.0, 80.0, 0.0015
    carbon_rwa = BROWN_EXPOSURE * BROWN_RW / 100 * CARBON_SENS * carbon
    years = [0, 1, 2, 3]
    cet1_cap, rwa = [CET1_CAP_0], [RWA_0]
    ratios, econ_profit, green_book = [CET1_RATIO_0], [0.0], [0.0]
    for t in years[1:]:
        book = growth * t
        profit = NET_PROFIT_ANNUAL + book * after_tax / 100
        cap_t = cet1_cap[-1] + profit * RETENTION
        rwa_t = (RWA_0 * (1 + ORGANIC_RWA_GROWTH + FLOOR_DRIFT) ** t
                 + book * RW / 100 * (1 - srt / 100) + carbon_rwa * t / 3)
        cet1_cap.append(cap_t)
        rwa.append(rwa_t)
        ratios.append(cap_t / rwa_t * 100)
        econ_profit.append(book * (after_tax - HURDLE / 100 * capital_pct) / 100)
        green_book.append(book)
    book_y3 = green_book[-1]

    # --- RoE impact versus no expansion (green capital allocated out of equity) ---
    eq_cf, profit_cf = EQUITY_0, NET_PROFIT_ANNUAL
    for t in years[1:]:
        roe_cf = profit_cf / eq_cf * 100
        eq_cf += profit_cf * RETENTION
    eq_start_y3 = eq_cf - profit_cf * RETENTION
    roe_with = (profit_cf + book_y3 * after_tax / 100) / (eq_start_y3 + book_y3 * capital_pct / 100) * 100
    roe_delta = roe_with - roe_cf

    # --- interest rate risk in the banking book: +200 bps parallel shock on the green book ---
    DUR_ASSET, DUR_FUNDING, SHOCK, AT1_SHARE, EVE_LIMIT = 8.0, 2.0, 0.02, 0.02, 5.0
    tier1 = cet1_cap[-1] + AT1_SHARE * rwa[-1]
    d_eve = -book_y3 * (1 - hedge / 100) * (DUR_ASSET - DUR_FUNDING) * SHOCK          # EUR bn
    eve_pct = abs(d_eve) / tier1 * 100 if tier1 else 0.0

    # --- external accountability: verified vs unverified green labels ---
    verified_y3 = book_y3 * verified / 100
    unverified_y3 = book_y3 - verified_y3
    UNVERIFIED_LIMIT = 10.0

    ipm_ok = raroc >= HURDLE
    bsm_ok = ratios[-1] >= AMBITION_CET1 and eve_pct <= EVE_LIMIT
    easm_ok = (100 - verified) <= UNVERIFIED_LIMIT

    with out:
        s1, s2, s3 = st.columns(3)
        for col, ok, title, sub in [
            (s1, ipm_ok, "Internal Performance Mgmt", f"RAROC {raroc:.1f}% vs {HURDLE:.0f}% hurdle"),
            (s2, bsm_ok, "Balance Sheet Mgmt", f"CET1 {ratios[-1]:.1f}% · IRRBB {eve_pct:.1f}% of Tier 1"),
            (s3, easm_ok, "External Accountability", f"{100 - verified:.0f}% of green book unverified"),
        ]:
            colour = GREEN if ok else RED
            mark = "✓" if ok else "✗"
            col.markdown(f"<div class='score' style='background:{colour}'>{mark} {title}<small>{sub}</small></div>",
                         unsafe_allow_html=True)
        st.write("")

        l1, l2, l3 = st.tabs(["Internal Performance", "Balance Sheet", "External Accountability"])

        # ----- Lens 1: Internal Performance Management -----
        with l1:
            st.caption("Is the growth priced right? We challenge the business with data: does every green euro "
                       "earn its cost of capital?")
            k1, k2, k3 = st.columns(3)
            with k1:
                kpi("Green RAROC", f"{raroc:.1f}%", f"Hurdle {HURDLE:.0f}%", "good" if ipm_ok else "bad")
            with k2:
                ep = econ_profit[-1] * 1000
                kpi("Value created Y3", f"€{ep:+,.0f}m", "Above hurdle", "good" if ep >= 0 else "bad")
            with k3:
                kpi("RoE impact Y3", f"{roe_delta * 100:+.0f} bps", f"{roe_with:.2f}% vs {roe_cf:.2f}% without",
                    "good" if roe_delta >= 0 else "bad")
            items = ["Margin", "Greenium", "Discount", "Opex", "Exp. loss", "Risk transfer", "Hedging", "Tax", "Profit"]
            vals = [round(v, 4) + 0.0 for v in (MARGIN, greenium_eff, -discount / 100, -OPEX, -exp_loss,
                                                 -srt_cost, -hedge_cost, -pretax * TAX, 0)]
            fig2 = go.Figure(go.Waterfall(
                orientation="v", measure=["relative"] * 8 + ["total"], x=items, y=vals,
                text=[f"{v:+.2f}" if i < 8 else f"{after_tax:.2f}" for i, v in enumerate(vals)],
                textposition="outside", connector=dict(line=dict(color=LIGHT_BLUE)),
                increasing=dict(marker=dict(color=BLUE)), decreasing=dict(marker=dict(color=ORANGE)),
                totals=dict(marker=dict(color=GREEN if ipm_ok else RED)),
            ))
            fig2.update_yaxes(title="% of loan per year", range=[0, MARGIN + 0.4])
            fig2.update_layout(title=f"Per €100 green loan, per year · capital used €{capital_pct:.2f}")
            st.plotly_chart(base_layout(fig2, 330), width="stretch")
            st.markdown("**CFO actions:** risk adjusted pricing (RAROC) on every green product · discounts shown as "
                        "an explicit, budgeted cost · KPIs on quality next to volume (stage 2 ratio, margin, RAROC) · "
                        "stage gated growth: scale a product only after its first vintage performs.")

        # ----- Lens 2: Balance Sheet Management -----
        with l2:
            st.caption("Is the growth funded and capitalised right? We steer capital, liquidity and interest rate "
                       "risk, and initiate the transactions to do so.")
            k1, k2, k3 = st.columns(3)
            with k1:
                r3 = ratios[-1]
                tone = "good" if r3 >= AMBITION_CET1 else ("warn" if r3 >= REQ_CET1 else "bad")
                kpi("CET1 ratio Y3", f"{r3:.1f}%", f"Green book €{book_y3:.0f}bn", tone)
            with k2:
                kpi("IRRBB: ΔEVE at +200 bps", f"€{d_eve:,.1f}bn", f"{eve_pct:.1f}% of Tier 1 · limit {EVE_LIMIT:.0f}%",
                    "good" if eve_pct <= EVE_LIMIT else "bad")
            with k3:
                kpi("Green bond eligible pool", f"€{verified_y3:.0f}bn", "Verified loans only")
            c1, c2 = st.columns([1.3, 1])
            with c1:
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=["Today", "Year 1", "Year 2", "Year 3"], y=ratios,
                                         mode="lines+markers+text", line=dict(color=BLUE, width=4),
                                         marker=dict(size=10), text=[f"{r:.1f}%" for r in ratios],
                                         textposition="top center", name="CET1 ratio"))
                fig.add_hline(y=AMBITION_CET1, line_dash="dot", line_color=ORANGE,
                              annotation_text=f"Own ambition {AMBITION_CET1:.0f}%", annotation_position="top left")
                fig.add_hline(y=REQ_CET1, line_dash="dash", line_color=RED,
                              annotation_text=f"Requirement {REQ_CET1}%", annotation_position="bottom left")
                fig.update_yaxes(range=[8, max(24, max(ratios) + 2)], title="CET1 ratio (%)")
                fig.update_layout(title="Capital path", showlegend=False)
                st.plotly_chart(base_layout(fig, 300), width="stretch")
            with c2:
                fig3 = go.Figure(go.Bar(
                    x=["Green book ΔEVE", "Internal limit"], y=[eve_pct, EVE_LIMIT],
                    marker_color=[GREEN if eve_pct <= EVE_LIMIT else RED, LIGHT_BLUE],
                    text=[f"{eve_pct:.1f}%", f"{EVE_LIMIT:.0f}%"], textposition="outside",
                ))
                fig3.update_yaxes(title="% of Tier 1", range=[0, max(EVE_LIMIT, eve_pct) * 1.35])
                fig3.update_layout(title="Interest rate risk, +200 bps shock")
                st.plotly_chart(base_layout(fig3, 300), width="stretch")
            st.markdown("**CFO actions:** capital budget and concentration limits by sector, technology and region · "
                        "hedge long fixed rate tenors with swaps · fund with green bonds backed by verified loans · "
                        "recycle capital through risk sharing (as with PGGM) · stress test policy reversal and "
                        "physical climate scenarios with the CRO.")

        # ----- Lens 3: External Accountability & Stakeholder Management -----
        with l3:
            st.caption("Is the growth reported right? Regulatory reporting, annual accounts and investor relations: "
                       "every green claim has to survive an auditor and a journalist.")
            k1, k2, k3 = st.columns(3)
            with k1:
                kpi("Reported as sustainable Y3", f"€{verified_y3:.0f}bn", "Verified, audit grade")
            with k2:
                kpi("Greenwashing exposure Y3", f"€{unverified_y3:.1f}bn", f"{100 - verified:.0f}% unverified · "
                    f"tolerance {UNVERIFIED_LIMIT:.0f}%", "good" if easm_ok else "bad")
            with k3:
                kpi("Green funding benefit", f"{greenium_eff * 100:.1f} bps", f"of {greenium} bps if all verified",
                    "good" if easm_ok else "warn")
            fig4 = go.Figure()
            fig4.add_trace(go.Bar(x=["Year 1", "Year 2", "Year 3"], y=[b * verified / 100 for b in green_book[1:]],
                                  name="Verified green", marker_color=GREEN))
            fig4.add_trace(go.Bar(x=["Year 1", "Year 2", "Year 3"], y=[b * (1 - verified / 100) for b in green_book[1:]],
                                  name="Labelled green, not verified", marker_color=RED))
            fig4.update_layout(barmode="stack", title="Green book: what we can defend in our reports")
            fig4.update_yaxes(title="EUR bn")
            base_layout(fig4, 320).update_layout(legend=dict(orientation="h", yanchor="top", y=-0.12, x=0))
            st.plotly_chart(fig4, width="stretch")
            st.markdown(
                f"""
                <div class='card'><h4>Who we are accountable to</h4>
                <b>Supervisors (ECB, DNB):</b> climate and environmental risk expectations, Pillar 3 ESG disclosures.<br>
                <b>Auditors and CSRD:</b> double materiality, EU Taxonomy alignment, audit grade ESG data.<br>
                <b>Investors and rating agencies:</b> green bond framework, CET1 and RoE, the A+ / Aa3 / AA- ratings.<br>
                <b>Members and clients:</b> fair pricing for farmers moving towards a True Value food system.<br>
                <b>Society and NGOs:</b> credibility of every green claim.
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("**CFO actions:** one clear definition of \"sustainable\", aligned with the EU Taxonomy · "
                        "independent second line check before a loan gets the label · ESG data held to the same "
                        "standard as financial data · honest disclosure in annual reports, Pillar 3 and investor "
                        "presentations.")

    n_ok = sum([ipm_ok, bsm_ok, easm_ok])
    if n_ok == 3 and srt == 0:
        msg = ("Good growth on all three lenses: priced to earn its cost of capital, carried by a strong balance "
               "sheet, and defensible in our reports.")
    elif n_ok == 3:
        msg = ("Targeted discounts, risk sharing, hedging and strict verification turn the same expansion into "
               "growth that creates value and can be defended. That is the CFO domain in action.")
    elif not ipm_ok and ratios[-1] >= AMBITION_CET1:
        msg = ("We are growing, but failing on " + str(3 - n_ok) + " of 3 lenses. Capital still looks fine, "
               "which is exactly why a CFO has to look through all three lenses, not only CET1.")
    else:
        msg = f"The expansion passes {n_ok} of 3 CFO lenses. Check the red ones before scaling up."
    if n_ok == 3:
        st.success(msg)
    else:
        st.error(msg)

# ===========================================================================
# METHODOLOGY
# ===========================================================================
with tab_method:
    st.markdown(f"<h3 style='color:{BLUE}'>Methodology &amp; assumptions</h3>", unsafe_allow_html=True)
    st.markdown(
        "A deliberately **simple and transparent** model: every number can be explained in one sentence. "
        "It is anchored to Rabobank's public H1 2026 figures and uses illustrative assumptions elsewhere. "
        "It is a thinking tool, not Rabobank's internal methodology."
    )
    st.markdown("#### Public anchors")
    st.table({
        "Item": ["CET1 ratio", "Overall CET1 requirement", "Own CET1 ambition", "Net profit",
                 "Impairment charges", "Return on equity", "Wholesale & Rural loans", "Food & Agri share of W&R"],
        "Value": ["20.2%", "11.2%", "at least 14%", "EUR 2,694m (H1), ×2 annualised",
                  "EUR 562m (H1)", "9.5%", "EUR 142.7bn", "59%"],
        "Source": ["H1 2026 results", "ECB SREP, from 1 Jan 2026", "Rabobank", "H1 2026 results",
                   "H1 2026 results", "H1 2026 results", "H1 2026 results", "FY 2025 results"],
    })
    st.markdown("#### Q1 · Credit stress on the Food & Agri book")
    st.latex(r"PD_{stress} = PD_{base}\,(1 + \text{sensitivity} \times \text{shock})")
    st.latex(r"\text{Extra provisions} = EAD \times (PD_s LGD_s - PD_b LGD_b) \times \text{lifetime (2.5y)}")
    st.latex(r"RW_{stress} = RW_{base} \times \sqrt{PD_s / PD_b} \times \left(1 + 0.5\,(LGD_s/LGD_b - 1)\right)")
    st.markdown(
        "- Base PD 1.2%, LGD 25%, average risk weight 70%; LGD rises by half the fall in collateral values.\n"
        "- Lifetime factor 2.5 years mimics IFRS 9 stage 2: stressed loans move to lifetime expected loss.\n"
        "- The square root reflects that IRB risk weights rise less than proportionally with PD."
    )
    st.markdown("#### Q2 · Green lending economics, per EUR 100 per year")
    st.table({
        "Driver": ["Interest margin", "Operating cost", "Base PD × LGD", "Risk weight", "Capital allocated",
                   "Hurdle rate (cost of equity)", "Tax rate", "Risk transfer cost", "Organic RWA growth",
                   "Output floor drift (toggle)", "Profit retention", "RoE impact"],
        "Assumption": ["2.20%", "0.70%", "1.0% × 25%", "60%", "14% of RWA (own ambition)", "10%", "25%",
                       "0.40% on the share protected", "4% per year", "+2% RWA per year", "70%", "green capital allocated from equity, versus no expansion"],
    })
    st.latex(r"RAROC = \frac{(\text{margin} - \text{discount} + \text{greenium} - \text{opex} - EL - \text{SRT cost})(1-t)}"
             r"{RW \times (1 - \text{SRT share}) \times 14\%}")
    st.latex(r"\text{Value created} = \text{Green book} \times (\text{after tax profit} - \text{hurdle} \times \text{capital})")
    st.markdown("#### Q2 · Balance Sheet Management: interest rate risk")
    st.latex(r"\Delta EVE = -\text{Green book} \times (1 - \text{hedge ratio}) \times (D_{assets} - D_{funding}) \times 200\,bps")
    st.markdown(
        "- Asset duration 8 years (15 year fixed rate amortising loans), funding duration 2 years (deposits).\n"
        "- +200 bps is the standard parallel shock for EUR in the EBA IRRBB framework. Shown as % of Tier 1 "
        "(CET1 plus AT1 of about 2% of RWA) against an illustrative internal limit of 5% for this book alone. "
        "The regulatory outlier test is 15% of Tier 1 for the whole bank.\n"
        "- Hedging with swaps costs 0.05% a year on the hedged notional."
    )
    st.markdown("#### Q2 · External Accountability: green label verification")
    st.markdown(
        "- Verified share = loans labelled green that pass an independent check against the EU Taxonomy or "
        "Rabobank's own criteria, with audit grade data.\n"
        "- Unverified labelled loans are treated as greenwashing exposure (Reputational risk, Conduct, Legal); "
        "illustrative tolerance 10%.\n"
        "- Only verified loans can back green bonds, so the funding advantage scales with the verified share."
    )
    st.markdown(
        "- **Shadow carbon price:** EUR 25bn of carbon intensive exposure at 80% RW; each EUR 1/t adds 0.15% "
        "to its risk weight, phased in over three years.\n"
        "- **Simplifications:** no amortisation of the green book, flat base profit, no funding or liquidity "
        "constraints, expected loss constant over time."
    )
    st.markdown(
        "<div class='foot'>Built in Python with Streamlit and Plotly by Yasemin Efe for the Rabobank Finance &amp; "
        "Risk Track selection day. Illustrative only.</div>",
        unsafe_allow_html=True,
    )
