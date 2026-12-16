import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_homepage():
    response = client.get("/")
    assert response.status_code == 200
    assert "Vero Outreach AI" in response.text
    assert "Automatyczny Generator Leadów" in response.text

def test_find_leads():
    response = client.post("/api/v1/find-leads", data={
        "industry": "software house",
        "location": "Warszawa",
        "max_results": 5
    })
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "company_name" in data[0]
    assert "email" in data[0]
    assert "confidence" in data[0]

def test_generate_outreach():
    response = client.post("/api/v1/generate-outreach", data={
        "your_company_name": "Test Company",
        "your_value_proposition": "Test value prop",
        "your_call_to_action": "Test CTA",
        "industry": "software house",
        "location": "Warszawa",
        "max_results": 3
    })
    assert response.status_code == 200
    data = response.json()
    assert "leads_found" in data
    assert "emails_generated" in data
    assert isinstance(data["emails_generated"], list)
    if data["emails_generated"]:
        email = data["emails_generated"][0]
        assert "subject" in email
        assert "body_html" in email
        assert "body_text" in email

def test_export_csv():
    response = client.post("/api/v1/export-csv", data={
        "your_company_name": "Test Company",
        "your_value_proposition": "Test value prop",
        "your_call_to_action": "Test CTA",
        "industry": "software house",
        "location": "Warszawa",
        "max_results": 3
    })
    assert response.status_code == 200
    assert "csv" in response.json()
    csv_content = response.json()["csv"]
    assert "Firma" in csv_content
    assert "Temat maila" in csv_content
