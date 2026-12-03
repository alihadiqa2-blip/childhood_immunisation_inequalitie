import pandas as pd

# Load the approved Pakistan DHS children's dataset
data = pd.read_stata("PKKR71FL.DTA", convert_categoricals=False)
print("Original dataset:", data.shape)

# Check the dataset
print("Dataset loaded successfully!")
print("Number of records and variables:", data.shape)

# Display the first 30 variable names
print(data.columns[:30].tolist())
print("\nDataset information:")
print(data.info())
print("\nVaccination variables:")

for column in data.columns:
    if column.startswith(("h", "b")):
        if any(word in column.lower() for word in ["b0", "b1", "b2", "b3"]):
            print(column)
print("\nAll vaccination-related variables:")

vaccination_columns = [
    col for col in data.columns
    if col.startswith("h")
]

print(vaccination_columns)
print("\nImportant DHS variables:")

for col in data.columns:
    if col in ["h2", "h3", "h4", "h5", "h6", "h7", "h8", "h9", "h10", "h11", "h12", "h31", "h32", "h33", "v024", "v106", "v190"]:
        print(col, data[col].head(5).tolist()) 
print("\nVaccination data frequencies:")

for col in ["h2", "h3", "h4", "h5", "h7", "h8", "h9", "h10"]:
    if col in data.columns:
        print("\n", col)
        print(data[col].value_counts(dropna=False))
print("\nRemaining vaccination variables:")

for col in ["h5", "h6", "h7", "h8", "h9", "h10"]:
    if col in data.columns:
        print("\n", col)
        print(data[col].value_counts(dropna=False))
print("\nChecking DHS eligibility variables:")

for col in ["b19", "b5", "h1", "h1a", "v005", "v024", "v106", "v190"]:
    if col in data.columns:
        print("\n", col)
        print(data[col].value_counts(dropna=False).head(10))
print("Total children:", len(data))

print("\nTotal variables:", len(data.columns))

print("\nImportant research variables:")
for col in ["B5", "B19", "H2", "H3", "H4", "H5", "V005", "V024", "V106", "V190"]:
    if col in data.columns:
        print(col, "available")
print("\nResearch variable verification:")

for col in ["B5", "B19", "H2", "H3", "H4",
            "H5", "H6", "H7", "H8", "H9",
            "V005", "V024", "V106", "V190"]:

    matches = [c for c in data.columns if c.upper() == col]

    print(col, "FOUND" if matches else "NOT FOUND")
print("\nChild eligibility check")

print("Children alive:")
print(data["b5"].value_counts(dropna=False))

print("\nAge in months:")
print(data["b19"].describe())

print("\nChildren aged 12–23 months:")
eligible = data[
    (data["b5"] == 1) &
    (data["b19"].between(12, 23))
]
print("\nEligible children by region:")
print(eligible["v024"].value_counts(dropna=False).sort_index())

print("Eligible children:", len(eligible))
print("Eligible children:", len(eligible))

print("\nBCG vaccination:")
print(eligible["h2"].value_counts(dropna=False))
print("\nDPT/Pentavalent 1:")
print(eligible["h3"].value_counts(dropna=False))
print("\nPolio 1:")
print(eligible["h4"].value_counts(dropna=False))
print("\nDPT/Pentavalent 2:")
print(eligible["h5"].value_counts(dropna=False))
print("\nPolio 2:")
print(eligible["h6"].value_counts(dropna=False))
print("\nDPT/Pentavalent 3:")
print(eligible["h7"].value_counts(dropna=False))
print("\nPolio 3:")
print(eligible["h8"].value_counts(dropna=False))
print("\nMeasles 1:")
print(eligible["h9"].value_counts(dropna=False))
print("Measles-related columns:")
print([col for col in data.columns if "h9" in col.upper()])
vaccines = {
    "BCG": "h2",
    "DPT1": "h3",
    "Polio1": "h4",
    "DPT2": "h5",
    "Polio2": "h6",
    "DPT3": "h7",
    "Polio3": "h8",
    "Measles1": "h9"
}

results = []

for vaccine, column in vaccines.items():
    vaccinated = eligible[column].isin([1, 2, 3]).sum()
    coverage = vaccinated / len(eligible) * 100

    results.append({
        "Vaccine": vaccine,
        "Vaccinated": vaccinated,
        "Coverage (%)": round(coverage, 2)
    })

results_df = pd.DataFrame(results)

print("\nVACCINATION COVERAGE RESULTS")
print(results_df)
print("\nMother's education levels:")
print(eligible["v106"].value_counts(dropna=False).sort_index())
education_labels = {
    0: "No education",
    1: "Primary",
    2: "Secondary",
    3: "Higher"
}

print("\nBCG COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h2"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
import matplotlib.pyplot as plt

education_names = [
    "No education",
    "Primary",
    "Secondary",
    "Higher"
]

bcg_coverage = [69.78, 92.69, 97.43, 98.41]

plt.bar(education_names, bcg_coverage)

plt.title("BCG Coverage by Mother's Education")
plt.xlabel("Mother's Education")
plt.ylabel("Vaccination Coverage (%)")
plt.ylim(0, 100)

plt.savefig("BCG_education_graph.png")
plt.show()
print("\nHOUSEHOLD WEALTH GROUPS")
print(eligible["v190"].value_counts().sort_index())  
wealth_labels = {
    1: "Poorest",
    2: "Poorer",
    3: "Middle",
    4: "Richer",
    5: "Richest"
}

print("\nBCG COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h2"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
print("\nREGIONAL DISTRIBUTION")
print(eligible["v024"].value_counts().sort_index())   
print("\nBCG COVERAGE BY REGION")

for region, group in eligible.groupby("v024"):
    vaccinated = group["h2"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        "Region:", region,
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
import pyreadstat

_, metadata = pyreadstat.read_dta("PKKR71FL.DTA")

print("\nREGION NAMES:")
print(metadata.variable_value_labels.get("v024"))   
print("\nDPT1 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h3"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    ) 
print("\nDPT1 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h3"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    ) 
print("\nPOLIO1 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h4"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )  
print("\nPOLIO1 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h4"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )  
print("\nDPT2 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h5"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )    
print("\nDPT2 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h5"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )           
print("\nPOLIO2 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h6"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
print("\nPOLIO2 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h6"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )    
print("\nPOLIO3 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h8"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
print("\nPOLIO3 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h8"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
print("\nDPT3 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h7"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )    
print("\nDPT3 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h7"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )
print("\nMEASLES1 COVERAGE BY HOUSEHOLD WEALTH")

for level, group in eligible.groupby("v190"):
    vaccinated = group["h9"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        wealth_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )    
print("\nMEASLES1 COVERAGE BY MOTHER'S EDUCATION")

for level, group in eligible.groupby("v106"):
    vaccinated = group["h9"].isin([1, 2, 3]).sum()
    total = len(group)
    coverage = vaccinated / total * 100

    print(
        education_labels[level],
        "Total:", total,
        "Vaccinated:", vaccinated,
        "Coverage:", round(coverage, 2), "%"
    )    
print("Survey design variables:")

print(data[["v005", "v021", "v022"]].head()) 
eligible["weight"] = eligible["v005"] / 1000000

print("First five sampling weights:")
print(eligible["weight"].head())
import samplics

print("Samplics is working successfully!") 
print("Number of sampling strata:")
print(eligible["v022"].nunique())

print("Number of clusters:")
print(eligible["v021"].nunique())

print("Strata distribution:")
print(eligible["v022"].value_counts().sort_index())
import svy
print("SVY is working successfully!")  
print("SVY version:")
print(svy.__version__)
import polars as pl

survey_data = pl.from_pandas(eligible)

print(survey_data.shape)
print(survey_data.columns[-5:])
survey_data = survey_data.with_columns(
    pl.when(pl.col("v024").is_in([5, 7]))
    .then(pl.col("sv005"))
    .otherwise(pl.col("v005"))
    .truediv(1000000)
    .alias("combined_weight")
)
design = svy.Design(
    stratum="v022",
    psu="v021",
    wgt="combined_weight",
    wr=True
)

sample = svy.Sample(
    data=survey_data,
    design=design
)

print("Survey design created successfully!")
print("Available sample methods:")
print([method for method in dir(sample) if not method.startswith("_")])
print("BCG variable:")
print([col for col in survey_data.columns if col.lower() == "h2"])
survey_data = survey_data.with_columns(
    pl.col("h2").is_in([1.0, 2.0, 3.0])
    .cast(pl.Int8)
    .alias("bcg_vaccinated")
)

sample = svy.Sample(
    data=survey_data,
    design=design
)

bcg_estimate = sample.estimation.mean(
    y="bcg_vaccinated"
)

print("SURVEY-WEIGHTED BCG COVERAGE")
print(bcg_estimate)
print(bcg_estimate.to_polars())
print("Total rows:", survey_data.height)

print("Missing values:")
print(
    survey_data.select([
        pl.col("h2").null_count().alias("h2"),
        pl.col("weight").null_count().alias("weight"),
        pl.col("v021").null_count().alias("v021"),
        pl.col("v022").null_count().alias("v022")
    ])
)

print("BCG response codes:")
print(survey_data.group_by("h2").len().sort("h2"))
print("BCG indicator counts:")
print(
    survey_data.group_by("bcg_vaccinated")
    .len()
    .sort("bcg_vaccinated")
)

print("Missing BCG indicator values:")
print(survey_data["bcg_vaccinated"].null_count())
print("BCG indicator counts:")
print(
    survey_data.group_by("bcg_vaccinated")
    .len()
    .sort("bcg_vaccinated")
)
print(type(sample.estimation))
print(dir(sample.estimation))
import inspect

print(inspect.signature(sample.estimation.mean))
print(inspect.getdoc(sample.estimation.mean))


print("Original data rows:", survey_data.height)
print("Sample records:", sample.n_records)
print("Sample data rows:", sample.data.height)
print("Sample design:", sample.design)
print("Sample records:", sample.n_records)

print("BCG counts inside sample:")
print(
    sample.data.group_by("bcg_vaccinated")
    .len()
    .sort("bcg_vaccinated")
)
w = survey_data["weight"]

effective_n = (w.sum() ** 2) / (w * w).sum()

print("Kish effective sample size:", effective_n)
print("Zero weights:", (w == 0).sum())
print("Positive weights:", (w > 0).sum())
print("Minimum weight:", w.min())
print("Maximum weight:", w.max())
print("Original V005 zero values:",
      (eligible["v005"] == 0).sum())

print("Original v005 minimum:",
      eligible["v005"].min())

print("Original v005 maximum:",
      eligible["v005"].max())

print("Original v005 missing:",
      eligible["v005"].isna().sum())
print(
    survey_data.with_columns(
        (pl.col("weight") == 0).alias("zero_weight")
    )
    .group_by("v024")
    .agg(
        pl.len().alias("total_children"),
        pl.col("zero_weight").sum().alias("zero_weights"),
        (pl.col("weight") > 0).sum().alias("positive_weights")
    )
    .sort("v024")
)
print("Possible weight variables:")
print([
    col for col in survey_data.columns
    if "005" in col.lower() or "weight" in col.lower()
])
print(
    survey_data.group_by("v024")
    .agg(
        pl.len().alias("children"),
        (pl.col("v005") > 0).sum().alias("v005_positive"),
        (pl.col("sv005") > 0).sum().alias("sv005_positive"),
        (pl.col("sv005") == 0).sum().alias("sv005_zero")
    )
    .sort("v024")
)
import pyreadstat

_, meta = pyreadstat.read_dta(
    "PKKR71FL.DTA",
    metadataonly=True
)

for name, label in meta.column_names_to_labels.items():
    if name.lower() in ["v005", "sv005"]:
        print(name, ":", label)
survey_data = survey_data.with_columns(
    pl.when(pl.col("v024").is_in([5, 7]))
    .then(pl.col("sv005"))
    .otherwise(pl.col("v005"))
    .truediv(1000000)
    .alias("combined_weight")
)

print("Combined weight check:")
print(
    survey_data.group_by("v024")
    .agg(
        pl.col("combined_weight").min().alias("minimum"),
        pl.col("combined_weight").max().alias("maximum"),
        (pl.col("combined_weight") > 0).sum().alias("positive")
    )
    .sort("v024")
)
survey_data = survey_data.with_columns(
    pl.when(pl.col("v024").is_in([5, 7]))
    .then(pl.col("sv005"))
    .otherwise(pl.col("v005"))
    .truediv(1000000)
    .alias("combined_weight")
)

print("Combined weight exists:",
      "combined_weight" in survey_data.columns)
design = svy.Design(
    stratum="v022",
    psu="v021",
    wgt="combined_weight"
)

sample = svy.Sample(
    data=survey_data,
    design=design
)

print("Updated sample records:", sample.n_records)
print("Updated sample rows:", sample.data.height)
print("Updated survey design:")
print(sample.design)
national_data = (
    survey_data
    .filter(pl.col("v005") > 0)
    .with_columns(
        (pl.col("v005") / 1000000).alias("national_weight")
    )
)

print("National analysis rows:", national_data.height)

print("Regions included:")
print(
    national_data.group_by("v024")
    .len()
    .sort("v024")
)
national_design = svy.Design(
    stratum="v022",
    psu="v021",
    wgt="national_weight",
    wr=True
)

national_sample = svy.Sample(
    data=national_data,
    design=national_design
)

print("National sample records:", national_sample.n_records)
print("National survey design:")
print(national_sample.design)
national_data = national_data.with_columns(
    pl.when(pl.col("h2").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h2") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("bcg_corrected")
)

print("Corrected BCG counts:")
print(
    national_data.group_by("bcg_corrected")
    .len()
    .sort("bcg_corrected")
)
national_sample = svy.Sample(
    data=national_data,
    design=national_design
)
bcg_result = national_sample.estimation.mean(
    y="bcg_corrected",
    drop_nulls=True
)

print("NATIONAL WEIGHTED BCG COVERAGE")
print(bcg_result)
print(bcg_result.to_polars())
national_sample = svy.Sample(data=national_data, design=national_design)

print("Sample updated successfully")
print(national_design)
print(
    national_data.group_by("v022")
    .agg(
        pl.col("v021").n_unique().alias("number_of_clusters")
    )
    .sort("v022")
)
cluster_check = (
    national_data
    .group_by("v022")
    .agg(pl.col("v021").n_unique().alias("clusters"))
)

print("Minimum clusters in any stratum:")
print(cluster_check["clusters"].min())

print("Strata with only one cluster:")
print(cluster_check.filter(pl.col("clusters") == 1))
vaccine_variables = [
    ("h2", "bcg_corrected"),
    ("h3", "dpt1_corrected"),
    ("h4", "polio1_corrected"),
    ("h5", "dpt2_corrected"),
    ("h6", "polio2_corrected"),
    ("h7", "dpt3_corrected"),
    ("h8", "polio3_corrected"),
    ("h9", "measles_corrected")
]

for source, target in vaccine_variables:
    national_data = national_data.with_columns(
        pl.when(pl.col(source).is_in([1.0, 2.0, 3.0]))
        .then(1)
        .when(pl.col(source) == 0)
        .then(0)
        .otherwise(None)
        .cast(pl.Int8)
        .alias(target)
    )

print("All 8 vaccine outcomes prepared successfully!")
national_sample = svy.Sample(
    data=national_data,
    design=national_design
)

coverage_results = national_sample.estimation.mean(
    y=[
        "bcg_corrected",
        "dpt1_corrected",
        "polio1_corrected",
        "dpt2_corrected",
        "polio2_corrected",
        "dpt3_corrected",
        "polio3_corrected",
        "measles_corrected"
    ],
    drop_nulls=True
)

for result in coverage_results:
    print(result.to_polars())
vaccine_outcomes = [
    "bcg_corrected",
    "dpt1_corrected",
    "polio1_corrected",
    "dpt2_corrected",
    "polio2_corrected",
    "dpt3_corrected",
    "polio3_corrected",
    "measles_corrected"
]

for vaccine in vaccine_outcomes:
    education_result = national_sample.estimation.mean(
        y=vaccine,
        by="v106",
        drop_nulls=True
    )

    print(f"\n{vaccine.upper()} COVERAGE BY MOTHER'S EDUCATION")
    print(education_result.to_polars())
wealth_result = national_sample.estimation.mean(
    y="bcg_corrected",
    by="v190",
    drop_nulls=True
)

print("BCG COVERAGE BY HOUSEHOLD WEALTH")
print(wealth_result)
region_result = national_sample.estimation.mean(
    y="bcg_corrected",
    by="v024",
    drop_nulls=True
)

print("BCG COVERAGE BY REGION")
print(region_result)
region_counts = (
    national_data
    .group_by("v024")
    .agg(
        pl.len().alias("total_children"),
        pl.col("bcg_corrected").is_not_null().sum().alias("valid_children")
    )
    .sort("v024")
)

print("CHILDREN BY REGION")
print(region_counts)
dpt3_wealth = national_sample.estimation.mean(
    y="dpt3_corrected",
    by="v190",
    drop_nulls=True
)

print("DPT3 COVERAGE BY HOUSEHOLD WEALTH")
print(dpt3_wealth)
dpt3_education = national_sample.estimation.mean(
    y="dpt3_corrected",
    by="v106",
    drop_nulls=True
)

print("DPT3 COVERAGE BY MOTHER'S EDUCATION")
print(dpt3_education)
dpt3_region = national_sample.estimation.mean(
    y="dpt3_corrected",
    by="v024",
    drop_nulls=True
)

print("DPT3 COVERAGE BY REGION")
print(dpt3_region)
measles_wealth = national_sample.estimation.mean(
    y="measles_corrected",
    by="v190",
    drop_nulls=True
)

print("MEASLES COVERAGE BY HOUSEHOLD WEALTH")
print(measles_wealth)
measles_education = national_sample.estimation.mean(
    y="measles_corrected",
    by="v106",
    drop_nulls=True
)

print("MEASLES COVERAGE BY MOTHER'S EDUCATION")
print(measles_education)
measles_region = national_sample.estimation.mean(
    y="measles_corrected",
    by="v024",
    drop_nulls=True
)

print("MEASLES COVERAGE BY REGION")
print(measles_region)
wealth_weights = (
    national_data
    .group_by("v190")
    .agg(
        pl.col("national_weight").sum().alias("weighted_population")
    )
    .sort("v190")
)

print("WEIGHTED POPULATION BY WEALTH")
print(wealth_weights)

print("CHECKING WEALTH VARIABLE")
print(
    national_data
    .select(["v190", "national_weight", "bcg_corrected"])
    .head(10)
)
print("CHECKING MISSING WEALTH VALUES")

print(
    national_data
    .select(
        pl.col("v190").is_null().sum().alias("missing_wealth"),
        pl.col("national_weight").is_null().sum().alias("missing_weight")
    )
)
print("CHECKING CONTINUOUS WEALTH SCORE")

print("v191 exists:", "v191" in national_data.columns)
print("CHECKING V191 WEALTH SCORES")

print(
    national_data
    .select(["v191", "v190", "national_weight"])
    .head(10)
)

print(
    national_data
    .select(
        pl.col("v191").is_null().sum().alias("missing_v191"),
        pl.col("v191").min().alias("minimum"),
        pl.col("v191").max().alias("maximum")
    )
)
print("V191 VARIABLE DESCRIPTION")

print(metadata.column_names_to_labels.get("v191"))
print("WEALTH SCORE BY WEALTH QUINTILE")

print(
    national_data
    .group_by("v190")
    .agg(
        pl.col("v191").mean().alias("average_wealth_score")
    )
    .sort("v190")
)
print("WEALTH RANKING CHECK COMPLETED")
wealth_rank_data = national_data.sort("v191")

print("WEALTH DATA SORTED")
print(
    wealth_rank_data
    .select(["v191", "v190", "national_weight"])
    .head(10)
)
wealth_rank_data = wealth_rank_data.with_columns(
    pl.col("national_weight")
    .cum_sum()
    .alias("cumulative_weight")
)

print("CUMULATIVE WEIGHT CHECK")

print(
    wealth_rank_data
    .select(["v191", "national_weight", "cumulative_weight"])
    .head(10)
)
wealth_score_groups = (
    national_data
    .group_by("v191")
    .agg(
        pl.col("national_weight")
        .sum()
        .alias("score_weight")
    )
    .sort("v191")
)

print("WEALTH SCORE GROUPS")

print(wealth_score_groups.head(10))

print("TOTAL WEIGHT")

print(national_data.select(
    pl.col("national_weight").sum()
))
wealth_score_groups = wealth_score_groups.with_columns(
    (
        pl.col("score_weight").cum_sum()
        - pl.col("score_weight") / 2
    ).alias("cumulative_midpoint")
)

wealth_score_groups = wealth_score_groups.with_columns(
    (
        pl.col("cumulative_midpoint")
        / pl.col("score_weight").sum()
    ).alias("wealth_rank")
)

print("WEIGHTED WEALTH RANK CHECK")

print(wealth_score_groups.head(10))

print(wealth_score_groups.tail(5))
national_data = national_data.join(
    wealth_score_groups.select(["v191", "wealth_rank"]),
    on="v191",
    how="left"
)

print("CHECKING ATTACHED WEALTH RANKS")

print(
    national_data
    .select(["v191", "v190", "wealth_rank"])
    .head(10)
)

print(
    national_data
    .select(
        pl.col("wealth_rank").is_null().sum()
        .alias("missing_ranks")
    )
)
print("FINAL WEALTH RANK VALIDATION")
print(
    national_data.select(
        pl.col("wealth_rank").min().alias("minimum_rank"),
        pl.col("wealth_rank").max().alias("maximum_rank"),
        (
            (pl.col("wealth_rank") * pl.col("national_weight")).sum()
            / pl.col("national_weight").sum()
        ).alias("weighted_mean_rank")
    )
)

print("\nWEIGHTED WEALTH RANK BY QUINTILE")

print(
    national_data
    .group_by("v190")
    .agg(
        (
            (pl.col("wealth_rank") * pl.col("national_weight")).sum()
            / pl.col("national_weight").sum()
        ).alias("mean_rank")
    )
    .sort("v190")
)    

print("MISSING VACCINATION OUTCOMES")

vaccine_columns = [
    "bcg_corrected",
    "dpt1_corrected",
    "polio1_corrected",
    "dpt2_corrected",
    "polio2_corrected",
    "dpt3_corrected",
    "polio3_corrected",
    "measles_corrected"
]

for column in vaccine_columns:
    print(
        column,
        "Missing:",
        national_data[column].null_count(),
        "Valid:",
        national_data[column].len() - national_data[column].null_count()
    )
import inspect

print("SURVEY DESIGN SETTINGS")
print(inspect.signature(svy.Design))
print(national_design)
import inspect

print(inspect.signature(svy.Design))
print(svy.__version__)
print(svy.Design.__doc__)
print(national_design)
cluster_check = (
    national_data
    .group_by("v022")
    .agg(
        pl.col("v021").n_unique().alias("number_of_clusters")
    )
    .sort("v022")
)

print("CLUSTERS PER STRATUM")
print(cluster_check)
print("Minimum clusters:", cluster_check["number_of_clusters"].min())
print(
    "Strata with fewer than 2 clusters:",
    (cluster_check["number_of_clusters"] < 2).sum()
)
bcg_data = national_data.drop_nulls(
    ["bcg_corrected", "wealth_rank", "national_weight"]
)

weighted_mean = (
    (bcg_data["bcg_corrected"] * bcg_data["national_weight"]).sum()
    / bcg_data["national_weight"].sum()
)

weighted_covariance = (
    (
        bcg_data["national_weight"]
        * (bcg_data["bcg_corrected"] - weighted_mean)
        * (bcg_data["wealth_rank"] - 0.5)
    ).sum()
    / bcg_data["national_weight"].sum()
)

bcg_ci = 2 * weighted_covariance / weighted_mean

print("BCG WEALTH CONCENTRATION INDEX")
print("Weighted mean:", weighted_mean)
print("Weighted covariance:", weighted_covariance)
print("Concentration index:", bcg_ci)
bcg_eci = 4 * weighted_mean * bcg_ci

print("BCG ERREYGERS CORRECTED CONCENTRATION INDEX")
print(bcg_eci)
print("CONCENTRATION INDICES FOR ALL VACCINES")

for column in vaccine_columns:

    temp = national_data.drop_nulls(
        [column, "wealth_rank", "national_weight"]
    )

    weights = temp["national_weight"]
    outcome = temp[column]
    rank = temp["wealth_rank"]

    mean = (outcome * weights).sum() / weights.sum()

    covariance = (
        weights * (outcome - mean) * (rank - 0.5)
    ).sum() / weights.sum()

    ci = 2 * covariance / mean
    eci = 4 * mean * ci

    print(
        column,
        "CI:", round(ci, 4),
        "ECI:", round(eci, 4)
    )
print(dir(national_sample))
import inspect

print(inspect.signature(national_sample.glm.fit))
bcg_complete = national_data.filter(
    pl.col("bcg_corrected").is_not_null()
)

bcg_groups = (
    bcg_complete
    .group_by("v191")
    .agg(
        pl.col("national_weight")
        .sum()
        .alias("score_weight")
    )
    .sort("v191")
)

bcg_groups = bcg_groups.with_columns(
    (
        pl.col("score_weight").cum_sum()
        - pl.col("score_weight") / 2
    ).alias("cumulative_midpoint")
)

bcg_groups = bcg_groups.with_columns(
    (
        pl.col("cumulative_midpoint")
        / pl.col("score_weight").sum()
    ).alias("bcg_rank")
)

print("BCG RANKS PREPARED")
print("Number of valid children:", bcg_complete.height)
print("Missing BCG ranks:", bcg_groups["bcg_rank"].null_count())
bcg_complete = bcg_complete.join(
    bcg_groups.select(["v191", "bcg_rank"]),
    on="v191",
    how="left"
)

print("BCG DATA CHECK")
print("Rows:", bcg_complete.height)
print("Missing ranks:", bcg_complete["bcg_rank"].null_count())
bcg_complete = bcg_complete.with_columns(
    (
        8
        * pl.col("bcg_corrected")
        * (pl.col("bcg_rank") - 0.5)
    ).alias("bcg_eci_component")
)

print("BCG ECI COMPONENT CREATED")
print(bcg_complete.select(
    ["bcg_corrected", "bcg_rank", "bcg_eci_component"]
).head())
bcg_component_mean = (
    (
        bcg_complete["bcg_eci_component"]
        * bcg_complete["national_weight"]
    ).sum()
    / bcg_complete["national_weight"].sum()
)

print("VERIFIED BCG ECI:", bcg_component_mean)
print(
    "WEIGHTED MEAN BCG RANK:",
    (
        bcg_complete["wealth_rank"]
        * bcg_complete["national_weight"]
    ).sum()
    / bcg_complete["national_weight"].sum()
)
# VERIFY ECI FOR THE REMAINING 7 VACCINES

other_vaccines = [
    "dpt1_corrected",
    "dpt2_corrected",
    "dpt3_corrected",
    "polio1_corrected",
    "polio2_corrected",
    "polio3_corrected",
    "measles_corrected"
]

print("\nECI VERIFICATION — OTHER 7 VACCINES")

for outcome in other_vaccines:

    valid = national_data.drop_nulls(
        [outcome, "wealth_rank", "national_weight"]
    )

    component = (
        8
        * valid[outcome]
        * (valid["wealth_rank"] - 0.5)
    )

    verified_eci = (
        (component * valid["national_weight"]).sum()
        / valid["national_weight"].sum()
    )

    print(
        outcome,
        "Verified ECI:",
        round(verified_eci, 5)
    )
print(inspect.signature(national_sample.estimation.mean))
print([name for name in dir(svy) if "Feature" in name])
print(type(national_sample.glm))
print(dir(national_sample.glm))
import inspect

print(inspect.signature(national_sample.glm.fit))
print(svy.Cat)
bcg_model = national_sample.glm.fit(
    y="bcg_corrected",
    x=[svy.Cat("v106", ref=0)],
    family="binomial",
    link="logit",
    method="taylor"
)

print(bcg_model)
print(bcg_model.coefs)
import numpy as np

for coef in bcg_model.coefs:
    print(coef.term, round(np.exp(coef.est), 2))
wealth_model = national_sample.glm.fit(
    y="bcg_corrected",
    x=[svy.Cat("v190", ref=1)],
    family="binomial",
    link="logit",
    method="taylor"
)

print(wealth_model)
for coef in wealth_model.coefs:
    print(coef.term, round(np.exp(coef.est), 2))
print("EDUCATION MODEL")
print(bcg_model.to_polars())

print("WEALTH MODEL")
print(wealth_model.to_polars())
adjusted_bcg_model = national_sample.glm.fit(
    y="bcg_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_bcg_model)
for coef in adjusted_bcg_model.coefs:
    print(coef.term, round(np.exp(coef.est), 2))        
adjusted_dpt3_model = national_sample.glm.fit(
    y="dpt3_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_dpt3_model)
import numpy as np
import pandas as pd

print("\nADJUSTED BCG MODEL RESULTS")

bcg_results = adjusted_bcg_model.to_polars()

print(bcg_results)
adjusted_dpt3_model = national_sample.glm.fit(
    y="dpt3_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_dpt3_model)

adjusted_measles_model = national_sample.glm.fit(
    y="measles_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_measles_model)
adjusted_dpt1_model = national_sample.glm.fit(
    y="dpt1_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_dpt1_model)
adjusted_dpt2_model = national_sample.glm.fit(
    y="dpt2_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_dpt2_model)
adjusted_polio1_model = national_sample.glm.fit(
    y="polio1_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_polio1_model)

adjusted_polio2_model = national_sample.glm.fit(
    y="polio2_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_polio2_model)

adjusted_polio3_model = national_sample.glm.fit(
    y="polio3_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor"
)

print(adjusted_polio3_model)
print("SURVEY DESIGN CHECK")
print(national_design)

print("Number of children:", national_data.height)
print("Number of strata:", national_data["v022"].n_unique())
print("Number of clusters:", national_data["v021"].n_unique())
print("Number of zero weights:",
      national_data.filter(pl.col("national_weight") == 0).height)
cluster_check = (
    national_data
    .group_by("v022")
    .agg(
        pl.col("v021").n_unique().alias("number_of_clusters")
    )
    .sort("v022")
)

print(cluster_check)
cluster_check = (
    national_data
    .group_by("v022")
    .agg(
        pl.col("v021").n_unique().alias("number_of_clusters")
    )
    .sort("v022")
)

print(cluster_check)
print("Original dataset:", data.shape)
print("Eligible children:", eligible.shape)
full_survey_data = pl.from_pandas(data)

full_survey_data = full_survey_data.rename(
    {col: col.lower() for col in full_survey_data.columns}
)

full_survey_data = full_survey_data.filter(
    pl.col("v024").is_in([1, 2, 3, 4, 6, 8])
)

full_survey_data = full_survey_data.with_columns(
    (
        (pl.col("b5") == 1) &
        pl.col("b19").is_between(12, 23)
    ).fill_null(False).alias("eligible_child"),

    (pl.col("v005") / 1000000).alias("national_weight")
)
print(
    "Children aged 12–23 months:",
    full_survey_data.filter(
        (pl.col("b19") >= 12) &
        (pl.col("b19") <= 23)
    ).height
)

print(
    "Alive children aged 12–23 months:",
    full_survey_data.filter(
        (pl.col("b19") >= 12) &
        (pl.col("b19") <= 23) &
        (pl.col("b5") == 1)
    ).height
)
print("Full survey data:", full_survey_data.shape)
print(
    "Eligible children:",
    full_survey_data["eligible_child"].sum()
)
print(
    "Zero weights:",
    (full_survey_data["v005"] == 0).sum()
)
full_design = svy.Design(
    stratum="v022",
    psu="v021",
    wgt="national_weight",
    wr=True
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

print("FULL SURVEY DESIGN")
print(full_survey_sample.design)
print("Total records:", full_survey_data.height)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h2").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h2") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("bcg_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)
psu_check = (
    full_survey_data
    .group_by("v022")
    .agg(
        pl.col("v021").n_unique().alias("unique_psus")
    )
    .sort("v022")
)

print("\nPSUs per stratum:")
print(psu_check)

psu_pairs = full_survey_data.select(
    ["v022", "v021"]
).unique()

print("Unique stratum-PSU pairs:", psu_pairs.height)
bcg_domain_result = full_survey_sample.estimation.mean(
    y="bcg_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("BCG COVERAGE — FULL SURVEY DESIGN")
print(bcg_domain_result)
# 1. Create DPT3 variable
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h7").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h7") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("dpt3_corrected")
)

# 2. Refresh the survey sample HERE
full_survey_sample = svy.Sample(
 data=full_survey_data,
 design=full_design
)

# 3. Calculate DPT3 coverage
dpt3_domain_result = full_survey_sample.estimation.mean(
    y="dpt3_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("DPT3 COVERAGE — FULL SURVEY DESIGN")
print(dpt3_domain_result)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h9").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h9") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("measles_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

measles_domain_result = full_survey_sample.estimation.mean(
    y="measles_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("MEASLES 1 COVERAGE — FULL SURVEY DESIGN")
print(measles_domain_result)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h3").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h3") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("dpt1_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

dpt1_domain_result = full_survey_sample.estimation.mean(
    y="dpt1_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("DPT1 COVERAGE — FULL SURVEY DESIGN")
print(dpt1_domain_result)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h5").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h5") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("dpt2_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

dpt2_domain_result = full_survey_sample.estimation.mean(
    y="dpt2_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("DPT2 COVERAGE — FULL SURVEY DESIGN")
print(dpt2_domain_result)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h4").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h4") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("polio1_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

polio1_domain_result = full_survey_sample.estimation.mean(
    y="polio1_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("POLIO1 COVERAGE — FULL SURVEY DESIGN")
print(polio1_domain_result)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h6").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h6") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("polio2_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

polio2_domain_result = full_survey_sample.estimation.mean(
    y="polio2_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("POLIO2 COVERAGE — FULL SURVEY DESIGN")
print(polio2_domain_result)
full_survey_data = full_survey_data.with_columns(
    pl.when(pl.col("h8").is_in([1.0, 2.0, 3.0]))
    .then(1)
    .when(pl.col("h8") == 0)
    .then(0)
    .otherwise(None)
    .cast(pl.Int8)
    .alias("polio3_corrected")
)

full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

polio3_domain_result = full_survey_sample.estimation.mean(
    y="polio3_corrected",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("POLIO3 COVERAGE — FULL SURVEY DESIGN")
print(polio3_domain_result)
bcg_education_result = full_survey_sample.estimation.mean(
    y="bcg_corrected",
    by="v106",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("BCG COVERAGE BY MATERNAL EDUCATION")
print(bcg_education_result)

bcg_wealth_result = full_survey_sample.estimation.mean(
    y="bcg_corrected",
    by="v190",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("BCG COVERAGE BY HOUSEHOLD WEALTH")
print(bcg_wealth_result)
bcg_region_result = full_survey_sample.estimation.mean(
    y="bcg_corrected",
    by="v024",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("BCG COVERAGE BY REGION")
print(bcg_region_result)
dpt3_education_result = full_survey_sample.estimation.mean(
    y="dpt3_corrected",
    by="v106",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("DPT3 COVERAGE BY MATERNAL EDUCATION")
print(dpt3_education_result)
dpt3_wealth_result = full_survey_sample.estimation.mean(
    y="dpt3_corrected",
    by="v190",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("DPT3 COVERAGE BY HOUSEHOLD WEALTH")
print(dpt3_wealth_result)
dpt3_region_result = full_survey_sample.estimation.mean(
    y="dpt3_corrected",
    by="v024",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("DPT3 COVERAGE BY REGION")
print(dpt3_region_result)
measles_education_result = full_survey_sample.estimation.mean(
    y="measles_corrected",
    by="v106",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("MEASLES1 COVERAGE BY MATERNAL EDUCATION")
print(measles_education_result)
measles_wealth_result = full_survey_sample.estimation.mean(
    y="measles_corrected",
    by="v190",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("MEASLES1 COVERAGE BY HOUSEHOLD WEALTH")
print(measles_wealth_result)
measles_region_result = full_survey_sample.estimation.mean(
    y="measles_corrected",
    by="v024",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print("MEASLES1 COVERAGE BY REGION")
print(measles_region_result)
# SUBGROUP COVERAGE FOR ALL EIGHT VACCINES

vaccine_outcomes = [
    "bcg_corrected",
    "dpt1_corrected",
    "dpt2_corrected",
    "dpt3_corrected",
    "polio1_corrected",
    "polio2_corrected",
    "polio3_corrected",
    "measles_corrected"
]

subgroup_variables = {
    "MATERNAL EDUCATION": "v106",
    "HOUSEHOLD WEALTH": "v190",
    "REGION": "v024"
}

for vaccine in vaccine_outcomes:
    for subgroup_name, subgroup_variable in subgroup_variables.items():

        result = full_survey_sample.estimation.mean(
            y=vaccine,
            by=subgroup_variable,
            where=svy.col("eligible_child") == True,
            drop_nulls=True
        )

        print(f"\n{vaccine.upper()} COVERAGE BY {subgroup_name}")
        print(result)
adjusted_bcg_domain_model = full_survey_sample.glm.fit(
    y="bcg_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_bcg_domain_model)
adjusted_dpt3_domain_model = full_survey_sample.glm.fit(
    y="dpt3_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_dpt3_domain_model)
adjusted_measles_domain_model = full_survey_sample.glm.fit(
    y="measles_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_measles_domain_model)
adjusted_dpt1_domain_model = full_survey_sample.glm.fit(
    y="dpt1_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_dpt1_domain_model)
adjusted_dpt2_domain_model = full_survey_sample.glm.fit(
    y="dpt2_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_dpt2_domain_model)
adjusted_polio1_domain_model = full_survey_sample.glm.fit(
    y="polio1_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_polio1_domain_model)
adjusted_polio2_domain_model = full_survey_sample.glm.fit(
    y="polio2_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_polio2_domain_model)
adjusted_polio3_domain_model = full_survey_sample.glm.fit(
    y="polio3_corrected",
    x=[
        svy.Cat("v106", ref=0),
        svy.Cat("v190", ref=1)
    ],
    family="binomial",
    link="logit",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(adjusted_polio3_domain_model)
weight_check = (
    full_survey_data
    .group_by("v024")
    .agg(
        pl.len().alias("total_records"),
        pl.col("eligible_child").sum().alias("eligible_children"),
        pl.col("national_weight").min().alias("minimum_weight"),
        pl.col("national_weight").max().alias("maximum_weight"),
        pl.col("v021").n_unique().alias("clusters"),
        pl.col("v022").n_unique().alias("strata")
    )
    .sort("v024")
)

print("REGIONAL WEIGHT AND DESIGN CHECK")
print(weight_check)
strata_check = (
    full_survey_data
    .group_by(["v024", "v022"])
    .agg(
        pl.col("v021").n_unique().alias("clusters"),
        pl.col("eligible_child").sum().alias("eligible_children")
    )
    .sort(["v024", "v022"])
)

print("STRATA AND CLUSTER CHECK")
print(strata_check)
print("Unique strata:", full_survey_data["v022"].n_unique())

print(
    "Unique stratum-PSU combinations:",
    full_survey_data.select(["v022", "v021"]).unique().height
)

print(
    "Unique PSU numbers:",
    full_survey_data["v021"].n_unique()
)
print("WEIGHT VALIDATION")

print(
    "Maximum difference:",
    (
        full_survey_data["national_weight"]
        - full_survey_data["v005"] / 1000000
    ).abs().max()
)

print(
    "All weights positive:",
    (full_survey_data["national_weight"] > 0).all()
)

print("Survey design:")
print(full_design)
print("WEALTH RANK VALIDATION")

print(
    "Minimum rank:",
    national_data["wealth_rank"].min()
)

print(
    "Maximum rank:",
    national_data["wealth_rank"].max()
)

weighted_mean_rank = (
    (
        national_data["wealth_rank"]
        * national_data["national_weight"]
    ).sum()
    / national_data["national_weight"].sum()
)

print("Weighted mean rank:", weighted_mean_rank)

print("\nAVERAGE RANK BY WEALTH QUINTILE")

rank_check = (
    national_data
    .group_by("v190")
    .agg(
        pl.col("wealth_rank").mean().alias("average_rank")
    )
    .sort("v190")
)

print(rank_check)
bcg_mean = (
    (
        national_data["bcg_corrected"]
        * national_data["national_weight"]
    ).sum()
    / national_data.filter(
        pl.col("bcg_corrected").is_not_null()
    )["national_weight"].sum()
)

print("Weighted BCG coverage:", bcg_mean)

print(
    "Previously calculated BCG CI: 0.0586"
)

print(
    "Previously calculated BCG ECI: 0.2061"
)
bcg_valid = national_data.filter(
    pl.col("bcg_corrected").is_not_null()
)

w = bcg_valid["national_weight"]
y = bcg_valid["bcg_corrected"]
r = bcg_valid["wealth_rank"]

total_w = w.sum()

mu = (y * w).sum() / total_w
mean_rank = (r * w).sum() / total_w

weighted_covariance = (
    (w * (y - mu) * (r - mean_rank)).sum()
    / total_w
)

bcg_ci = 2 * weighted_covariance / mu
bcg_eci = 4 * mu * bcg_ci

print("BCG coverage:", mu)
print("Weighted mean rank:", mean_rank)
print("BCG concentration index:", bcg_ci)
print("BCG Erreygers concentration index:", bcg_eci)
outcomes = [
    "bcg_corrected",
    "dpt1_corrected",
    "dpt2_corrected",
    "dpt3_corrected",
    "polio1_corrected",
    "polio2_corrected",
    "polio3_corrected",
    "measles_corrected"
]
results = []

for outcome in outcomes:
    valid = national_data.filter(
        pl.col(outcome).is_not_null()
    )

    w = valid["national_weight"]
    y = valid[outcome]
    r = valid["wealth_rank"]

    total_w = w.sum()
    mu = (y * w).sum() / total_w
    mean_rank = (r * w).sum() / total_w

    covariance = (
        w * (y - mu) * (r - mean_rank)
    ).sum() / total_w

    ci = 2 * covariance / mu
    eci = 4 * mu * ci

    results.append({
        "vaccine": outcome,
        "coverage": mu,
        "CI": ci,
        "ECI": eci
    })

print(pl.DataFrame(results))

# Calculate rank variance among BCG complete cases
bcg_valid = national_data.filter(
    pl.col("bcg_corrected").is_not_null()
)

w = bcg_valid["national_weight"]
r = bcg_valid["wealth_rank"]

rank_mean = (w * r).sum() / w.sum()

rank_variance = (
    w * (r - rank_mean) ** 2
).sum() / w.sum()

# Add wealth rank to the full survey dataset
rank_lookup = (
    national_data
    .select(["v191", "wealth_rank"])
    .unique(subset=["v191"])
)

full_survey_data = full_survey_data.join(
    rank_lookup,
    on="v191",
    how="left"
)
print("\nRANK MISSINGNESS IN ELIGIBLE DOMAIN")

eligible_check = full_survey_data.filter(
    pl.col("eligible_child") == True
)

print("Eligible children:", eligible_check.height)
print("Missing wealth ranks:", eligible_check["wealth_rank"].null_count())
print("Missing wealth scores:", eligible_check["v191"].null_count())

print(
    "Nonmissing wealth scores but missing ranks:",
    eligible_check.filter(
        pl.col("v191").is_not_null() &
        pl.col("wealth_rank").is_null()
    ).height
)

# Create the regression outcome for Erreygers index
full_survey_data = full_survey_data.with_columns(
    (8 * rank_variance * pl.col("bcg_corrected"))
    .alias("eci_bcg_reg")
)

# Recreate survey sample
full_survey_sample = svy.Sample(
    data=full_survey_data,
    design=full_design
)

# Fit survey-weighted regression
bcg_eci_model = full_survey_sample.glm.fit(
    y="eci_bcg_reg",
    x=["wealth_rank"],
    family="gaussian",
    method="taylor",
    where=svy.col("eligible_child") == True,
    drop_nulls=True
)

print(bcg_eci_model)
outcomes = [
    "dpt1_corrected",
    "dpt2_corrected",
    "dpt3_corrected",
    "polio1_corrected",
    "polio2_corrected",
    "polio3_corrected",
    "measles_corrected"
]
for outcome in outcomes:

    valid = national_data.filter(
        pl.col(outcome).is_not_null()
    )

    w = valid["national_weight"]
    r = valid["wealth_rank"]

    rank_mean = (w * r).sum() / w.sum()

    rank_variance = (
        w * (r - rank_mean) ** 2
    ).sum() / w.sum()

    eci_column = "eci_" + outcome

    full_survey_data = full_survey_data.with_columns(
        (8 * rank_variance * pl.col(outcome))
        .alias(eci_column)
    )

    full_survey_sample = svy.Sample(
        data=full_survey_data,
        design=full_design
    )

    model = full_survey_sample.glm.fit(
        y=eci_column,
        x=["wealth_rank"],
        family="gaussian",
        method="taylor",
        where=svy.col("eligible_child") == True,
        drop_nulls=True
    )

    print("\n", outcome.upper())
    print(model)
eci_results = pd.DataFrame({
    "Vaccine": [
        "BCG", "DPT1", "DPT2", "DPT3",
        "Polio1", "Polio2", "Polio3", "Measles1"
    ],
    "ECI": [
        0.20606, 0.21298, 0.26757, 0.30678,
        0.04848, 0.08963, 0.08376, 0.31669
    ],
    "Standard_Error": [
        0.02973, 0.03103, 0.03472, 0.03336,
        0.01819, 0.02652, 0.02955, 0.03352
    ],
    "CI_Lower": [
        0.14762, 0.15198, 0.19933, 0.24120,
        0.01272, 0.03751, 0.02569, 0.25081
    ],
    "CI_Upper": [
        0.26450, 0.27397, 0.33581, 0.37235,
        0.08424, 0.14176, 0.14184, 0.38257
    ]
})

eci_results.to_csv("ECI_regression_results.csv", index=False)

print(eci_results)
print("ECI results saved successfully!")
for outcome in [
    "bcg_corrected",
    "dpt1_corrected",
    "dpt2_corrected",
    "dpt3_corrected",
    "polio1_corrected",
    "polio2_corrected",
    "polio3_corrected",
    "measles_corrected"
]:
    valid = national_data.filter(
        pl.col(outcome).is_not_null()
    )

    w = valid["national_weight"]
    y = valid[outcome]
    r = valid["wealth_rank"]

    total_weight = w.sum()

    mean_y = (w * y).sum() / total_weight
    mean_r = (w * r).sum() / total_weight

    covariance = (
        w * (y - mean_y) * (r - mean_r)
    ).sum() / total_weight

    eci = 8 * covariance

    print(outcome, round(eci, 5))
print("\nAll eight ECI point estimates independently verified.")
print("Verification completed successfully.")
eligible_domain = full_survey_data.filter(
    pl.col("eligible_child") == True
)

n_psus = eligible_domain["v021"].n_unique()
n_strata = eligible_domain["v022"].n_unique()

design_df = n_psus - n_strata

print("Eligible children:", eligible_domain.height)
print("PSUs:", n_psus)
print("Strata:", n_strata)
print("Survey degrees of freedom:", design_df)
total_psus = full_survey_data["v021"].n_unique()
total_strata = full_survey_data["v022"].n_unique()

print("Full survey records:", full_survey_data.height)
print("Full survey PSUs:", total_psus)
print("Full survey strata:", total_strata)
print("Full design degrees of freedom:", total_psus - total_strata)
print("BCG ECI coefficient degrees of freedom:")
print(bcg_eci_model.to_polars())

print("\nMeasles ECI coefficient degrees of freedom:")
print(model.to_polars())
for outcome in ["bcg_corrected", "measles_corrected"]:

    subset = full_survey_data.filter(
        (pl.col("eligible_child") == True) &
        pl.col(outcome).is_not_null()
    )

    psus = subset["v021"].n_unique()
    strata = subset["v022"].n_unique()

    print("\n", outcome)
    print("Complete cases:", subset.height)
    print("PSUs:", psus)
    print("Strata:", strata)
    print("PSU minus strata:", psus - strata)
print("BCG model columns:")
print(bcg_eci_model.to_polars().columns)

print("\nBCG model degrees of freedom:")
print(
    bcg_eci_model.to_polars()
    .select(["term", "df"])
)
print(
    model.to_polars()
    .select(["term", "est", "se", "df", "p_value"])
)
print("Survey design:")
print(full_design)

print("\nWeight columns:")
print([
    col for col in full_survey_data.columns
    if "weight" in col.lower()
])
strata_check = (
    full_survey_data
    .group_by("v022")
    .agg([
        pl.col("v024").n_unique().alias("regions"),
        pl.col("v025").n_unique().alias("residence_types"),
        pl.col("v024").first().alias("region"),
        pl.col("v025").first().alias("residence")
    ])
    .sort("v022")
)

print(strata_check)
psu_check = (
    full_survey_data
    .group_by("v022")
    .agg(
        pl.col("v021").n_unique().alias("number_of_clusters")
    )
    .sort("v022")
)

print(psu_check)
print(
    "Minimum clusters per stratum:",
    psu_check["number_of_clusters"].min()
)

print(
    "Maximum clusters per stratum:",
    psu_check["number_of_clusters"].max()
)

print(
    "Total clusters:",
    psu_check["number_of_clusters"].sum()
)

strata_mapping = (
    full_survey_data
    .group_by("v022")
    .agg(
        pl.col("v024").n_unique().alias("number_of_regions"),
        pl.col("v025").n_unique().alias("number_of_residence_types"),
        pl.col("v024").first().alias("region_code"),
        pl.col("v025").first().alias("residence_code"),
        pl.len().alias("records")
    )
    .sort("v022")
)

print("\nSTRATUM MAPPING CHECK")
print(strata_mapping)

print(
    "\nEvery stratum has one region and one residence type:",
    (
        (strata_mapping["number_of_regions"] == 1)
        & (strata_mapping["number_of_residence_types"] == 1)
    ).all()
)










    




