import pandas as pd

def simple_trading_strategy(historical_data: pd.DataFrame):
    """
    A simple trading strategy based on price and volume.

    :param historical_data: A pandas DataFrame with columns like 'timestamp', 'open', 'high', 'low', 'close', 'volume'.
    :return: A signal to 'BUY', 'SELL', or 'HOLD'.
    """
    if historical_data.empty:
        return "HOLD"

    latest_data = historical_data.iloc[-1]

    # Example logic: Buy if the closing price is higher than the opening price (a green candle)
    # and the volume is above a certain threshold (e.g., average volume).

    average_volume = historical_data['volume'].mean()

    if latest_data['close'] > latest_data['open'] and latest_data['volume'] > average_volume:
        return "BUY"

    # Example logic: Sell if the closing price is lower than the opening price (a red candle)
    # and the volume is above average.

    if latest_data['close'] < latest_data['open'] and latest_data['volume'] > average_volume:
        return "SELL"

    return "HOLD"