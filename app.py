import math
from datetime import datetime
from urllib.parse import urlparse

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import yfinance as yf
from streamlit_searchbox import st_searchbox


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="ValuEdge Terminal",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ---------------- STYLING ----------------
st.markdown(
    """
<style>
:root {
    --bg: #f4f7fb;
    --card: #ffffff;
    --text: #132238;
    --muted: #667085;
    --blue: #2563eb;
    --green: #059669;
    --red: #dc2626;
    --gold: #b7791f;
    --border: #e6eaf0;
}

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #f7faff 0%, #eef4fb 100%) !important;
    color: var(--text) !important;
}

[data-testid="stHeader"] { background: transparent !important; }

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1300px;
}

.hero {
    background: linear-gradient(135deg, #ffffff 0%, #edf4ff 100%);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 28px 32px;
    box-shadow: 0 18px 45px rgba(16, 24, 40, 0.08);
    margin-bottom: 22px;
}

.hero h1 {
    font-size: 2.45rem;
    line-height: 1.05;
    margin: 0 0 8px 0;
    color: #0f172a;
}

.hero p {
    color: var(--muted);
    font-size: 1.03rem;
    margin: 0;
}

.pill {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 999px;
    background: #eaf1ff;
    color: #1d4ed8;
    font-weight: 700;
    font-size: 0.82rem;
    margin-right: 8px;
    margin-top: 14px;
}

.card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 12px 28px rgba(16, 24, 40, 0.07);
}

.company-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 22px 24px;
    box-shadow: 0 14px 32px rgba(16, 24, 40, 0.07);
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 18px 0 20px 0;
}

.company-left {
    display: flex;
    align-items: center;
    gap: 18px;
}

.company-logo {
    width: 72px;
    height: 72px;
    border-radius: 18px;
    background: #f1f5f9;
    border: 1px solid #dbe4f0;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
}

.company-logo-img {
    width: 46px;
    height: 46px;
    object-fit: contain;
}

.company-logo-text {
    font-size: 1.35rem;
    font-weight: 900;
    color: #2563eb;
}

.company-name {
    font-size: 1.45rem;
    font-weight: 900;
    color: #0f172a;
    margin-bottom: 5px;
}

.company-meta {
    color: var(--muted);
    font-size: 0.95rem;
    font-weight: 700;
}

.verdict-badge {
    padding: 11px 18px;
    border-radius: 999px;
    font-weight: 900;
    font-size: 0.92rem;
    border: 1px solid var(--border);
    display: inline-block;
    margin-top: 8px;
}

.verdict-badge.buy {
    background: #ecfdf3;
    color: #027a48;
    border-color: #abefc6;
}

.verdict-badge.hold {
    background: #fffaeb;
    color: #b54708;
    border-color: #fedf89;
}

.verdict-badge.sell {
    background: #fef3f2;
    color: #b42318;
    border-color: #fecdca;
}

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 16px 16px;
    box-shadow: 0 10px 24px rgba(16, 24, 40, 0.06);
    min-height: 112px;
}

.metric-label {
    color: var(--muted);
    font-size: 0.78rem;
    font-weight: 800;
    margin-bottom: 8px;
}

.metric-value {
    color: #101828;
    font-size: 1.35rem;
    font-weight: 900;
}

.metric-sub {
    color: var(--muted);
    font-size: 0.72rem;
    margin-top: 6px;
}

.small-note {
    color: var(--muted);
    font-size: 0.88rem;
}

.stButton > button {
    background: linear-gradient(135deg, #2563eb, #1d4ed8) !important;
    color: white !important;
    border: 0 !important;
    border-radius: 14px !important;
    padding: 0.72rem 1.2rem !important;
    font-weight: 800 !important;
    box-shadow: 0 10px 22px rgba(37, 99, 235, 0.22) !important;
}

[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid var(--border);
}

[data-testid="stTabs"] button {
    font-weight: 800;
}

hr {
    border: none;
    border-top: 1px solid var(--border);
    margin: 18px 0;
}


/* ---------- DESIGN PRO OVERRIDES ---------- */
.hero {
    position: relative !important;
    overflow: hidden !important;
    background: radial-gradient(circle at top left, #dbeafe 0%, transparent 32%), linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #2563eb 100%) !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    border-radius: 30px !important;
    padding: 34px 38px !important;
    box-shadow: 0 26px 60px rgba(15, 23, 42, 0.22) !important;
    margin-bottom: 22px !important;
    color: white !important;
}
.hero:after {content:"";position:absolute;right:-80px;top:-80px;width:260px;height:260px;border-radius:999px;background:rgba(255,255,255,0.10);} 
.hero-topline {font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;font-weight:900;opacity:.84;margin-bottom:10px;}
.hero h1 {font-size:3.05rem !important;line-height:1 !important;margin:0 0 12px 0 !important;color:white !important;letter-spacing:-.04em;}
.hero p {color:rgba(255,255,255,.82) !important;font-size:1.04rem !important;margin:0 !important;max-width:820px;}
.hero-grid {display:grid;grid-template-columns:1.4fr .8fr;gap:24px;align-items:end;position:relative;z-index:1;}
.hero-kpis {display:grid;grid-template-columns:repeat(2,1fr);gap:10px;}
.hero-kpi {background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);border-radius:18px;padding:14px;backdrop-filter:blur(12px);} 
.hero-kpi b{display:block;font-size:1.25rem;color:white}.hero-kpi span{font-size:.75rem;color:rgba(255,255,255,.76);font-weight:700}
.pill {background:rgba(255,255,255,.14) !important;color:white !important;border:1px solid rgba(255,255,255,.16);font-weight:800 !important;backdrop-filter:blur(10px);}
.search-shell {background:white;border:1px solid var(--border);border-radius:22px;padding:18px;box-shadow:0 14px 36px rgba(16,24,40,.07);margin-bottom:18px;}
.metric-grid {display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin:18px 0;}
.metric-card {min-height:126px !important;padding:17px 18px !important;display:flex;flex-direction:column;justify-content:space-between;border-radius:20px !important;transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease;}
.metric-card:hover {transform:translateY(-3px);box-shadow:0 20px 42px rgba(16,24,40,.12) !important;border-color:#bfdbfe !important;}
.metric-label {font-size:.72rem !important;line-height:1.25 !important;font-weight:900 !important;text-transform:uppercase;letter-spacing:.035em;min-height:28px;}
.metric-value {font-size:1.42rem !important;line-height:1.08 !important;letter-spacing:-.035em;word-break:keep-all;}
.metric-sub {font-size:.72rem !important;line-height:1.35 !important;margin-top:8px !important;}
[data-testid="stExpander"] {border-radius:20px !important;border:1px solid var(--border) !important;background:rgba(255,255,255,.86) !important;box-shadow:0 12px 30px rgba(16,24,40,.06) !important;}
[data-testid="stTabs"] button {font-weight:900 !important;border-radius:999px !important;padding:10px 15px !important;}
[data-testid="stTabs"] [aria-selected="true"] {background:#eaf1ff !important;color:#1d4ed8 !important;}
@media(max-width:1100px){.metric-grid{grid-template-columns:repeat(3,minmax(0,1fr));}.hero-grid{grid-template-columns:1fr;}}


/* ---------- ELITE FINAL UI PATCH ---------- */
html, body, [data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at 85% 5%, rgba(37,99,235,.10) 0%, transparent 30%),
        linear-gradient(180deg, #f8fbff 0%, #eef4fb 100%) !important;
}
.block-container { padding-top: 1.15rem !important; max-width: 1220px !important; }
.hero {
    background:
        radial-gradient(circle at 84% 18%, rgba(96,165,250,.34) 0%, transparent 28%),
        radial-gradient(circle at 18% 0%, rgba(59,130,246,.18) 0%, transparent 26%),
        linear-gradient(135deg, #07111f 0%, #111d3d 46%, #1d4ed8 100%) !important;
    border: 1px solid rgba(255,255,255,.14) !important;
    border-radius: 32px !important;
    padding: 38px 42px !important;
    margin-bottom: 18px !important;
    box-shadow: 0 28px 70px rgba(15,23,42,.24) !important;
}
.hero:after { right:-110px !important; top:-130px !important; width:360px !important; height:360px !important; background:rgba(255,255,255,.08) !important; }
.hero:before {
    content:""; position:absolute; inset:0;
    background-image: linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px);
    background-size: 34px 34px; opacity:.18; pointer-events:none;
}
.hero-topline { color:#bfdbfe !important; opacity:1 !important; }
.hero h1 { font-size:3.15rem !important; letter-spacing:-.055em !important; }
.hero p { font-size:1.08rem !important; line-height:1.65 !important; color:rgba(255,255,255,.80) !important; }
.hero-kpi { background:rgba(255,255,255,.10) !important; border:1px solid rgba(255,255,255,.16) !important; box-shadow: inset 0 1px 0 rgba(255,255,255,.08); }
.pill { padding:8px 14px !important; box-shadow: inset 0 1px 0 rgba(255,255,255,.10); }
.section-label { margin: 12px 0 8px 2px; color:#0f172a; font-weight:900; letter-spacing:-.015em; }
.stButton > button:hover { transform: translateY(-2px); box-shadow:0 18px 36px rgba(37,99,235,.30) !important; }
[data-testid="stExpander"] { margin: 16px 0 14px 0 !important; }
[data-testid="stExpander"] details { border-radius:20px !important; }
[data-testid="stVerticalBlock"] > div:empty { display:none !important; }
.company-card { border-radius:28px !important; padding:24px 26px !important; background: linear-gradient(180deg, #ffffff 0%, #f8fbff 100%) !important; box-shadow: 0 22px 54px rgba(15,23,42,.10) !important; }
.company-logo { width:84px !important; height:84px !important; border-radius:24px !important; background:#ffffff !important; box-shadow:0 14px 30px rgba(15,23,42,.10); }
.company-logo-img { width:58px !important; height:58px !important; }
.company-name { font-size:1.62rem !important; letter-spacing:-.035em; }
.metric-grid { grid-template-columns: repeat(5, minmax(0,1fr)) !important; gap:16px !important; }
.metric-card { min-height:132px !important; background: linear-gradient(180deg,#ffffff 0%,#fbfdff 100%) !important; border:1px solid #e5edf7 !important; box-shadow:0 16px 34px rgba(15,23,42,.07) !important; }
.metric-label { min-height:auto !important; }
.metric-value { overflow-wrap:anywhere; }
[data-testid="stTabs"] { margin-top: 4px !important; }
[data-testid="stTabs"] button { font-size:.92rem !important; }
.card { transition: transform .18s ease, box-shadow .18s ease; }
.card:hover { transform: translateY(-3px); box-shadow:0 18px 42px rgba(15,23,42,.10) !important; }
@media(max-width:1100px){ .metric-grid{grid-template-columns:repeat(2,minmax(0,1fr)) !important;} .hero h1{font-size:2.45rem !important;} }

/* ---------- ULTRA POLISH PATCH ---------- */
@keyframes fadeSlideUp { from { opacity:0; transform:translateY(16px); } to { opacity:1; transform:translateY(0); } }
@keyframes rabbitRun { 0% { transform:translateX(0) scaleX(1); } 45% { transform:translateX(260px) scaleX(1); } 50% { transform:translateX(275px) scaleX(-1); } 95% { transform:translateX(10px) scaleX(-1); } 100% { transform:translateX(0) scaleX(1); } }
@keyframes glowPulse { 0%,100% { box-shadow:0 18px 40px rgba(37,99,235,.12); } 50% { box-shadow:0 26px 60px rgba(37,99,235,.25); } }
.company-card, .metric-card, .card, [data-testid="stExpander"] { animation: fadeSlideUp .45s ease both; }
.company-card:hover, .metric-card:hover, .card:hover { transform: translateY(-5px) !important; border-color:#93c5fd !important; box-shadow:0 28px 70px rgba(37,99,235,.16) !important; }
.valuation-insights-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:14px; margin: 8px 0 18px 0; }
.insight-details { background:linear-gradient(180deg,#ffffff,#f8fbff); border:1px solid #e5edf7; border-radius:20px; padding:18px 20px; min-height:128px; box-shadow:0 16px 34px rgba(15,23,42,.07); transition:all .18s ease; }
.insight-details:hover { transform:translateY(-4px); border-color:#93c5fd; box-shadow:0 26px 58px rgba(37,99,235,.16); }
.insight-details summary { cursor:pointer; font-weight:900; color:#0f172a; list-style:none; }
.insight-details summary::-webkit-details-marker { display:none; }
.insight-details p { color:#667085; font-size:.86rem; line-height:1.55; margin:10px 0 0 0; }
.rabbit-loader { background:linear-gradient(135deg,#eff6ff,#ffffff); border:1px solid #bfdbfe; border-radius:20px; padding:16px 18px; margin:12px 0; overflow:hidden; animation:glowPulse 1.6s ease-in-out infinite; }
.rabbit-track { height:42px; position:relative; }
.rabbit { position:absolute; left:0; top:2px; font-size:2rem; animation:rabbitRun 1.6s linear infinite; }
.rabbit-text { font-weight:900; color:#1d4ed8; font-size:.9rem; margin-top:6px; }
@media(max-width:900px){ .valuation-insights-grid{grid-template-columns:1fr;} }

</style>
""",
    unsafe_allow_html=True,
)


# ---------------- HELPERS ----------------
def money(x, currency=""):
    if x is None or pd.isna(x) or not np.isfinite(x):
        return "N/A"

    symbol = "₹" if currency in ["INR", "INR=X"] else "$"

    if abs(x) >= 1e12:
        return f"{symbol}{x / 1e12:,.2f}T"
    if abs(x) >= 1e9:
        return f"{symbol}{x / 1e9:,.2f}B"
    if abs(x) >= 1e6:
        return f"{symbol}{x / 1e6:,.2f}M"

    return f"{symbol}{x:,.2f}"


def pct(x):
    if x is None or pd.isna(x) or not np.isfinite(x):
        return "N/A"
    return f"{x * 100:.1f}%"


def safe_series(df, labels):
    if df is None or df.empty:
        return pd.Series(dtype=float)

    for label in labels:
        if label in df.index:
            s = pd.to_numeric(df.loc[label], errors="coerce").dropna()
            return s.sort_index()

    return pd.Series(dtype=float)


def clamp(x, lo, hi):
    if x is None or pd.isna(x) or not np.isfinite(x):
        return (lo + hi) / 2
    return min(max(float(x), lo), hi)


def company_initials(name):
    words = [w for w in str(name).replace(".", "").split() if w]
    return "".join([w[0] for w in words[:2]]).upper() or "?"


def get_company_logo_url(ticker, website=None, name=None):
    """Reliable logo URL using domain mapping + Google favicon fallback.

    Google favicon is more stable in Streamlit than many direct logo CDNs.
    If a logo still fails, the UI keeps company initials visible instead of a blank box.
    """
    ticker = str(ticker).upper().strip()

    domain_map = {
        "AAPL": "apple.com", "MSFT": "microsoft.com", "GOOGL": "abc.xyz",
        "GOOG": "abc.xyz", "AMZN": "amazon.com", "META": "meta.com",
        "TSLA": "tesla.com", "NVDA": "nvidia.com", "NFLX": "netflix.com",
        "ORCL": "oracle.com", "AMD": "amd.com", "INTC": "intel.com",

        "RELIANCE.NS": "ril.com", "RELIANCE.BO": "ril.com",
        "TCS.NS": "tcs.com", "TCS.BO": "tcs.com",
        "INFY.NS": "infosys.com", "INFY.BO": "infosys.com",
        "HDFCBANK.NS": "hdfcbank.com", "HDFCBANK.BO": "hdfcbank.com",
        "ICICIBANK.NS": "icicibank.com", "ICICIBANK.BO": "icicibank.com",
        "SBIN.NS": "sbi.co.in", "SBIN.BO": "sbi.co.in",
        "KOTAKBANK.NS": "kotak.com", "AXISBANK.NS": "axisbank.com",
        "ADANIENT.NS": "adani.com", "ADANIPORTS.NS": "adaniports.com",
        "ADANIPOWER.NS": "adani.com", "ADANIPOWER.BO": "adani.com",
        "ITC.NS": "itcportal.com", "ITC.BO": "itcportal.com",
        "LT.NS": "larsentoubro.com", "LT.BO": "larsentoubro.com",
        "HINDUNILVR.NS": "hul.co.in", "HINDUNILVR.BO": "hul.co.in",
        "MARUTI.NS": "marutisuzuki.com", "MARUTI.BO": "marutisuzuki.com",
        "TITAN.NS": "titancompany.in", "TITAN.BO": "titancompany.in",
        "BAJFINANCE.NS": "bajajfinserv.in", "BAJFINANCE.BO": "bajajfinserv.in",
        "ASIANPAINT.NS": "asianpaints.com", "ASIANPAINT.BO": "asianpaints.com",
        "WIPRO.NS": "wipro.com", "HCLTECH.NS": "hcltech.com",
        "TECHM.NS": "techmahindra.com", "SUNPHARMA.NS": "sunpharma.com",
        "CIPLA.NS": "cipla.com", "ULTRACEMCO.NS": "ultratechcement.com",
        "NTPC.NS": "ntpc.co.in", "POWERGRID.NS": "powergrid.in",
        "ONGC.NS": "ongcindia.com", "COALINDIA.NS": "coalindia.in",
        "BHARTIARTL.NS": "airtel.in",
    }

    domain = domain_map.get(ticker)

    if not domain and website:
        try:
            domain = urlparse(website).netloc.replace("www.", "")
        except Exception:
            domain = None

    if domain:
        return f"https://www.google.com/s2/favicons?sz=128&domain_url=https://{domain}"

    return None


def logo_url_from_website(website):
    return get_company_logo_url("", website)


# ---------------- SEARCH ----------------
@st.cache_data(ttl=3600, show_spinner=False)
def search_stocks(searchterm: str):
    if not searchterm:
        return []

    try:
        results = yf.Search(searchterm).quotes
        suggestions = []

        for r in results[:10]:
            sym = r.get("symbol", "")
            name = r.get("shortname") or r.get("longname") or ""
            exch = r.get("exchDisp", "")

            if sym:
                suggestions.append(
                    f"{sym} — {name} {f'({exch})' if exch else ''}".strip()
                )

        return suggestions

    except Exception:
        common = {
            "adani": [
                "ADANIPOWER.BO — ADANI POWER LTD.",
                "ADANIENT.NS — ADANI ENTERPRISES",
                "ADANIPORTS.NS — ADANI PORTS",
            ],
            "reliance": [
                "RELIANCE.NS — RELIANCE INDUSTRIES",
                "RELIANCE.BO — RELIANCE INDUSTRIES",
            ],
            "tcs": ["TCS.NS — TATA CONSULTANCY SERVICES"],
            "apple": ["AAPL — APPLE INC."],
            "microsoft": ["MSFT — MICROSOFT CORP."],
            "tesla": ["TSLA — TESLA INC."],
            "nvidia": ["NVDA — NVIDIA CORPORATION"],
        }

        key = searchterm.lower()

        for k, v in common.items():
            if k in key:
                return v

        return []


# ---------------- DATA FETCH ----------------
@st.cache_data(ttl=3600, show_spinner=False)
def fetch_data(ticker):
    stock = yf.Ticker(ticker)

    info = stock.get_info()
    fin = stock.financials
    bs = stock.balance_sheet
    cf = stock.cashflow
    hist = stock.history(period="5y")

    revenue = safe_series(fin, ["Total Revenue", "Operating Revenue"])
    ebit = safe_series(fin, ["EBIT", "Operating Income"])
    net_income = safe_series(fin, ["Net Income"])
    capex = safe_series(cf, ["Capital Expenditure", "Capital Expenditures"]).abs()
    ocf = safe_series(cf, ["Operating Cash Flow", "Total Cash From Operating Activities"])
    interest = safe_series(fin, ["Interest Expense"])
    debt_s = safe_series(bs, ["Total Debt", "Long Term Debt", "Short Long Term Debt Total"])
    cash_s = safe_series(
        bs,
        ["Cash And Cash Equivalents", "Cash Cash Equivalents And Short Term Investments", "Cash"],
    )

    current_price = (
        info.get("currentPrice")
        or info.get("regularMarketPrice")
        or info.get("previousClose")
    )

    shares = info.get("sharesOutstanding") or info.get("impliedSharesOutstanding")
    market_cap = info.get("marketCap")
    beta = info.get("beta") or 1.0
    currency = info.get("currency") or "USD"

    fallbacks = []

    if not shares and market_cap and current_price:
        shares = market_cap / current_price
        fallbacks.append("shares outstanding estimated from market cap / current price")

    if not market_cap and shares and current_price:
        market_cap = shares * current_price
        fallbacks.append("market cap estimated from shares × current price")

    return {
        "ticker": ticker,
        "name": info.get("longName") or info.get("shortName") or ticker,
        "website": info.get("website") or "",
        "sector": info.get("sector") or "Not available",
        "currency": currency,
        "current_price": current_price,
        "market_cap": market_cap,
        "shares": shares,
        "beta": beta,
        "trailing_pe": info.get("trailingPE"),
        "forward_pe": info.get("forwardPE"),
        "enterprise_value": info.get("enterpriseValue"),
        "ebitda": info.get("ebitda"),
        "ev_to_ebitda": info.get("enterpriseToEbitda"),
        "book_value": info.get("bookValue"),
        "price_to_book": info.get("priceToBook"),
        "revenue": revenue,
        "ebit": ebit,
        "net_income": net_income,
        "capex": capex,
        "ocf": ocf,
        "interest": interest,
        "total_debt": float(debt_s.iloc[-1]) if len(debt_s) else float(info.get("totalDebt") or 0),
        "cash": float(cash_s.iloc[-1]) if len(cash_s) else float(info.get("totalCash") or 0),
        "hist": hist,
        "fallbacks": fallbacks,
    }


# ---------------- VALUATION LOGIC ----------------
def calibrate(d, terminal_growth_user, erp, risk_free):
    revenue = d["revenue"]
    ebit = d["ebit"]
    capex = d["capex"]
    net_income = d["net_income"]

    if len(revenue) < 2:
        raise ValueError("Not enough revenue data. Try ticker suffix .NS or .BO for Indian stocks.")

    start_revenue = float(revenue.iloc[-1])

    rev_growth = revenue.pct_change().replace([np.inf, -np.inf], np.nan).dropna()
    g_mean = clamp(rev_growth.mean() if len(rev_growth) else 0.06, -0.10, 0.18)
    g_std = clamp(rev_growth.std() if len(rev_growth) > 1 else 0.05, 0.02, 0.16)

    aligned_ebit, aligned_rev = ebit.align(revenue, join="inner")
    margins = (aligned_ebit / aligned_rev).replace([np.inf, -np.inf], np.nan).dropna()
    margin_mean = clamp(margins.mean() if len(margins) else 0.15, 0.03, 0.38)
    margin_std = clamp(margins.std() if len(margins) > 1 else 0.04, 0.015, 0.12)

    aligned_capex, aligned_rev2 = capex.align(revenue, join="inner")
    capex_ratios = (aligned_capex / aligned_rev2).replace([np.inf, -np.inf], np.nan).dropna()
    capex_mean = clamp(capex_ratios.mean() if len(capex_ratios) else 0.04, 0.005, 0.18)
    capex_std = clamp(capex_ratios.std() if len(capex_ratios) > 1 else 0.025, 0.005, 0.08)

    aligned_ni, aligned_ebit2 = net_income.align(ebit, join="inner")
    tax_rates = (1 - aligned_ni / aligned_ebit2).replace([np.inf, -np.inf], np.nan).dropna()
    tax_rate = clamp(
        tax_rates[(tax_rates > 0) & (tax_rates < 0.45)].mean() if len(tax_rates) else 0.25,
        0.15,
        0.34,
    )

    beta = clamp(d["beta"], 0.6, 1.8)
    cost_equity = risk_free + beta * erp

    debt = max(float(d["total_debt"] or 0), 0)
    cash = max(float(d["cash"] or 0), 0)

    market_cap = d["market_cap"] or ((d["shares"] or 0) * (d["current_price"] or 0))

    E = max(float(market_cap or 0), 1)
    D = max(debt, 0)

    interest = abs(float(d["interest"].iloc[-1])) if len(d["interest"]) and D > 0 else None

    pre_tax_kd = clamp((interest / D) if interest and D else risk_free + 0.025, 0.04, 0.12)
    kd_after_tax = pre_tax_kd * (1 - tax_rate)

    wacc = (E / (E + D)) * cost_equity + (D / (E + D)) * kd_after_tax
    wacc = clamp(wacc, 0.07, 0.16)

    tg = clamp(terminal_growth_user, 0.015, min(0.055, wacc - 0.015))

    return {
        "starting_revenue": start_revenue,
        "g_mean": g_mean,
        "g_std": g_std,
        "margin_mean": margin_mean,
        "margin_std": margin_std,
        "capex_mean": capex_mean,
        "capex_std": capex_std,
        "tax_rate": tax_rate,
        "wacc": wacc,
        "wacc_std": 0.015,
        "terminal_growth": tg,
        "terminal_growth_std": 0.006,
        "net_debt": debt - cash,
        "shares": float(d["shares"] or 0),
        "current_price": float(d["current_price"] or 0),
        "cost_equity": cost_equity,
        "cost_debt_after_tax": kd_after_tax,
    }


def dcf_value(p, g, margin, capex_ratio, wacc, terminal_growth, years=5):
    if p["shares"] <= 0 or wacc <= terminal_growth + 0.005:
        return np.nan, [], []

    rev = p["starting_revenue"]
    fcfs = []
    revenues = []

    for _ in range(1, years + 1):
        rev = rev * (1 + g)
        revenues.append(rev)

        ebit = rev * margin
        nopat = ebit * (1 - p["tax_rate"])
        fcf = nopat - rev * capex_ratio

        fcfs.append(fcf)

    pv_fcf = sum(f / ((1 + wacc) ** (i + 1)) for i, f in enumerate(fcfs))

    terminal_value = fcfs[-1] * (1 + terminal_growth) / (wacc - terminal_growth)
    pv_terminal = terminal_value / ((1 + wacc) ** years)

    enterprise = pv_fcf + pv_terminal
    equity = enterprise - p["net_debt"]

    value_per_share = equity / p["shares"]

    return value_per_share, revenues, fcfs


def reverse_dcf_growth(p, target_price, years=5):
    if not target_price or target_price <= 0:
        return np.nan

    low = -0.20
    high = 0.30

    for _ in range(80):
        mid = (low + high) / 2

        value, _, _ = dcf_value(
            p,
            mid,
            p["margin_mean"],
            p["capex_mean"],
            p["wacc"],
            p["terminal_growth"],
            years,
        )

        if not np.isfinite(value):
            return np.nan

        if value < target_price:
            low = mid
        else:
            high = mid

    return (low + high) / 2


def scenario_valuation(p, years=5):
    scenarios = {
        "Bear": {
            "g": p["g_mean"] - p["g_std"],
            "margin": p["margin_mean"] - p["margin_std"],
            "capex": p["capex_mean"] + p["capex_std"],
            "wacc": p["wacc"] + p["wacc_std"],
            "tg": p["terminal_growth"] - p["terminal_growth_std"],
        },
        "Base": {
            "g": p["g_mean"],
            "margin": p["margin_mean"],
            "capex": p["capex_mean"],
            "wacc": p["wacc"],
            "tg": p["terminal_growth"],
        },
        "Bull": {
            "g": p["g_mean"] + p["g_std"],
            "margin": p["margin_mean"] + p["margin_std"],
            "capex": p["capex_mean"] - p["capex_std"],
            "wacc": p["wacc"] - p["wacc_std"],
            "tg": p["terminal_growth"] + p["terminal_growth_std"],
        },
    }

    results = {}

    for name, s in scenarios.items():
        val, _, _ = dcf_value(
            p,
            clamp(s["g"], -0.15, 0.25),
            clamp(s["margin"], 0.02, 0.45),
            clamp(s["capex"], 0.002, 0.20),
            clamp(s["wacc"], 0.06, 0.18),
            clamp(s["tg"], 0.005, 0.05),
            years,
        )

        results[name] = val

    return results


def relative_valuation(d):
    current_price = d.get("current_price")
    shares = d.get("shares")

    trailing_pe = d.get("trailing_pe")
    forward_pe = d.get("forward_pe")
    ev_to_ebitda = d.get("ev_to_ebitda")
    ebitda = d.get("ebitda")

    net_debt = d.get("total_debt", 0) - d.get("cash", 0)

    values = {}

    if current_price and trailing_pe and trailing_pe > 0:
        eps = current_price / trailing_pe
        values["P/E Value"] = eps * trailing_pe
    else:
        values["P/E Value"] = np.nan

    if current_price and forward_pe and forward_pe > 0:
        forward_eps = current_price / forward_pe
        values["Forward P/E Value"] = forward_eps * forward_pe
    else:
        values["Forward P/E Value"] = np.nan

    if ebitda and ev_to_ebitda and ev_to_ebitda > 0 and shares and shares > 0:
        implied_ev = ebitda * ev_to_ebitda
        implied_equity = implied_ev - net_debt
        values["EV/EBITDA Value"] = implied_equity / shares
    else:
        values["EV/EBITDA Value"] = np.nan

    valid_vals = [v for v in values.values() if np.isfinite(v) and v > 0]
    values["Relative Blended Value"] = np.mean(valid_vals) if valid_vals else np.nan

    return values


def risk_dashboard_metrics(d, p):
    market_cap = d.get("market_cap") or 0
    debt = d.get("total_debt") or 0
    cash = d.get("cash") or 0
    net_debt = debt - cash

    debt_to_market_cap = net_debt / market_cap if market_cap and market_cap > 0 else np.nan

    interest_series = d.get("interest")
    ebit_series = d.get("ebit")

    if interest_series is not None and len(interest_series) and ebit_series is not None and len(ebit_series):
        interest_expense = abs(float(interest_series.iloc[-1]))
        latest_ebit = float(ebit_series.iloc[-1])
        interest_coverage = latest_ebit / interest_expense if interest_expense > 0 else np.nan
    else:
        interest_coverage = np.nan

    if np.isfinite(debt_to_market_cap) and debt_to_market_cap > 0.40:
        risk_label = "High Financial Risk"
        risk_class = "sell"
    elif np.isfinite(debt_to_market_cap) and debt_to_market_cap > 0.20:
        risk_label = "Moderate Financial Risk"
        risk_class = "hold"
    else:
        risk_label = "Low Financial Risk"
        risk_class = "buy"

    return {
        "Debt / Market Cap": debt_to_market_cap,
        "Interest Coverage": interest_coverage,
        "Risk Label": risk_label,
        "Risk Class": risk_class,
    }


def investment_score(stats, p, implied_growth, growth_gap, scenario_vals, blended_gap, risk_metrics):
    score = 0
    details = []

    mos = stats["mos"]
    mos_score = 25 if mos > 0.30 else 18 if mos > 0.15 else 10 if mos > 0 else 4
    score += mos_score
    details.append(["Margin of Safety", mos_score, "Based on P50 intrinsic value vs market price"])

    prob = stats["prob"]
    prob_score = 20 if prob > 0.70 else 15 if prob > 0.60 else 10 if prob > 0.50 else 4
    score += prob_score
    details.append(["Probability Undervalued", prob_score, "Monte Carlo probability that IV > market price"])

    if np.isfinite(growth_gap):
        reverse_score = 15 if growth_gap > 0.03 else 10 if growth_gap > 0 else 5
    else:
        reverse_score = 5
    score += reverse_score
    details.append(["Reverse DCF", reverse_score, "Compares model growth with market-implied growth"])

    current_price = p["current_price"]
    if scenario_vals["Bear"] > current_price:
        scenario_score = 15
    elif scenario_vals["Base"] > current_price:
        scenario_score = 11
    elif scenario_vals["Bull"] > current_price:
        scenario_score = 7
    else:
        scenario_score = 3
    score += scenario_score
    details.append(["Scenario Strength", scenario_score, "Checks Bear/Base/Bull value vs market price"])

    if np.isfinite(blended_gap):
        blended_score = 15 if blended_gap > 0.25 else 11 if blended_gap > 0.10 else 7 if blended_gap > -0.10 else 3
    else:
        blended_score = 5
    score += blended_score
    details.append(["Blended Valuation", blended_score, "DCF + scenario + relative valuation signal"])

    risk_label = risk_metrics["Risk Label"]
    if "Low" in risk_label:
        risk_score = 10
    elif "Moderate" in risk_label:
        risk_score = 6
    else:
        risk_score = 2
    score += risk_score
    details.append(["Financial Risk", risk_score, "Balance sheet and leverage risk"])

    if score >= 75:
        rating = "Attractive"
        rating_class = "buy"
    elif score >= 55:
        rating = "Neutral / Watchlist"
        rating_class = "hold"
    else:
        rating = "Risky / Avoid"
        rating_class = "sell"

    return score, rating, rating_class, pd.DataFrame(
        details,
        columns=["Factor", "Score", "Explanation"],
    )


def expectation_gap_model(p, implied_growth, growth_gap):
    if not np.isfinite(implied_growth) or not np.isfinite(growth_gap):
        return {
            "label": "Not Available",
            "class": "hold",
            "score": np.nan,
            "gap_bps": np.nan,
            "message": "Expectation gap could not be calculated.",
        }

    gap_bps = growth_gap * 10000

    if growth_gap > 0.04:
        label = "Large Positive Gap"
        cls = "buy"
        score = 90
        message = "Model growth is meaningfully above market-implied growth. The market may be underpricing future growth."
    elif growth_gap > 0.02:
        label = "Positive Gap"
        cls = "buy"
        score = 75
        message = "Model growth is above market-implied growth. Expectations appear conservative."
    elif growth_gap > -0.02:
        label = "Neutral Gap"
        cls = "hold"
        score = 55
        message = "Model growth and market-implied growth are broadly aligned."
    elif growth_gap > -0.04:
        label = "Negative Gap"
        cls = "sell"
        score = 35
        message = "Market-implied growth is above model growth. The stock may need stronger execution."
    else:
        label = "Large Negative Gap"
        cls = "sell"
        score = 20
        message = "Market expectations are much higher than model growth. Valuation risk may be elevated."

    return {
        "label": label,
        "class": cls,
        "score": score,
        "gap_bps": gap_bps,
        "message": message,
    }


def downside_risk_engine(sim_df, current_price):
    vals = sim_df["Intrinsic Value"].dropna()

    if vals.empty or not current_price or current_price <= 0:
        return {
            "p5": np.nan,
            "prob_10_loss": np.nan,
            "prob_20_loss": np.nan,
            "prob_30_loss": np.nan,
            "label": "Not Available",
            "class": "hold",
            "message": "Downside risk could not be calculated.",
        }

    p5 = np.percentile(vals, 5)

    prob_10_loss = (vals < current_price * 0.90).mean()
    prob_20_loss = (vals < current_price * 0.80).mean()
    prob_30_loss = (vals < current_price * 0.70).mean()

    if prob_30_loss > 0.25 or prob_20_loss > 0.40:
        label = "High Downside Risk"
        cls = "sell"
        message = "A meaningful share of simulations show large downside versus the current market price."
    elif prob_20_loss > 0.20 or prob_10_loss > 0.40:
        label = "Moderate Downside Risk"
        cls = "hold"
        message = "Downside risk is present but not extreme. Assumption discipline is important."
    else:
        label = "Low Downside Risk"
        cls = "buy"
        message = "Monte Carlo outcomes show limited probability of major downside under current assumptions."

    return {
        "p5": p5,
        "prob_10_loss": prob_10_loss,
        "prob_20_loss": prob_20_loss,
        "prob_30_loss": prob_30_loss,
        "label": label,
        "class": cls,
        "message": message,
    }


def generate_investment_thesis(
    d,
    ticker,
    p,
    stats,
    implied_growth,
    growth_gap,
    blended_value,
    blended_gap,
    expectation_gap,
    downside_risk,
    score,
    rating,
):
    thesis_points = []

    thesis_points.append(
        f"{d['name']} ({ticker}) is currently trading at {money(p['current_price'], d['currency'])}, "
        f"while the model's final blended value is {money(blended_value, d['currency'])}."
    )

    if np.isfinite(blended_gap):
        if blended_gap > 0.20:
            thesis_points.append(
                f"The blended valuation suggests meaningful upside of {pct(blended_gap)}, indicating a potentially attractive valuation setup."
            )
        elif blended_gap < -0.20:
            thesis_points.append(
                f"The blended valuation suggests downside of {pct(abs(blended_gap))}, meaning current expectations may already be aggressive."
            )
        else:
            thesis_points.append(
                "The blended valuation is broadly close to the current market price, suggesting a balanced risk-reward profile."
            )

    thesis_points.append(
        f"Reverse DCF shows the market is pricing in approximately {pct(implied_growth)} revenue growth, "
        f"compared with the model-calibrated growth of {pct(p['g_mean'])}."
    )

    thesis_points.append(expectation_gap["message"])

    thesis_points.append(
        f"Monte Carlo simulation gives a P10/P50/P90 valuation range of "
        f"{money(stats['p10'], d['currency'])}, {money(stats['p50'], d['currency'])}, and {money(stats['p90'], d['currency'])}."
    )

    thesis_points.append(
        f"Downside risk is classified as {downside_risk['label']}, with a "
        f"{pct(downside_risk['prob_30_loss'])} probability of more than 30% downside."
    )

    thesis_points.append(
        f"The final investment score is {score}/100, leading to a model rating of '{rating}'."
    )

    if score >= 75 and np.isfinite(blended_gap) and blended_gap > 0:
        conclusion = (
            "Overall thesis: the stock appears attractive on a risk-adjusted basis, "
            "supported by valuation upside, expectation gap, and probabilistic analysis."
        )
    elif score >= 55:
        conclusion = (
            "Overall thesis: the stock deserves watchlist treatment. "
            "Some valuation signals are supportive, but risks or expectations require monitoring."
        )
    else:
        conclusion = (
            "Overall thesis: the stock appears weak under the model assumptions. "
            "Upside is not strong enough relative to risk and market expectations."
        )

    return thesis_points, conclusion


# ---------------- MONTE CARLO + STATS ----------------
def run_monte_carlo(p, n=8000, years=5):
    rng = np.random.default_rng(42)

    vals = []
    records = []
    attempts = 0

    while len(vals) < n and attempts < n * 4:
        attempts += 1

        g = clamp(rng.normal(p["g_mean"], p["g_std"]), -0.18, 0.28)
        margin = clamp(rng.normal(p["margin_mean"], p["margin_std"]), 0.02, 0.45)
        capex = clamp(rng.normal(p["capex_mean"], p["capex_std"]), 0.002, 0.22)
        wacc = clamp(rng.normal(p["wacc"], p["wacc_std"]), 0.055, 0.19)
        tg = clamp(rng.normal(p["terminal_growth"], p["terminal_growth_std"]), 0.005, 0.06)

        if tg >= wacc - 0.01:
            continue

        iv, _, _ = dcf_value(p, g, margin, capex, wacc, tg, years)

        if np.isfinite(iv) and iv > 0:
            vals.append(iv)
            records.append([g, margin, capex, wacc, tg, iv])

    df = pd.DataFrame(
        records,
        columns=[
            "Revenue Growth",
            "EBIT Margin",
            "CapEx Ratio",
            "WACC",
            "Terminal Growth",
            "Intrinsic Value",
        ],
    )

    return df


def get_stats(sim_df, current_price):
    vals = sim_df["Intrinsic Value"].dropna()

    p10, p50, p90 = np.percentile(vals, [10, 50, 90])

    mos = (p50 - current_price) / current_price if current_price else np.nan
    prob = (vals > current_price).mean() if current_price else np.nan

    if mos > 0.20 and prob > 0.60:
        verdict = "Potentially Undervalued"
        cls = "buy"
    elif mos < -0.20 and prob < 0.40:
        verdict = "Potentially Overvalued"
        cls = "sell"
    else:
        verdict = "Fairly Valued / Watchlist"
        cls = "hold"

    return {
        "p10": p10,
        "p50": p50,
        "p90": p90,
        "mos": mos,
        "prob": prob,
        "verdict": verdict,
        "cls": cls,
    }


# ---------------- PEER BENCHMARKING ----------------
def default_peers(ticker):
    peer_map = {
        "AAPL": ["MSFT", "GOOGL", "AMZN", "META"],
        "MSFT": ["AAPL", "GOOGL", "AMZN", "ORCL"],
        "GOOGL": ["META", "MSFT", "AMZN", "AAPL"],
        "TSLA": ["GM", "F", "TM", "RIVN"],
        "RELIANCE.NS": ["TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"],
        "TCS.NS": ["INFY.NS", "WIPRO.NS", "HCLTECH.NS", "TECHM.NS"],
        "INFY.NS": ["TCS.NS", "WIPRO.NS", "HCLTECH.NS", "TECHM.NS"],
        "HDFCBANK.NS": ["ICICIBANK.NS", "KOTAKBANK.NS", "AXISBANK.NS", "SBIN.NS"],
    }
    return peer_map.get(ticker, [])


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_peer_data(tickers):
    rows = []

    for t in tickers:
        try:
            info = yf.Ticker(t).get_info()

            rows.append(
                {
                    "Ticker": t,
                    "Name": info.get("shortName") or info.get("longName") or t,
                    "Market Cap": info.get("marketCap"),
                    "P/E": info.get("trailingPE"),
                    "Forward P/E": info.get("forwardPE"),
                    "EV/EBITDA": info.get("enterpriseToEbitda"),
                    "P/B": info.get("priceToBook"),
                    "Currency": info.get("currency") or "",
                }
            )

        except Exception:
            continue

    return pd.DataFrame(rows)



# ---------------- BACKTESTING ENGINE ----------------
@st.cache_data(ttl=3600, show_spinner=False)
def run_simple_backtest(ticker, backtest_start, holding_years, terminal_growth_user, erp, risk_free, years):
    start_date = pd.to_datetime(backtest_start).tz_localize(None)
    end_date = start_date + pd.DateOffset(years=holding_years)

    stock = yf.Ticker(ticker)

    hist = stock.history(
        start=(start_date - pd.DateOffset(days=10)).strftime("%Y-%m-%d"),
        end=(end_date + pd.DateOffset(days=10)).strftime("%Y-%m-%d"),
        auto_adjust=False,
    )

    if hist.empty or "Close" not in hist.columns:
        raise ValueError("Historical price data not available for this backtest period.")

    # Yahoo sometimes returns timezone-aware dates. Convert them to timezone-free
    # so they can be compared safely with the Streamlit date input.
    hist = hist.copy()
    if getattr(hist.index, "tz", None) is not None:
        hist.index = hist.index.tz_localize(None)

    start_prices = hist[hist.index >= start_date]
    end_prices = hist[hist.index >= end_date]

    if start_prices.empty or end_prices.empty:
        raise ValueError("Not enough future price data. Choose an older backtest start date.")

    starting_price = float(start_prices["Close"].iloc[0])
    ending_price = float(end_prices["Close"].iloc[0])

    actual_return = (ending_price - starting_price) / starting_price

    d_bt = fetch_data(ticker)

    if d_bt["hist"] is not None and not d_bt["hist"].empty:
        d_bt["hist"] = d_bt["hist"].copy()
        if getattr(d_bt["hist"].index, "tz", None) is not None:
            d_bt["hist"].index = d_bt["hist"].index.tz_localize(None)
        d_bt["hist"] = d_bt["hist"][d_bt["hist"].index <= start_date]

    d_bt["current_price"] = starting_price

    if d_bt["shares"] and d_bt["shares"] > 0:
        d_bt["market_cap"] = d_bt["shares"] * starting_price

    p_bt = calibrate(d_bt, terminal_growth_user, erp, risk_free)
    p_bt["current_price"] = starting_price

    sim_bt = run_monte_carlo(p_bt, n=2000, years=years)

    if sim_bt.empty:
        raise ValueError("Backtest simulation failed.")

    stats_bt = get_stats(sim_bt, starting_price)
    implied_growth_bt = reverse_dcf_growth(p_bt, starting_price, years)
    growth_gap_bt = p_bt["g_mean"] - implied_growth_bt if np.isfinite(implied_growth_bt) else np.nan

    scenario_bt = scenario_valuation(p_bt, years)
    relative_bt = relative_valuation(d_bt)

    blend_inputs_bt = [
        stats_bt["p50"],
        scenario_bt["Base"],
        relative_bt["Relative Blended Value"],
    ]
    valid_blend_bt = [x for x in blend_inputs_bt if np.isfinite(x) and x > 0]
    blended_value_bt = np.mean(valid_blend_bt) if valid_blend_bt else np.nan

    model_return_signal = (
        (blended_value_bt - starting_price) / starting_price
        if np.isfinite(blended_value_bt) and starting_price > 0
        else np.nan
    )

    if model_return_signal > 0.10:
        model_signal = "Bullish"
    elif model_return_signal < -0.10:
        model_signal = "Bearish"
    else:
        model_signal = "Neutral"

    if model_signal == "Bullish":
        signal_correct = actual_return > 0
    elif model_signal == "Bearish":
        signal_correct = actual_return < 0
    else:
        signal_correct = abs(actual_return) <= 0.10

    error = actual_return - model_return_signal if np.isfinite(model_return_signal) else np.nan

    summary = {
        "Backtest Start Date": start_prices.index[0].strftime("%Y-%m-%d"),
        "Backtest End Date": end_prices.index[0].strftime("%Y-%m-%d"),
        "Starting Price": starting_price,
        "Ending Price": ending_price,
        "Actual Return": actual_return,
        "Historical Model Value": blended_value_bt,
        "Model Expected Return": model_return_signal,
        "Model Signal": model_signal,
        "Signal Correct": "Yes" if signal_correct else "No",
        "Forecast Error": error,
        "Hit Rate": 1.0 if signal_correct else 0.0,
        "Model Growth": p_bt["g_mean"],
        "Market-Implied Growth": implied_growth_bt,
        "Expectation Gap": growth_gap_bt,
        "Monte Carlo P50": stats_bt["p50"],
    }

    return summary, sim_bt


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_close_history(ticker, start, end):
    start = pd.to_datetime(start).tz_localize(None)
    end = pd.to_datetime(end).tz_localize(None)
    hist = yf.Ticker(ticker).history(
        start=start.strftime("%Y-%m-%d"),
        end=(end + pd.DateOffset(days=7)).strftime("%Y-%m-%d"),
        auto_adjust=False,
    )
    if hist.empty or "Close" not in hist.columns:
        return pd.DataFrame()
    hist = hist.copy()
    if getattr(hist.index, "tz", None) is not None:
        hist.index = hist.index.tz_localize(None)
    return hist[["Close"]].dropna()


def default_benchmark_for_ticker(ticker):
    ticker = str(ticker).upper()
    if ticker.endswith(".NS") or ticker.endswith(".BO"):
        return "^NSEI"
    return "^GSPC"


def signal_from_expected_return(expected_return):
    if not np.isfinite(expected_return):
        return "Not Available"
    if expected_return >= 0.25:
        return "Strong Bullish"
    if expected_return >= 0.10:
        return "Bullish"
    if expected_return <= -0.25:
        return "Strong Bearish"
    if expected_return <= -0.10:
        return "Bearish"
    return "Neutral"


def is_signal_correct(signal, actual_return):
    if not np.isfinite(actual_return):
        return False
    if signal in ["Strong Bullish", "Bullish"]:
        return actual_return > 0
    if signal in ["Strong Bearish", "Bearish"]:
        return actual_return < 0
    return abs(actual_return) <= 0.10


@st.cache_data(ttl=3600, show_spinner=False)
def run_rolling_backtest(
    ticker,
    first_start,
    last_start,
    step_months,
    holding_years,
    terminal_growth_user,
    erp,
    risk_free,
    years,
    benchmark_ticker,
):
    first_start = pd.to_datetime(first_start).tz_localize(None)
    last_start = pd.to_datetime(last_start).tz_localize(None)

    if last_start <= first_start:
        raise ValueError("Last start date must be after first start date.")

    rows = []
    current = first_start

    while current <= last_start:
        try:
            summary, _ = run_simple_backtest(
                ticker,
                current.date(),
                holding_years,
                terminal_growth_user,
                erp,
                risk_free,
                years,
            )

            bench_return = np.nan
            if benchmark_ticker:
                bench_hist = fetch_close_history(
                    benchmark_ticker,
                    current - pd.DateOffset(days=10),
                    current + pd.DateOffset(years=holding_years) + pd.DateOffset(days=10),
                )
                if not bench_hist.empty:
                    bh = bench_hist.copy()
                    b_start = bh[bh.index >= current]
                    b_end = bh[bh.index >= current + pd.DateOffset(years=holding_years)]
                    if not b_start.empty and not b_end.empty:
                        b0 = float(b_start["Close"].iloc[0])
                        b1 = float(b_end["Close"].iloc[0])
                        if b0 > 0:
                            bench_return = (b1 - b0) / b0

            alpha = summary["Actual Return"] - bench_return if np.isfinite(bench_return) else np.nan
            expected = summary["Model Expected Return"]
            actual = summary["Actual Return"]
            hit = 1 if summary["Signal Correct"] == "Yes" else 0

            rows.append(
                {
                    "Start Date": summary["Backtest Start Date"],
                    "End Date": summary["Backtest End Date"],
                    "Starting Price": summary["Starting Price"],
                    "Ending Price": summary["Ending Price"],
                    "Model Value": summary["Historical Model Value"],
                    "Expected Return": expected,
                    "Actual Return": actual,
                    "Benchmark Return": bench_return,
                    "Alpha": alpha,
                    "Forecast Error": actual - expected if np.isfinite(expected) else np.nan,
                    "Absolute Error": abs(actual - expected) if np.isfinite(expected) else np.nan,
                    "Model Signal": summary["Model Signal"],
                    "Correct": hit,
                    "Expectation Gap": summary.get("Expectation Gap", np.nan),
                    "Model Growth": summary.get("Model Growth", np.nan),
                    "Market-Implied Growth": summary.get("Market-Implied Growth", np.nan),
                }
            )
        except Exception:
            pass

        current = current + pd.DateOffset(months=int(step_months))

    df = pd.DataFrame(rows)
    if df.empty:
        raise ValueError("Rolling backtest could not generate valid observations. Try older dates or a shorter holding period.")

    hit_rate = df["Correct"].mean()
    avg_actual = df["Actual Return"].mean()
    avg_expected = df["Expected Return"].replace([np.inf, -np.inf], np.nan).mean()
    avg_alpha = df["Alpha"].replace([np.inf, -np.inf], np.nan).mean()
    mae = df["Absolute Error"].replace([np.inf, -np.inf], np.nan).mean()
    consistency = (df["Alpha"] > 0).mean() if df["Alpha"].notna().any() else np.nan

    credibility_score = 0
    credibility_score += min(max(hit_rate, 0), 1) * 40
    credibility_score += min(max((avg_alpha + 0.10) / 0.20, 0), 1) * 25 if np.isfinite(avg_alpha) else 10
    credibility_score += min(max((0.35 - mae) / 0.35, 0), 1) * 20 if np.isfinite(mae) else 8
    credibility_score += min(max(consistency, 0), 1) * 15 if np.isfinite(consistency) else 7
    credibility_score = round(float(credibility_score), 1)

    if credibility_score >= 75:
        reliability = "High Model Reliability"
        reliability_class = "buy"
    elif credibility_score >= 55:
        reliability = "Moderate Model Reliability"
        reliability_class = "hold"
    else:
        reliability = "Weak Model Reliability"
        reliability_class = "sell"

    metrics = {
        "Observations": len(df),
        "Hit Rate": hit_rate,
        "Average Actual Return": avg_actual,
        "Average Expected Return": avg_expected,
        "Average Alpha": avg_alpha,
        "Mean Absolute Error": mae,
        "Alpha Consistency": consistency,
        "Credibility Score": credibility_score,
        "Reliability Label": reliability,
        "Reliability Class": reliability_class,
        "Benchmark": benchmark_ticker,
    }

    return df, metrics


# ---------------- CHARTS ----------------
def fig_distribution(sim_df, stats, current_price, currency):
    x = sim_df["Intrinsic Value"].clip(
        sim_df["Intrinsic Value"].quantile(0.01),
        sim_df["Intrinsic Value"].quantile(0.99),
    )

    fig = go.Figure()

    fig.add_trace(
        go.Histogram(
            x=x,
            nbinsx=55,
            name="Simulated IV",
            marker_color="#93c5fd",
            opacity=0.85,
        )
    )

    for label, val, color in [
        ("P10", stats["p10"], "#ef4444"),
        ("P50", stats["p50"], "#2563eb"),
        ("P90", stats["p90"], "#16a34a"),
        ("Market", current_price, "#111827"),
    ]:
        fig.add_vline(
            x=val,
            line_width=3,
            line_dash="dash",
            line_color=color,
            annotation_text=label,
            annotation_position="top",
        )

    fig.update_layout(
        title="Monte Carlo Intrinsic Value Distribution",
        plot_bgcolor="white",
        paper_bgcolor="white",
        bargap=0.03,
        height=430,
        margin=dict(l=20, r=20, t=60, b=20),
        xaxis_title=f"Intrinsic Value per Share ({currency})",
        yaxis_title="Frequency",
    )

    return fig


def fig_price(hist, ticker):
    fig = go.Figure()

    if hist is not None and not hist.empty:
        fig.add_trace(
            go.Scatter(
                x=hist.index,
                y=hist["Close"],
                mode="lines",
                line=dict(color="#2563eb", width=2.5),
                name="Close",
            )
        )

    fig.update_layout(
        title=f"5-Year Price Trend — {ticker}",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=360,
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis_title="Date",
        yaxis_title="Price",
    )

    return fig


def fig_tornado(sim_df):
    corr = (
        sim_df.corr(numeric_only=True)["Intrinsic Value"]
        .drop("Intrinsic Value")
        .sort_values(key=np.abs)
    )

    colors = ["#dc2626" if v < 0 else "#059669" for v in corr.values]

    fig = go.Figure(
        go.Bar(
            x=corr.values,
            y=corr.index,
            orientation="h",
            marker_color=colors,
        )
    )

    fig.update_layout(
        title="Valuation Driver Sensitivity",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=380,
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis_title="Correlation with Intrinsic Value",
    )

    return fig


def fig_scenarios(scenario_vals, current_price, currency):
    labels = ["Bear", "Base", "Bull"]
    values = [scenario_vals["Bear"], scenario_vals["Base"], scenario_vals["Bull"]]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=values,
            text=[money(v, currency) for v in values],
            textposition="outside",
            marker_color=["#fca5a5", "#93c5fd", "#86efac"],
        )
    )
    fig.add_hline(y=current_price, line_dash="dash", annotation_text="Current Price")

    fig.update_layout(
        title="Scenario Valuation Range",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=360,
        margin=dict(l=20, r=20, t=55, b=20),
        yaxis_title=f"Value per Share ({currency})",
    )
    return fig


def fig_valuation_stack(stats, scenario_vals, relative_vals, blended_value, currency):
    labels = ["Monte Carlo P50", "Scenario Base", "Relative", "Blended"]
    values = [
        stats["p50"],
        scenario_vals["Base"],
        relative_vals["Relative Blended Value"],
        blended_value,
    ]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=values,
            text=[money(v, currency) for v in values],
            textposition="outside",
            marker_color="#93c5fd",
        )
    )

    fig.update_layout(
        title="Valuation Stack",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=360,
        margin=dict(l=20, r=20, t=55, b=20),
        yaxis_title=f"Value per Share ({currency})",
    )
    return fig


def fig_score_gauge(score, rating):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={"suffix": "/100"},
            title={"text": rating},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#2563eb"},
                "steps": [
                    {"range": [0, 55], "color": "#fee2e2"},
                    {"range": [55, 75], "color": "#fef3c7"},
                    {"range": [75, 100], "color": "#dcfce7"},
                ],
            },
        )
    )

    fig.update_layout(
        title="Investment Score Gauge",
        paper_bgcolor="white",
        height=330,
        margin=dict(l=20, r=20, t=55, b=20),
    )
    return fig


def fig_peer_multiples(peer_df):
    fig = go.Figure()

    if peer_df.empty or "P/E" not in peer_df.columns:
        return fig

    chart_df = peer_df.dropna(subset=["P/E"])

    fig.add_trace(
        go.Bar(
            x=chart_df["Ticker"],
            y=chart_df["P/E"],
            name="P/E",
            text=chart_df["P/E"].round(1),
            textposition="outside",
            marker_color="#93c5fd",
        )
    )

    fig.update_layout(
        title="Peer P/E Comparison",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=360,
        margin=dict(l=20, r=20, t=55, b=20),
        yaxis_title="P/E Multiple",
    )

    return fig



def fig_backtest_result(bt_summary, currency):
    labels = ["Starting Price", "Historical Model Value", "Ending Price"]
    values = [
        bt_summary["Starting Price"],
        bt_summary["Historical Model Value"],
        bt_summary["Ending Price"],
    ]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=values,
            text=[money(v, currency) for v in values],
            textposition="outside",
            marker_color=["#93c5fd", "#86efac", "#fbbf24"],
        )
    )

    fig.update_layout(
        title="Backtest: Price vs Historical Model Value",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=380,
        margin=dict(l=20, r=20, t=55, b=20),
        yaxis_title=f"Value per Share ({currency})",
    )

    return fig



def fig_rolling_backtest_returns(rolling_df):
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=rolling_df["Start Date"],
            y=rolling_df["Actual Return"],
            name="Actual Return",
            marker_color="#93c5fd",
        )
    )
    if "Benchmark Return" in rolling_df.columns and rolling_df["Benchmark Return"].notna().any():
        fig.add_trace(
            go.Scatter(
                x=rolling_df["Start Date"],
                y=rolling_df["Benchmark Return"],
                mode="lines+markers",
                name="Benchmark Return",
                line=dict(color="#111827", width=2.5),
            )
        )
    fig.update_layout(
        title="Rolling Backtest Returns vs Benchmark",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=390,
        margin=dict(l=20, r=20, t=55, b=20),
        yaxis_title="Return",
        yaxis_tickformat=".0%",
    )
    return fig


def fig_expected_vs_actual(rolling_df):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=rolling_df["Expected Return"],
            y=rolling_df["Actual Return"],
            mode="markers+text",
            text=rolling_df["Start Date"],
            textposition="top center",
            marker=dict(size=11, color="#2563eb"),
            name="Backtest windows",
        )
    )
    min_v = np.nanmin([rolling_df["Expected Return"].min(), rolling_df["Actual Return"].min(), -0.5])
    max_v = np.nanmax([rolling_df["Expected Return"].max(), rolling_df["Actual Return"].max(), 0.5])
    fig.add_trace(
        go.Scatter(
            x=[min_v, max_v],
            y=[min_v, max_v],
            mode="lines",
            line=dict(color="#111827", dash="dash"),
            name="Perfect forecast",
        )
    )
    fig.update_layout(
        title="Expected Return vs Actual Return",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=390,
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis_title="Model Expected Return",
        yaxis_title="Actual Return",
        xaxis_tickformat=".0%",
        yaxis_tickformat=".0%",
    )
    return fig


def fig_alpha_timeline(rolling_df):
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=rolling_df["Start Date"],
            y=rolling_df["Alpha"],
            text=[pct(x) for x in rolling_df["Alpha"]],
            textposition="outside",
            marker_color=["#16a34a" if x >= 0 else "#dc2626" for x in rolling_df["Alpha"].fillna(0)],
        )
    )
    fig.add_hline(y=0, line_dash="dash", line_color="#111827")
    fig.update_layout(
        title="Alpha by Backtest Window",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=360,
        margin=dict(l=20, r=20, t=55, b=20),
        yaxis_title="Alpha vs Benchmark",
        yaxis_tickformat=".0%",
    )
    return fig


def fig_heatmap(p, years, currency):
    waccs = np.linspace(max(0.06, p["wacc"] - 0.025), min(0.18, p["wacc"] + 0.025), 9)
    tgs = np.linspace(0.01, min(0.05, p["wacc"] - 0.015), 9)

    z = []

    for w in waccs:
        row = []

        for tg in tgs:
            if tg >= w - 0.006:
                row.append(np.nan)
            else:
                iv, _, _ = dcf_value(
                    p,
                    p["g_mean"],
                    p["margin_mean"],
                    p["capex_mean"],
                    w,
                    tg,
                    years,
                )
                row.append(iv)

        z.append(row)

    fig = go.Figure(
        data=go.Heatmap(
            z=z,
            x=[f"{x * 100:.1f}%" for x in tgs],
            y=[f"{y * 100:.1f}%" for y in waccs],
            colorscale="RdYlGn",
            colorbar=dict(title=f"Value ({currency})"),
        )
    )

    fig.update_layout(
        title="WACC × Terminal Growth Sensitivity Heatmap",
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=430,
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis_title="Terminal Growth",
        yaxis_title="WACC",
    )

    return fig


# ---------------- REPORT EXPORT ----------------
def build_html_report(
    d,
    ticker,
    p,
    stats,
    implied_growth,
    scenario_vals,
    relative_vals,
    blended_value,
    score,
    rating,
    thesis_points,
    thesis_conclusion,
):
    today = datetime.now().strftime("%d %b %Y, %I:%M %p")
    thesis_html = "".join([f"<li>{point}</li>" for point in thesis_points])

    html = f"""
    <html>
    <head>
        <title>{ticker} Valuation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; background: #f6f8fb; color: #111827; padding: 32px; }}
            .report {{ max-width: 900px; margin: auto; background: white; border-radius: 18px; padding: 32px; box-shadow: 0 12px 30px rgba(0,0,0,0.08); }}
            h1 {{ margin-bottom: 4px; color: #0f172a; }}
            h2 {{ margin-top: 30px; border-bottom: 1px solid #e5e7eb; padding-bottom: 8px; }}
            .muted {{ color: #667085; }}
            .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin-top: 20px; }}
            .card {{ border: 1px solid #e5e7eb; border-radius: 14px; padding: 16px; background: #f9fafb; }}
            .label {{ font-size: 12px; color: #667085; font-weight: bold; }}
            .value {{ font-size: 22px; font-weight: 800; margin-top: 6px; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
            th, td {{ border: 1px solid #e5e7eb; padding: 10px; text-align: left; }}
            th {{ background: #f3f4f6; }}
            .disclaimer {{ margin-top: 30px; font-size: 12px; color: #667085; }}
        </style>
    </head>
    <body>
        <div class="report">
            <h1>{d['name']} ({ticker})</h1>
            <div class="muted">{d['sector']} • {d['currency']} • Generated {today}</div>

            <div class="grid">
                <div class="card"><div class="label">Current Price</div><div class="value">{money(p['current_price'], d['currency'])}</div></div>
                <div class="card"><div class="label">Monte Carlo P50</div><div class="value">{money(stats['p50'], d['currency'])}</div></div>
                <div class="card"><div class="label">Blended Value</div><div class="value">{money(blended_value, d['currency'])}</div></div>
                <div class="card"><div class="label">Margin of Safety</div><div class="value">{pct(stats['mos'])}</div></div>
                <div class="card"><div class="label">Probability Undervalued</div><div class="value">{pct(stats['prob'])}</div></div>
                <div class="card"><div class="label">Investment Score</div><div class="value">{score}/100</div></div>
            </div>

            <h2>Valuation Range</h2>
            <table>
                <tr><th>Metric</th><th>Value</th></tr>
                <tr><td>P10 Intrinsic Value</td><td>{money(stats['p10'], d['currency'])}</td></tr>
                <tr><td>P50 Intrinsic Value</td><td>{money(stats['p50'], d['currency'])}</td></tr>
                <tr><td>P90 Intrinsic Value</td><td>{money(stats['p90'], d['currency'])}</td></tr>
                <tr><td>Market-Implied Growth</td><td>{pct(implied_growth)}</td></tr>
            </table>

            <h2>Scenario Valuation</h2>
            <table>
                <tr><th>Scenario</th><th>Intrinsic Value</th></tr>
                <tr><td>Bear</td><td>{money(scenario_vals['Bear'], d['currency'])}</td></tr>
                <tr><td>Base</td><td>{money(scenario_vals['Base'], d['currency'])}</td></tr>
                <tr><td>Bull</td><td>{money(scenario_vals['Bull'], d['currency'])}</td></tr>
            </table>

            <h2>Relative Valuation</h2>
            <table>
                <tr><th>Method</th><th>Implied Value</th></tr>
                <tr><td>P/E Value</td><td>{money(relative_vals['P/E Value'], d['currency'])}</td></tr>
                <tr><td>Forward P/E Value</td><td>{money(relative_vals['Forward P/E Value'], d['currency'])}</td></tr>
                <tr><td>EV/EBITDA Value</td><td>{money(relative_vals['EV/EBITDA Value'], d['currency'])}</td></tr>
                <tr><td>Relative Blended Value</td><td>{money(relative_vals['Relative Blended Value'], d['currency'])}</td></tr>
            </table>

            <h2>Investment Thesis</h2>
            <ul>{thesis_html}</ul>
            <p><b>{thesis_conclusion}</b></p>

            <h2>Final View</h2>
            <p><b>Investment Rating:</b> {rating}</p>
            <p><b>Final Blended Value:</b> {money(blended_value, d['currency'])}</p>

            <div class="disclaimer">This report is generated for educational valuation analysis only and is not investment advice.</div>
        </div>
    </body>
    </html>
    """
    return html



# ---------------- FINAL UI OVERRIDES ----------------
st.markdown("""
<style>
[data-testid="stSearchbox"] label { display: none !important; }
.company-logo {
    width: 82px !important; height: 82px !important; border-radius: 22px !important;
    background: linear-gradient(145deg, #ffffff, #eef4ff) !important;
    border: 1px solid #dbe4f0 !important; display: flex !important; align-items: center !important;
    justify-content: center !important; overflow: hidden !important; position: relative !important;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.9), 0 14px 30px rgba(15,23,42,0.08) !important;
    flex-shrink: 0 !important;
}
.company-logo-img {
    width: 58px !important; height: 58px !important; object-fit: contain !important;
    position: absolute !important; inset: 12px !important; z-index: 2 !important;
}
.company-logo-text {
    width: 100% !important; height: 100% !important; display: flex !important; align-items: center !important; justify-content: center !important;
    font-size: 1.35rem !important; font-weight: 900 !important; color: #2563eb !important; letter-spacing: -0.02em !important; z-index: 1 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- UI ----------------
st.markdown(
    """
<div class="hero">
  <div class="hero-grid">
    <div>
      <div class="hero-topline">Institutional Equity Research Workbench</div>
      <h1>ValuEdge Terminal</h1>
      <p>Build a full investment view with DCF, Monte Carlo valuation range, expectation gap, peer multiples, risk scoring, thesis generation and pro backtesting.</p>
      <span class="pill">DCF Engine</span>
      <span class="pill">Monte Carlo</span>
      <span class="pill">Backtest Pro</span>
      <span class="pill">Research Export</span>
    </div>
    <div class="hero-kpis">
      <div class="hero-kpi"><b>IV</b><span>Intrinsic Value</span></div>
      <div class="hero-kpi"><b>P10/P50/P90</b><span>Valuation Range</span></div>
      <div class="hero-kpi"><b>Alpha</b><span>Backtest Validation</span></div>
      <div class="hero-kpi"><b>Score</b><span>Investment Rating</span></div>
    </div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

with st.expander("⚙️ Assumption Control Panel", expanded=False):
    st.caption("Adjust assumptions here instead of using a large sidebar. Keep defaults for a clean first run.")
    set1, set2, set3, set4, set5 = st.columns(5)
    with set1:
        years = st.slider("Projection years", 3, 10, 5)
    with set2:
        simulations = st.slider("Monte Carlo simulations", 1000, 30000, 8000, step=1000)
    with set3:
        terminal_growth_user = st.slider("Terminal growth", 1.0, 5.0, 3.0, step=0.1) / 100
    with set4:
        erp = st.slider("Equity risk premium", 4.0, 9.0, 5.5, step=0.1) / 100
    with set5:
        risk_free = st.slider("Risk-free rate", 2.0, 8.0, 4.5, step=0.1) / 100
    st.caption("Tip: for Indian stocks, try .NS or .BO suffixes.")

st.markdown("<div class='section-label'>🔎 Company Search</div>", unsafe_allow_html=True)
search_col, button_col = st.columns([5, 1.25], vertical_alignment="bottom")

with search_col:
    selected = st_searchbox(
        search_stocks,
        placeholder="Search ticker or company: TCS, Reliance, Apple, Adani...",
        label=None,
        key="stock_search",
    )

ticker = selected.split(" — ")[0].strip() if selected else None

# Keep valuation results visible after Streamlit reruns.
# Without this, clicking buttons inside tabs resets the app back to home.
if "run_model" not in st.session_state:
    st.session_state.run_model = False

if "last_ticker" not in st.session_state:
    st.session_state.last_ticker = None

if ticker != st.session_state.last_ticker:
    st.session_state.run_model = False
    st.session_state.run_backtest = False
    st.session_state.last_ticker = ticker

with button_col:
    if st.button("Run Valuation", disabled=not bool(ticker), use_container_width=True):
        st.session_state.run_model = True
        st.session_state.run_backtest = False

run = st.session_state.run_model


if not ticker:
    c1, c2, c3 = st.columns(3)

    for c, title, body in [
        (c1, "1. Search", "Type a company name and choose the correct ticker from the dropdown."),
        (c2, "2. Run", "The app fetches financial statements and calibrates assumptions automatically."),
        (c3, "3. Analyze", "Review value range, expectation gap, risk, peers and thesis."),
    ]:
        with c:
            st.markdown(
                f"<div class='card'><b>{title}</b><p class='small-note'>{body}</p></div>",
                unsafe_allow_html=True,
            )


if run and ticker:
    progress = st.progress(0)
    status = st.empty()
    rabbit_box = st.empty()
    rabbit_box.markdown(
        "<div class='rabbit-loader'><div class='rabbit-track'><span class='rabbit'>🐇</span></div><div class='rabbit-text'>Running valuation engine… fetching data, calibrating assumptions and building dashboard.</div></div>",
        unsafe_allow_html=True,
    )

    try:
        status.info("Fetching company data from Yahoo Finance...")
        d = fetch_data(ticker)
        progress.progress(20)

        status.info("Calibrating DCF assumptions...")
        p = calibrate(d, terminal_growth_user, erp, risk_free)
        progress.progress(45)

        status.info("Running Monte Carlo simulation...")
        sim_df = run_monte_carlo(p, simulations, years)

        if sim_df.empty:
            raise ValueError("Simulation failed because valid valuation cases were not generated.")

        stats = get_stats(sim_df, p["current_price"])
        implied_growth = reverse_dcf_growth(p, p["current_price"], years)
        growth_gap = p["g_mean"] - implied_growth if np.isfinite(implied_growth) else np.nan

        scenario_vals = scenario_valuation(p, years)
        relative_vals = relative_valuation(d)

        blend_inputs = [
            stats["p50"],
            scenario_vals["Base"],
            relative_vals["Relative Blended Value"],
        ]
        valid_blend_inputs = [x for x in blend_inputs if np.isfinite(x) and x > 0]
        blended_value = np.mean(valid_blend_inputs) if valid_blend_inputs else np.nan
        blended_gap = (
            (blended_value - p["current_price"]) / p["current_price"]
            if np.isfinite(blended_value) and p["current_price"]
            else np.nan
        )

        risk_metrics = risk_dashboard_metrics(d, p)
        score, rating, rating_class, score_df = investment_score(
            stats,
            p,
            implied_growth,
            growth_gap,
            scenario_vals,
            blended_gap,
            risk_metrics,
        )
        expectation_gap = expectation_gap_model(p, implied_growth, growth_gap)
        downside_risk = downside_risk_engine(sim_df, p["current_price"])
        thesis_points, thesis_conclusion = generate_investment_thesis(
            d,
            ticker,
            p,
            stats,
            implied_growth,
            growth_gap,
            blended_value,
            blended_gap,
            expectation_gap,
            downside_risk,
            score,
            rating,
        )

        peer_list = default_peers(ticker)
        peer_tickers = [ticker] + peer_list
        peer_df = fetch_peer_data(peer_tickers)

        progress.progress(75)
        status.info("Building charts and dashboard...")
        progress.progress(100)
        status.empty()
        progress.empty()
        rabbit_box.empty()

        logo_url = get_company_logo_url(ticker, d.get("website"), d.get("name"))
        initials = company_initials(d["name"])
        img_html = (
            f"<img src='{logo_url}' class='company-logo-img' referrerpolicy='no-referrer' "
            f"onerror=\"this.style.display='none';\">"
            if logo_url
            else ""
        )
        logo_html = (
            f"<div class='company-logo'>"
            f"<div class='company-logo-text'>{initials}</div>"
            f"{img_html}"
            f"</div>"
        )

        company_card_html = (
            f"<div class='company-card'>"
            f"<div class='company-left'>"
            f"{logo_html}"
            f"<div>"
            f"<div class='company-name'>{d['name']} ({ticker})</div>"
            f"<div class='company-meta'>{d['sector']} • {d['currency']} • Updated {datetime.now().strftime('%d %b %Y, %I:%M %p')}</div>"
            f"</div>"
            f"</div>"
            f"<div class='verdict-badge {stats['cls']}'>{stats['verdict']}</div>"
            f"</div>"
        )
        st.markdown(company_card_html, unsafe_allow_html=True)

        st.markdown(
            f"""
<div class='metric-grid'>
  <div class='metric-card'><div class='metric-label'>Current Price</div><div class='metric-value'>{money(p['current_price'], d['currency'])}</div><div class='metric-sub'>Live market reference</div></div>
  <div class='metric-card'><div class='metric-label'>P50 Intrinsic Value</div><div class='metric-value'>{money(stats['p50'], d['currency'])}</div><div class='metric-sub'>Median simulation value</div></div>
  <div class='metric-card'><div class='metric-label'>Margin of Safety</div><div class='metric-value'>{pct(stats['mos'])}</div><div class='metric-sub'>P50 value vs price</div></div>
  <div class='metric-card'><div class='metric-label'>Probability Undervalued</div><div class='metric-value'>{pct(stats['prob'])}</div><div class='metric-sub'>Monte Carlo outcomes</div></div>
  <div class='metric-card'><div class='metric-label'>Market Growth</div><div class='metric-value'>{pct(implied_growth)}</div><div class='metric-sub'>Reverse DCF estimate</div></div>
  <div class='metric-card'><div class='metric-label'>Blended Value</div><div class='metric-value'>{money(blended_value, d['currency'])}</div><div class='metric-sub'>DCF + scenario + relative</div></div>
  <div class='metric-card'><div class='metric-label'>Investment Score</div><div class='metric-value'>{score}/100</div><div class='metric-sub'>{rating}</div></div>
  <div class='metric-card'><div class='metric-label'>Expectation Gap</div><div class='metric-value'>{pct(growth_gap)}</div><div class='metric-sub'>{expectation_gap['label']}</div></div>
  <div class='metric-card'><div class='metric-label'>30% Downside Risk</div><div class='metric-value'>{pct(downside_risk['prob_30_loss'])}</div><div class='metric-sub'>{downside_risk['label']}</div></div>
  <div class='metric-card'><div class='metric-label'>Model View</div><div class='metric-value'>{stats['verdict'].split('/')[0]}</div><div class='metric-sub'>Valuation signal</div></div>
</div>
""",
            unsafe_allow_html=True,
        )

        insight_html = (
            f"<div class='section-label'>💡 Clickable Valuation Insights</div>"
            f"<div class='valuation-insights-grid'>"
            f"<details open class='insight-details'><summary>Margin of Safety</summary><p>The model shows a margin of safety of <b>{pct(stats['mos'])}</b>. Positive values suggest the estimated intrinsic value is above market price; negative values suggest the stock may already be expensive.</p></details>"
            f"<details open class='insight-details'><summary>Expectation Gap</summary><p>Market-implied growth is <b>{pct(implied_growth)}</b> versus model growth of <b>{pct(p['g_mean'])}</b>. The gap helps identify whether expectations look conservative or stretched.</p></details>"
            f"<details open class='insight-details'><summary>Risk-Adjusted View</summary><p>The investment score is <b>{score}/100</b> with a model rating of <b>{rating}</b>. This combines valuation upside, scenario strength, probabilistic support and financial risk.</p></details>"
            f"</div>"
        )
        st.markdown(insight_html, unsafe_allow_html=True)

        tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs(
            [
                "🏠 Overview",
                "🎲 Monte Carlo",
                "🧭 Sensitivity",
                "🔥 Heatmap",
                "🛡️ Risk",
                "🏢 Peers",
                "📈 Backtest Pro",
                "📤 Export",
            ]
        )

        with tab1:
            st.markdown("### Executive Valuation Overview")

            top_left, top_right = st.columns([1.35, 1])
            with top_left:
                st.plotly_chart(fig_price(d["hist"], ticker), use_container_width=True)

            with top_right:
                st.markdown("#### Core Assumptions")
                assumptions = pd.DataFrame(
                    {
                        "Assumption": [
                            "Revenue Growth",
                            "Market-Implied Growth",
                            "Growth Gap",
                            "EBIT Margin",
                            "CapEx / Revenue",
                            "Tax Rate",
                            "WACC",
                            "Terminal Growth",
                        ],
                        "Value": [
                            pct(p["g_mean"]),
                            pct(implied_growth),
                            pct(growth_gap),
                            pct(p["margin_mean"]),
                            pct(p["capex_mean"]),
                            pct(p["tax_rate"]),
                            pct(p["wacc"]),
                            pct(p["terminal_growth"]),
                        ],
                    }
                )
                st.dataframe(assumptions, use_container_width=True, hide_index=True)

            st.markdown("---")
            st.markdown("### Visual Valuation Dashboard")
            chart_left, chart_right = st.columns(2)
            with chart_left:
                st.plotly_chart(fig_scenarios(scenario_vals, p["current_price"], d["currency"]), use_container_width=True)
            with chart_right:
                st.plotly_chart(fig_valuation_stack(stats, scenario_vals, relative_vals, blended_value, d["currency"]), use_container_width=True)

            st.markdown("### Expectation Gap Model")
            eg1, eg2, eg3 = st.columns(3)
            with eg1:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Model Growth</div><div class='metric-value'>{pct(p['g_mean'])}</div><div class='metric-sub'>Historical calibration</div></div>", unsafe_allow_html=True)
            with eg2:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Market-Implied Growth</div><div class='metric-value'>{pct(implied_growth)}</div><div class='metric-sub'>Reverse DCF estimate</div></div>", unsafe_allow_html=True)
            with eg3:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Expectation Gap</div><div class='metric-value'>{pct(growth_gap)}</div><div class='metric-sub'>{expectation_gap['label']}</div></div>", unsafe_allow_html=True)

            st.markdown(f"<div class='verdict-badge {expectation_gap['class']}'>{expectation_gap['label']}</div>", unsafe_allow_html=True)
            st.info(expectation_gap["message"])

            st.markdown("### Downside Risk Engine")
            dr1, dr2, dr3, dr4 = st.columns(4)
            with dr1:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>P5 Worst-Case Value</div><div class='metric-value'>{money(downside_risk['p5'], d['currency'])}</div><div class='metric-sub'>5th percentile</div></div>", unsafe_allow_html=True)
            with dr2:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>10% Loss Probability</div><div class='metric-value'>{pct(downside_risk['prob_10_loss'])}</div><div class='metric-sub'>Below 90% of price</div></div>", unsafe_allow_html=True)
            with dr3:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>20% Loss Probability</div><div class='metric-value'>{pct(downside_risk['prob_20_loss'])}</div><div class='metric-sub'>Below 80% of price</div></div>", unsafe_allow_html=True)
            with dr4:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>30% Loss Probability</div><div class='metric-value'>{pct(downside_risk['prob_30_loss'])}</div><div class='metric-sub'>Below 70% of price</div></div>", unsafe_allow_html=True)

            st.markdown(f"<div class='verdict-badge {downside_risk['class']}'>{downside_risk['label']}</div>", unsafe_allow_html=True)
            st.info(downside_risk["message"])

            st.markdown("### Valuation Summary")
            v1, v2, v3, v4 = st.columns(4)
            with v1:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Monte Carlo P50</div><div class='metric-value'>{money(stats['p50'], d['currency'])}</div><div class='metric-sub'>Probabilistic fair value</div></div>", unsafe_allow_html=True)
            with v2:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Scenario Base</div><div class='metric-value'>{money(scenario_vals['Base'], d['currency'])}</div><div class='metric-sub'>Base-case DCF value</div></div>", unsafe_allow_html=True)
            with v3:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Relative Value</div><div class='metric-value'>{money(relative_vals['Relative Blended Value'], d['currency'])}</div><div class='metric-sub'>Multiples-based value</div></div>", unsafe_allow_html=True)
            with v4:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Final Blended Value</div><div class='metric-value'>{money(blended_value, d['currency'])}</div><div class='metric-sub'>Combined valuation output</div></div>", unsafe_allow_html=True)

            st.markdown("### Scenario Valuation")
            scenario_df = pd.DataFrame(
                {
                    "Scenario": ["Bear", "Base", "Bull"],
                    "Intrinsic Value": [
                        money(scenario_vals["Bear"], d["currency"]),
                        money(scenario_vals["Base"], d["currency"]),
                        money(scenario_vals["Bull"], d["currency"]),
                    ],
                    "View": [
                        "Low growth, lower margin, higher discount rate",
                        "Model-calibrated central case",
                        "Higher growth, stronger margin, lower discount rate",
                    ],
                }
            )
            st.dataframe(scenario_df, use_container_width=True, hide_index=True)

            st.markdown("### Relative Valuation")
            relative_df = pd.DataFrame(
                {
                    "Method": [
                        "P/E Value",
                        "Forward P/E Value",
                        "EV/EBITDA Value",
                        "Relative Blended Value",
                    ],
                    "Implied Value": [
                        money(relative_vals["P/E Value"], d["currency"]),
                        money(relative_vals["Forward P/E Value"], d["currency"]),
                        money(relative_vals["EV/EBITDA Value"], d["currency"]),
                        money(relative_vals["Relative Blended Value"], d["currency"]),
                    ],
                }
            )
            st.dataframe(relative_df, use_container_width=True, hide_index=True)

            st.markdown("### Investment Score")
            st.plotly_chart(fig_score_gauge(score, rating), use_container_width=True)
            s1, s2 = st.columns([0.45, 1])
            with s1:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Final Rating</div><div class='metric-value'>{score}/100</div><div class='metric-sub'>{rating}</div></div>", unsafe_allow_html=True)
                st.markdown(f"<div class='verdict-badge {rating_class}'>{rating}</div>", unsafe_allow_html=True)
            with s2:
                st.dataframe(score_df, use_container_width=True, hide_index=True)

            st.markdown("### AI-Style Investment Thesis")
            st.markdown(
                "<div class='card'>"
                "<b>Generated Thesis</b><br><br>"
                + "<br><br>".join([f"• {point}" for point in thesis_points])
                + f"<br><br><b>{thesis_conclusion}</b>"
                + "</div>",
                unsafe_allow_html=True,
            )

            st.markdown("### Model Interpretation")
            if np.isfinite(blended_gap):
                if blended_gap > 0.20:
                    st.success(
                        f"The final blended valuation suggests upside of {pct(blended_gap)} versus the current market price. "
                        f"The model indicates a potentially attractive valuation setup."
                    )
                elif blended_gap < -0.20:
                    st.warning(
                        f"The final blended valuation suggests downside of {pct(abs(blended_gap))} versus the current market price. "
                        f"The stock may be pricing in strong future expectations."
                    )
                else:
                    st.info(
                        "The final blended valuation is broadly close to the current market price. "
                        "This suggests a balanced risk-reward profile."
                    )

            st.caption("This dashboard is for educational valuation analysis only and should not be treated as investment advice.")

        with tab2:
            st.plotly_chart(
                fig_distribution(sim_df, stats, p["current_price"], d["currency"]),
                use_container_width=True,
            )
            st.dataframe(sim_df.head(100), use_container_width=True)

        with tab3:
            st.plotly_chart(fig_tornado(sim_df), use_container_width=True)
            st.caption(
                "Positive values increase intrinsic value; negative values reduce intrinsic value. WACC usually has the largest negative impact."
            )

        with tab4:
            st.plotly_chart(fig_heatmap(p, years, d["currency"]), use_container_width=True)
            st.caption(
                "Professional DCF sensitivity table showing how valuation changes under different WACC and terminal growth assumptions."
            )

        with tab5:
            st.markdown("#### Risk Dashboard")
            r1, r2, r3, r4 = st.columns(4)
            with r1:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Beta</div><div class='metric-value'>{d['beta']:.2f}</div><div class='metric-sub'>Market sensitivity</div></div>", unsafe_allow_html=True)
            with r2:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>WACC</div><div class='metric-value'>{pct(p['wacc'])}</div><div class='metric-sub'>Discount rate</div></div>", unsafe_allow_html=True)
            with r3:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Debt / Market Cap</div><div class='metric-value'>{pct(risk_metrics['Debt / Market Cap'])}</div><div class='metric-sub'>Leverage pressure</div></div>", unsafe_allow_html=True)
            with r4:
                coverage = risk_metrics["Interest Coverage"]
                coverage_text = f"{coverage:.1f}x" if np.isfinite(coverage) else "N/A"
                st.markdown(f"<div class='metric-card'><div class='metric-label'>Interest Coverage</div><div class='metric-value'>{coverage_text}</div><div class='metric-sub'>EBIT / Interest</div></div>", unsafe_allow_html=True)

            st.markdown(f"<div class='verdict-badge {risk_metrics['Risk Class']}'>{risk_metrics['Risk Label']}</div>", unsafe_allow_html=True)
            risk_df = pd.DataFrame(
                {
                    "Risk Metric": [
                        "Cost of Equity",
                        "After-tax Cost of Debt",
                        "Net Debt",
                        "Debt / Market Cap",
                        "Interest Coverage",
                    ],
                    "Value": [
                        pct(p["cost_equity"]),
                        pct(p["cost_debt_after_tax"]),
                        money(p["net_debt"], d["currency"]),
                        pct(risk_metrics["Debt / Market Cap"]),
                        coverage_text,
                    ],
                }
            )
            st.dataframe(risk_df, use_container_width=True, hide_index=True)
            st.info(
                "Risk dashboard helps evaluate whether valuation upside is supported by balance sheet strength. High leverage or weak interest coverage can reduce the reliability of DCF upside."
            )

        with tab6:
            st.markdown("#### Peer Benchmarking")
            if peer_df.empty or len(peer_df) <= 1:
                st.info(
                    "No default peers were available for this ticker. Peer benchmarking works best for common large-cap companies."
                )
            else:
                display_peer_df = peer_df.copy()
                display_peer_df["Market Cap"] = display_peer_df["Market Cap"].apply(lambda x: money(x, d["currency"]))
                for col in ["P/E", "Forward P/E", "EV/EBITDA", "P/B"]:
                    display_peer_df[col] = display_peer_df[col].apply(
                        lambda x: f"{x:.1f}x" if pd.notna(x) and np.isfinite(x) else "N/A"
                    )

                st.dataframe(display_peer_df, use_container_width=True, hide_index=True)
                st.plotly_chart(fig_peer_multiples(peer_df), use_container_width=True)

                selected_row = peer_df[peer_df["Ticker"] == ticker]
                if not selected_row.empty:
                    selected_pe = selected_row["P/E"].iloc[0]
                    peer_median_pe = peer_df[peer_df["Ticker"] != ticker]["P/E"].median()
                    if np.isfinite(selected_pe) and np.isfinite(peer_median_pe):
                        pe_discount = (selected_pe - peer_median_pe) / peer_median_pe
                        if pe_discount < -0.15:
                            st.success(f"{ticker} trades at a P/E discount of about {pct(abs(pe_discount))} versus the peer median.")
                        elif pe_discount > 0.15:
                            st.warning(f"{ticker} trades at a P/E premium of about {pct(pe_discount)} versus the peer median.")
                        else:
                            st.info(f"{ticker} trades broadly in line with the peer median P/E.")

                st.caption(
                    "Peer benchmarking is based on available Yahoo Finance multiples. Use it as a relative valuation reference, not as a standalone investment decision."
                )


        with tab7:
            st.markdown("#### Backtesting Engine Pro")
            st.caption(
                "Tests whether the valuation signal had predictive power using both a single historical test and a rolling backtest with alpha, hit rate and reliability score."
            )

            bt_mode = st.radio(
                "Backtest mode",
                ["Single Point Backtest", "Rolling Pro Backtest"],
                horizontal=True,
            )

            if bt_mode == "Single Point Backtest":
                bt_col1, bt_col2, bt_col3 = st.columns(3)

                with bt_col1:
                    backtest_start = st.date_input(
                        "Backtest start date",
                        value=pd.to_datetime("2021-01-01"),
                        key="single_backtest_start",
                    )

                with bt_col2:
                    holding_years = st.slider(
                        "Future holding period",
                        1,
                        5,
                        3,
                        key="single_holding_years",
                    )

                with bt_col3:
                    st.write("")
                    st.write("")

                    if "run_backtest" not in st.session_state:
                        st.session_state.run_backtest = False

                    if st.button("Run Single Backtest"):
                        st.session_state.run_backtest = True

                    run_backtest_btn = st.session_state.run_backtest

                if run_backtest_btn:
                    try:
                        bt_summary, bt_sim = run_simple_backtest(
                            ticker,
                            backtest_start,
                            holding_years,
                            terminal_growth_user,
                            erp,
                            risk_free,
                            years,
                        )

                        b1, b2, b3, b4 = st.columns(4)

                        with b1:
                            st.markdown(
                                f"<div class='metric-card'><div class='metric-label'>Starting Price</div><div class='metric-value'>{money(bt_summary['Starting Price'], d['currency'])}</div><div class='metric-sub'>{bt_summary['Backtest Start Date']}</div></div>",
                                unsafe_allow_html=True,
                            )

                        with b2:
                            st.markdown(
                                f"<div class='metric-card'><div class='metric-label'>Ending Price</div><div class='metric-value'>{money(bt_summary['Ending Price'], d['currency'])}</div><div class='metric-sub'>{bt_summary['Backtest End Date']}</div></div>",
                                unsafe_allow_html=True,
                            )

                        with b3:
                            st.markdown(
                                f"<div class='metric-card'><div class='metric-label'>Actual Return</div><div class='metric-value'>{pct(bt_summary['Actual Return'])}</div><div class='metric-sub'>Future realized return</div></div>",
                                unsafe_allow_html=True,
                            )

                        with b4:
                            st.markdown(
                                f"<div class='metric-card'><div class='metric-label'>Model Signal</div><div class='metric-value'>{bt_summary['Model Signal']}</div><div class='metric-sub'>Correct: {bt_summary['Signal Correct']}</div></div>",
                                unsafe_allow_html=True,
                            )

                        st.plotly_chart(
                            fig_backtest_result(bt_summary, d["currency"]),
                            use_container_width=True,
                        )

                        bt_table = pd.DataFrame(
                            {
                                "Metric": [
                                    "Backtest Start Date",
                                    "Backtest End Date",
                                    "Starting Price",
                                    "Ending Price",
                                    "Actual Return",
                                    "Historical Model Value",
                                    "Model Expected Return",
                                    "Model Signal",
                                    "Signal Correct",
                                    "Forecast Error",
                                    "Hit Rate",
                                    "Model Growth",
                                    "Market-Implied Growth",
                                    "Expectation Gap",
                                    "Monte Carlo P50",
                                ],
                                "Value": [
                                    bt_summary["Backtest Start Date"],
                                    bt_summary["Backtest End Date"],
                                    money(bt_summary["Starting Price"], d["currency"]),
                                    money(bt_summary["Ending Price"], d["currency"]),
                                    pct(bt_summary["Actual Return"]),
                                    money(bt_summary["Historical Model Value"], d["currency"]),
                                    pct(bt_summary["Model Expected Return"]),
                                    bt_summary["Model Signal"],
                                    bt_summary["Signal Correct"],
                                    pct(bt_summary["Forecast Error"]),
                                    pct(bt_summary["Hit Rate"]),
                                    pct(bt_summary["Model Growth"]),
                                    pct(bt_summary["Market-Implied Growth"]),
                                    pct(bt_summary["Expectation Gap"]),
                                    money(bt_summary["Monte Carlo P50"], d["currency"]),
                                ],
                            }
                        )

                        st.dataframe(bt_table, use_container_width=True, hide_index=True)

                        st.download_button(
                            "Download Single Backtest CSV",
                            bt_table.to_csv(index=False),
                            file_name=f"{ticker}_single_backtest.csv",
                        )

                        if bt_summary["Signal Correct"] == "Yes":
                            st.success("Backtest result: the model signal was directionally correct.")
                        else:
                            st.warning("Backtest result: the model signal was not directionally correct.")

                    except Exception as ex:
                        st.error(f"Backtest failed: {ex}")
                        st.info("Try an older start date or a shorter holding period.")

            else:
                st.markdown("##### Rolling Pro Backtest Settings")
                default_benchmark = default_benchmark_for_ticker(ticker)
                rb1, rb2, rb3, rb4, rb5 = st.columns(5)

                with rb1:
                    rolling_first = st.date_input(
                        "First test start",
                        value=pd.to_datetime("2016-01-01"),
                        key="rolling_first",
                    )
                with rb2:
                    rolling_last = st.date_input(
                        "Last test start",
                        value=pd.to_datetime("2021-01-01"),
                        key="rolling_last",
                    )
                with rb3:
                    rolling_step = st.selectbox(
                        "Rebalance gap",
                        [6, 12],
                        index=1,
                        format_func=lambda x: f"Every {x} months",
                    )
                with rb4:
                    rolling_holding = st.slider(
                        "Holding period",
                        1,
                        5,
                        3,
                        key="rolling_holding",
                    )
                with rb5:
                    benchmark_ticker = st.text_input(
                        "Benchmark",
                        value=default_benchmark,
                        help="Use ^NSEI for NIFTY 50, ^BSESN for Sensex, ^GSPC for S&P 500.",
                    )

                run_rolling = st.button("Run Rolling Pro Backtest")

                if run_rolling:
                    try:
                        rolling_df, rolling_metrics = run_rolling_backtest(
                            ticker,
                            rolling_first,
                            rolling_last,
                            rolling_step,
                            rolling_holding,
                            terminal_growth_user,
                            erp,
                            risk_free,
                            years,
                            benchmark_ticker,
                        )

                        m1, m2, m3, m4, m5 = st.columns(5)
                        with m1:
                            st.markdown(f"<div class='metric-card'><div class='metric-label'>Observations</div><div class='metric-value'>{rolling_metrics['Observations']}</div><div class='metric-sub'>Rolling windows</div></div>", unsafe_allow_html=True)
                        with m2:
                            st.markdown(f"<div class='metric-card'><div class='metric-label'>Hit Rate</div><div class='metric-value'>{pct(rolling_metrics['Hit Rate'])}</div><div class='metric-sub'>Directional accuracy</div></div>", unsafe_allow_html=True)
                        with m3:
                            st.markdown(f"<div class='metric-card'><div class='metric-label'>Avg Alpha</div><div class='metric-value'>{pct(rolling_metrics['Average Alpha'])}</div><div class='metric-sub'>Vs {rolling_metrics['Benchmark']}</div></div>", unsafe_allow_html=True)
                        with m4:
                            st.markdown(f"<div class='metric-card'><div class='metric-label'>Avg Actual Return</div><div class='metric-value'>{pct(rolling_metrics['Average Actual Return'])}</div><div class='metric-sub'>Future return</div></div>", unsafe_allow_html=True)
                        with m5:
                            st.markdown(f"<div class='metric-card'><div class='metric-label'>Reliability Score</div><div class='metric-value'>{rolling_metrics['Credibility Score']}/100</div><div class='metric-sub'>{rolling_metrics['Reliability Label']}</div></div>", unsafe_allow_html=True)

                        st.markdown(f"<div class='verdict-badge {rolling_metrics['Reliability Class']}'>{rolling_metrics['Reliability Label']}</div>", unsafe_allow_html=True)

                        c_left, c_right = st.columns(2)
                        with c_left:
                            st.plotly_chart(fig_rolling_backtest_returns(rolling_df), use_container_width=True)
                        with c_right:
                            st.plotly_chart(fig_expected_vs_actual(rolling_df), use_container_width=True)

                        st.plotly_chart(fig_alpha_timeline(rolling_df), use_container_width=True)

                        display_roll = rolling_df.copy()
                        for col in ["Expected Return", "Actual Return", "Benchmark Return", "Alpha", "Forecast Error", "Absolute Error", "Expectation Gap", "Model Growth", "Market-Implied Growth"]:
                            if col in display_roll.columns:
                                display_roll[col] = display_roll[col].apply(pct)
                        for col in ["Starting Price", "Ending Price", "Model Value"]:
                            if col in display_roll.columns:
                                display_roll[col] = display_roll[col].apply(lambda x: money(x, d["currency"]))
                        display_roll["Correct"] = display_roll["Correct"].apply(lambda x: "Yes" if x == 1 else "No")

                        st.markdown("##### Rolling Backtest Table")
                        st.dataframe(display_roll, use_container_width=True, hide_index=True)

                        summary_table = pd.DataFrame(
                            {
                                "Metric": [
                                    "Observations",
                                    "Hit Rate",
                                    "Average Expected Return",
                                    "Average Actual Return",
                                    "Average Alpha",
                                    "Mean Absolute Error",
                                    "Alpha Consistency",
                                    "Credibility Score",
                                    "Reliability Label",
                                    "Benchmark",
                                ],
                                "Value": [
                                    rolling_metrics["Observations"],
                                    pct(rolling_metrics["Hit Rate"]),
                                    pct(rolling_metrics["Average Expected Return"]),
                                    pct(rolling_metrics["Average Actual Return"]),
                                    pct(rolling_metrics["Average Alpha"]),
                                    pct(rolling_metrics["Mean Absolute Error"]),
                                    pct(rolling_metrics["Alpha Consistency"]),
                                    f"{rolling_metrics['Credibility Score']}/100",
                                    rolling_metrics["Reliability Label"],
                                    rolling_metrics["Benchmark"],
                                ],
                            }
                        )

                        st.download_button(
                            "Download Rolling Backtest CSV",
                            rolling_df.to_csv(index=False),
                            file_name=f"{ticker}_rolling_pro_backtest.csv",
                        )

                        st.download_button(
                            "Download Backtest Scorecard CSV",
                            summary_table.to_csv(index=False),
                            file_name=f"{ticker}_backtest_scorecard.csv",
                        )

                        st.info(
                            "Professional note: this is a rolling signal-validation engine. It is stronger than a single-date test, but Yahoo Finance does not provide perfect point-in-time financial statements, so treat it as model validation rather than institutional-grade audit backtesting."
                        )

                    except Exception as ex:
                        st.error(f"Rolling backtest failed: {ex}")
                        st.info("Try fewer windows, older dates, or a shorter holding period.")

        with tab8:
            st.markdown("#### Data Quality")
            if d["fallbacks"]:
                st.warning("Fallbacks used: " + "; ".join(d["fallbacks"]))
            else:
                st.success("Core market data loaded without major fallbacks.")

            st.download_button(
                "Download Monte Carlo CSV",
                sim_df.to_csv(index=False),
                file_name=f"{ticker}_monte_carlo.csv",
            )

            st.download_button(
                "Download Assumptions CSV",
                assumptions.to_csv(index=False),
                file_name=f"{ticker}_assumptions.csv",
            )

            export_summary = pd.DataFrame(
                {
                    "Metric": [
                        "Current Price",
                        "Monte Carlo P10",
                        "Monte Carlo P50",
                        "Monte Carlo P90",
                        "Market-Implied Growth",
                        "Expectation Gap",
                        "Expectation Gap Label",
                        "Scenario Bear",
                        "Scenario Base",
                        "Scenario Bull",
                        "Relative Blended Value",
                        "Final Blended Value",
                        "Margin of Safety",
                        "Probability Undervalued",
                        "P5 Downside Value",
                        "10% Loss Probability",
                        "20% Loss Probability",
                        "30% Loss Probability",
                        "Downside Risk Label",
                        "Investment Score",
                        "Investment Rating",
                    ],
                    "Value": [
                        money(p["current_price"], d["currency"]),
                        money(stats["p10"], d["currency"]),
                        money(stats["p50"], d["currency"]),
                        money(stats["p90"], d["currency"]),
                        pct(implied_growth),
                        pct(growth_gap),
                        expectation_gap["label"],
                        money(scenario_vals["Bear"], d["currency"]),
                        money(scenario_vals["Base"], d["currency"]),
                        money(scenario_vals["Bull"], d["currency"]),
                        money(relative_vals["Relative Blended Value"], d["currency"]),
                        money(blended_value, d["currency"]),
                        pct(stats["mos"]),
                        pct(stats["prob"]),
                        money(downside_risk["p5"], d["currency"]),
                        pct(downside_risk["prob_10_loss"]),
                        pct(downside_risk["prob_20_loss"]),
                        pct(downside_risk["prob_30_loss"]),
                        downside_risk["label"],
                        f"{score}/100",
                        rating,
                    ],
                }
            )

            st.download_button(
                "Download Valuation Summary CSV",
                export_summary.to_csv(index=False),
                file_name=f"{ticker}_valuation_summary.csv",
            )

            html_report = build_html_report(
                d,
                ticker,
                p,
                stats,
                implied_growth,
                scenario_vals,
                relative_vals,
                blended_value,
                score,
                rating,
                thesis_points,
                thesis_conclusion,
            )

            st.download_button(
                "Download HTML Valuation Report",
                html_report,
                file_name=f"{ticker}_valuation_report.html",
                mime="text/html",
            )

    except Exception as ex:
        progress.empty()
        status.empty()
        rabbit_box.empty()
        st.error(f"Could not complete valuation for {ticker}. Reason: {ex}")
        st.info("Try another ticker, or use Yahoo suffixes like .NS and .BO for Indian stocks.")
