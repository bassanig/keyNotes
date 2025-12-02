import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from routes.user_routes import router as user_router

app = FastAPI()

# Cria as tabelas no SQLite
Base.metadata.create_all(bind=engine)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas
app.include_router(user_router)

@app.get("/")
def root():
    return {"message": "Backend com SQLite funcionando!"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
