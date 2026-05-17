from ingestion import (
    ingest_all,
    combine_datasets,
    DATASETS
)

from reporting import (
    generate_data_quality_report,
    save_report
)

from validation import (
    validate_age,
    validate_blood_pressure,
    validate_bmi,
    validate_duplicate_patient_ids
)

harmonized_dfs, profiles = ingest_all(DATASETS)

combined_df = combine_datasets(harmonized_dfs)

age_issues = validate_age(combined_df)

bp_issues = validate_blood_pressure(combined_df)

bmi_issues = validate_bmi(combined_df)

duplicate_ids = validate_duplicate_patient_ids(combined_df)

report = generate_data_quality_report(
    combined_df=combined_df,
    missingness_report="See logs",
    age_issues=age_issues,
    bp_issues=bp_issues,
    bmi_issues=bmi_issues,
    duplicate_ids=duplicate_ids
)

save_report(
    report,
    "reports/data_quality_report.md"
)

print("\n=== DATASET SUMMARY ===")

for profile in profiles:

    print(
        f"{profile['dataset']}: "
        f"{profile['num_rows']} rows"
    )

print("\n=== COMBINED DATASET ===")

print(combined_df.head())

print(
    f"\nFinal combined shape: "
    f"{combined_df.shape}"
)

combined_df.to_csv(
    "data/processed/harmonized_dataset.csv",
    index=False
)