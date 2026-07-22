#start here
import datetime
from gtts import gTTS
import os
from playsound3 import playsound
import webbrowser
import time
import wikipedia
b="bye exit quit "
def greet_user():
    hour = datetime.datetime.now().hour
    if 6 <= hour < 12:
        return "Good morning!How can I Help You"
    elif 12 <= hour < 18:
        return "Good Afternoon!How can I Help You"
    else:
        return "Good Evening!Ready to work"
print(greet_user())  
g=greet_user()
s=gTTS(text=g,lang="en",slow=True)
s.save("voice.mp3")
playsound("voice.mp3")
d=input("Enter command")
d1=d.lower()
if ("date" in d1) or ("time" in d1):
    date=datetime.datetime.now()
    print(date)
elif "open" in d1:
    # Websites
    sites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "facebook": "https://www.facebook.com",
        "instagram": "https://www.instagram.com"
        
    }
    # Internal apps
    internal = {
        "notepad": "C:\\Windows\\System32\\notepad.exe",
        "calculator": "C:\\Windows\\System32\\calc.exe",
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "word": "C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE"
    }

    # Open website
    for site in sites:
        if site in d1:
            n = f"Opening {site}"
            k = gTTS(text=n, lang="en", slow=True)
            k.save("voice.mp3")
            playsound("voice.mp3")
            webbrowser.open(sites[site])
            break

    # Open internal apps
    
    for app in internal:
        if app in d1:
            n = f"Opening {app}"
            k = gTTS(text=n, lang="en", slow=True)
            k.save("voice.mp3")
            playsound("voice.mp3")
            os.startfile(internal[app])
            break
elif "remind" in d1:
    reminder=input("enter what you want remind ,again")
    time_input=input("enter time for reminder (HH:MM:SS): ")
    h, m, s=map(int,time_input.split(":"))
    now=datetime.datetime.now()
    target_time=now.replace(hour=h,minute=m,second=s,microsecond=0)
    if target_time<now:
        target_time += datetime.timedelta(days=1)
        diff_seconds=(target_time-now).total_seconds()
        print(f"Remaind set for {target_time}.waiting.....")
        time.sleep(diff_seconds)
        print(f"Remainder: {reminder}")
        tts=gTTS(text=reminder,lang="en",slow=False)
        tts.save("remainder.mp3")
        playsound("reminder.mp3")
elif d1 in b:
    print("Good Bye! Have a Nice Day")
else:
    a=input("if you want your answer with sound or not ,say yes or no")
    if a == "yes":
        v=wikipedia.summary(d1,sentences=5)
        print(v)
        c=gTTS(text=v,lang="en",slow=True)
        c.save("voice.mp3")
        playsound("voice.mp3")
    else:
        v=wikipedia.summary(d1,sentences=5)
        print(v)