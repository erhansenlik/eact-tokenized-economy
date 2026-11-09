"""Generate journal-specific manuscript variants from shared sections in common/.
Author: Erhan Senlik. Each variant: <dir>/main.tex (elsarticle), <dir>/highlights.txt."""
import os, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))

PREAMBLE = r"""\documentclass[preprint,12pt,%(cls)s]{elsarticle}
\usepackage{amsmath,amssymb,amsthm,booktabs,xcolor,graphicx}
\usepackage{xurl}
\usepackage[hidelinks]{hyperref}
\graphicspath{{../figures/}}
\newtheorem{proposition}{Proposition}
\newcommand{\pending}[1]{\textcolor{red}{[PENDING: #1]}}
\newcommand{\nocopy}[1]{\textcolor{orange}{[CITATION BLOCKED -- no copy in resources/: #1]}}
\journal{%(journal)s}
\begin{document}
\begin{frontmatter}
\title{%(title)s}
\author{Erhan \c{S}enlik}
\affiliation{organization={Hacettepe University, Chemical Engineering Department},city={Ankara},country={Türkiye}}
\begin{abstract}
%(abstract)s
\end{abstract}
\begin{keyword}
%(keywords)s
\end{keyword}
\end{frontmatter}
"""
END = r"""
\input{../common/declarations}
\bibliographystyle{%(bst)s}
\bibliography{../references}
\end{document}
"""
FACTS = ("Over September 2025 to September 2026, the energy-implied price of a standard LLM query ranges from 0.8 to "
         "32 USD/kWh across developers, a pooled median of about sixty times US industrial electricity, whereas the median "
         "energy-implied price of newly issued Bitcoin lies within about 20\\% of electricity prices.")

V = {}
# ---------------------------------------------------------------- Applied Energy
V['applied_energy'] = dict(
    cls='3p', journal='Applied Energy', bst='elsarticle-num',
    title=r"Pricing artificial intelligence in energy units: energy-implied prices of large language model inference and crypto tokens, and an energy-anchored compute token",
    abstract=("The electricity demand of artificial intelligence is now dominated by inference, yet inference is sold in money per "
              "token, with no explicit link to the energy it consumes. This paper expresses the prices of large language model (LLM) "
              "inference and of crypto tokens in a common physical unit, the kilowatt-hour, and proposes the Energy-Anchored Compute "
              "Token (EACT), a claim on a fixed quantity of inference energy whose fiat price follows an electricity-cost index. "
              "Using listed prices of the flagship models of nine developers, per-query energy estimates at the facility boundary, "
              "network energy of Bitcoin, Ethereum, Solana and the XRP Ledger, and electricity prices in the United States, China and "
              + "T\\\"urkiye, " + FACTS[0].lower() + FACTS[1:] +
              " An energy anchor stabilises user costs only if the chosen "
              "electricity index is less volatile than token prices; this holds for US industrial and Chinese tariffs but not for the "
              "Turkish day-ahead price. A market simulation shows that an EACT index is as stable as a quarterly list price under a "
              "stable index and passes efficiency gains to users. At DeepSeek-V3 scale, electricity is 2.7--4.8\\% of the "
              "rental-equivalent cost of training, so low wholesale prices alone do not make LLM training competitive."),
    keywords=r"AI energy use \sep energy per token \sep electricity prices \sep large language models \sep unit of account \sep Bitcoin mining \sep data centres",
    highlights=["LLM inference priced 8 to 370 times the cost of its embodied electricity",
                "Newly issued Bitcoin is priced within about 20% of electricity cost",
                "Energy anchor stabilises AI prices only under a low-volatility power index",
                "An energy-anchored token passes AI efficiency gains to users by design",
                "Electricity is 2.7-4.8% of LLM training cost at DeepSeek-V3 scale"],
    intro=r"""\section{Introduction}
The electricity consumed by artificial intelligence (AI) has become a concern for grid planning and energy policy, and inference, rather than training, has been reported to account for most of the power consumed by deployed large language model (LLM) services \citep{niu2026tokenpowerbench}. The energy of a single query is now estimated at production scale with quantified uncertainty \citep{oviedo2026energy}, energy per token has been proposed as a primary efficiency metric \citep{wilhelm2025energypertoken}, and inference has been characterised as energy-to-token production under constraints of delivered power, cooling and utilisation \citep{liu2026energytotoken}.

Prices, by contrast, are set in money per token and are not systematically related to that physical production function: listed API prices vary by more than an order of magnitude across providers \citep{liu2026energytotoken}, and measurements on GPU platforms show a mismatch between token-based pricing and the energy structure of a request \citep{vellaisamy2026energy}. From an energy perspective the question is therefore how much of the price of AI is energy, and whether energy could serve as the unit in which AI compute is priced.

This paper answers both parts. We measure, over twelve months, the \emph{energy-implied price} of LLM inference (price divided by embodied energy) for the flagship models of nine developers and compare it with electricity prices in the United States, China and T\"urkiye and with the same quantity for four crypto assets, one of which (Bitcoin) is produced by expending electricity. We then propose the Energy-Anchored Compute Token (EACT), a claim on a fixed quantity of inference energy with a fiat price derived from an electricity-cost index, derive when it stabilises user costs, test this in a market simulation, and estimate the electricity cost of training a competitive LLM in T\"urkiye.
""",
    order=['related', 'model', 'energy', 'data', 'results', 'simulation', 'turkiye'],
    discussion=r"""\section{Discussion}
\paragraph{Energy is a small share of the price of AI.} With a pooled median markup of about sixty times US industrial electricity (Table~\ref{tab:mu}), electricity is about 1.6\% of the price a user pays for a standard query at the pooled median (0.3--10\% across developers), and 2.7--4.8\% of the rental-equivalent cost of training (Table~\ref{tab:train}). Energy efficiency gains therefore lower providers' costs far more in relative terms than they lower users' prices, unless pricing passes them through, which is the property EACT is designed to have (Proposition~\ref{prop:passthrough}).

\paragraph{Choice of electricity index.} Proposition~\ref{prop:vol} and the simulation show that the anchor is only as stable as its index. Regulated or averaged industrial prices (USA, China) satisfy the stability condition; a spot price with the variability of the Turkish day-ahead market in spring 2026 does not. For energy-market design this suggests indexing to a contract or averaged price rather than to the day-ahead price.

\paragraph{Comparison with Bitcoin.} Newly issued Bitcoin is the one observed market in which a token is priced close to its energy cost; its energy-implied price lies between Turkish wholesale and US or Chinese industrial prices, consistent with miners operating at or near electricity cost. Proof-of-stake ledgers, in contrast, are priced independently of energy.
""",
    conclusion=r"""\section{Conclusions}
Measured in energy units, LLM tokens are sold at roughly sixty times the cost of the electricity they embody, with a forty-fold spread across developers, while newly issued Bitcoin is priced close to electricity. An energy-denominated unit of account for AI compute is therefore both informative, because it exposes the gap between price and physical cost, and feasible in principle. It stabilises user costs only under a low-volatility electricity index. For T\"urkiye, low wholesale electricity prices reduce the cost of training only marginally; access to accelerators is decisive.
""")
# ---------------------------------------------------------------- TFSC
V['tfsc'] = dict(
    cls='3p,authoryear', journal='Technological Forecasting and Social Change', bst='elsarticle-harv',
    title=r"Energy as the unit of account for AI compute: an energy-anchored compute token and twelve months of evidence from LLM and crypto markets",
    abstract=("Tokens of large language models (LLMs) are becoming a traded commodity, yet their prices carry no reference to the "
              "physical resource that produces them. This paper proposes the Energy-Anchored Compute Token (EACT), a unit of account "
              "for AI compute defined as a claim on a fixed quantity of inference energy, with a fiat price derived from an "
              "electricity-cost index and revised on declared schedules. We state two properties: efficiency gains pass to users by "
              "design, and the anchor stabilises user costs if and only if the electricity index is less volatile than the prices it "
              "replaces. We test both against twelve months of data on the rolling flagship models of nine developers, four crypto "
              "assets and electricity prices in the United States, China and T\\\"urkiye. " + FACTS +
              " The stability condition holds for US and Chinese industrial prices but fails for the Turkish day-ahead price. "
              "Under three efficiency scenarios, a simulated EACT index matches the stability of a quarterly list price "
              "while passing efficiency gains through, whereas a list price retains them. For T\\\"urkiye, electricity is 2.7--4.8\\% "
              "of the cost of training an LLM at DeepSeek-V3 scale. The choice of electricity index is the critical design parameter."),
    keywords=r"AI compute markets \sep tokenization \sep unit of account \sep energy per token \sep technology pricing \sep large language models \sep T\"urkiye",
    highlights=["An energy-anchored token is proposed as unit of account for AI compute",
                "LLM tokens are priced about 60 times the electricity they embody",
                "Anchor stabilises costs only if the power index is less volatile",
                "EACT passes AI efficiency gains to users; list prices retain them",
                "Twelve months of data on nine LLM developers and four crypto assets"],
    intro=r"""\section{Introduction}
AI inference is becoming a commodity. Tokens consumed by LLM applications have been analysed as a new raw material of the digital economy, with proposals for standardised token futures modelled on electricity markets \citep{xing2026tokenfutures}, while token-based economic systems already coordinate physical infrastructure at scale \citep{alshater2026depin}. How such a commodity should be priced, and in what unit, is therefore a forward-looking question for technology markets.

Current practice prices tokens in money, per provider, with little relation to the physical production function: inference has been characterised as energy-to-token production \citep{liu2026energytotoken}, and the energy structure of a request does not match token-based pricing \citep{vellaisamy2026energy}. At the same time, energy per token has become measurable and is expected to fall substantially with further efficiency improvements \citep{oviedo2026energy,wilhelm2025energypertoken}. If prices remain denominated in money, the social distribution of these efficiency gains is left to provider pricing decisions.

This paper proposes and evaluates an alternative: the Energy-Anchored Compute Token (EACT), in which AI compute is denominated in energy. We formalise the unit and its pricing rule, derive two properties that determine its social value (efficiency pass-through and cost stability), measure the relevant quantities over twelve months for nine LLM developers, four crypto assets and three electricity markets, simulate market outcomes under three efficiency scenarios, and estimate implementation-relevant costs for an emerging AI economy, T\"urkiye.
""",
    order=['related', 'model', 'energy', 'data', 'results', 'simulation', 'turkiye'],
    discussion=r"""\section{Discussion}
\paragraph{Implications for the market in AI compute.} The evidence supports three statements about the emerging market. First, current token prices are not anchored to energy: markups over electricity span one to three orders of magnitude and differ across developers by a factor of about forty. Second, a token priced close to its energy content is empirically observable (newly issued Bitcoin), so an energy-anchored unit is not a purely theoretical construct. Third, the social value of an energy anchor depends on the electricity index: with a stable index it combines the predictability of a list price with automatic pass-through of efficiency gains (Proposition~\ref{prop:passthrough}, Figure~\ref{fig:sim}); with a volatile spot index it transmits energy-market shocks to users.

\paragraph{Forecasting perspective.} Under efficiency improvement of 30--60\% per year, the simulated list price retains an increasing share of the gains (price-to-cost ratio rising to 2.2--2.7), while the EACT index keeps it near 2.0--2.1. If efficiency improves as projected \citep{oviedo2026energy}, the distributional difference between the regimes grows over time.

\paragraph{Policy perspective for T\"urkiye.} Low wholesale electricity prices reduce the cost of training by little (electricity is 2.7--4.8\% of rental-equivalent compute), so energy is not the binding constraint for developing competitive models; an energy-price oracle would, however, require institutional access to market data.
""",
    conclusion=r"""\section{Conclusion}
An energy-denominated unit of account for AI compute is informative and feasible in principle, and it distributes efficiency gains to users by design. Whether it also stabilises costs depends on a single design choice, the electricity index. These results position energy-anchored pricing as a concrete option for the governance and design of the emerging market in AI compute.
""")
# ---------------------------------------------------------------- FGCS
V['fgcs'] = dict(
    cls='3p', journal='Future Generation Computer Systems', bst='elsarticle-num',
    title=r"EACT: an energy-anchored unit of account for pricing LLM inference in distributed compute markets",
    abstract=("Distributed and decentralised compute markets for large language model (LLM) inference price tokens in money or in "
              "native crypto assets, with no link to the energy that inference consumes. This paper proposes EACT, an Energy-Anchored "
              "Compute Token: a unit of account defined as a claim on a fixed quantity of inference energy, with usage metered from "
              "per-token energy and a fiat price derived from an electricity-cost index. We specify the unit, the metering tiers, the "
              "parameter-revision protocol and the market mechanisms, and prove that EACT passes efficiency gains to users and "
              "stabilises costs if and only if the electricity index is less volatile than token prices. We evaluate it over twelve "
              "months of data on nine LLM developers, four crypto networks and three electricity markets. " + FACTS +
              " A market simulation with fixed-list, market-clearing and EACT-indexed pricing shows that the EACT index is as stable "
              "as a quarterly list price under a stable electricity index and keeps the price-to-cost ratio near 2.0 as efficiency "
              "improves, whereas the list price rises to 2.2--2.7. The results identify per-token energy metering and the choice of "
              "electricity index as the two system components on which an energy-anchored compute market depends."),
    keywords=r"LLM inference \sep compute markets \sep energy metering \sep pricing mechanisms \sep tokenization \sep unit of account \sep energy efficiency \sep blockchain",
    highlights=["EACT prices LLM inference in energy units rather than money per token",
                "Metering tiers, revision protocol and market mechanisms are specified",
                "LLM tokens are priced about 60 times their embodied electricity cost",
                "EACT keeps price/cost near 2.0 as efficiency rises; list prices do not",
                "Anchor stability hinges on the volatility of the electricity index"],
    intro=r"""\section{Introduction}
LLM inference is increasingly supplied through distributed and decentralised compute markets, in which heterogeneous providers offer GPU capacity and users buy tokens \citep{li2026dynamic,alshater2026depin}. These markets price tokens either in money or in native crypto assets, and standardised token units have been proposed for trading and hedging \citep{xing2026tokenfutures}. None of these units is tied to the physical resource that inference consumes.

At the systems level, energy per token has become a measurable quantity: it can be benchmarked \citep{niu2026tokenpowerbench}, decomposed into prefill and decode components \citep{vellaisamy2026energy}, measured across serving configurations \citep{fernandez2025energy,fadelargerich2024energy}, and estimated at production scale including facility overhead \citep{oviedo2026energy}. It has been argued that inference should be evaluated as energy-to-token production \citep{liu2026energytotoken}. This makes it possible to meter compute in energy units and to use energy as the unit of account of a compute market.

This paper designs and evaluates such a unit. We define the Energy-Anchored Compute Token (EACT), specify how usage is metered and how parameters are revised, derive its pass-through and stability properties, and evaluate it with twelve months of data and a market simulation.
""",
    order=['related', 'model', 'architecture', 'energy', 'data', 'results', 'simulation', 'turkiye'],
    discussion=r"""\section{Discussion}
\paragraph{System implications.} The empirical results show that metering and index selection, rather than the settlement layer, determine whether an energy-anchored market works. Per-token energy for closed models is not disclosed, so an EACT deployment needs either provider-attested metering (tier A) or an agreed bottom-up estimator (tier B) with published uncertainty. The electricity index must be less volatile than token prices (Proposition~\ref{prop:vol}); in the data this holds for averaged industrial prices and fails for a volatile day-ahead market.

\paragraph{Market mechanisms.} In the simulation, market clearing gives the lowest price-to-cost ratio and the largest served volume but the highest volatility, the quarterly list price is stable but retains efficiency gains and rations under volatile costs, and the EACT index combines list-price stability with pass-through when the index is stable. A hybrid, in which an EACT reference price bounds a clearing auction, is a natural next design to evaluate.
""",
    conclusion=r"""\section{Conclusion}
EACT turns per-token energy, now a measurable systems metric, into the unit of account of a compute market. It passes efficiency gains to users by construction and stabilises costs under a stable electricity index. Its feasibility rests on two system components: trustworthy per-token energy metering and a low-volatility energy-price oracle.
""")

ARCH = r"""\section{System architecture}\label{sec:arch}
An EACT deployment consists of five components.
\begin{enumerate}
  \item \textbf{Metering agents} on provider nodes record node power by inference phase (prefill, decode) using device counters (e.g.\ NVML for GPUs, RAPL for CPU and memory) and token counts per request, and compute $e_{m,i}$ at the facility boundary with the declared PUE (tier A) \citep{niu2026tokenpowerbench,vellaisamy2026energy}. Providers that do not meter use an agreed bottom-up estimator (tier B) \citep{oviedo2026energy}.
  \item \textbf{A parameter registry} publishes versioned parameter sets $\{e_{m,i}, c, \mu\}$ with their effective dates and uncertainty ranges; monthly for $e_{m,i}$, daily for $c$, and immediately on a system change.
  \item \textbf{An energy-price oracle} supplies the electricity index $c(t)$ from designated public sources. The index definition (averaged or contract price rather than day-ahead spot) is a governance choice with a direct effect on stability (Proposition~\ref{prop:vol}).
  \item \textbf{A usage ledger} records per-request token counts and computes $J_r$ from \eqref{eq:usage}; it can be a conventional database or a distributed ledger.
  \item \textbf{Market and settlement}: users hold or are billed in EACT; providers are paid $J_r P(t)$ in fiat at settlement, where $P(t)$ follows \eqref{eq:price}. The price-formation mechanism (fixed index, list price or auction) is evaluated in Section~\ref{sec:sim}.
\end{enumerate}
Metering integrity is the main security requirement: under-reporting energy lowers users' costs, over-reporting raises providers' revenue. Attestation of metering agents and cross-checks against tier-B estimates are therefore required; verifying claimed computation is known to be difficult \nocopy{Fang et al.\ 2023, proof-of-learning; Fitzi et al.\ 2022, Ofelimos}.
"""

def wc(text):
    import re
    return len(re.sub(r'\\[a-zA-Z]+|[{}$\\]', ' ', text).split())

for name, v in V.items():
    d = os.path.join(HERE, name); os.makedirs(d, exist_ok=True)
    body = [PREAMBLE % v, v['intro']]
    for part in v['order']:
        body.append(ARCH if part == 'architecture' else r'\input{../common/%s}' % part + '\n')
    body.append(v['discussion'])
    body.append(r'\input{../common/limitations}' + '\n')
    body.append(v['conclusion'])
    body.append(END % v)
    open(os.path.join(d, 'main.tex'), 'w').write('\n'.join(body))
    open(os.path.join(d, 'highlights.txt'), 'w').write('\n'.join('- ' + h for h in v['highlights']) + '\n')
    print(name, 'abstract words', wc(v['abstract']), '| highlight lengths', [len(h) for h in v['highlights']])
