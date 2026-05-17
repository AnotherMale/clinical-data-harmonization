def generate_data_quality_report(
    combined_df,
    missingness_report,
    age_issues,
    bp_issues,
    bmi_issues,
    duplicate_ids
):
    report = f"""
# Data Quality Report

## Dataset Shape
Rows: {combined_df.shape[0]}
Columns: {combined_df.shape[1]}

## Missingness Summary
{missingness_report}

## Invalid Ages
{len(age_issues)}

## Invalid Blood Pressure Values
{len(bp_issues)}

## Invalid BMI Values
{len(bmi_issues)}

## Duplicate Patient IDs
{len(duplicate_ids)}
"""

    return report

def save_report(report, path):
    with open(path, "w") as f:
        f.write(report)