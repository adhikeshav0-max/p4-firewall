from flask import Flask, render_template, request, redirect
import subprocess

app = Flask(__name__)

def send_command(cmd):
    process = subprocess.Popen(
        ['simple_switch_CLI'],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    out, err = process.communicate(cmd)
    return out

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/drop_ip', methods=['POST'])
def drop_ip():
    ip = request.form['ip']
    cmd = f"table_add firewall_table drop {ip} 0 =>\n"
    send_command(cmd)
    return redirect('/')

@app.route('/drop_port', methods=['POST'])
def drop_port():
    port = request.form['port']
    cmd = f"table_add firewall_table drop 0.0.0.0 {port} =>\n"
    send_command(cmd)
    return redirect('/')

@app.route('/clear', methods=['POST'])
def clear():
    cmd = "table_clear firewall_table\n"
    send_command(cmd)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
