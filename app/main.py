from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.routes import customers, orders, pet

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url='/docs',
    redoc_url='/redoc'
)

# prefix=f'{settings.PREFIX}'
prefix= '/api/v1'

app.include_router(customers.router, prefix=prefix)
app.include_router(orders.router, prefix=prefix)
app.include_router(pet.router, prefix=prefix)

@app.get('/health')
async def health_check():
    return {'status': 'ok', 'version': settings.APP_VERSION}