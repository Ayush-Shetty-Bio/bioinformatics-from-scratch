# Lesson 9: Filtering, Sorting & Summarizing Protein QC Tables with Pandas

import pandas as pd

# 1. Load the CSV report you generated in Lesson 8
df = pd.read_csv("day08/developability_report.csv")

print("=== FULL QC TABLE ===")
print(df)

# 2. Filter only sequences that passed QC
passed_df = df[df["QC_Note"] == "PASS"]
print("\n=== PASSED CANDIDATES ONLY ===")
print(passed_df[["ID", "MW_kDa", "pI", "GRAVY"]])

# 3. Sort all proteins from lowest to highest GRAVY (most soluble first)
sorted_df = df.sort_values(by="GRAVY", ascending=True)
print("\n=== RANKED BY SOLUBILITY (LOWEST GRAVY FIRST) ===")
print(sorted_df[["ID", "GRAVY", "Deamidation_Sites", "QC_Note"]])

# 4. Save the top soluble candidates to a new CSV
sorted_df.to_csv("day09/ranked_candidates.csv", index=False)
print("\nSaved ranked candidates to day09/ranked_candidates.csv")
