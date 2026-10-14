#Kode	Resultat
#print(a > 1)	True
#print(a <= 19)	True
#print(a != b)	True
#print(b == "85")	False
#print(a < 19 or b > 90)	False
#print(((a + b) > 100) and b > a)	True
#Forklaring på hvert svar
#1. a > 1
#Er 19 større enn 1? Ja, altså True.
#2. a <= 19
#Betyr «mindre enn eller lik». 19 er lik 19, altså True.
#3. a != b
#!= betyr «ikke lik». 19 er ikke lik 85, altså True.
#4. b == "85"
#Her sammenligner vi tallet 85 med teksten "85". De har ulik datatype, så resultatet er False.
#5. a < 19 or b > 90
#- Er 19 mindre enn 19? Nei.
#- Er 85 større enn 90? Nei.
#- or betyr at minst én betingelse må være sann. Begge er usanne, så resultatet er False.
#6. ((a + b) > 100) and b > a
#- \(19 + 85 = 104\), og 104 er større enn 100: True.
#- 85 er større enn 19: True.
#- and betyr at begge betingelsene må være sanne. Derfor blir resultatet True.
#Husk disse tegnene til prøven
#Tegn	Betydning
#==	Er lik
#!=	Er ikke lik
#>	Større enn
#<	Mindre enn
#>=	Større enn eller lik
#<=	Mindre enn eller lik
#and	Begge må være sanne
#or	Minst én må være sann