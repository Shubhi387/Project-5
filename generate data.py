import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker('en_IN')

cities = [
    "Delhi", "Mumbai", "Bangalore", "Chandigarh",
    "Pune", "Hyderabad", "Jaipur", "Lucknow"
]

occupations = [
    "Software Engineer", "Teacher", "Doctor",
    "Business Owner", "Driver", "Bank Employee",
    "Sales Executive", "Student"
]

vehicle_types = [
    "Bike", "Hatchback", "SUV", "Sedan"
]

medical_conditions = [
    "None", "Diabetes", "BP", "Heart Disease"
]

data = []

for _ in range(1500):

    age = random.randint(21, 65)

    occupation = random.choice(occupations)

    city = random.choice(cities)

    vehicle = random.choice(vehicle_types)

    medical = random.choice(medical_conditions)

    annual_income = random.randint(250000, 2500000)

    vehicle_age = random.randint(0, 12)

    previous_claims = random.randint(0, 4)

    driving_experience = max(age - 18, 1)

    # Risk Logic

    risk_score = 0

    if age < 25:
        risk_score += 20

    if vehicle_age > 7:
        risk_score += 15

    if previous_claims >= 2:
        risk_score += 30

    if medical != "None":
        risk_score += 15

    if annual_income < 400000:
        risk_score += 10

    if vehicle == "SUV":
        risk_score += 5

    claim_probability = min(round(risk_score / 100, 2), 0.95)

    # Premium Logic

    premium = (
        8000
        + (vehicle_age * 1000)
        + (previous_claims * 3500)
        + (risk_score * 120)
    )

    # Risk Level

    if risk_score >= 50:
        risk_level = "High"

    elif risk_score >= 25:
        risk_level = "Medium"

    else:
        risk_level = "Low"

    # Indian PAN-like number

    pan = (
        ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=5))
        + ''.join(random.choices('0123456789', k=4))
        + random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    )

    # Aadhaar-like number

    aadhaar = ''.join(random.choices('0123456789', k=12))

    data.append({
        "Customer_Name": fake.name(),
        "Aadhaar_Number": aadhaar,
        "PAN_Number": pan,
        "City": city,
        "Occupation": occupation,
        "Age": age,
        "Annual_Income": annual_income,
        "Vehicle_Type": vehicle,
        "Vehicle_Age": vehicle_age,
        "Medical_Condition": medical,
        "Driving_Experience": driving_experience,
        "Previous_Claims": previous_claims,
        "Claim_Probability": claim_probability,
        "Premium_Amount": premium,
        "Risk_Level": risk_level
    })

df = pd.DataFrame(data)

df.to_csv("insurance_data.csv", index=False)

print("Realistic Insurance Dataset Created")