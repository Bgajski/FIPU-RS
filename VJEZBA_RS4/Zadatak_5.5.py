import asyncio

async def dohvati_brzinu(pokusaj):
    if pokusaj==1:
        await asyncio.sleep(0.8)
    
    if pokusaj==2:
        await asyncio.sleep(0.6)
        
    if pokusaj==3:
        await asyncio.sleep(0.1)
        
    return 54

async def dohvati_s_ponavljanjem():
    odgoda=0.5
    
    for pokusaj in range(1,4):
        print(f"pokusaj {pokusaj}")
        
        try:
            brzina=await asyncio.wait_for(dohvati_brzinu(pokusaj), timeout=0.3)
            print(f"pokusaj {pokusaj} uspio")
            return brzina
        
        except asyncio.TimeoutError:
            print(f"pokusaj {pokusaj}: isteklo vrijeme cekanja")

            if pokusaj<3:
                print(f"cekam {odgoda} sekundi prije sljedeceg pokusaja")
                await asyncio.sleep(odgoda)
                odgoda=odgoda*2

    return None

async def main():
    brzina=await dohvati_s_ponavljanjem()

    if brzina is not None:
        print(f"izmjerena brzina: {brzina} km/h")
    else:
        print("dohvat brzine nije uspio")

    # Ako i treci pokusaj traje 0.8 sekundi, klijent salje 3 zahtjeva
    # i ceka 2 puta izmedju pokusaja, prvo 0.5 pa 1 sekundu.
    # Nakon treceg isteka odmah ispisuje da dohvat nije uspio.

asyncio.run(main())