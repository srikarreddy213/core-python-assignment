def search_patients(patients, disease):
    result = []
    for p in patients:
        if p["Disease"] == disease:
            result.append(p["Name"])
    return result

patients = [
    {"Name": "Alice", "Age": 30, "Disease": "Flu"},
    {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
    {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
]

search_disease = "Flu"

matched_patients = search_patients(patients, search_disease)

print("Patients with", search_disease + ":", matched_patients)
