from langchain.tools import Tool
from datetime import datetime
import pytz

def get_current_time(timezone: str = "UTC") -> str:
   
    try:
        if timezone.upper() == "LOCAL" or timezone == "":
            # Get local time
            now = datetime.now()
            timezone_name = "Local"
        else:
            # Get time in specified timezone
            tz = pytz.timezone(timezone)
            now = datetime.now(tz)
            timezone_name = timezone
        
        formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
        day_name = now.strftime("%A")
        
        return f"Current time ({timezone_name}): {formatted_time}, {day_name}"
    except Exception as e:
        now = datetime.now(pytz.UTC)
        formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
        return f"Current time (UTC): {formatted_time}"


time_tool = Tool(
    name="Current_Time",
    func=get_current_time,
    description="Useful for getting the current date and time. Input can be empty for local time, or a timezone like 'UTC', 'US/Eastern', 'Asia/Tokyo'."
)

