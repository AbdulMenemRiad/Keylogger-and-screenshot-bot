import subprocess
import time

print("Starting Telemetry Services...")

# Spawn the keylogger and the unified bot
p_keys = subprocess.Popen(['python', 'k.py'])
p_bot = subprocess.Popen(['python', 'bot.py'])

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nTerminating processes...")
    p_keys.terminate()
    p_bot.terminate()
    print("Clean exit.")