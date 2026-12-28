import pandas as pd

df = pd.read_csv("data/raw/updated_merged_massage_clients.csv")

#treatment mapping
TREATMENT_REPLACEMENTS  = {
    "100 acres of relaxation cannabis cure massage": "cbd massage",
    "cannabis cure massage": "cbd massage",
    "warm winter glow cbd massage": "cbd massage",
    "himalayan hot stone massage": "hot stone massage",
    "signature aromatherapy massage": "aromatherapy massage",
    "90 minute deep tissue": "deep tissue massage",
    "90 minute swedish": "swedish massage",
    "deep tissue massage.": "deep tissue massage",
    "winter warmup massage": "cbd massage",
    "cbd body knead": "cbd massage",
}

DURATION_FALLBACKS = {
    'cbd massage': 60,
    'cbd body knead': 60,
    'hot stone massage': 90,
    'aromatherapy massage': 60,
    'back & shoulder massage': 30,
    'prenatal massage': 60,
    'foot and leg therapy': 30,
    'deep tissue massage': 60,
    'swedish massage': 60,
    "total detox massage and wrap": 90,
    "winter warmup massage": 60,
}


#Normalize Treatment names
def normalize_treatments(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    cleaned_raw = (
        df["Treatment Name"]
        .str.strip()
        .str.lower()
        .str.replace(r"\.", "", regex=True)
        .str.replace(r"\s+", " ", regex=True)

    )

    # Extract explicit durations (e.g., "90 minute deep tissue") BEFORE mapping names
    pattern = r"(?i)(\d+)\s*[- ]?\s*min(?:ute)?s?"
    extracted = pd.to_numeric(cleaned_raw.str.extract(pattern)[0], errors="coerce")

    # Apply treatment replacements so fallback mapping works cleanly
    mapped_names = cleaned_raw
    for raw_name, standard_name in TREATMENT_REPLACEMENTS.items():
        mapped_names = mapped_names.str.replace(raw_name, standard_name, regex=False)

    df["Treatment Name"] = mapped_names
    df["Treatment Name"] = (
        mapped_names.replace("", pd.NA).fillna("other massage"))
    df["Duration"] = (
        extracted.fillna(df["Treatment Name"].map(DURATION_FALLBACKS))
        .fillna(60)
        .astype(int)
        )
    return df



#clean status field
def clean_status(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    cleaned = (
        df['Status']
        .str.replace('/complete', '', regex=False)
        .str.replace('guest checked-in', 'paid', regex=False)
        .str.replace('confirmed', '', regex=False)
        .str.replace(r'paid(\(in service\))?', 'paid', regex=True)
        .str.strip()
    )

    df["Status"] = cleaned.replace("", pd.NA).fillna("paid")
    return df

def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Appointment On"] = pd.to_datetime(df["Appointment On"])
    df["Day of Week"] = df["Appointment On"].dt.day_name()
    df["Hour"] = df["Appointment On"].dt.hour
    return df


def clean_massage_data(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.pipe(normalize_treatments)
        .pipe(clean_status)
        .pipe(add_time_features)
    )