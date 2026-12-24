# Concrete Evidence Engine — Initial Design

## 1. Problem Statement

Finding experimental research papers has become easier with large language models (LLMs) such as ChatGPT. However, identifying comparable experimental results and verifying numerical claims remain challenging.

In concrete materials research, making direct comparisons is difficult because of differences in experimental conditions such as curing methods, mix proportions, testing ages and replacement percentages. Researchers often have to manually review multiple publications, extract relevant experimental results, verify their sources and perform calculations. This process can be time-consuming and prone to errors.

There is a need for a system that enables researchers to retrieve relevant experimental evidence, verify numerical claims against their original sources and compare results under clearly defined experimental conditions.

## 2. Project Objectives

The objectives of this project are to:

- Collect and organise research papers on supplementary cementitious materials (SCMs) in concrete.
- Enable researchers to search the collection using natural language queries.
- Retrieve relevant experimental evidence and generate answers with traceable citations.
- Extract relevant experimental information, including mix proportions, curing methods, testing ages and compressive strength values.
- Calculate and compare percentage changes in compressive strength of RHA concrete relative to the corresponding control mixtures.
- Present verified numerical evidence in a downloadable, versioned CSV file.
- Clearly indicate when the available evidence is insufficient and refrain from generating unsupported answers.

## 3. Scope

### 3.1 Supported Capabilities

- Answering general research questions on SCMs in concrete.
- Retrieving experimental evidence with traceable citations.
- Comparing experimental compressive strength measurements against their corresponding control mixtures using a material-independent comparison engine, with initial validation focused on 28-day water-cured RHA concrete.
- Exporting verified experimental comparisons as versioned CSV files.

### 3.2 Out of Scope

- Comprehensive, verified quantitative coverage of all supplementary cementitious materials in the initial release.
- Establishing a universally optimum replacement percentage.
- Exhaustive coverage of all published concrete research.

## 4. Dataset Specification

### 4.1 Target Materials

The target materials are supplementary cementitious materials (SCMs) used in concrete. The material targets are flexible, and papers investigating more than one SCM will be counted once but assigned multiple material tags.

| Material | Target papers |
|----------|---------------|
| Rice husk ash | 60 |
| Sugarcane bagasse ash | 40 |
| Palm oil fuel ash | 30 |
| Other agricultural ashes | 40 |
| Fly ash | 50 |
| Silica fume | 35 |
| Ground granulated blast-furnace slag | 40 |
| Metakaolin | 30 |
| Other relevant SCMs | 25 |
| Total | 350 |

### 4.2 Dataset Size

We aim to discover 600–1,000 candidate papers, of which 300–400 unique papers are expected to meet the inclusion criteria.

### 4.3 Data Sources

Semantic Scholar will serve as the primary data source. Its API will be used to search for research papers, retrieve their metadata and download available full-text documents, subject to usage permissions. Paper eligibility is defined in Section 4.4.

### 4.4 Paper Eligibility Criteria

| Criterion | Inclusion | Exclusion |
|-----------|-----------|-----------|
| Publication year | 2020 to the collection date | Before 2020 |
| Language | English full text | Non-English full text |
| Research domain | Supplementary cementitious materials | Studies unrelated to SCMs |
| Material application | SCMs used in concrete | Mortar, paste and other non-concrete applications |
| Study type | Primary experimental studies | Reviews and purely numerical or theoretical studies |
| Full-text availability | Accessible full text | Abstract-only or inaccessible papers |
| Document readability | Readable and processable documents | Corrupted or unusable documents |
| Usage permissions | Verified permission for the intended use | Prohibited use |

Papers with insufficient information to determine eligibility will be flagged for manual review.

### 4.5 Data Rights and Accessibility

Only papers with verified permission to process their contents will be used. Priority will be given to papers published under CC BY and CC0 licences.

Original PDFs will be stored privately. Only data with verified redistribution permissions will be made publicly available on Hugging Face, subject to the applicable licence conditions and data provider terms.

Papers with unclear permissions will be flagged for manual review.

## 5. Quantitative Comparison

### 5.1 Rationale for Selecting Rice Husk Ash

Rice husk ash (RHA) was selected because of its widespread investigation as a supplementary cementitious material and the anticipated availability of experimental studies.

Quantitative comparison is initially restricted to one material to evaluate the system's performance, establish a reliable comparison methodology and determine the benefits of the proposed approach before extending it to other materials.

The quantitative comparison engine will be designed to support multiple supplementary cementitious materials. RHA will serve as the initial validation case, allowing the extraction, verification and comparison workflow to be evaluated before extending coverage to other materials.

### 5.2 Initial RHA Comparison Eligibility Criteria

To establish a uniform basis for comparison, only experimental measurements satisfying the following criteria will be considered:

| Parameter | Requirement |
|-----------|-------------|
| Material | Rice husk ash |
| Application | Partial cement replacement |
| Additional experimental cement replacements | None |
| Testing age | 28 days |
| Curing method | Water curing |
| Mechanical property | Compressive strength |
| Control mixture | Corresponding control from the same study |
| Replacement percentage | Explicitly identifiable |
| Strength units | MPa or convertible to MPa |
| Source | Traceable to the original experimental results |

### 5.3 Handling Missing and Ambiguous Evidence

Missing or ambiguous experimental evidence will be flagged for manual review. Measurements that cannot be verified will be excluded from quantitative comparisons until sufficient evidence is available.

Where the available evidence is insufficient to answer a query, the system will explicitly communicate this limitation and refrain from making unsupported claims.

### 5.4 Calculation Method

The percentage change in compressive strength will be calculated relative to the corresponding control mixture within each study.

$$
\text{Percentage change} =
\frac{f_{\mathrm{RHA}} - f_{\mathrm{control}}}
{f_{\mathrm{control}}} \times 100
$$

Where:

- $f_{\mathrm{RHA}}$ is the 28-day compressive strength of concrete containing RHA.
- $f_{\mathrm{control}}$ is the 28-day compressive strength of the corresponding control mixture.

Positive values indicate an increase in compressive strength, while negative values indicate a reduction. A value of zero indicates no change.

## 6. Assumptions and Limitations

### 6.1 Assumptions

- Experimental measurements and conditions reported in the original publications are assumed to be accurate.
- The corresponding control mixtures provide a suitable baseline for evaluating the relative change in compressive strength within each study.

### 6.2 Limitations

- Differences in experimental conditions, including RHA combustion temperature, water-to-binder ratio, mix proportions and specimen geometry, may influence the reported compressive strength and limit direct comparisons across studies.
- The document processing system may incorrectly extract experimental information. Source traceability, validation checks and manual verification will be implemented to minimise these errors.
- The research collection is limited to publications discovered, accessed and accepted through the acquisition process. It does not guarantee exhaustive coverage of published research.
- The results cannot establish a universally optimum RHA replacement percentage or the inherent superiority of one material over another.