import asyncio
import aiohttp

async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get("https://catfact.ninja/fact") as odgovor:
        odgovor.raise_for_status()
        podaci=await odgovor.json()
        
    print(f"stigao odgovor za zahtjev{broj_zahtjeva}")
    
    return broj_zahtjeva, podaci["fact"], podaci["length"]