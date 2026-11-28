import asyncio
import time

async def posalji_zahtjev(kamera_id, trajanje):
    print(f"saljem zahtjev kameri {kamera_id}")
    
    await asyncio.sleep(trajanje)
    
    print(f"stigao odgovor kamere {kamera_id}")
    
    return kamera_id

async def main():
    # Sekvencijalno traje oko 6 sekundi, a konkurentno oko 3 sekunde.
    print("sekvencijalno:")

    pocetak = time.perf_counter()

    await posalji_zahtjev(1, 3)
    await posalji_zahtjev(2, 1)
    await posalji_zahtjev(3, 2)

    kraj = time.perf_counter()
    print(f"trajanje: {kraj - pocetak:.2f} sekundi")

    print("konkurentno:")

    pocetak = time.perf_counter()

    rezultati = await asyncio.gather(
        posalji_zahtjev(1, 3),
        posalji_zahtjev(2, 1),
        posalji_zahtjev(3, 2)
    )

    kraj = time.perf_counter()
    print(f"trajanje: {kraj - pocetak:.2f} sekundi")
    print(f"rezultati: {rezultati}")

    # Odgovori dolaze redom 2, 3, 1 jer druga kamera najbrze obradi zahtjev,
    # zatim treca i na kraju prva.
    # Lista je [1, 2, 3] jer gather vraca rezultate redom kojim smo
    # zadali kamere, a ne redom kojim su odgovori stigli.
    
asyncio.run(main())