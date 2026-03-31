import numpy as np
import matplotlib
matplotlib.use('TkAgg') 

import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Arial'
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# =========================
# 1. Variabel Fuzzy
# =========================

# Input
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')

# Output
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# =========================
# 2. Membership Function
# =========================

# Suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas']  = fuzz.trimf(suhu.universe, [30, 40, 40])

# Kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['normal'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Kecepatan kipas
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat']  = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# =========================
# 3. Aturan Fuzzy
# =========================

rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan['lambat'])
rule2 = ctrl.Rule(suhu['normal'] & kelembapan['normal'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['panas'] | kelembapan['lembap'], kecepatan['cepat'])

# =========================
# 4. Sistem Kontrol
# =========================

fan_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
fan_simulasi = ctrl.ControlSystemSimulation(fan_ctrl)

# =========================
# 5. Input dari User
# =========================

fan_simulasi.input['suhu'] = float(input("Masukkan suhu (0-40): "))
fan_simulasi.input['kelembapan'] = float(input("Masukkan kelembapan (0-100): "))

# =========================
# 6. Proses & Output
# =========================

fan_simulasi.compute()

print("\nKecepatan kipas:", fan_simulasi.output['kecepatan'])

# =========================
# 7. Visualisasi (opsional)
# =========================

suhu.view()
kelembapan.view()
kecepatan.view()

kecepatan.view(sim=fan_simulasi)
input("Tekan Enter untuk keluar...")