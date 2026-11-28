import asyncio
import aiohttp

async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get("https://catfact.ninja/fact") as odgovor:
        odgovor.raise_for_status()
        podaci=await odgovor.json()
        
    print(f"stigao odgovor za zahtjev{broj_zahtjeva}")
    
    return broj_zahtjeva, podaci["fact"], podaci["length"]

async def main():
    async with aiohttp.ClientSession() as klijent:
        rezultati=await asyncio.gather(
            dohvati_cinjenicu(klijent, 1),
            dohvati_cinjenicu(klijent, 2),
            dohvati_cinjenicu(klijent, 3),
            dohvati_cinjenicu(klijent, 4),
            dohvati_cinjenicu(klijent, 5)
        )

    najdulja=max(rezultati, key=lambda rezultat: rezultat[2])
    
    print(f"najdulja cinjenica: {najdulja[1]}")
    print(f"duljina: {najdulja[2]}")
    print(f"broj zahtjeva: {najdulja[0]}")
    
asyncio.run(main())