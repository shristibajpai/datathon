import argparse
from pathlib import Path

import pandas as pd

from .database import Base, SessionLocal, engine
from .models import Crime


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Import crime CSV data into the database.")
    parser.add_argument(
        "csv_path",
        nargs="?",
        default=Path(__file__).resolve().parents[1] / "district_crime_data_cleaned.csv",
        help="Path to the CSV file to import. Defaults to ../district_crime_data_cleaned.csv",
    )
    return parser.parse_args()


def to_int(value):
    if pd.isna(value):
        return None
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def import_csv(csv_path: Path) -> None:
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    print(f"Loading CSV: {csv_path}")
    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip()
    expected_columns = [
        "Crime_Code",
        "Crime_Name",
        "District 1",
        "District 2",
        "District 3",
        "District 4",
        "District 5",
        "District 6",
        "District 7",
        "District 8",
        "District 9",
        "District 10",
        "District 11",
        "District 12",
        "District 13",
        "District 14",
        "District 15",
        "District 16",
        "District 17",
        "District 18",
        "District 19",
        "District 20",
        "District 21",
        "District 22",
        "District 23",
        "District 24",
        "District 25",
        "District 26",
        "District 27",
        "District 28",
        "District 29",
        "District 30",
        "District 31",
        "District 32",
        "District 33",
        "District 34",
        "District 35",
        "District 36",
        "District 37",
        "District 38",
        "District 39",
        "Source_File",
    ]

    missing = [col for col in expected_columns if col not in df.columns]
    if missing:
        raise ValueError(f"CSV is missing expected columns: {missing}")

    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        imported = 0
        for index, row in df.iterrows():
            try:
                crime = Crime(
                    crime_code=str(row["Crime_Code"]),
                    crime_name=str(row["Crime_Name"]),
                    district_1=to_int(row["District 1"]),
                    district_2=to_int(row["District 2"]),
                    district_3=to_int(row["District 3"]),
                    district_4=to_int(row["District 4"]),
                    district_5=to_int(row["District 5"]),
                    district_6=to_int(row["District 6"]),
                    district_7=to_int(row["District 7"]),
                    district_8=to_int(row["District 8"]),
                    district_9=to_int(row["District 9"]),
                    district_10=to_int(row["District 10"]),
                    district_11=to_int(row["District 11"]),
                    district_12=to_int(row["District 12"]),
                    district_13=to_int(row["District 13"]),
                    district_14=to_int(row["District 14"]),
                    district_15=to_int(row["District 15"]),
                    district_16=to_int(row["District 16"]),
                    district_17=to_int(row["District 17"]),
                    district_18=to_int(row["District 18"]),
                    district_19=to_int(row["District 19"]),
                    district_20=to_int(row["District 20"]),
                    district_21=to_int(row["District 21"]),
                    district_22=to_int(row["District 22"]),
                    district_23=to_int(row["District 23"]),
                    district_24=to_int(row["District 24"]),
                    district_25=to_int(row["District 25"]),
                    district_26=to_int(row["District 26"]),
                    district_27=to_int(row["District 27"]),
                    district_28=to_int(row["District 28"]),
                    district_29=to_int(row["District 29"]),
                    district_30=to_int(row["District 30"]),
                    district_31=to_int(row["District 31"]),
                    district_32=to_int(row["District 32"]),
                    district_33=to_int(row["District 33"]),
                    district_34=to_int(row["District 34"]),
                    district_35=to_int(row["District 35"]),
                    district_36=to_int(row["District 36"]),
                    district_37=to_int(row["District 37"]),
                    district_38=to_int(row["District 38"]),
                    district_39=to_int(row["District 39"]),
                    source_file=str(row["Source_File"]),
                )
                db.add(crime)
                imported += 1
                if imported % 200 == 0:
                    db.commit()
                    print(f"Imported {imported} rows...")
            except Exception as exc:
                db.rollback()
                print(f"❌ Error importing row {index}: {exc}")
                print(row.to_dict())
                raise

        db.commit()

    print(f"✅ Completed import. {imported} rows added to the database.")


if __name__ == "__main__":
    args = parse_args()
    import_csv(args.csv_path)
