from fastapi import FastAPI, HTTPException
from app.strategies.simple_strategy import simple_trading_strategy
from app.smart_api.data import get_historical_data

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Algorithmic Trading Platform API"}

@app.get("/strategy/{symbol_token}")
def get_trading_signal(symbol_token: str):
    historical_data = get_historical_data(symbol_token)

    if historical_data.empty:
        raise HTTPException(status_code=404, detail="Could not fetch historical data.")

    signal = simple_trading_strategy(historical_data)

    return {"symbol_token": symbol_token, "signal": signal}