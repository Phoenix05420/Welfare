import pytest
from ai_aligner import (
    _classify_categories,
    _classify_type,
    _generate_id,
    _generate_tamil,
    generate_fallback_alignment
)

def test_classify_categories():
    assert "SC" in _classify_categories("Post-Matric Scholarship for SC students")
    assert "ST" in _classify_categories("Tribal Welfare Scholarship")
    assert "Women" in _classify_categories("Pudhumai Penn Girl Education Assistance")
    assert "Students" in _classify_categories("College Student Laptop Scheme")
    assert "Persons with Disabilities" in _classify_categories("Disabled Pension Support")
    assert "General" in _classify_categories("Random Unknown Welfare Support")

def test_classify_type():
    assert _classify_type("Post Matric Scholarship") == "scholarship"
    assert _classify_type("Free Laptop for Students") == "education"
    assert _classify_type("Moovalur Ramamirtham Marriage Scheme") == "marriage"
    assert _classify_type("Maternity Health Care") == "health"

def test_generate_id():
    id1 = _generate_id("Pudhumai Penn Scheme")
    assert id1.startswith("pudhumai-penn-scheme-")
    assert len(id1) > 15

def test_generate_tamil():
    tam = _generate_tamil("Scholarship for Women")
    assert "உதவித்தொகை" in tam
    assert "பெண்கள்" in tam

def test_generate_fallback_alignment():
    raw_items = [
        {
            "name": "Post-Matric Scholarship for SC Students",
            "source": "govtschemes",
            "url": "https://www.tnepass.tn.gov.in/",
            "benefits": ["Full tuition reimbursement"],
            "eligibility": ["SC community member"]
        }
    ]
    aligned = generate_fallback_alignment(raw_items)
    assert len(aligned) == 1
    item = aligned[0]
    assert item["name"]["en"] == "Post-Matric Scholarship for SC Students"
    assert "SC" in item["categories"]
    assert item["type"] == "scholarship"
    assert item["sourceUrl"] == "https://www.tnepass.tn.gov.in/"
    assert len(item["benefits"]) == 1
