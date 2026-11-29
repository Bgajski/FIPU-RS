import asyncio
import time

aktivni=0
najvise_aktivnih=0

async def obradi_zahtjev(broj_zahtjeva, semafor):
    global aktivni, najvise_aktivnih
    
    async with semafor:
        aktivni+=1
        
        if aktivni>najvise_aktivnih:
            najvise_aktivnih=aktivni
            
        print(f"zahtjev {broj_zahtjeva} zapoceo")
        
        await asyncio.sleep(1)
        
        aktivni-=1
        
        print(f"zahtjev {broj_zahtjeva} zavrsio")
        
async def main():
    global aktivni, najvise_aktivnih
    
    for ogranicenje in [3,4]:
        aktivni=0
        najvise_aktivnih=0
        
        semafor = asyncio.Semaphore(ogranicenje)

        print(f"ogranicenje: {ogranicenje}")

        pocetak = time.perf_counter()

        await asyncio.gather(
            obradi_zahtjev(1, semafor),
            obradi_zahtjev(2, semafor),
            obradi_zahtjev(3, semafor),
            obradi_zahtjev(4, semafor),
            obradi_zahtjev(5, semafor),
            obradi_zahtjev(6, semafor),
            obradi_zahtjev(7, semafor),
            obradi_zahtjev(8, semafor)
        )

        kraj = time.perf_counter()

        print(f"najvise aktivnih zahtjeva: {najvise_aktivnih}")
        print(f"trajanje: {kraj - pocetak:.2f} sekundi")

        
    # Za 8 zahtjeva i ogranicenje 3 trebaju 3 grupe, pa je trajanje oko 3 sekunde.
    # Za ogranicenje 4 trebaju 2 grupe, pa je trajanje oko 2 sekunde.
    # Broj grupa dobijemo dijeljenjem broja zahtjeva s ogranicenjem,
    # a rezultat zaokruzimo na veci cijeli broj.

asyncio.run(main())