patient_name = input("Nhap ho va ten benh nhan: ")
patient_age = int(input("Nhap tuoi benh nhan: "))
spo2_level = int(input("Nhap chi so spo2 phan tram: "))
heart_rate = int(input("Nhap nhip tim bpm vi du: "))
has_insurance = input("Ban co bao hiem y te khong(yes/no): ")

# Phan luong muc do can cap cuu khan cap
if spo2_level < 90 or heart_rate > 120:
    triage_result = "Bao dong do cap cuu khan cap"
# Phan luong muc vang can theo doi sat
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_result = "Bao dong vang can theo doi sat"
# Cac truong hop con lai kham thong thuong
else:
    triage_result = "Xanh - kham thong thuong"

if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0
elif has_insurance == "yes":
    hospital_fee = 250000
else:
    hospital_fee = 500000

print("Ho va ten benh nhan:", patient_name)
print("Tuoi benh nhan:", patient_age)
print("Chi so spo2:", spo2_level)
print("Nhip tim:", heart_rate)
print("Bao hiem y te:", has_insurance)
print("Ket qua phan luong:", triage_result)
print("Vien phi tam ung:", hospital_fee, "vnd\n")

print("Patient_name =", patient_name, "Kieu du lieu =", type(patient_name))
print("Patient_age =", patient_age, "Kieu du lieu =", type(patient_age))
print("Spo2_level =", spo2_level, "Kieu du lieu =", type(spo2_level))
print("Heart_rate =", heart_rate, "Kieu du lieu =", type(heart_rate))
print("Has_insurance =", has_insurance, "Kieu du lieu =", type(has_insurance))