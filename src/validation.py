def validate_basic(df):
    """
    Basic dataset integrity checks.
    """

    if df.shape[0] == 0:
        raise ValueError("Dataset is empty")

    if df.shape[1] == 0:
        raise ValueError("Dataset has no columns")


def validate_missingness(
    df,
    name,
    low_threshold=0.1,
    high_threshold=0.3,
    raise_error=False,
    verbose=True
):
    """
    Classify dataset missingness into buckets.
    """

    missing_fraction = df.isnull().mean()

    missing_fraction = missing_fraction.sort_values(
        ascending=False
    )

    low = missing_fraction[
        missing_fraction < low_threshold
    ]

    moderate = missing_fraction[
        (missing_fraction >= low_threshold)
        & (missing_fraction < high_threshold)
    ]

    high = missing_fraction[
        missing_fraction >= high_threshold
    ]

    result = {
        "low_missing": low.to_dict(),
        "moderate_missing": moderate.to_dict(),
        "high_missing": high.to_dict()
    }

    if verbose:

        if result["moderate_missing"]:
            print(
                f"[INFO] Moderate missingness in {name}: "
                f"{result['moderate_missing']}"
            )

        if result["high_missing"]:

            message = (
                f"High missingness in {name}: "
                f"{result['high_missing']}"
            )

            if raise_error:
                raise ValueError(message)

            else:
                print(f"[WARNING] {message}")

    return result


def validate_column_names(
    df,
    expected_columns=None,
    strict=False
):
    """
    Validate expected schema columns.
    """

    df_columns = set(df.columns)

    if expected_columns is None:
        return {
            "message": "No expected columns provided"
        }

    expected_set = set(expected_columns)

    missing = expected_set - df_columns

    extra = df_columns - expected_set

    result = {
        "missing_columns": list(missing),
        "extra_columns": list(extra)
    }

    if missing:
        print(f"[WARNING] Missing columns: {missing}")

    if strict and extra:
        raise ValueError(
            f"Unexpected columns found: {extra}"
        )

    return result

def validate_age(df, column="age"):
    """
    Validate realistic human age range.
    """

    invalid = df[
        (df[column].notnull())
        & (
            (df[column] < 0)
            | (df[column] > 120)
        )
    ]

    return invalid

def validate_blood_pressure(
    df,
    column="systolic_blood_pressure"
):
    """
    Validate realistic systolic blood pressure.
    """

    invalid = df[
        (df[column].notnull())
        & (
            (df[column] < 50)
            | (df[column] > 250)
        )
    ]

    return invalid

def validate_bmi(df, column="bmi"):
    """
    Validate realistic BMI range.
    """

    invalid = df[
        (df[column].notnull())
        & (
            (df[column] < 10)
            | (df[column] > 80)
        )
    ]

    return invalid

def validate_duplicate_patient_ids(
    df,
    column="patient_id"
):
    """
    Detect duplicate patient IDs.
    """

    duplicates = df[
        df[column].duplicated(keep=False)
    ]

    return duplicates