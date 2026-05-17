from validation import validate_column_names


CDM = {
    "patient_id": "str",
    "age": "float",
    "sex": "str",
    "bmi": "float",
    "systolic_blood_pressure": "float",
    "cholesterol": "float",
    "diabetes_outcome": "int",
    "heart_disease": "int",
    "smoker": "str",
    "insurance_type": "str",
    "race": "str",
    "data_source": "str"
}


COLUMN_MAPPING = {

    "diabetes": {
        "age": "age",
        "bmi": "bmi",
        "bloodpressure": "systolic_blood_pressure",
        "outcome": "diabetes_outcome"
    },

    "heart": {
        "age": "age",
        "sex": "sex",
        "trestbps": "systolic_blood_pressure",
        "chol": "cholesterol",
        "target": "heart_disease"
    },

    "cost": {
        "age": "age",
        "sex": "sex",
        "bmi": "bmi",
        "smoker": "smoker"
    },

    "patients": {
        "subject_id": "patient_id",
        "gender": "sex",
        "anchor_age": "age"
    },

    "admissions": {
        "subject_id": "patient_id",
        "insurance": "insurance_type",
        "race": "race"
    }
}


def harmonize_dataset(df, dataset_name):
    """
    Rename dataset columns into CDM schema.
    """

    df = df.copy()

    column_map = COLUMN_MAPPING.get(dataset_name, {})

    df = df.rename(columns=column_map)

    return df


def align_to_cdm(df):
    """
    Ensure dataframe matches CDM schema.
    Missing columns are added as None.
    """

    df = df.copy()

    for column in CDM.keys():

        if column not in df.columns:
            df[column] = None

    df = df[list(CDM.keys())]

    return df


def validate_against_cdm(df):
    """
    Validate harmonized dataframe schema.
    """

    return validate_column_names(
        df,
        expected_columns=list(CDM.keys()),
        strict=False
    )