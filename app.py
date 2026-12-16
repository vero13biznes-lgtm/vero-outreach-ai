import os
import json
import re
import requests
from typing import List, Optional
from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List

app = FastAPI(
    title="Vero Outreach AI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class LeadOutput(BaseModel):
    company_name: str
    city: str
    website: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    description: Optional[str]
    confidence: int

class OutreachEmail(BaseModel):
    company_name: str
    subject: str
    body_html: str
    body_text: str

class OutreachResponse(BaseModel):
    leads_found: int
    emails_generated: List[OutreachEmail]

app = FastAPI(
    title="Vero Outreach AI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def search_companies_ceidg(industry: str, location: str, max_results: int = 20) -> List[dict]:
    """
    Symulacja wyszukiwania firm w CEIDG/KRS.
    W wersji produkcyjnej tutaj integracja z API CEIDG, KRS, Google Places API, LinkedIn API.
    Tutaj zwracamy mockowane dane dla demo.
    """
    # Przykładowe mockowane firmy pasujące do branży i lokalizacji
    mock_companies = [
        {
            "company_name": f"{industry.title()} Sp. z o.o.",
            "city": location,
            "website": f"https://{industry.lower().replace(' ', '')}-{location.lower().replace(' ', '')}.pl",
            "email": f"biuro@{industry.lower().replace(' ', '')}-{location.lower().replace(' ', '')}.pl",
            "phone": "+48 12 345 67 89",
            "description": f"Profesjonalna firma z branży {industry} działająca w {location} od 2010 roku.",
            "confidence": 92
        },
        {
            "company_name": f"{industry.title()} Plus Sp. j.",
            "city": location,
            "website": f"https://{industry.lower().replace(' ', '')}plus.pl",
            "email": f"kontakt@{industry.lower().replace(' ', '')}plus.pl",
            "phone": "+48 22 987 65 43",
            "description": f"Lokalny lider w branży {industry}. Oferta usług kompleksowych dla firm i indywidualnych klientów.",
            "confidence": 88
        },
        {
            "company_name": f"Mega {industry.title()} S.A.",
            "city": location,
            "website": None,
            "email": f"office@mega{industry.lower().replace(' ', '')}.pl",
            "phone": "+48 42 111 22 33",
            "description": f"Duża spółka z branży {industry} z gałęziami w całym województwie.",
            "confidence": 85
        },
        {
            "company_name": f"Ekspert {industry.title()} Sp. z o.o.",
            "city": location,
            "website": f"https://ekspert-{industry.lower().replace(' ', '')}.pl",
            "email": f"biuro@ekspert-{industry.lower().replace(' ', '')}.pl",
            "phone": "+48 55 444 55 66",
            "description": f"Specjalistyczna firma oferująca usługi {industry} premium. Certyfikaty ISO.",
            "confidence": 90
        },
    ]
    
    return mock_companies[:max_results]

def generate_outreach_email(
    company: dict,
    your_company: str,
    value_prop: str,
    cta: str
) -> dict:
    """
    Generuje spersonalizowany cold email przez AI (tutaj template-based, w produkcji LLM).
    """
    company_name = company.get("company_name", "Państwa Firma")
    website = company.get("website")
    email = company.get("email", "biuro@przyklad.pl")
    
    # Personalizacja na podstawie danych firmy
    personalization = ""
    if website:
        personalization = f"Zauważyłem Państwa stronę internetową ({website}) i podoba mi się Państwa podejście do "
    else:
        personalization = "Zainteresował mnie profil Państwa firmy w branży "
    
    subject = f"Współpraca z {company_name} – {your_company} / Propozycja wartości"
    
    body_text = f"""Dzień dobry,

{personalization}rozwoju biznesu. Nazywam się {{Imię}}, reprezentuję firmę {your_company}.

{value_prop}

Chciałbym zaproponować krótką rozmowę (15 min), by omówić, jak możemy wspomóc {company_name} w realizacji celów na nadchodzący kwartał.

{cta}

Czy poniedziałek lub wtorek w godzinach porannych by Ci pasowały?

Pozdrawiam,
{{Imię Nazwisko}}
{your_company}
{{Twój numer telefonu}}
{{Twój LinkedIn}}"""

    body_html = f"""<!DOCTYPE html>
<html>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <p>Dzień dobry,</p>
    
    <p>{personalization}rozwoju biznesu. Nazywam się {{Imię}}, reprezentuję firmę <strong>{your_company}</strong>.</p>
    
    <p>{value_prop}</p>
    
    <p>Chciałbym zaproponować krótką rozmowę (15 min), by omówić, jak możemy wspomóc <strong>{company_name}</strong> w realizacji celów na nadchodzący kwartał.</p>
    
    <p>{cta}</p>
    
    <p>Czy poniedziałek lub wtorek w godzinach porannych by Ci pasowały?</p>
    
    <p>Pozdrawiam,<br>
    {{Imię Nazwisko}}<br>
    {your_company}<br>
    {{Twój numer telefonu}}<br>
    {{Twój LinkedIn}}</p>
</body>
</html>"""

    return {
        "company_name": company_name,
        "subject": subject,
        "body_text": body_text,
        "body_html": body_html
    }

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/api/v1/find-leads", response_model=List[LeadOutput])
async def find_leads(
    industry: str = Form(...),
    location: str = Form(...),
    max_results: int = Form(20)
):
    companies = search_companies_ceidg(industry, location, max_results)
    return companies

@app.post("/api/v1/generate-outreach", response_model=OutreachResponse)
async def generate_outreach(
    your_company_name: str = Form(...),
    your_value_proposition: str = Form(...),
    your_call_to_action: str = Form(...),
    industry: str = Form(...),
    location: str = Form(...),
    max_results: int = Form(10)
):
    companies = search_companies_ceidg(industry, location, max_results)
    emails = []
    for company in companies:
        if company.get("email"):  # Generuj tylko dla firm z emailem
            email_data = generate_outreach_email(
                company,
                your_company_name,
                your_value_proposition,
                your_call_to_action
            )
            emails.append(OutreachEmail(**email_data))
    
    return OutreachResponse(
        leads_found=len(companies),
        emails_generated=emails
    )

@app.post("/api/v1/export-csv")
async def export_csv(
    your_company_name: str = Form(...),
    your_value_proposition: str = Form(...),
    your_call_to_action: str = Form(...),
    industry: str = Form(...),
    location: str = Form(...),
    max_results: int = Form(3)
):
    """Eksport leadów i maili do CSV."""
    companies = search_companies_ceidg(industry, location, max_results)
    import io
    import csv
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Firma", "Miasto", "Email", "Telefon", "Strona WWW", "Temat maila", "Treść maila"])
    
    for company in companies:
        if company.get("email"):
            email_data = generate_outreach_email(company, your_company_name, your_value_proposition, your_call_to_action)
            writer.writerow([
                company["company_name"],
                company["city"],
                company["email"],
                company["phone"] or "",
                company["website"] or "",
                email_data["subject"],
                email_data["body_text"][:200] + "..."
            ])
    
    return JSONResponse(
        content={"csv": output.getvalue()},
        headers={"Content-Disposition": f"attachment; filename=outreach_leads.csv"}
    )
