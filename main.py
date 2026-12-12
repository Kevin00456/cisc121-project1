"""Arc Lab. Run this file to open the simulator in a local browser."""
import json
import math
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

G = 9.81
RELEASE = 2.0
RIM = 3.05
RADIUS = 0.12
CLEARANCE = 0.23 - RADIUS


def simulate(angle, speed, distance):
    """Return sampled positions for drawing and an exact rim crossing for scoring."""
    if not (25 <= angle <= 75 and 5 <= speed <= 11 and 2 <= distance <= 8):
        raise ValueError("Settings outside slider range")
    radians = math.radians(angle)
    vx = speed * math.cos(radians)
    vy = speed * math.sin(radians)
    peak = RELEASE + vy ** 2 / (2 * G)
    # Solve height(t) = ball radius to find first floor contact.
    duration = (vy + math.sqrt(vy ** 2 + 2 * G * (RELEASE - RADIUS))) / G
    path = []
    for step in range(121):
        t = step * duration / 120
        path.append([vx * t, RELEASE + vy * t - G * t ** 2 / 2])

    made = False
    if peak <= RIM:
        result = "Too low"
        hint = "Increase the angle or speed to reach rim height."
    else:
        # The positive root gives the crossing on the way down.
        crossing = (vy + math.sqrt(2 * G * (peak - RIM))) / G
        error = vx * crossing - distance
        made = abs(error) <= CLEARANCE
        if made:
            result = "Basket!"
            hint = "The ball crossed within 11 cm of the centre on its way down."
        else:
            result = "Short" if error < 0 else "Long"
            change = "Increase" if error < 0 else "Reduce"
            hint = f"{abs(error):.2f} m from centre at rim height. {change} launch speed."
    return dict(path=path, made=made, result=result, hint=hint, peak=peak,
                duration=duration, vx=vx, vy=vy)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            data = Path(__file__).with_name("court.html").read_bytes()
            kind = "text/html"
        elif url.path == "/shot":
            params = parse_qs(url.query)
            try:
                settings = [float(params[key][0]) for key in ("angle", "speed", "distance")]
                data = json.dumps(simulate(*settings)).encode()
            except (KeyError, ValueError):
                self.send_error(400)
                return
            kind = "application/json"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        address = f"http://127.0.0.1:{server.server_port}/"
        print("Open", address, "in your browser. Press Ctrl+C to stop.", flush=True)
        webbrowser.open(address)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
