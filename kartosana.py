rezultati = [90, 45]
print (rezultati)
rezultati[0], rezultati[1] = rezultati[1], rezultati[0]
print (rezultati)

rezultati = [51,83,12, 65, 2, 99]
for i in range(len(rezultati) - 1):
    if rezultati[i] > rezultati[i +1]:
        rezultati[i], rezultati[i + 1] = rezultati[i + 1], rezultati[i]
print(rezultati)

rezultati = [51,83,12, 65, 2, 99, 44,71,7,30]
salidzinajumi = 0

for j in range(len(rezultati)):
    for i in range(len(rezultati) - 1):
        salidzinajumi += 1

        if rezultati[i] > rezultati[i +1]:
            rezultati[i], rezultati[i + 1] = rezultati[i + 1], rezultati[i]
    print ("pēc gājiena", rezultati)
print("Sakārtots rezultātu saraksts:", rezultati)
print("Salidzinājumu skaits:", salidzinajumi)