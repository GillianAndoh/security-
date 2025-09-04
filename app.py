from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Global states
system_armed = False
alarm_active = False


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/toggle_system', methods=['POST'])
def toggle_system():
    global system_armed
    system_armed = not system_armed
    return jsonify({"system_armed": system_armed})


@app.route('/silence_alarm', methods=['POST'])
def silence_alarm():
    global alarm_active
    alarm_active = False
    return jsonify({"alarm_active": alarm_active})


@app.route('/status')
def status():
    return jsonify({
        "system_armed": system_armed,
        "alarm_active": alarm_active
    })


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
