kitob = {
    "Ali": "998901112233",
    "Javohir": "998902223344",
    "Dilnoza": "998903334455",
    "Lola": "998904445566",
}

def ism_uzunligi(juftlik):
    return len(juftlik[0])

saralangan = sorted(kitob.items(), key=ism_uzunligi)
print(saralangan)
