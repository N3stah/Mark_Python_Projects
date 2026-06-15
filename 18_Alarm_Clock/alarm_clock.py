# Bro Code Python Full Course — Project: Alarm Clock
import time
import datetime
import os
import pygame

def set_alarm(alarm_time):
    print(f"⏰ Alarm set successfully for: {alarm_time}")
    sound_file = "alarm_sound.wav"
    is_running = True

    while is_running:
        # Fetch current system time string every second
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"Current System Time: {current_time}", end="\r")

        # Check if system time matches target time precisely
        if current_time == alarm_time:
            print("\n🚨 WAKE UP! ALARM TRIGGERED! 🚨")
            
            if os.path.exists(sound_file):
                pygame.mixer.init()
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play()

                # Keep thread alive while the synthesizer plays out the wave data
                while pygame.mixer.music.get_busy():
                    time.sleep(1)
            else:
                print(f"⚠️ Sound asset '{sound_file}' missing.")
                
            is_running = False

        time.sleep(1)

def main():
    print("--- Python Command Line Alarm Clock ---")
    target_time = input("Enter alarm time (Format HH:MM:SS): ").strip()
    set_alarm(target_time)

if __name__ == "__main__":
    main()