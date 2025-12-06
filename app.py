from flask import Flask, render_template, jsonify, request
from dhcp_simulator import DHCPServer
from datetime import timedelta

app = Flask(__name__)
dhcp = DHCPServer(start_ip='192.168.1.100', end_ip='192.168.1.150', lease_seconds=300)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/api/request', methods=['POST'])
def request_ip():
    data = request.json or {}
    mac = data.get('mac')
    hostname = data.get('hostname','unknown-host')
    if not mac:
        return jsonify({'success': False, 'error': 'MAC address required'}), 400
    lease = dhcp.request_lease(mac, hostname)
    return jsonify({'success': True, 'lease': lease})

@app.route('/api/release', methods=['POST'])
def release_ip():
    data = request.json or {}
    mac = data.get('mac')
    if not mac:
        return jsonify({'success': False, 'error': 'MAC address required'}), 400
    ok = dhcp.release_lease(mac)
    return jsonify({'success': ok})

@app.route('/api/leases', methods=['GET'])
def leases():
    return jsonify(dhcp.get_leases())

if __name__ == '__main__':
    app.run(debug=True)
