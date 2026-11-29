import asyncio

async def dohvati_brzinu(kamera_id):
    if kamera_id==1:
        await asyncio.sleep(0.2)
        return 48

    if kamera_id==2:
        await asyncio.sleep(2)
        return 65

    if kamera_id==3:
        await asyncio.sleep(0.1)
        raise ConnectionError("greska u povezivanju")

    if kamera_id==4:
        await asyncio.sleep(0.4)
        return 52
    
async def obradi_ocitanje(kamera_id):
    try:
        brzina=await asyncio.wait_for(dohvati_brzinu(kamera_id), timeout=1)
        return kamera_id, brzina, None

    except asyncio.TimeoutError:
        return kamera_id, None, "isteklo vrijeme cekanja"

    except ConnectionError:
        return kamera_id, None, "greska u povezivanju"
    
async def main():
    rezultati=await asyncio.gather(
        obradi_ocitanje(1),
        obradi_ocitanje(2),
        obradi_ocitanje(3),
        obradi_ocitanje(4)
    )
    
    brzine=[]
    
    for kamera_id, brzina, greska in rezultati:
        if greska is None:
            print(f"kamera {kamera_id}: {brzina} km/h")
            brzine.append(brzina)
        else:
            print(f"kamera {kamera_id}: {greska}")

    if brzine:
        prosjek = sum(brzine) / len(brzine)
        print(f"prosjecna brzina: {prosjek:.2f} km/h")
    else:
        print("nema uspjesnih ocitanja")

    # Ako sve kamere zakasne, za svaku ce se ispisati da je isteklo
    # vrijeme cekanja i da nema uspjesnih ocitanja.

asyncio.run(main())