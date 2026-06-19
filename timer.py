import time


def focus_timer(minutes):
    seconds = minutes * 60
    print(f"Focus timer started: {minutes} minutes")

    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        print(f"\r{mins:02d}:{secs:02d}", end="")
        time.sleep(1)
        seconds -= 1

    print("\nTime's up! Take a break.")


if __name__ == "__main__":
    focus_timer(25)
