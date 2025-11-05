# Brute force
def brute_force(barang, jk):
    isi = []
    optimal = ""
    for a in range(2 ** len(barang)):
        b, c = "", a
        while c > 1:
            c = c / 2
            if int(c) == c:
                b = "0" + b
            else:
                b = "1" + b
            c = int(c)
        b = ("0" * (len(barang) - len(str(c) + b))) + str(c) + b

        isi2, jk2 = [], 0
        for d in range(len(b)):
            if b[d] == "1":
                isi2.append(barang[d])
                jk2 += barang[d][1]
        
        if isi2 not in isi and jk2 <= jk:
            isi.append(isi2)
            if optimal == "":
                optimal = [isi2, jk2]
            elif optimal[1] < jk2:
                 optimal = [isi2, jk2]
            elif optimal[1] == jk2 and len(optimal[0]) > len(isi):
                optimal = [isi2, jk2]
    return [isi, optimal]

# greedy
def greedy(barang, jk):
    isi = [[]]
    for a in range(1, len(barang)):
        for b in range(0, a):
            if barang[a][1] > barang[b][1]:
                barang.insert(b, barang.pop(a))
                break

    for a in range(len(barang)):
        if barang[a][1] <= jk:
            isi[0].append(barang[a])
            jk -= barang[a][1]
        
        if jk == 0:
            break
    return isi

# Output
def tampil(isi):
    for a in range(len(isi)):
        print(str(a + 1) + ". ", end="")
        if len(isi[a]) == 0:
            print("Kosong")
        else:
            for b in range(len(isi[a])):
                print(isi[a][b][0] + "(" + str(isi[a][b][1]) + ")", end=" ")
            print()

# Input
u, jk, barang = "y", int(input("Jumlah kapasitas tas = ")), []
while u == "y":
    flag, nama = True, input("Nama barang = ")
    for a in range(len(barang)):
        if nama.lower() == barang[a][0].lower():
            flag = False
            break
    
    barang.append([nama, int(input("Kapasitas barang = "))]) if flag else print("Barang sudah ada")
    u = input("Lagi(y/t) = ")

bf = brute_force(barang, jk)
print("Brute Force:")
tampil(bf[0])

print("Optimal yang sama dengan jumlah kapasitas: ", end="")
for a in range(len(bf[1][0])):
    print(bf[1][0][a][0] + "(" + str(bf[1][0][a][1]) + ") ", end="")

print("\nGreedy:")
tampil(greedy(barang, jk))

# Nama barang = Dompet
# Kapasitas barang = 1
# Lagi(y/t) = y
# Nama barang = Charger
# Kapasitas barang = 2
# Lagi(y/t) = y
# Nama barang = Headset
# Kapasitas barang = 4
# Lagi(y/t) = y
# Nama barang = Buku 
# Kapasitas barang = 5
# Lagi(y/t) = y
# Nama barang = Powerbank
# Kapasitas barang = 17