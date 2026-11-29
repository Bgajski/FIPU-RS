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
        
    