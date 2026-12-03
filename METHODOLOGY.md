Methodology

1. Study Design

This study is a secondary analysis of data from the Pakistan Demographic and Health Survey (PDHS) 2017–18. It examines socioeconomic and regional inequalities in childhood immunisation coverage across six Pakistani regions.

2. Data Source

The analysis uses the Pakistan Demographic and Health Survey 2017–18, conducted by the National Institute of Population Studies (NIPS) in collaboration with ICF.

The original individual-level dataset is not included in this repository. Access to the dataset must be obtained through the appropriate DHS data access procedures.

3. Study Population

The study population consisted of children aged 12–23 months who were alive at the time of the survey.

Children were selected using the following eligibility criteria:

- Child was alive ("b5 = 1").
- Child's age was between 12 and 23 months ("b19").

The final eligible analytical sample consisted of 1,893 children.

4. Geographical Coverage

The analysis included six regions:

- Punjab
- Sindh
- Khyber Pakhtunkhwa (KPK)
- Balochistan
- Islamabad Capital Territory (ICT)
- Federally Administered Tribal Areas (FATA)

Azad Jammu and Kashmir (AJK) and Gilgit-Baltistan (GB) were excluded from the regional analysis because of survey-weight considerations requiring further methodological validation.

5. Immunisation Indicators

Childhood immunisation coverage was assessed using the following vaccination indicators:

- BCG
- DPT1
- DPT2
- DPT3
- Polio1
- Polio2
- Polio3
- Measles

These indicators were derived from the relevant vaccination variables in the DHS dataset (H2–H9).

6. Socioeconomic Variables

Socioeconomic characteristics included:

Maternal education

- No education
- Primary
- Secondary
- Higher

Household wealth

- Poorest
- Poorer
- Middle
- Richer
- Richest

These variables were derived from the DHS education and household wealth index variables.

7. Complex Survey Design

The analysis accounted for the complex survey design using:

- Sampling weights
- Primary sampling units (PSUs)
- Survey strata

The national sampling weight was calculated using the DHS sampling weight variable divided by 1,000,000.

The survey design was specified using:

- Strata: "v022"
- Primary sampling unit: "v021"
- Sampling weight: "national_weight"

Taylor series linearisation was used for variance estimation.

8. Statistical Analysis

Statistical analyses were conducted using Python.

The analysis included:

1. Estimation of immunisation coverage.
2. Comparison of vaccination coverage across maternal education categories.
3. Comparison of vaccination coverage across household wealth quintiles.
4. Assessment of regional differences in immunisation coverage.
5. Measurement of socioeconomic inequalities using the Erreygers Concentration Index (ECI).
6. Adjusted binomial logistic regression to examine associations between socioeconomic characteristics and childhood immunisation.

Regression results were interpreted as associations rather than causal effects.

9. Data Analysis Software

Python was used for data management, statistical analysis and graphical presentation. Survey-weighted analyses were conducted using the "svy" Python package.

10. Methodological Considerations

The analysis is based on secondary cross-sectional survey data. Consequently, findings describe associations and inequalities and should not be interpreted as evidence of causation.

The estimates remain provisional pending further methodological validation.
