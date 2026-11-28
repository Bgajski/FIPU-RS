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