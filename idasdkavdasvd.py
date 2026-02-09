import csv, os
from datetime import datetime

# Küsime kasutajalt sünnikuupäeva ja eraldame päeva ning kuu
user_date = input("Sisesta oma sünnipäev (vormingus PP.KK, nt 30.04): ")
target_day, target_month = map(int, user_date.split('.'))

IN_FILE, OUT_FILE = 'andmed.csv', 'tulemus.csv'

def format_date(s):
    # Muudab YYYY-MM-DD -> PP.KK.AAAA
    if not s or '-' not in s: return s
    return datetime.strptime(s.strip(), '%Y-%m-%d').strftime('%d.%m.%Y')

def calculate_age(birth_s, death_s):
    # Arvutab vanuse ainult siis, kui surmaaeg on olemas
    if not death_s or '-' not in death_s: return ""
    b, d = datetime.strptime(birth_s.strip(), '%Y-%m-%d'), datetime.strptime(death_s.strip(), '%Y-%m-%d')
    return d.year - b.year - ((d.month, d.day) < (b.month, b.day))

def is_match(s):
    # Kontrollib, kas kuupäev langeb kokku sisestatud päeva ja kuuga
    if not s or '-' not in s: return False
    dt = datetime.strptime(s.strip(), '%Y-%m-%d')
    return dt.day == target_day and dt.month == target_month

# Kontrollime faili olemasolu ja tuvastame eraldaja (koma või semikoolon)
if not os.path.exists(IN_FILE): print(f"Faili {IN_FILE} ei leitud!"); exit()
with open(IN_FILE, 'r', encoding='utf-8') as f:
    line = f.readline()
    dialect = ';' if ';' in line else ','
    f.seek(0)
    # Loeme andmed, jättes vahele vigased/tühjad read
    raw_data = [r for r in csv.reader(f, delimiter=dialect) if len(r) > 3]

# Filtreerimine ja töötlemine
header = raw_data[0] + ["Vanus"]
processed = [header]

for row in raw_data[1:]:
    birth, death = row[3], row[11] if len(row) > 11 else ""
    if is_match(birth) or is_match(death):
        age = calculate_age(birth, death)
        row[3] = format_date(birth)
        if len(row) > 11: row[11] = format_date(death)
        processed.append(row + [str(age)])

# Tulemuse salvestamine semikooloniga eraldatult, rida lõppeb semikooloniga
with open(OUT_FILE, 'w', encoding='utf-8') as f:
    for row in processed:
        f.write(";".join(row) + ";\n")

print(f"Valmis! Otsiti kuupäeva {target_day}.{target_month}. Tulemused failis {OUT_FILE}")