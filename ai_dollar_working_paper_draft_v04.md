# From Petrodollar to AI-Dollar: Compute Chokepoints, Dollar Demand, and a Hormuz Stress Scenario

**Working Paper — Draft v0.4**

**Author:** Sungmoon Ong, MD
Physician-Informaticist

**Date:** April 3, 2026

**Keywords:** dollar hegemony, petrodollar, AI-dollar, compute chokepoints, dollar demand, Strait of Hormuz, high bandwidth memory, structural transition, monetary regime change

**JEL Codes:** F33 (International Monetary Arrangements), F51 (International Conflicts), O33 (Technological Change), E42 (Monetary Systems)

-----

## Abstract

Using a Hormuz stress scenario, this paper examines how the structural basis of dollar power could shift from oil to compute. Its contribution is to formalize and quantify the compute-dollar thesis through a political-economy model that combines oil trade, AI hardware and service flows, supply-chain concentration, and geopolitical shock transmission.

The central quantitative result is a crossover in annual gross cross-border USD-settled trade flows: under Monte Carlo simulation (N=10,000), AI-related dollar turnover overtakes oil-related turnover with a median crossover year of roughly 2032 across scenarios, and the result remains robust even under strict balance-of-payments tradability assumptions (2033-2034). This flow crossover does not imply a clean petrodollar-style reserve transition. A stricter directional diagnostic is materially slower in the Baseline, implying that gross transactional turnover can migrate toward compute before net foreign-demand dependence fully does.

The paper's broader argument rests on *substitutability asymmetry*. Oil production is competitive and increasingly substitutable as an energy source, whereas frontier AI compute depends on highly concentrated chokepoints. Measured at the country level, oil production has HHI 513, versus 9,038 for AI chip design, 6,682 for HBM memory, and 5,160 for advanced foundry capacity. This concentration gap implies a shift from vehicle-currency enforcement toward chokepoint coercion. On this reading, the Hormuz case is useful not as proof of a completed transition but as an analytical forcing function: it reveals a two-stage path in which oil-price inelasticity and energy stress can delay the visible crossover even as compute dependence deepens beneath it.

-----

## 1. Introduction: The Puzzle

This paper analyzes an observed geopolitical shock and a scenario extension of its persistence. On February 28, 2026, the United States and Israel launched joint military strikes against Iran, triggering the effective closure of the Strait of Hormuz—the maritime chokepoint through which approximately 20% of global oil supply transits daily (EIA, 2026; Reuters, 2026). The model treats that initial rupture as observed and then uses a stylized scenario path to study its persistence, spillovers, and implications for the structural basis of dollar power. This stress case is not the sole basis of the paper's quantitative result: the baseline model later in the paper already produces a gross-flow crossover without a Hormuz shock.

The immediate economic consequences in this stress scenario—oil prices exceeding $100/barrel, severe energy supply disruptions, and cascading effects on manufacturing, transportation, and food security—are straightforward. What has received less analytical attention is the structural paradox embedded in the US response.

In the scenario extension developed here, the US response to the Hormuz closure is modeled as not restoring freedom of navigation, as the implicit petrodollar bargain would require. Instead, countries dependent on the Strait are assumed to face a weaker US security guarantee while access to memory semiconductors—the critical bottleneck for AI hardware—remains comparatively protected.

These developments appear contradictory through the lens of petrodollar maintenance. They become more coherent through the lens of hegemonic transition: regardless of whether they reflect deliberate design or emergent convergence, they are consistent with a structural outcome in which the United States becomes less willing to defend an oil-backed monetary order while consolidating control over a compute-backed successor logic.

This paper formalizes that hypothesis. The baseline model later in the paper already produces a gross-flow crossover without the Hormuz shock; the Hormuz scenario is used to stress-test the transition and to clarify its geopolitical mechanics, not to manufacture the result.

-----

## 2. Literature Review

### 2.1 The Petrodollar System

The petrodollar system, established through a series of arrangements between the United States and Saudi Arabia beginning in 1974, linked global oil trade to dollar settlement, creating structural demand for US currency (Spiro, 1999). The scholarly consensus characterizes this not as a single formal treaty—no such document has been publicly verified—but as a bundle of economic cooperation agreements, security guarantees, and financial channels through which Saudi oil revenues were recycled into US Treasury securities and financial assets (IMF, 2006; ECB, 2007).

At peak, OPEC revenues reached approximately $500 billion annually (IMF WEO, 2006), with Middle East oil exporters purchasing roughly $120 billion in US securities in 2022 alone (Federal Reserve). As of January 2026, Reuters reported market estimates that as much as 20% of global crude trade may now be priced in non-dollar currencies, while also noting that no official figure exists, indicating gradual but still imperfectly measured diversification.

The system's decay predates the 2026 crisis. Rather than a single formal expiry event, the erosion is better understood as a broader weakening of exclusivity: diversification in invoicing practices, the expansion of the BRICS+ bloc, and China's promotion of yuan-denominated oil settlement through the Shanghai International Energy Exchange have all chipped away at the old arrangement. The Hormuz crisis has accelerated this trend by demonstrating that the United States is no longer willing to guarantee the security of the oil shipping lanes that underpin the petrodollar's implicit bargain.

### 2.2 The Emerging Compute-Dollar Literature

A nascent body of policy commentary has begun to articulate the idea of compute-based dollar hegemony, though the literature remains thin and predominantly non-academic. The most relevant direct predecessors are policy and gray-literature interventions rather than peer-reviewed articles, and they should be read as conceptual building blocks rather than equivalent academic antecedents. Girishankar (CSIS, December 2025) proposed conditioning US chip export licenses on commitments to settle AI-enabled exports in dollars or dollar-backed stablecoins, the clearest mainstream articulation of a "compute-dollar" system. Girishankar and Palazzi (CSIS, March 2026) extended the argument by proposing regulated stablecoins as a new recycling mechanism analogous to petrodollar Treasury purchases. Gladwyn (Substack, May 2025) coined the term "technodollar" to describe US leverage through the AI stack. Ikeda (Substack, January 2026) published a six-part "AI Dollar" series arguing that compute is the new oil and that US control of AI infrastructure constitutes a monetary weapon. Johannsson (Substack, September 2025) drew explicit parallels to petrodollar mechanics in the context of US-Gulf AI diplomacy.

Adjacent formal literature includes RAND's work on the AI Diffusion Framework (2025), Brookings' analyses of payment systems and AI sovereignty (2024; 2026), and the ECB's working paper on stablecoins and the global safe-asset channel (2026). Taken together, these literatures establish many of the building blocks of a compute-dollar argument. What remains underdeveloped is a single framework that links post-Hormuz geopolitics, AI supply-chain concentration, stablecoin recycling, balance-of-payments logic, and a formal crossover estimate for oil- versus compute-derived dollar demand.

This paper addresses that gap.

### 2.3 The Original Contributions of This Paper

This paper advances three contributions within that emerging discourse:

**First, the substitutability asymmetry.** Oil is increasingly substitutable as an energy source—nuclear fission, solar photovoltaics, wind, and eventually fusion provide alternative pathways to energy generation. Frontier AI compute, by contrast, has no substitute for productivity generation. An economy can survive an oil shock by burning coal; an economy cut off from frontier AI via Entity List restrictions experiences an immediate halt in technological progress. This asymmetry—energy is substitutable, productivity is not—helps explain why compute-backed hegemony may prove more durable than energy-backed hegemony.

**Second, the war-as-accelerator thesis.** The 2026 Iran war and Hormuz closure are interpreted here as a two-stage transition accelerator—not necessarily because they were designed for this purpose, but because they simultaneously demonstrate the fragility of oil-backed security guarantees and the irreplaceability of US-controlled compute supply chains. In the near term, the shock can delay the visible crossover through oil-price inelasticity and energy drag; over a longer horizon, it can still accelerate the structural shift by weakening the petrodollar security bargain and increasing reliance on compute chokepoints.

**Third, the quantitative crossover model.** The paper's strongest original contribution is a formal scenario-based model estimating when gross cross-border USD-settled AI trade flows will exceed those associated with oil. It does so through dual-flow decomposition (hardware CapEx vs. inference OpEx), directional balance-of-payments splitting, endogenous energy-price linkage to AI scaling costs, and Monte Carlo uncertainty quantification.

-----

## 3. Theoretical Framework: The Structural Parallel

The petrodollar and AI-dollar systems share a common architecture consisting of five elements: a scarce resource, a chokepoint, a settlement currency enforcement mechanism, a recycling channel, and a coercion instrument. Table 1 maps this parallel.

### Table 1: Structural Architecture Comparison

|Element                 |Petrodollar                                              |AI-Dollar                                                                 |
|------------------------|---------------------------------------------------------|--------------------------------------------------------------------------|
|**Scarce resource**     |Crude oil (~$1.84–2.70T annual USD trade, author's est.) |AI compute (~$2.52T gross spending, 2026; Gartner)*                       |
|**Chokepoint**          |Strait of Hormuz (20% of global oil; EIA)                |TSMC (>90% advanced chips; CFR), SK hynix/Samsung (combined 79% HBM; Counterpoint)      |
|**Currency enforcement**|SWIFT exclusion; implicit oil-USD linkage                |Entity List; chip export controls (emerging, not yet currency-conditioned)|
|**Recycling mechanism** |Petrodollar recycling into US Treasuries (~$120B/yr; Fed)|US tech firms, allied hardware chokepoints, and stablecoin/Treasury channels |
|**Coercion instrument** |US Navy (5th Fleet, CENTCOM)                             |Commerce Department Bureau of Industry and Security (BIS)                 |

*\*Note: The oil figure represents estimated cross-border USD-settled trade; the AI figure represents global gross spending including domestic consumption. The model's quantitative crossover analysis (Section 5) applies IT load discounts and cross-border share adjustments to extract the comparable tradable fraction from gross AI spending.*

The critical structural difference lies in enforcement cost and programmability. Maintaining freedom of navigation through Hormuz requires continuous naval presence costing tens of billions annually. Maintaining compute chokepoint control requires legal instruments—export licenses, Entity Lists, end-use restrictions—that are orders of magnitude cheaper, more precise, and more easily adjusted.

### 3.1 The Substitutability Asymmetry and HHI-Based Durability Index

The deepest structural argument for AI-dollar durability concerns not the chokepoints themselves, but the nature of the underlying resource.

Oil is an energy input. Energy can be generated through multiple pathways: nuclear fission (providing approximately 10% of global electricity), solar and wind (rapidly growing), hydroelectric, geothermal, and eventually fusion. The existence of substitutes means that oil's strategic value depreciates over time as alternatives scale. A nation subject to an oil embargo can, at cost, restructure its energy mix.

Frontier AI compute is a productivity input. There is currently no alternative pathway to the cognitive capabilities provided by large language models, autonomous agents, and AI-driven scientific discovery. A nation excluded from US-controlled compute via Entity List restrictions cannot substitute its way to equivalent capability—SMIC's 7nm process remains generations behind TSMC's frontier, CXMT holds only 4% of global DRAM (Reuters, 2025), and China's 15th Five-Year Plan acknowledges the gap by targeting "decisive breakthroughs" that have not yet materialized.

This asymmetry—energy sources are diversifying while compute sources are concentrating—can be quantified using the Herfindahl-Hirschman Index (HHI), the standard measure of market concentration employed by the US Department of Justice and Federal Trade Commission. The HHI is computed as the sum of squared market shares (scaled to 10,000), where values above 2,500 indicate a "highly concentrated" market under DOJ/FTC merger guidelines.

Table 2 reports HHI calculations from actual market share data across oil and AI supply chain segments.

### Table 2: Herfindahl-Hirschman Index — Oil vs. AI Supply Chains

|Market                      |HHI    |Classification         |Key Players — Country (share)                               |
|----------------------------|-------|-----------------------|------------------------------------------------------------|
|Global Oil Production       |513    |Competitive            |US (13.2%), Saudi Arabia (10.5%), Russia (9.5%), Canada (5.5%), 50+ fragmented others|
|AI Chip Design (Country)    |9,038  |Extremely Concentrated |United States (~95%), China (~3%), Others (~2%)              |
|HBM Memory (Country)        |6,682  |Highly Concentrated    |South Korea (combined 79%: SK hynix 57% + Samsung 22%), US (21%)|
|Advanced Foundry (Country)  |5,160  |Very Highly Concentrated|Taiwan (70%), South Korea (12%), US (8%), China (6%), Others (4%)|

*Sources: All HHIs computed at country level for geopolitical comparability. Oil from IEA 2026/EIA, with the residual 20.5% "other producers" share conservatively distributed across 50 equal-country fragments rather than treated as a single bloc, which would overstate concentration; AI chip design classified by corporate headquarters (NVIDIA, AMD, Intel, Qualcomm are all US-headquartered; note that significant design operations occur in Israel, India, and Taiwan, but export control jurisdiction follows incorporation); HBM from Counterpoint-linked Q3 2025 revenue-share estimates (public reporting varies across sources, so this should be read as an indicative concentration snapshot rather than a single definitive market census); Foundry from TrendForce Q3 2025.*

Three findings emerge from the HHI comparison:

1. **Oil production is competitive; AI supply chains are not.** Global oil production (HHI = 513) falls well below the DOJ/FTC "moderately concentrated" threshold of 1,500, reflecting dispersion across dozens of producing nations. Every AI supply chain segment, by contrast, exceeds the "highly concentrated" threshold of 2,500—with AI chip design (HHI = 9,038, reflecting US dominance at ~95%) nearly eighteen times as concentrated as oil. The asymmetry is not marginal; it is categorical.

2. **The AI stack exhibits compounding concentration at the national level.** A frontier AI system requires chips designed in the United States (HHI = 9,038), manufactured in Taiwan (HHI = 5,160), using memory from South Korea (HHI = 6,682). Each layer is controlled by one or two nations. The effective concentration of the full stack is the product of sequential chokepoints—implying far greater geopolitical leverage than any single HHI suggests.

3. **Oil's structural vulnerability is fragmented supply, not concentrated supply.** Unlike OPEC's challenge of coordinating cartel behavior among diverse sovereign producers, the AI supply chain's concentration is organic at the country level: design jurisdiction is overwhelmingly American, frontier fabrication is centered in Taiwan, and HBM supply is concentrated in South Korea. This means compute chokepoint control requires no cartel coordination—it is embedded in market structure itself.

These HHI calculations provide quantitative support for the substitutability asymmetry argument: the AI-dollar's structural foundation is not merely "stronger" than the petrodollar's in some qualitative sense—it is measurably more concentrated at every layer of the supply chain, while oil production is structurally competitive. (See Figure 1.)

**From vehicle currency to chokepoint currency.** A potential objection to the AI-dollar thesis is that the petrodollar functioned as a *vehicle currency system*: third parties (e.g., Japan and Saudi Arabia) were forced to use a non-native currency (USD) to trade a physical commodity with each other, generating global offshore dollar demand. The AI-dollar, by contrast, involves primarily bilateral US exports—when Europe buys AI from America, it pays in dollars, but this is standard bilateral invoicing, not vehicle currency dynamics.

The HHI analysis shows why this objection misses the relevant mechanism. *Because* oil is competitive (HHI = 513), the United States needed a decentralized, multilateral vehicle-currency network to enforce dollar hegemony: no single producer could be controlled, so the market as a whole had to be dollarized. *Because* AI compute is highly concentrated at a small number of US-aligned chokepoints (chip design HHI = 9,038), vehicle-currency dynamics are less important. Hegemony shifts from *network enforcement* (everyone trading in dollars) to *chokepoint coercion* (no economy can function without US-controlled compute). The mechanism changes, and with it the character of dollar dominance. Chokepoint coercion can preserve baseline reserve demand for USD, but the absence of third-party vehicle trading implies structurally lower offshore dollar velocity and multilateral FX volume than in the petrodollar era. The AI-dollar is therefore a *deeper but narrower* form of dollar dependence: fewer nations trading with each other in dollars, but every nation needing dollars to access the non-substitutable productivity substrate. This is not, by itself, a proof of reserve-currency replacement. It is a structural argument that coercive chokepoint control can sustain dollar dependence even when classic vehicle-currency dynamics weaken.

### 3.2 The Balance of Payments Recomposition

The petrodollar operated through a specific balance-of-payments circuit: the US ran current account deficits (importing oil), and oil-exporting states recycled dollar surpluses into US Treasuries (capital account inflows), financing US government debt.

The AI-dollar does not invert this circuit cleanly. The OpEx side of the model is consistent with a US export-surplus logic in APIs, cloud, and model services. The hardware CapEx side is directionally mixed: much of the tradable AI hardware stack is fabricated or assembled in Taiwan and supplied with critical memory from South Korea, so part of the modeled dollar flow reflects US and allied purchases of Asian hardware chokepoints rather than foreign purchases from the United States.

This creates a macroeconomic ambiguity. The quantitative model in this paper should therefore be read as identifying a crossover in gross cross-border USD-settled trade flows under a US-centered compute stack, not a direct crossover in net US current-account surplus or foreign reserve accumulation. A system that drains foreign dollar reserves through US compute exports does not automatically reproduce the reserve-supplying logic of the classic petrodollar; a system that also relies on US-aligned hardware imports complicates the balance-of-payments picture further.

What would make the broader hegemonic interpretation plausible is a second layer of institutional plumbing: recycling. In the petrodollar era, oil-exporting surpluses were recycled into US Treasuries, financing both sovereign debt and geopolitical power. In the AI-dollar era, some primary flows finance US private tech monopolies, while other flows move dollars through allied hardware chokepoints operating within a US-centered legal and standards perimeter. The underlying settlement layer could still preserve a Treasury channel if dollar-backed stablecoin issuers hold large quantities of T-bills as reserves. The mechanism of American power would then split: compute monopolies and allied hardware chokepoints control the productivity substrate, while stablecoin-mediated recycling helps preserve sovereign dollar demand.

A potential objection is that large export sectors do not inherently create monetary hegemony—the United States exports hundreds of billions in aerospace in USD without producing a "Boeing-Dollar" system. The distinction lies in the HHI-documented chokepoint concentration. Oil production is competitive (HHI = 513); any nation can find an alternative supplier. AI compute is concentrated at a handful of national chokepoints (chip design HHI = 9,038); there is no comparably scalable alternative supplier set. When access to a non-substitutable input requires dollars, the monetary demand becomes more structural than discretionary. The argument, however, is cumulative: flow crossover alone is insufficient; it matters because it is paired with chokepoint leverage and a plausible recycling mechanism.

Furthermore, the AI-Dollar could generate a form of involuntary reserve accumulation. If foreign nations face persistent compute trade deficits, their central banks and regulated financial intermediaries may be pushed to maintain USD and US-regulated stablecoin reserves—not to buy foreign oil, but to guarantee access to US chips, models, and APIs. This potential "compute reserve" function parallels the petrodollar's oil-import reserve function, but operates through corporate chokepoint leverage rather than sovereign bilateral agreement. Girishankar and Palazzi (CSIS, 2026) note that dollar-backed stablecoins could serve as the recycling mechanism: stablecoin issuers hold US Treasury bills as reserves, creating a structural channel through which global AI payments could still finance US government debt. This possibility does not eliminate the Triffin-style liquidity problem, but it does identify a plausible bridge between private compute flows and sovereign dollar demand.

-----

## 4. Model Specification

### 4.1 Petrodollar Flow

Annual cross-border USD demand from oil trade:

$$P(t) = Q(t) \times 365 \times \pi(t) \times \theta(t) \times \phi(t) \times 10^{-6}$$

Where:

- $Q(t)$: Global oil output (mb/d), anchored to IEA 108.6 mb/d (2026)
- $\pi(t)$: Oil price ($/bbl), endogenously determined (see below)
- $\theta(t)$: Export share of production (~63%)
- $\phi(t)$: USD settlement share, declining from 80% (Reuters, 2026)

*Unit note:* because $Q(t)$ is measured in million barrels per day, the $10^{-6}$ factor scales the annual flow into USD trillions.

**Endogenous pricing.** Rather than hardcoding scenario-specific price paths, the model derives oil prices endogenously via the inverse demand function:

$$\pi(t) = \pi_{ref}(t) \times \left(\frac{Q_{actual}(t)}{Q_{ref}(t)}\right)^{1/\varepsilon}$$

In the baseline and fragmentation cases, $\varepsilon = -0.10$ is held fixed as a short-run demand elasticity (Hamilton, 2009; Kilian, 2009). In the Prolonged Hormuz Closure scenario, however, the model now allows elasticity to relax toward a medium-run value as market adaptation sets in: $\varepsilon$ transitions linearly from $-0.10$ in 2026 toward $-0.25$ by 2028. This makes the counter-intuitive inelasticity effect arise structurally rather than by assumption, while avoiding an unrealistically static multi-year price plateau. Under the Prolonged Hormuz Closure scenario, the gross 15% physical disruption is reduced to an 8% net supply shock after a 7% mitigation buffer for OPEC spare capacity, strategic petroleum reserve releases, and pipeline rerouting. At the 2026 short-run elasticity of $-0.10$, this implies a price multiple of $(0.92)^{-10} \approx 2.3\times$, producing an endogenous Hormuz price of roughly $173/bbl in the first year of the shock. The relevant reference price in 2026 is roughly $75/bbl after the model's pre-crisis trajectory, not the 2024 anchor of $71/bbl. This still exceeds the Goldman Sachs/Reuters analyst range of $112–$140/bbl and should therefore be interpreted as an upper bound on the immediate inelasticity effect. As elasticity becomes less extreme over 2027–2028, the modeled price path softens accordingly, but the revised scenario no longer assumes a clean reset after 2028: a residual supply-disruption tail persists into the early 2030s.

### 4.2 AI-Dollar Flow (Dual-Flow Model)

Annual gross cross-border USD-settled AI trade flow:

$$A(t) = A_{capex}(t) + A_{opex}(t)$$

**Hardware CapEx flow (logistic S-curve):**
$$A_{capex}(t) = G_{capex}(t) \times \lambda_{IT} \times \alpha_{capex}(t) \times \psi_{capex}$$

where $G_{capex}(t)$ follows a logistic growth curve anchored at $635B (Reuters, 2026) and saturating at a ceiling of $4T—approximately 11% of projected mid-2030s global gross fixed capital formation, consistent with the historical peak investment share of prior general-purpose technologies (McKinsey, 2025). The logistic steepness parameter $k = 0.384$ is algebraically derived to constrain the S-curve's initial 2026–2028 trajectory to match the 35% analyst consensus CAGR (Gartner/IDC/Goldman Sachs). Cross-border share $\alpha_{capex}$ ranges from 55–63% (COMTRADE semiconductor export patterns); USD settlement share $\psi_{capex}$ is ~92%.

**Inference/API OpEx flow (capital stock model):**
$$A_{opex}(t) = \gamma \times K(t) \times \alpha_{opex}(t) \times \psi_{opex}(t)$$

where $K(t)$ is the cumulative installed AI infrastructure (capital stock), governed by:

$$K(t) = K(t-1) \times (1 - \delta) + G_{capex}(t) \times \lambda_{IT}$$

with depreciation rate $\delta = 0.25$ under a **Perpetual Inventory Method (PIM) with geometric depreciation** (reflecting the ~4-year AI accelerator cycle: Ampere 2020 → Hopper 2022 → Blackwell 2024), and $\gamma = 0.25$ (derived from bottom-up data center TCO: an 8×H100 node at ~$300K CapEx generates ~$75K/yr in OpEx from power, networking, and software licensing). Cross-border share $\alpha_{opex}$ ranges from 30–50% (BEA/10-K international revenue ratios); USD settlement share $\psi_{opex}$ is 84–88% (Gopinath Dominant Currency Paradigm, 2021).

This capital stock formulation structurally links the two flows: OpEx is not an independent exponential but a function of cumulatively installed hardware. The OpEx ceiling is not an independent parameter but emerges endogenously from the capital stock steady state: $K_{steady} = (G_{capex}^{max} \times \lambda_{IT}) / \delta = (\$4\text{T} \times 0.50) / 0.25 = \$8\text{T}$, implying $\text{OpEx}_{steady} = \gamma \times K_{steady} = \$2\text{T}$.

**Note on IT Load Discount.** Gross hyperscaler CapEx includes substantial non-tradable domestic infrastructure—land, concrete, construction labor, and power grid upgrades. Only the "IT load" (silicon, servers, networking equipment) enters the tradable global supply chain. The model applies a 50% IT load discount before calculating cross-border flows, consistent with broad industry benchmarks that place servers, networking, and other IT equipment near half of total data-center build cost while the remainder is absorbed by land, buildings, power, and site work (Uptime Institute benchmarks; hyperscaler and colocation capital-allocation disclosures).

**Directional BoP split.** For balance-of-payments interpretation, the model also decomposes the hardware leg into a foreign-demand component and a US outbound import component. Let $\xi_{cap}(t)$ denote the share of cross-border hardware flow reflecting foreign purchases that require dollar acquisition; the complement $1-\xi_{cap}(t)$ is treated as US-led hardware imports into Asian fabrication and memory chokepoints. The foreign-demand diagnostic is therefore:

$$A_{FD}(t) = \xi_{cap}(t) \times A_{capex}(t) + A_{opex}(t)$$

with $\xi_{cap}(t)$ rising from 35% to 43% over the baseline horizon and receiving an additional +8 percentage point premium under the Fragmentation scenario. This range is not directly observed in bilateral data; it is a stylized calibration anchored to the paper's broader proxy set, which combines Asian hardware chokepoint exposure with US-heavy service and platform control. In the revised Prolonged Hormuz case, a lagged partial version of that premium is phased in from 2028 onward to capture the geopolitical after-effects of a prolonged Gulf rupture. This directional split is used only for the stricter balance-of-payments diagnostic; the headline crossover metric remains gross cross-border USD-settled turnover.

**Note on constant $\gamma$.** The model holds $\gamma$ constant despite rapid algorithmic efficiency gains (e.g., DeepSeek V3 achieving comparable performance at a fraction of prior training costs). This is defensible because $\gamma$ measures *physical* data center TCO—electricity, cooling, networking, and facility maintenance—not *cognitive* cost per token. A server rack has a fixed thermal design power (TDP) of ~10–15 kW regardless of whether it generates 1 million inefficient tokens or 100 million efficient ones. Furthermore, the Jevons Paradox applies: as the cost of intelligence drops toward zero, demand (agentic loops, continuous background reasoning, synthetic data generation) is expected to expand to saturate available hardware capacity, maintaining physical OpEx as a constant fraction of the installed capital base.

### 4.3 Endogenous Energy-Compute Linkage

To link energy stress to AI growth, the model derives the energy cost index from the model's own oil-price path via a partial pass-through rule:

$$E(t) = 1 + \eta \left(\frac{\pi(t)}{\pi_{2024}} - 1\right)$$

where $\eta = 0.50$ captures the fact that data-center electricity costs are not one-for-one functions of oil, but broader oil shocks proxy wider energy and logistics stress. The model then allows energy costs to affect the two AI flows asymmetrically:

$$G_{capex}(t) = G_{capex}^{baseline}(t) \times \delta_{cap}(E(t)), \qquad \delta_{cap}(E) = \max(0.6, 1.0 - \lambda_{cap}(E - 1.0))$$

$$A_{opex}(t) = \gamma K(t) \times \delta_{op}(E(t)), \qquad \delta_{op}(E) = \max(0.85, 1.0 + \lambda_{op}(E - 1.0))$$

with $\lambda_{cap} = 0.15$ and $\lambda_{op} = 0.10$. The intuition is that an energy shock suppresses new infrastructure buildout while simultaneously inflating the nominal operating cost of the installed base. This captures the paper's central vulnerability: a Hormuz shock can delay AI scaling even as it raises the dollar cost of keeping existing compute online.

### 4.4 HHI-Based Durability Index

To formalize the substitutability asymmetry, the model computes Herfindahl-Hirschman Indices from actual market shares:

$$\text{HHI} = \sum_{i=1}^{n} s_i^2 \times 10{,}000$$

where $s_i$ is country $i$'s market share. All HHI values—both oil and AI—are computed at the country level for geopolitical comparability (see Table 2 and Figure 1). This ensures like-for-like comparison: the relevant unit for geopolitical leverage is the nation-state, not the individual firm.

### 4.5 Monte Carlo Implementation

The model implements nested uncertainty quantification: three discrete macro-scenarios (Baseline Transition, Prolonged Hormuz Closure, Sovereign AI Fragmentation), each subjected to 10,000 Monte Carlo draws varying:

- USD oil settlement decline rate: $N(\mu=1.5\%, \sigma=0.5\%)$
- AI spending CAGR: $N(\mu=35\%, \sigma=8\%)$, which drives the logistic steepness parameter $k$
- Stochastic shocks: AR(1) autocorrelated noise ($\rho = 0.7$) applied to petrodollar flows, AI flows, and energy costs, reflecting path dependence in macroeconomic variables

The Fragmentation scenario is implemented through faster erosion of oil's USD settlement share, rather than through an independent downward shock to the oil price path. This keeps the scenario aligned with its intended mechanism: sovereign diversification away from dollar invoicing.

Convergence diagnostics (Figure 9, Appendix B) confirm that the median crossover year stabilizes at N ≥ 500, and N = 10,000 provides more than sufficient precision. The P10–P90 range also stabilizes, indicating well-behaved convergence properties.

-----

## 5. Results

### 5.1 Crossover Year Estimates

Table 3 presents Monte Carlo crossover year distributions for the headline gross-flow metric.

### Table 3: Gross-Flow Crossover Year by Scenario (N=10,000)

|Scenario                       |P10 |P50 (Median)|P90 |% Crossing by 2035|
|-------------------------------|----|------------|----|------------------|
|Baseline Transition            |2031|2032        |2034|~98%              |
|Prolonged Hormuz Closure       |2031|2032        |2033|~99%              |
|Sovereign AI Fragmentation     |2031|2032        |2033|~99%              |

The achievement of crossover by 2035 across all scenarios (98–99% of simulations) is the paper's central quantitative finding. The question is not whether gross cross-border USD-settled AI trade flows will exceed those associated with oil, but when—and the answer is robustly within the next decade. This is narrower than a claim about net foreign dollar demand or reserve accumulation, but still establishes that the transactional center of gravity can shift decisively toward compute. The relatively tight convergence of gross crossover dates across scenarios also clarifies the model's structure: aggregate AI growth dominates the headline timing result, while geopolitical scenarios matter more for directional balance-of-payments splits and for the political-economy mechanics of the transition. (See Figure 2 for the crossover fan chart and Figure 3 for crossover year probability distributions.)

A stricter directional balance-of-payments diagnostic yields a different result, not a contradictory one. When the hardware leg is split into foreign-demand purchases versus the US outbound hardware-import leg, Baseline remains the most cautious case: it does not deliver deterministic crossover by 2035 and crosses by 2035 in only about 45% of Monte Carlo draws. The revised Prolonged Hormuz case is materially stronger, with P10/P50/P90 of roughly 2033/2034/2035, about 74% crossing by 2035, and a deterministic crossover near 2034.1. Fragmentation remains the strongest directional case: P10/P50/P90 of roughly 2033/2034/2035, about 85% crossing by 2035, and a deterministic crossover near 2033.5. The implication is that gross transactional turnover shifts toward compute earlier than clean foreign-demand dependence does, but a prolonged Gulf rupture can still accelerate the directional transition once geopolitical after-effects are allowed to persist beyond the initial oil shock.

### 5.2 Two-Stage Hormuz Transition

The revised Prolonged Hormuz Closure scenario is best understood as a two-stage transition rather than a simple delay. In the first stage, oil demand inelasticity temporarily increases the absolute USD value of oil trade, widening the gap that AI must close, while the same shock feeds into the model's energy-cost channel and slows AI infrastructure buildout. The petrodollar thus becomes temporarily stronger in nominal terms at the same moment that energy stress drags on its successor system. Even so, the gross-flow median remains close to the baseline at 2032 because aggregate AI growth continues to dominate the headline timing result.

Figure 4 illustrates the inelasticity side of that mechanism directly. Under the Prolonged Hormuz Closure scenario, petrodollar USD demand rises above the baseline trajectory during 2026–2028: the shaded inelasticity premium in which the price spike more than offsets the volume reduction. In the revised specification, that physical shock no longer vanishes cleanly after 2028; it decays into the early 2030s, while the scenario also imposes a lagged de-dollarization premium and a lagged foreign-demand premium for AI hardware. The result is a second stage. Nominal oil trade remains elevated for longer than in the baseline, but the revised scenario is constructed so that the institutional and directional consequences of the Gulf rupture begin to favor compute more strongly beneath the headline oil numbers. In the full model, what matters is therefore not a large standalone petrodollar "bounce," but the interaction between nominal oil inflation, energy-constrained AI scaling, and a later structural acceleration of compute dependence.

### 5.3 Dual-Flow Decomposition

With the IT Load Discount applied and capital stock accumulating only tradable IT equipment, the CapEx (hardware) component dominates AI-dollar flows throughout the projection horizon. In the deterministic Prolonged Hormuz trace shown in Figure 5, OpEx (inference/API) constitutes approximately 27% of total AI-dollar flow in 2026 and rises to approximately 35% by 2035. This reflects the capital stock model's logic: OpEx is proportional to the installed IT base ($K$), which accumulates only the tradable fraction of CapEx, and it also rises in nominal terms when energy costs increase. The transition is therefore hardware-led, but not hardware-only; inference and API service flows remain subordinate while becoming materially more important over time. In directional terms, however, not all of that hardware-led flow should be read as foreign demand for dollars. Under the deterministic Hormuz trace, the foreign-demand share of total AI flow is roughly 54% in 2026 and 66% by 2035, because a large share of tradable hardware is treated as US outbound imports into Taiwan- and Korea-centered chokepoints. This is why the stricter foreign-demand crossover lags the gross-flow crossover. The trajectory still mirrors the historical petrodollar pattern in one respect: initial infrastructure investment precedes the recurring operational flow that anchors dependence. The implication is that the AI-dollar transition begins with tradable hardware bottlenecks but becomes more directionally demand-driven only as the installed base generates recurring service flows. (See Figure 5.)

### 5.4 Sensitivity Analysis

The model tests six parameters for their impact on the crossover year using sub-year interpolation for precision (Figure 6). The two dominant parameters remain AI spending CAGR and baseline oil price $\pi_0$. A ±8 percentage point variation in AI CAGR shifts the crossover year by +0.8/−0.6 years from the ~2032.1 deterministic base under Prolonged Hormuz Closure. Baseline oil price $\pi_0$ (±20%) shifts crossover by +0.8/−0.8 years. Cross-border share (±5pp) shifts crossover by approximately ±0.4 years, while USD decline rate (±0.5pp/yr) and energy drag (±20%) each shift by approximately ±0.2 years.

The enhanced sensitivity analysis also tests parameter interaction effects. When AI CAGR is simultaneously low (27%, i.e. −1σ) and Hormuz energy drag is high (+20%), the crossover year shifts to ~2033.0—a combined delay of +0.9 years from the base case. The mirror scenario (high CAGR at 43% with low energy drag) advances crossover to ~2031.4 (−0.7 years). The total range across all tested parameters and interactions is approximately 1.6 years, and even the most adverse combination achieves crossover before 2034.

As an additional robustness check, we apply a "Strict BOP Tradability" scenario in which cross-border tradability is compressed for both AI flows: the OpEx cross-border share is cut from 30% to 12.5%, and the CapEx cross-border share is shifted from 55% to 37.5%, approximating an extreme accounting view in which most AI spending is domestically absorbed rather than internationally settled. Under these draconian rules, deterministic gross-flow crossover still occurs at approximately 2033.4–2034.3 across scenarios (Baseline 2034.3, Prolonged Hormuz 2033.7, Fragmentation 2033.4), confirming that the paper's turnover-based result survives the most hostile tradability interpretation. The stricter directional foreign-demand diagnostic is more fragile: under the same strict BOP settings, no scenario delivers deterministic crossover before 2035.

### 5.5 Transition Valley

Figure 7 illustrates the transition valley using simulated index values rather than a separate conceptual sketch. The energy line is the model's endogenous Hormuz energy-cost series, scaled to 100 at Q1 2024. The AI line is an infrastructure index derived from the Prolonged Hormuz capital-stock path relative to the Baseline path, also normalized to 100 at Q1 2024. To avoid imposing a spurious subtractive welfare metric, the figure now plots these on dual y-axes rather than collapsing them into a single gap variable. The valley therefore marks the first stage of the Hormuz transition, in which energy stress rises faster than AI infrastructure catch-up under the shock, with the maximum divergence occurring around 2026Q1 in the current simulation. Exiting the valley still depends heavily on SMR and broader nuclear commercialization timelines, currently projected for 2030 and beyond (Reuters: NuScale, Oklo, TerraPower). During this period, the AI-dollar thesis may be economically coherent yet politically fragile: $4-plus gasoline creates domestic pressure to reverse course before compute hegemony has matured. The revised Hormuz scenario therefore implies not only a valley but also a tail: the visible energy shock peaks early, while the directional and institutional consequences continue into the next stage of the transition.

### 5.6 Historical Consistency Check: 1970–1985 Backtesting

As a consistency check, I apply the model's structural equations to the historical petrodollar formation period (1970–1985) using historical oil prices (BP Statistical Review) and OPEC/world production data (EIA). This tests whether the structural equation produces plausible output when fed known historical inputs—a necessary (though not sufficient) condition for trusting its forward projections.

For an apples-to-apples comparison, I apply the model's structural equation $P(t) = Q(t) \times 365 \times \pi(t) \times \theta(t) \times \phi(t) \times 10^{-6}$ to OPEC production data specifically, producing a model-predicted OPEC USD flow that can be directly compared against estimated OPEC gross revenues (the closest available benchmark). The model predicts a 16.5× increase in OPEC USD flow between 1970 and 1985; estimated OPEC gross revenues show a 10.6× increase over the same period. The model shows a higher growth rate than gross revenue because the structural multipliers—export share (rising from ~50% to ~58%) and USD share (jumping from ~70% to ~90% after the 1974 arrangement)—increase over time. In absolute terms, the model's USD flow is lower than gross revenue at every point (the model/benchmark ratio is ~51.2% at the 1980 peak), which is consistent with the structural parameters: only a fraction of gross output becomes cross-border USD-settled trade.

The two historical oil shocks are clearly captured: the 1973 Arab Oil Embargo and the 1979 Iranian Revolution both produce sharp upward inflections in model-predicted USD flows, consistent with the historical record of petrodollar reserve accumulation. At the world level, the model predicts a 28.6× increase in total cross-border USD oil trade—a broader measure capturing non-OPEC flows that also contributed to petrodollar recycling.

This result constitutes a consistency check rather than a full validation: the model's assumed USD share jump at 1974 is itself an exogenous input, so the test cannot independently confirm that parameter. What the backtest does confirm is that the structural equation $P = Q \times 365 \times \pi \times \theta \times \phi \times 10^{-6}$ produces the correct shape (shock-driven explosion), the correct direction (monotonic increase through 1980), and plausible absolute magnitudes (model/benchmark ratio of ~51.2% at 1980 peak, consistent with the structural parameters). A true validation would require an independent time series of cross-border USD-settled oil flows, which is not publicly available for the 1970s. Likewise, the forward AI-dollar projection would become genuinely falsifiable only when statistical agencies or firm disclosures begin to report cross-border AI/cloud flows, invoice currencies, and bilateral hardware-service splits in enough detail to reject the model's current proxy assumptions. (See Figure 8.)

-----

## 6. Discussion

### 6.1 The "Saudi Arabia of Memory" — South Korea's Position

South Korea occupies a structurally unique position in the AI-dollar framework. SK hynix (57%) and Samsung (22%) together control 79% of global High Bandwidth Memory revenue (Counterpoint, Q3 2025), the critical bottleneck for AI training and inference hardware. In that sense, Korea is to the AI-dollar what Saudi Arabia was to the petrodollar: the upstream chokepoint supplier.

However, Korea simultaneously suffers from acute energy vulnerability, depending on the Middle East for approximately 70% of crude imports, a large share of which normally transits Hormuz (Reuters, 2026). This dual identity—compute-Saudi on the supply side, energy-hostage on the demand side—creates both extraordinary leverage and extraordinary risk.

One possible Korean response, which I term "Silicon Realpolitik," would be a strategy of transactional linkage: conditioning HBM supply allocations for US hyperscalers on guaranteed access to US LNG at controlled prices and on the maintenance of security assets, including THAAD systems recently redeployed from Korea to the Middle East. On this view, Korea could seek to convert structural vulnerability into bargaining leverage within the emerging AI-dollar regime.

### 6.2 China's Counter-Strategy

China's 15th Five-Year Plan (2026–2030) explicitly targets "decisive breakthroughs in key core technologies," yuan internationalization, and an independent cross-border payment system (mBridge). However, the open record shows China still lacks full-stack independence at the frontier: SMIC operates at 7nm while TSMC leads at 2nm (Reuters, March 2026), CXMT holds approximately 4% of global DRAM (Reuters, December 2025), and DeepSeek's V3 training was performed on restricted NVIDIA H800 chips (DeepSeek Technical Report, arXiv 2024). These gaps underpin the AI supply chain HHI concentration documented in Section 3.1 and suggest that the US chokepoint advantage is unlikely to erode in the near term.

### 6.3 Limitations

This model has significant limitations that future work must address:

1. **The cross-border AI revenue gap.** No public dataset directly measures cross-border AI/cloud trade by settlement currency. The model relies on proxy estimation, which can be partially grounded in available data. BEA reports US digitally deliverable services exports at $655.5 billion (2023) and ICT services exports at $96.5 billion—the closest available proxy for cloud/API trade. UNCTAD estimates global ICT services exports at $1.2 trillion (2024). On the hardware side, COMTRADE data shows semiconductor trade (HS 8542) at hundreds of billions annually in cross-border flows. For USD denomination, ECB/IMF data indicates the dollar is used in approximately 40% of global trade invoicing (~60% excluding intra-eurozone trade), but no digital-services-specific breakdown exists. Hyperscaler 10-K filings disclose geographic revenue splits (e.g., Microsoft reports 48.7% international revenue in FY2025) but do not disclose invoice currency mix. The model's CapEx cross-border share of 55% is consistent with—but not directly measured from—these proxies. Direct measurement by statistical agencies would substantially strengthen the model.
1. **Stylized directional aggregation.** The model now includes a directional split between foreign-demand AI flows and the US outbound hardware-import leg, but this remains a stylized approximation rather than a measured bilateral balance-of-payments map. The hardware foreign-demand share $\xi_{cap}(t)$ is an explicit scenario assumption, not a directly observed dataset. A future version should replace this stylized split with bilateral data separating US hardware imports, foreign purchases of US services, and third-country compute trade.
1. **No official currency conditionality.** The CSIS proposal to condition chip export licenses on dollar settlement remains a policy recommendation, not current law. The AI-dollar thesis is therefore modeling an emergent structural tendency, not a formally enacted regime.
1. **Unidirectional energy-compute feedback.** The model captures the effect of energy costs on AI growth (Hormuz shock → energy drag → slower AI buildout) but omits two reverse channels that operate in opposite directions. First, AI infrastructure growth generates massive electricity demand (IEA projects data centers reaching 945 TWh by 2030), which could raise baseline fossil fuel prices and inflate petrodollar flows—biasing the model toward an earlier crossover. Second, AI may accelerate energy efficiency improvements and clean energy deployment, reducing fossil fuel demand and deflating petrodollar flows—biasing the model toward a later crossover. Because these effects partially offset, the net direction of bias is ambiguous. Incorporating computable general equilibrium (CGE) bidirectionality is left to future work.
1. **The AGI variable.** If AGI arrives by 2027–2028 as some frontier lab leaders project, the entire model's dynamics accelerate dramatically. If AGI is delayed to 2035+, the transition valley deepens and political sustainability weakens. The model does not endogenize AGI timing.
1. **Stylized Hormuz persistence.** The model no longer treats Hormuz as a pure three-year shock: it now adds a decaying residual supply-disruption tail and a lagged geopolitical premium for de-dollarization and foreign AI-demand reallocation. This is directionally more realistic, but it remains a stylized annual approximation rather than an estimated conflict-duration model with endogenous ceasefire probabilities, capacity destruction, shipping insurance, and regional escalation dynamics.
1. **Chokepoint fragility (Taiwan Strait).** The paper's HHI analysis demonstrates that AI supply chain concentration creates hegemonic leverage. However, extreme concentration is simultaneously a single point of failure: a Taiwan Strait disruption would halt >70% of advanced chip fabrication with no short-term substitute. The model does not include this tail risk. The policy implication—that the US must redirect security assets from the Persian Gulf to the Indo-Pacific—is consistent with the paper's thesis but not formally modeled.
1. **Global dollar liquidity constraint (Triffin Dilemma).** The petrodollar system functioned because the US ran current account deficits (oil imports), injecting dollars into the global economy. In the AI-dollar setting modeled here, the OpEx side resembles a compute trade surplus, but the hardware side may include substantial US dollar outflows into allied Asian chokepoints. The model therefore does not yet deliver a clean directional balance-of-payments mapping. For the system to sustain itself as a reserve structure, the US must still supply sufficient dollar liquidity globally, whether through non-compute deficits, hardware-import circuits, or stablecoin/Treasury recycling. The model does not incorporate that full macro-financial constraint.
1. **End-user revenue gap.** The CapEx S-curve is bounded by macroeconomic capacity (global GFCF), but assumes the $8T steady-state capital stock gets built regardless of downstream commercial viability. If AI applications fail to generate sufficient end-user revenues to justify continued infrastructure scaling, CapEx growth could stall before reaching the modeled ceiling.
1. **Open-source and sovereign AI.** The proliferation of open-weight models (Meta Llama, DeepSeek) and sovereign AI strategies—where nations deploy locally hosted models using domestic energy and local-currency billing—could substantially reduce cross-border AI inference demand. If this trend accelerates, the OpEx component of AI-dollar flows may grow more slowly than the capital stock model projects, extending the crossover timeline.
1. **Endogenous substitute-building.** The paper's HHI logic treats concentration as a source of durability, but the same concentration can intensify the incentive for rivals to invest in alternatives. A chokepoint is durable only if the technological gap, capital requirements, and expected returns to catching up remain unfavorable. The current model does not endogenize the possibility that high AI-supply-chain concentration itself accelerates sovereign semiconductor investment, domestic cloud buildout, or non-dollar settlement infrastructure. If those counter-investments succeed faster than assumed, the durability of compute chokepoints could erode more quickly than the paper projects.

-----

## 7. Conclusion

In the Hormuz stress scenario developed here, the 2026 crisis marks a possible inflection point in the architecture of dollar power. The petrodollar system, built on the implicit bargain that the United States would guarantee the security of global oil shipping lanes in exchange for dollar-denominated oil trade, appears materially weakened if that guarantee no longer holds under stress. "Go get your own oil" should therefore be read here not as proof of a completed strategic redesign, but as a stylized shorthand for a world in which the United States no longer treats petroleum security as the sole foundation of its monetary power.

What is emerging in its place is visible in capital flows, export-control architecture, and chokepoint concentration: a compute-backed dollar system in which global access to frontier AI—chips, models, cloud infrastructure, and inference services—requires dollars, just as global access to energy once did. The structural parallel is suggestive rather than complete, and the successor system may prove more durable because its underlying resource, productivity, is less substitutable than its predecessor, energy.

The transition is not painless. The valley between oil-backed and compute-backed hegemony—a period where energy costs are elevated, AI infrastructure is still scaling, and political tolerance for disruption is limited—represents the greatest vulnerability. Whether the United States navigates this valley depends on the timeline of nuclear energy commercialization, the pace of AI capability scaling, and the political capacity to absorb short-term pain for long-term structural advantage.

Building on an emerging compute-dollar discourse, this paper pushes the argument into a formal political-economy model of transition. The model's first quantitative result is a crossover in gross cross-border dollar-denominated trade flows: the median crossover arrives around 2032 across all scenarios modeled, with the central Monte Carlo range concentrated between 2031 and 2034, and the result survives even the most conservative balance-of-payments tradability assumptions (2033–2034 under strict BOP rules). A stricter directional diagnostic is less sweeping in the Baseline, but no longer absent under Prolonged Hormuz: the revised Hormuz case now crosses deterministically around 2034.1 and in roughly 74% of Monte Carlo draws by 2035, versus about 45% in the Baseline and 85% under Fragmentation. That divergence defines the successor system rather than invalidating it. The petrodollar required broad vehicle-currency circulation because oil supply was competitive; compute hegemony operates differently because the model quantifies severe concentration at every critical chokepoint. The route to dollar power therefore shifts from market-wide dollarization toward non-substitutable access control, coercive enforceability, and narrower but deeper channels of dependence. On that reading, the Hormuz scenario reveals a two-stage transition: first, a nominal delay in which oil inelasticity and energy stress keep the petrodollar visibly strong; then a structural acceleration in which the security bargain weakens and compute dependence deepens through chokepoint control before a clean balance-of-payments inversion ever appears. The Hormuz scenario is valuable not as prophecy, but as an analytical forcing function that reveals how the dollar's foundation could shift from beneath the ground to inside the machine.

-----

## References

Acemoglu, D., & Restrepo, P. (2018). The race between man and machine: Implications of technology for growth, factor shares, and employment. *American Economic Review*, 108(6), 1488–1542.

BP. (2025). *Statistical Review of World Energy 2025*.

Bureau of Economic Analysis. (2024, October). International services: Trade in services in 2023. *Survey of Current Business*.

Brookings Institution. (2026, February). Is AI sovereignty possible? Balancing autonomy and interdependence.

Klein, A. (2024, February). Payment systems’ changing role from economic growth to the new foreign policy lever. *Brookings Institution*.

Counterpoint Research. (2025). HBM market share and quarterly memory market data (Q3 2025 revenue shares).

Council on Foreign Relations. (2025). Onshoring semiconductor production: National security versus economic efficiency.

DeepSeek. (2024, December). DeepSeek-V3 Technical Report. *arXiv:2412.19437*.

Epoch AI. (2025). AI chip supply chain constraints. *epochai.org*.

European Central Bank. (2007). Oil-exporting countries: Key structural features, economic developments and oil revenue recycling. *Review of the International Role of the Euro*.

European Central Bank. (2025). The international role of the euro: Trade invoicing data.

European Central Bank. (2026). Private money and public debt: U.S. stablecoins and the global safe asset channel. *ECB Working Paper*.

Federal Reserve. (2023). Financial flows to the United States in 2022: Was there fragmentation? *FEDS Notes*.

AFP Fact Check. (2024, August 6). Saudi Arabia did not scrap "50-year petrodollar deal" with United States.

Gartner. (2026, January 12). Worldwide semiconductor revenue grew 21 percent in 2025.

Gartner. (2026, January 15). Worldwide AI spending will total $2.5 trillion in 2026.

Gladwyn, H. (2025, May). From petrodollar to technodollar. *Substack*.

Hamilton, J. D. (2009). Understanding crude oil prices. *Energy Journal*, 30(2), 179–206.

Girishankar, N. (2025, December 8). Turning the AI revolution into dollar dominance. *CSIS Commentary*.

Girishankar, N., & Palazzi, A. L. (2026, March 6). Can stablecoins serve as a building block for a petrodollar successor? *CSIS Blog*.

Goldman Sachs. (2025, February). AI to drive 165% increase in data center power demand by 2030.

Gopinath, G., & Stein, J. C. (2021). Banking, trade, and the making of a dominant currency. *Quarterly Journal of Economics*, 136(2), 783–830.

IDC. (2025). AI infrastructure spending forecast. *idc.com*.

Ikeda, T. (2026, January). The AI Dollar: A 6-part series. *Substack*.

Kilian, L. (2009). Not all oil price shocks are alike: Disentangling demand and supply shocks in the crude oil market. *American Economic Review*, 99(3), 1053–1069.

International Energy Agency. (2026). Oil Market Report, February 2026.

International Energy Agency. (2025). Energy and AI.

International Energy Agency. (2025). World Energy Outlook 2025.

International Monetary Fund. (2006). World Economic Outlook, April 2006, Chapter II.

Johannsson, A. (2025, September). U.S.-Gulf AI diplomacy and “petrodollar 2.0” commentary. *Substack*.

McKinsey & Company. (2025, April). The cost of compute: A $7 trillion race to scale data centers.

OpenAI. (2026, February). AI and international security: Pathways of impact and key uncertainties.

RAND Corporation. (2025). Understanding the Artificial Intelligence Diffusion Framework.

Reuters. (2026, January 6). Trading Day: No pain, plenty gAIn for world stocks.

Reuters. (2026, February 28). Market analysts react to US-Israel strikes on Iran.

Spiro, D. E. (1999). *The Hidden Hand of American Hegemony: Petrodollar Recycling and International Markets*. Cornell University Press.

Stanford University. (2025). AI Index Report 2025. *Human-Centered AI Institute*.

SUERF. (2025). Unpacking the AI supply chain: Market structure and policy implications. *SUERF Policy Brief*.

TrendForce. (2025, September). TSMC foundry market share Q3 2025.

U.S. Energy Information Administration. (2026). World oil transit chokepoints; Short-Term Energy Outlook.

U.S. Government Accountability Office. (1983). Activities of the Joint Commission on Economic Cooperation (ID-83-4).

U.S. National Archives. (1974). U.S.-Saudi Joint Commission on Economic Cooperation schedule (RG-0056).

UNCTAD. (2024). Digital economy statistics. *UNCTADstat*.

Uptime Institute. (2025). Data center TCO and operational cost benchmarks.

World Bank / WITS. (2024). COMTRADE data, HS 8542 (Electronic integrated circuits).

Tran, H. (2024, June 20). Is the end of the petrodollar near? *Atlantic Council*.

-----

## Appendix A: Model Parameters and Data Sources

### Table A1: Full Parameter Table

|Parameter               |Symbol              |Distribution            |Anchor Value    |Source            |Defense                            |
|------------------------|--------------------|------------------------|----------------|------------------|-----------------------------------|
|Global oil output       |$Q(t)$              |Deterministic           |108.6 mb/d      |IEA 2026          |Published forecast                 |
|Oil price base          |$\pi_{ref,2024}$    |Endogenous path anchor  |$71/bbl         |EIA Feb 2026      |Inverse demand function base       |
|Demand elasticity       |$\varepsilon$       |Scenario-linked         |−0.10 → −0.25   |Hamilton/Kilian + assumption|Short-run to medium-run adaptation |
|Mitigation buffer       |$b$                 |Fixed                   |7%              |OPEC spare + SPR  |Net supply shock model             |
|Hormuz tail duration    |$T_H$               |Fixed                   |4 years         |Scenario assumption|Residual regional disorder tail    |
|Hormuz tail decay       |$\rho_H$            |Fixed                   |0.60            |Scenario assumption|Gradual post-2028 normalization    |
|Export share            |$\theta$            |Fixed                   |63%             |IEA               |Stable historical ratio            |
|Initial USD oil share   |$\phi_0$            |Fixed                   |80%             |Reuters Jan 2026  |Starting invoicing share           |
|USD decline rate        |$d_\phi$            |$N(0.015, 0.005)$      |1.5%/yr         |BRICS+ trend      |Reuters/S&P Global                 |
|Fragmentation premium   |$\Delta d_\phi$     |Fixed                   |+1.0pp/yr       |Scenario assumption|Accelerated de-dollarization       |
|AI CAGR                 |$g$                 |$N(0.35, 0.08)$        |35%             |Gartner/IDC/GS    |Multi-source consensus             |
|S-curve steepness       |$k$                 |$= k_0 \times g/0.35$  |0.384           |Algebraic         |Derived from 35% CAGR over 2026–28 |
|IT load share           |$\lambda_{IT}$      |Fixed                   |50%             |Industry CapEx mix|Tradable equipment only            |
|CapEx ceiling           |$M_{cap}$           |Fixed                   |$4T             |GFCF constraint   |~11% of global gross investment    |
|Initial capital stock   |$K_{2024}$          |Fixed                   |$300B           |IEA               |Existing AI/DC installed base      |
|Depreciation            |$\delta$            |Fixed                   |25%/yr          |10-K filings      |AI accelerator ~4yr cycle          |
|OpEx/Capital            |$\gamma$            |Fixed                   |25%             |TCO analysis      |8×H100 node: ~$75K/$300K annualized TCO |
|CapEx cross-border      |$\alpha_{capex}$    |Linear                  |55–63%          |COMTRADE proxy    |Semiconductor export-pattern calibration |
|OpEx cross-border       |$\alpha_{opex}$     |Linear                  |30–50%          |BEA/10-K proxy    |US tech intl. revenue-ratio calibration  |
|CapEx USD share         |$\psi_{capex}$      |Fixed                   |92%             |Proxy assumption  |USD-dominant hardware invoicing         |
|OpEx USD share          |$\psi_{opex}$       |Linear                  |84–88%          |Gopinath-based proxy |Dominant-currency calibration       |
|CapEx foreign-demand share|$\xi_{cap}$       |Linear                  |35–43%          |Scenario assumption|Directional BoP diagnostic         |
|Fragmentation capex premium|$\Delta \xi_{frag}$|Fixed                 |+8pp            |Scenario assumption|Sovereign AI buildout outside US   |
|Hormuz premium passthrough|$\kappa_H$        |Fixed                   |60%             |Scenario assumption|Lagged geopolitical spillover      |
|Oil-energy pass-through |$\eta$              |Fixed                   |0.50            |Scenario assumption|Oil shocks proxy broader energy stress|
|CapEx energy drag       |$\lambda_{cap}$     |Fixed                   |0.15            |DC electricity    |CapEx sensitivity to power costs   |
|OpEx energy uplift      |$\lambda_{op}$      |Fixed                   |0.10            |DC electricity    |Higher power cost raises nominal OpEx|
|AR(1) persistence       |$\rho$              |Fixed                   |0.7             |Macro literature  |Oil/macro variable autocorrelation |

## Appendix B: Monte Carlo Convergence Diagnostics

Convergence diagnostics confirm that Monte Carlo results are stable across simulation sizes. The median crossover year stabilizes at N ≥ 500, and the P10–P90 range also converges, indicating that N = 10,000 provides robust and reproducible results. (See Figure 9.)

## Appendix C: Public Repository

The public repository for this paper is available at: https://github.com/softkorea/ai-dollar-model

It includes the v0.4 Python model source code, the current manuscript snapshot, generated figures, and exported data files used for the Monte Carlo results, sensitivity analysis, HHI calculations, backtesting, and other raw output tables discussed in the paper.

-----

**Recent Source Verification Note**

For the factual cleanup in Draft v0.4, the most important spot-check sources were Reuters on the January 2026 non-dollar crude-trade estimate and the February 28, 2026 Iran strikes/Hormuz disruption, IEA's *Energy and AI* (2025), Klein's Brookings paper on payment systems (2024), Atlantic Council and AFP fact-check coverage on the absence of a single expiring "petrodollar pact," and Counterpoint's Q3 2025 HBM revenue-share data. These sources were used to verify event dating, citation years, disputed Saudi/petrodollar claims, and HBM concentration figures.

-----

**AI Use Disclosure**

During the preparation of this manuscript, large language models were used for language refinement, structured feedback, and limited code-review assistance. All scientific decisions, modeling choices, code, source selection, and claims are the author's responsibility.

**Disclosure**

The author declares no conflicts of interest.

-----

*First draft: April 3, 2026*
*Model version: v0.4*
*Status: SSRN working paper — pre-submission*
