# Python Data Pipeline

A small ETL pipeline in Python that ingests CSV data, validates it, and applies transformations.

Features:
- CSV ingestion with pandas
- Data validation (null checks, positive-value checks)
- Transformation (computed totals)
- Unit tests with pytest

How to run tests:
pip install -r requirements.txt
pytest

Project Structure:
- pipeline/ (ingestion, validation, transformation)
- tests/ (unit tests)
- sample_data/ (example input)