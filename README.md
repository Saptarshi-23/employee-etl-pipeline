# Employee Data ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline built in Python using Pandas.

This project reads employee data from multiple CSV and JSON files, transforms the data by converting measurement units, and loads the cleaned data into a single processed CSV file. It also generates execution logs to track each stage of the ETL process.

---

## Features

- Extracts data from multiple CSV files
- Extracts data from JSON files
- Combines all records into a single DataFrame
- Converts:
  - Height: Inches → Meters
  - Weight: Pounds → Kilograms
- Saves transformed data into a processed CSV file
- Generates timestamped log entries for each ETL phase

---

## Project Structure

```

ETL/
│
├── data/
│ ├── raw/
│ └── processed/
│
├── logs/
│ └── logfile.txt
│
├── src/
│ └── etl_pipeline.py
│
├── requirements.txt
└── README.md

```

---

## Technologies Used

- Python 3
- Pandas
- Glob
- JSON
- CSV

---

## How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
cd ETL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the ETL pipeline

```bash
python src/etl_pipeline.py
```

---

## Input

The project expects raw files inside:

```

data/raw/

```

Supported formats:

- CSV
- JSON (JSON Lines)

---

## Output

The processed dataset is generated inside:

```

data/processed/

```

The execution log is generated inside:

```

logs/

```

---

## Sample Transformation

| Original | Transformed |
|----------|-------------|
| Height: 70 inches | Height: 1.78 m |
| Weight: 154 lbs | Weight: 69.85 kg |

---

## Future Improvements

- XML support
- Database loading (PostgreSQL/MySQL)
- Configuration file support
- Unit testing
- Docker support

---

## Author

**Saptarshi Kayari**