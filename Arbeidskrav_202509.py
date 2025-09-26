
"""
Beregning av årlige kostander for elbil og bensinbil,og årlig kostnadsdifferanse
Stine Raaden (straa4528@usn.no)
Oppdatert 2025 09 26
"""

#%% Elbil

F = 5000 # forsikring elbil
T = 8.38*365  # trafikkforsikringsavgift
S = (0.2*12000)*2  # strømkostnader elbil
B = 0.1*12000  # bomring elbil
E = F + T + S + B  # kostnader elbil
print ("E=", E)

#%% Bensinbil

F = 7500  # forsikring bensinbil
T = 8.38*365  # trafikkforsikringsavgift
D = 1*12000  # drivstoff bensinbil
B = 0.3*12000  # bomring bensinbil
K = F + T + D + B  #kostnader bensinbil
print ("K=", K)

#%% Kostnadsdifferanse

E = 14058.7  # kostnader elbil
K = 26158.7  # kostnader bensinbil
D = K - E  # kostnadsdifferanse 
print ("D", D)
