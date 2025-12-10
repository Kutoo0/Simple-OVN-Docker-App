from flask import Flask, jsonify, render_template_string
import socket
import time
import psycopg2
import os

app = Flask(__name__)
# Database connection function
def get_db_connection():
    conn = psycopg2.connect(
        host='ovn-db',
        database='ovndb',
        user='ovnuser',
        password='ovnpass'
    )
    return conn

@app.route('/')
def home():
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>My First OVN Docker App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 40px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                min-height: 100vh;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: rgba(255, 255, 255, 0.1);
                padding: 30px;
                border-radius: 10px;
                backdrop-filter: blur(10px);
            }
            h1 {
                color: white;
                text-align: center;
                font-size: 2.5em;
            }
            .box {
                background: rgba(255, 255, 255, 0.2);
                padding: 20px;
                margin: 20px 0;
                border-radius: 8px;
                border-left: 5px solid #4CAF50;
            }
            .command {
                background: rgba(0, 0, 0, 0.3);
                padding: 10px;
                border-radius: 5px;
                font-family: Consolas, monospace;
                margin: 10px 0;
            }
            .success {
                color: #4CAF50;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 My First OVN Docker App</h1>
            
            <div class="box">
                <h2>✅ Congratulations!</h2>
                <p>You successfully created a Docker application with OVN concepts!</p>
                <p>Running on: <span class="success">Docker Desktop for Windows</span></p>
            </div>
            
            <div class="box">
                <h2>📊 System Info</h2>
                <p><strong>Hostname:</strong> {{ hostname }}</p>
                <p><strong>Current Time:</strong> {{ time }}</p>
                <p><strong>Database Status:</strong> {{ db_status }}</p>
                <p><strong>Containers Running:</strong> 4</p>
            </div>
            
            <div class="box">
                <h2>🔗 Test Commands (Run in PowerShell)</h2>
                
                <div class="command">
                    # List all containers<br>
                    docker ps
                </div>
                
                <div class="command">
                    # Access client1 container<br>
                    docker exec -it client1 sh
                </div>
                
                <div class="command">
                    # From inside client1, ping client2<br>
                    ping client2
                </div>
                
                <div class="command">
                    # View app logs<br>
                    docker logs ovn-web-interface
                </div>
            </div>
            
            <div class="box">
                <h2>🌐 API Endpoints</h2>
                <p><a href="/api/status" style="color: #4CAF50;">/api/status</a> - Check application status</p>
                <p><a href="/api/containers" style="color: #4CAF50;">/api/containers</a> - List simulated containers</p>
                <p><a href="/api/networks" style="color: #4CAF50;">/api/networks</a> - List network info</p>
            </div>
            
            <div class="box">
                <h2>📚 What You've Built</h2>
                <ul>
                    <li>Multi-container Docker application</li>
                    <li>Web interface with Flask</li>
                    <li>PostgreSQL database</li>
                    <li>Container networking</li>
                    <li>REST API endpoints</li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    '''
     # Get current info
    hostname = socket.gethostname()
    current_time = time.strftime("%Y-%m-%d %H:%M:%S")
    # Try to connect to database
    db_status = "Connected ✅" if test_db_connection() else "Not connected"
    
    return render_template_string(html, 
                                  hostname=hostname, 
                                  time=current_time,
                                  db_status=db_status)
@app.route('/api/status')
def status():
    return jsonify({
        "status": "running",
        "service": "ovn-simulator",
        "platform": "docker-desktop-windows",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "containers": ["ovn-web-interface", "ovn-database", "client1", "client2"]
    })
@app.route('/api/containers')
def containers():
    return jsonify([
        {"name": "ovn-web-interface", "type": "web-app", "port": 5000},
        {"name": "ovn-database", "type": "postgres", "port": 5432},
        {"name": "client1", "type": "alpine-test", "ip": "10.5.0.4"},
        {"name": "client2", "type": "alpine-test", "ip": "10.5.0.5"}
    ])
@app.route('/api/networks')
def networks():
    return jsonify({
        "network": "ovn-net",
        "subnet": "10.5.0.0/16",
        "driver": "bridge",
        "containers": 4
    })
def test_db_connection():
    try:
        conn = get_db_connection()
        conn.close()
        return True
    except:
        return False
if __name__ == '__main__':
    print("=" * 50)
    print("Starting My First OVN Docker Application...")
    print("Web Interface: http://localhost:8080")
    print("API Status: http://localhost:8080/api/status")
    print("=" * 50)

    app.run(host='0.0.0.0', port=5000, debug=True)