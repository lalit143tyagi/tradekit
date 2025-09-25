from app.smart_api.connection import get_smart_api_session
import pandas as pd
from datetime import datetime, timedelta

def get_historical_data(symbol_token: str, interval: str = "ONE_MINUTE"):
    """
    Fetches historical data for a given symbol token.

    :param symbol_token: The token of the symbol.
    :param interval: The interval for the data (e.g., 'ONE_MINUTE', 'FIVE_MINUTE').
    :return: A pandas DataFrame with historical data.
    """
    smart_api = get_smart_api_session()
    if not smart_api:
        return pd.DataFrame()

    try:
        to_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        from_date = (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d %H:%M")

        params = {
            "exchange": "NSE",
            "symboltoken": symbol_token,
            "interval": interval,
            "fromdate": from_date,
            "todate": to_date
        }

        historical_data = smart_api.getCandleData(params)

        if historical_data['status'] and 'data' in historical_data and historical_data['data']:
            df = pd.DataFrame(historical_data['data'], columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            return df
        else:
            print(f"No historical data received: {historical_data}")
            return pd.DataFrame()

    except Exception as e:
        print(f"Error fetching historical data: {e}")
        return pd.DataFrame()