import asyncio

async def dohvati_brzinu(pokusaj):
    if pokusaj==1:
        await asyncio.sleep(0.8)
    
    if pokusaj==2:
        await asyncio.sleep(0.6)
        
    if pokusaj==3:
        await asyncio.sleep(0.1)
        
    return 54

