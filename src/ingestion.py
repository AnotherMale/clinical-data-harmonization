import pandas as pd

from validation import (
    validate_basic,
    validate_missingness
)

from cleaning import basic_cleaning_pipeline

from harmonization import (
    harmonize_dataset,
    align_to_cdm,
    validate_against_cdm
)


DATASETS = {

    "diabetes": {
        "path": "data/raw/diabetes-data/diabetes.csv"
    },

    "heart": {
        "path": "data/raw/heart-disease-data/heart.csv"
    },

    "cost": {
        "path": "data/raw/medical-insurance-cost-data/insurance.csv"
    },

    "patients": {
        "path": (
            "data/raw/mimic-iv-clinical-database-demo-2.2/"
            "hosp/patients.csv/patients.csv"
        )
    },

    "admissions": {
        "path": (
            "data/raw/mimic-iv-clinical-database-demo-2.2/"
            "hosp/admissions.csv/admissions.csv"
        )
    }
}


def load_dataset(path):
    """
    Generic dataset loader.
    """

    return pd.read_csv(path)


def profile_dataset(df, name):

    profile = {
        "dataset": name,
        "num_rows": df.shape[0],
        "num_columns": df.shape[1],
        "columns": list(df.columns),
        "missing_percent": (
            df.isnull().mean() * 100
        ).to_dict(),
        "dtypes": (
            df.dtypes.astype(str)
        ).to_dict()
    }

    return profile


def ingest_all(datasets_config):

    harmonized_datasets = {}

    profiles = []

    for name, config in datasets_config.items():

        print(f"\n--- Processing {name} ---")

        path = config["path"]

        df = load_dataset(path)

        validate_basic(df)

        df = basic_cleaning_pipeline(df, name)

        validate_missingness(df, name)

        df = harmonize_dataset(df, name)

        df["data_source"] = name

        df = align_to_cdm(df)

        validate_against_cdm(df)

        harmonized_datasets[name] = df

        profile = profile_dataset(df, name)

        profiles.append(profile)

    return harmonized_datasets, profiles


def combine_datasets(harmonized_datasets):
    """
    Combine all harmonized datasets into one dataframe.
    """

    combined_df = pd.concat(
        harmonized_datasets.values(),
        ignore_index=True
    )

    return combined_df


def get_categorical_summary(df):

    summary = {}

    for col in df.select_dtypes(
        include="object"
    ).columns:

        summary[col] = (
            df[col]
            .dropna()
            .unique()
            .tolist()
        )

    return summary