import re


def standardize_column_names(df):
    """
    Standardize column names to lowercase snake_case.
    """
    df = df.copy()

    df.columns = [
        re.sub(r"\W+", "_", col.lower()).strip("_")
        for col in df.columns
    ]

    return df


def standardize_sex_values(df, column="sex"):
    """
    Standardize sex/gender labels.
    """

    if column not in df.columns:
        return df

    df = df.copy()

    mapping = {
        "m": "male",
        "male": "male",
        "f": "female",
        "female": "female"
    }

    df[column] = (
        df[column]
        .astype(str)
        .str.lower()
        .map(mapping)
    )

    return df


def handle_missing_basic(df):
    """
    Drop columns that are completely empty.
    """
    df = df.copy()

    df = df.dropna(axis=1, how="all")

    return df


def remove_duplicates(df):
    """
    Remove duplicate rows.
    """
    df = df.copy()

    return df.drop_duplicates()


def add_patient_id(df, dataset_name):
    """
    Add synthetic patient_id only if no real identifier exists.
    """

    df = df.copy()

    if (
        "patient_id" not in df.columns
        and "subject_id" not in df.columns
    ):

        df["patient_id"] = [
            f"{dataset_name}_{i}"
            for i in range(len(df))
        ]

    return df


def basic_cleaning_pipeline(df, dataset_name):
    """
    Run lightweight reusable cleaning steps.
    """
    df = standardize_column_names(df)

    df = standardize_sex_values(df, column="sex")

    df = handle_missing_basic(df)

    df = remove_duplicates(df)

    df = add_patient_id(df, dataset_name)

    return df