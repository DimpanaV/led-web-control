from flask import Flask
from gpiozero import LED

app = Flask(__name__)

# GPIO Mapping
# Physical Pin 11 = GPIO17
# Physical Pin 13 = GPIO27
led1 = LED(17)
led2 = LED(27)

@app.route("/")
def home():
    return '''
    <h1>Two LED Control</h1>

    <h3>LED 1 (Pin 11)</h3>
    <a href="/led1_on"><button>ON</button></a>
    <a href="/led1_off"><button>OFF</button></a>

    <h3>LED 2 (Pin 13)</h3>
    <a href="/led2_on"><button>ON</button></a>
    <a href="/led2_off"><button>OFF</button></a>

    <h3>Both LEDs</h3>
    <a href="/both_on"><button>ON Both</button></a>
    <a href="/both_off"><button>OFF Both</button></a>
    '''

@app.route("/led1_on")
def led1_on():
    led1.on()
    return '<h2>LED 1 ON</h2><a href="/">Back</a>'

@app.route("/led1_off")
def led1_off():
    led1.off()
    return '<h2>LED 1 OFF</h2><a href="/">Back</a>'

@app.route("/led2_on")
def led2_on():
    led2.on()
    return '<h2>LED 2 ON</h2><a href="/">Back</a>'

@app.route("/led2_off")
def led2_off():
    led2.off()
    return '<h2>LED 2 OFF</h2><a href="/">Back</a>'

@app.route("/both_on")
def both_on():
    led1.on()
    led2.on()
    return '<h2>Both LEDs ON</h2><a href="/">Back</a>'

@app.route("/both_off")
def both_off():
    led1.off()
    led2.off()
    return '<h2>Both LEDs OFF</h2><a href="/">Back</a>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
