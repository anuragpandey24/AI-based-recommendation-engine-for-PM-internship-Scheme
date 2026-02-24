import pandas as pd
import random

# Official PMIS Partners 2026
partner_companies = {
    "IT & Software": ["TCS", "Infosys", "Wipro", "HCL Tech", "Tech Mahindra", "LTIMindtree"],
    "BFSI (Banking)": ["HDFC Bank", "ICICI Bank", "SBI", "Axis Bank", "Kotak Mahindra", "Bajaj Finserv"],
    "Manufacturing": ["Tata Steel", "JSW Steel", "L&T", "Adani Group", "Vedanta", "Hindalco"],
    "Healthcare/Pharma": ["Sun Pharma", "Dr. Reddy's", "Cipla", "Apollo Hospitals", "Lupin", "Zydus Life"],
    "FMCG & Retail": ["Reliance Retail", "Hindustan Unilever", "ITC", "Nestle India", "Britannia", "Titan"],
    "Automotive": ["Maruti Suzuki", "Tata Motors", "Mahindra & Mahindra", "Hero MotoCorp", "Bajaj Auto", "Ashok Leyland"]
}

sectors = {
    "IT & Software": ["Full Stack Developer", "Cloud Engineer Trainee", "Data Analyst", "Cybersecurity Intern", "Mobile App Intern"],
    "BFSI (Banking)": ["Digital Finance Associate", "Credit Analyst Trainee", "Branch Operations", "Fintech Intern"],
    "Manufacturing": ["Production Engineer", "Quality Assurance", "Supply Chain Trainee", "Industrial Safety Intern"],
    "Healthcare/Pharma": ["R&D Assistant", "Quality Control Trainee", "Clinical Data Associate", "Medical Affairs"],
    "FMCG & Retail": ["Marketing Management", "Logistics Associate", "E-commerce Operations", "Retail Manager Trainee"],
    "Automotive": ["EV Powertrain Intern", "Vehicle Design Trainee", "Service Tech Associate", "Embedded Systems Intern"]
}

skills_map = {
    "IT & Software": "Python, SQL, HTML, CSS, JavaScript, Excel, Git, Java, AWS",
    "BFSI (Banking)": "Accounting, Tally, Communication, MS Office, Finance, KYC, Risk Analysis",
    "Manufacturing": "AutoCAD, Physics, Safety Management, Mechanics, Lean Six Sigma, Six Sigma",
    "Healthcare/Pharma": "Biology, Chemistry, Documentation, Lab Safety, Research, Pharmacology",
    "FMCG & Retail": "Communication, Sales, Hindi, English, Marketing, Excel, Market Research",
    "Automotive": "Mechanics, EV Systems, Electronics, Troubleshooting, CAD, MATLAB"
}

cities = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Ahmedabad", "Chennai", "Kolkata", "Pune", "Jaipur", "Gurugram", "Noida", "Bhopal", "Indore", "Vadodara", "Nashik", "Coimbatore"]

data = []
for i in range(1000):
    sector = random.choice(list(sectors.keys()))
    company = random.choice(partner_companies[sector])
    title = random.choice(sectors[sector])
    location = random.choice(cities)
    m_skills = skills_map[sector].split(", ")
    sampled_skills = ", ".join(random.sample(m_skills, random.randint(3, 5)))
    
    data.append({
        "title": f"{title} at {company}",
        "sector": sector,
        "location": location,
        "skills": sampled_skills,
        "apply_link": "https://pminternship.mca.gov.in"
    })

pd.DataFrame(data).to_csv("internship.csv", index=False)
print("✅ Created internship.csv with 1000 professional entries.")