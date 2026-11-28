import asyncio
import time

async def posalji_zahtjev(kamera_id, trajanje):
    print(f"saljem zahtjev kameri {kamera_id}")
    
    await asyncio.sleep(trajanje)
    
    print(f"stigao odgovor kamere {kamera_id}")
    
    return kamera_id