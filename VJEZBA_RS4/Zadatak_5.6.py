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

async def dohvati_s_ponavljanjem(klijent, broj_zahtjeva, semafor):
    odgoda=0.5

    for pokusaj in range(1, 4):
        try:
            async with semafor:
                cinjenica, status=await asyncio.wait_for(
                    dohvati_cinjenicu(klijent, broj_zahtjeva, pokusaj),
                    timeout=2
                )

            if status==200:
                print(f"zahtjev {broj_zahtjeva}, pokusaj {pokusaj}: {cinjenica}")
                return broj_zahtjeva, cinjenica, pokusaj

            if status==503:
                razlog="greska 503"
            else:
                razlog=f"http greska {status}"
                print(f"zahtjev {broj_zahtjeva}, pokusaj {pokusaj}: {razlog}")
                return broj_zahtjeva, None, pokusaj

        except asyncio.TimeoutError:
            razlog="isteklo vrijeme cekanja"

        except aiohttp.ClientError as greska:
            razlog=f"greska povezivanja: {greska}"
            print(f"zahtjev {broj_zahtjeva}, pokusaj {pokusaj}: {razlog}")
            return broj_zahtjeva, None, pokusaj

        print(f"zahtjev {broj_zahtjeva}, pokusaj {pokusaj}: {razlog}")

        if pokusaj<3:
            await asyncio.sleep(odgoda)
            odgoda=odgoda*2

    return broj_zahtjeva, None, pokusaj

async def main():
    semafor=asyncio.Semaphore(3)

    async with aiohttp.ClientSession() as klijent:
        rezultati=await asyncio.gather(
            dohvati_s_ponavljanjem(klijent, 1, semafor),
            dohvati_s_ponavljanjem(klijent, 2, semafor),
            dohvati_s_ponavljanjem(klijent, 3, semafor),
            dohvati_s_ponavljanjem(klijent, 4, semafor),
            dohvati_s_ponavljanjem(klijent, 5, semafor),
            dohvati_s_ponavljanjem(klijent, 6, semafor),
            dohvati_s_ponavljanjem(klijent, 7, semafor),
            dohvati_s_ponavljanjem(klijent, 8, semafor)
        )

    uspjesni=0
    neuspjesni=0
    ukupno_pokusaja=0

    for broj_zahtjeva, cinjenica, pokusaj in rezultati:
        ukupno_pokusaja=ukupno_pokusaja+pokusaj

        if cinjenica is not None:
            uspjesni=uspjesni+1
        else:
            neuspjesni=neuspjesni+1

    print(f"dohvaceno cinjenica: {uspjesni}")
    print(f"neuspjesnih zahtjeva: {neuspjesni}")
    print(f"ukupno pokusaja: {ukupno_pokusaja}")

asyncio.run(main())