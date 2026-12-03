import pandas as pd

results = [
    ["BCG", 87.93, 1.29, 85.39, 90.47],
    ["DPT1", 86.43, 1.36, 83.75, 89.11],
    ["DPT2", 82.82, 1.61, 79.65, 85.98],
    ["DPT3", 75.68, 1.75, 72.24, 79.12],
    ["Polio1", 94.82, 0.75, 93.34, 96.30],
    ["Polio2", 89.96, 1.12, 87.76, 92.17],
    ["Polio3", 86.18, 1.29, 83.64, 88.71],
    ["Measles1", 73.51, 1.81, 69.96, 77.07]
]

columns = [
    "Vaccine",
    "Coverage_Percent",
    "Standard_Error",
    "CI_Lower",
    "CI_Upper"
]

df = pd.DataFrame(results, columns=columns)

df.to_csv(
    "Results_Tables/Final_Coverage_Table.csv",
    index=False
)

print("Coverage table saved successfully!")
print(df)
