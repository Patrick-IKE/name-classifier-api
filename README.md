# Name Classifier API

## Description
This API classifies a given name using the Genderize API and returns a processed response.

## Endpoint
GET / api/classify?name=john

## Response
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 1.0,
    "sample_size": 2692560,
    "is_confident": true,
    "processed_at": "2026-04-15T22:40:32.166706+00:00"
  }
}
## Tech Stack
- Python (Flask)

## How to Run Locally
pip install -r requirements.txt
python app.py