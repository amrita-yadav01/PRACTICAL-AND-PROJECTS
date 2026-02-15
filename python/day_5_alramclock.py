from playsound import playsound
import time
CLEAR="\033[2J"
CLEAR_AND_RETURN="\033[H"

#time_elapsed=0
def alarm(seconds):
    time_elapsed=0
    print(CLEAR)
    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed+=1

        time_left=seconds-time_elapsed
        minute_left=time_left//60
        seconds_left=time_left%60
        #total_seconds=minute_left*60+seconds_left
        print(f"{CLEAR_AND_RETURN}Alaram will sound in {minute_left:02d}:{seconds_left:02d}")
    playsound(r"f:\amrita\python\Alarm.mp3")

minutes=int(input("how many minute to wait: "))
second=int(input("how many second to wait: "))
total_seconds=minutes*60+second
alarm(total_seconds)



