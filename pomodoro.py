import time

print("⏳ Welcome to the Pomodoro Timer")

minutes = int(input("Enter Time in Minutes: "))
sec = minutes * 60

while sec > 0:

    minutes = sec // 60
    secs = sec % 60
    clock = f"{minutes:02d}:{secs:02d}"
    print(f"\rRemaining Time: {clock}", end="")
    sec -= 1

    time.sleep(1)

print("\n⏰ Time is finished!")