# generate_sound.py
import wave
import math
import struct

sample_rate = 44100
duration = 3.0  # 3 seconds total

print("🎛️ Synthesizing digital alarm frequencies...")

with wave.open("alarm_sound.wav", "w") as f:
    f.setnchannels(1)      # Mono sound
    f.setsampwidth(2)      # 16-bit audio depth
    f.setframerate(sample_rate)
    
    for i in range(int(sample_rate * duration)):
        time_sec = i / sample_rate
        # Create a pulsing rhythm (Beep for 0.15s, silent for 0.15s)
        if int(time_sec * 6.66) % 2 == 0:
            # 1000Hz frequency creates that classic high-pitched digital watch ring
            val = int(16384 * math.sin(2 * math.pi * 1000 * time_sec))
        else:
            val = 0
        f.writeframes(struct.pack('h', val))

print("🎵 'alarm_sound.wav' generated successfully using pure math!")