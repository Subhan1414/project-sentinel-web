# run_public.py
import os
import subprocess
import time
from app import app
import threading

def run_ngrok():
    # Start ngrok tunnel
    subprocess.run(['ngrok', 'http', '5000'], capture_output=True)

# Start ngrok in a separate thread
ngrok_thread = threading.Thread(target=run_ngrok)
ngrok_thread.daemon = True
ngrok_thread.start()

# Give ngrok a second to start
time.sleep(2)

print("🌐 Ngrok tunnel started! Check http://localhost:4040 for your public URL")
print("📋 Look for the 'Forwarding' URL on the ngrok status page")

# Run your app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)