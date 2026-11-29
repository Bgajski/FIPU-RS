import asyncio
import aiohttp

simulacija=True

async def dohvati_cinjenicu(klijent, broj_zahtjeva, pokusaj):
    if simulacija:
        if broj_zahtjeva==2 and pokusaj==1:
            await asyncio.sleep(3)

        if broj_zahtjeva==5:
            return None, 503

        return f"cinjenica za zahtjev {broj_zahtjeva}", 200

    async with klijent.get("https://catfact.ninja/fact") as odgovor:
        if odgovor.status!=200:
            return None, odgovor.status

        podaci=await odgovor.json()
        return podaci["fact"], odgovor.status

