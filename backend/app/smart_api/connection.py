from SmartApi import SmartConnect
from app.config import settings

def get_smart_api_session():
    try:
        obj = SmartConnect(api_key=settings.API_KEY)
        data = obj.generateSession(settings.USER_NAME, settings.PASSWORD)
        if data['status'] and data['data']['jwtToken']:
            return obj
        else:
            # Log the error
            print(f"Failed to generate session: {data}")
            return None
    except Exception as e:
        print(f"Error connecting to SmartAPI: {e}")
        return None