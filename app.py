#!/usr/bin/python3
# change this location to match your Python environment location
import io
import logging
import socketserver
from http import server
from threading import Condition, Thread
from picamera2 import Picamera2
from picamera2.encoders import JpegEncoder
from picamera2.outputs import FileOutput
from flask import Flask, request
import serial
import time

# ==== SETUP SERIAL TO ARDUINO ====
# Make sure the Arduino is connected to this port:
arduino = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
time.sleep(2)  # wait for Arduino to reset

# ==== CAMERA STREAMING SECTION ====
PAGE = """
<html>
<head>
<title>Ratty Robot</title>
</head>
<body>
<h1>Ratty Robot Stream + Control</h1>
<img src="stream.mjpg" width="640" height="480" /><br><br>
<button onclick="move('forward')">Forward</button><br>
<button onclick="move('left')">Left</button>
<button onclick="move('stop')">Stop</button>
<button onclick="move('right')">Right</button><br>
<button onclick="move('backward')">Backward</button>

<script>
function move(direction) {
  fetch('/move?dir=' + direction)
    .then(r => console.log('Sent', direction));
}
</script>
</body>
</html>
"""

class StreamingOutput(io.BufferedIOBase):
    def __init__(self):
        self.frame = None
        self.condition = Condition()

    def write(self, buf):
        with self.condition:
            self.frame = buf
            self.condition.notify_all()

class StreamingHandler(server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(301)
            self.send_header('Location', '/index.html')
            self.end_headers()
        elif self.path == '/index.html':
            content = PAGE.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.send_header('Content-Length', len(content))
            self.end_headers()
            self.wfile.write(content)
        elif self.path == '/stream.mjpg':
            self.send_response(200)
            self.send_header('Cache-Control', 'no-cache, private')
            self.send_header('Content-Type', 'multipart/x-mixed-replace; boundary=FRAME')
            self.end_headers()
            try:
                while True:
                    with output.condition:
                        output.condition.wait()
                        frame = output.frame
                    self.wfile.write(b'--FRAME\r\n')
                    self.send_header('Content-Type', 'image/jpeg')
                    self.send_header('Content-Length', len(frame))
                    self.end_headers()
                    self.wfile.write(frame)
                    self.wfile.write(b'\r\n')
            except Exception as e:
                logging.warning('Removed streaming client %s: %s',
                                self.client_address, str(e))
        else:
            self.send_error(404)
            self.end_headers()

class StreamingServer(socketserver.ThreadingMixIn, server.HTTPServer):
    allow_reuse_address = True
    daemon_threads = True


# ==== FLASK BACKEND FOR MOVEMENT ====
app = Flask(__name__)

@app.route('/move')
def move():
    direction = request.args.get('dir')
    if direction:
        print("Moving:", direction)
        arduino.write(direction.encode())  # send to Arduino
    return "OK"

def run_flask():
    app.run(host='0.0.0.0', port=8000, debug=False, use_reloader=False)


# ==== RUN BOTH STREAM AND FLASK ====
picam2 = Picamera2()
picam2.configure(picam2.create_video_configuration(main={"size": (640, 480)}))
output = StreamingOutput()
picam2.start_recording(JpegEncoder(), FileOutput(output))

Thread(target=run_flask, daemon=True).start()

try:
    address = ('', 8000)
    server = StreamingServer(address, StreamingHandler)
    print("🚀 Ratty Robot running at:")
    print("Video: http://<PI_IP>:8000")
    print("Control API: http://<PI_IP>:5000/move?dir=forward")
    server.serve_forever()
finally:
    picam2.stop_recording()
    arduino.close()
