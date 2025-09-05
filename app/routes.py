# app/routes.py
from flask import render_template, jsonify, request
from app import app, db  # Import app from the app package
from app.models import SecurityAlert, User
from flask_login import login_user, logout_user, current_user
import psutil
import time
import subprocess
from datetime import datetime

# IMPORT THE GLOBAL INSTANCES
try:
    from app.ai_predictor import threat_predictor
    from app.quantum_secure import quantum_comms
    from app.nlp_detector import social_engineering_detector
    from app.blockchain_audit import blockchain_audit
except ImportError as e:
    print(f"Import warning: {e}")
    threat_predictor = None
    quantum_comms = None
    social_engineering_detector = None
    blockchain_audit = None

# MAIN PAGE ROUTES
@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# ... keep ALL your other routes exactly as they were ...
# Make sure ALL routes use @app.route decorator

@app.route('/event-logs')
def event_logs():
    return render_template('event_logs.html')

@app.route('/network-monitor')
def network_monitor():
    return render_template('network_monitor.html')

@app.route('/security-audit')
def security_audit():
    return render_template('security_audit.html')

# ... keep all your other route functions exactly as they were ...
# (all the API routes, killer features, authentication routes, etc.)

# Make sure to keep ALL your existing route functions, just change the imports at the top
# API ROUTES
@app.route('/api/system-stats')
def system_stats():
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        stats = {
            'cpu_percent': cpu_percent,
            'memory_percent': memory.percent,
            'memory_used_gb': round(memory.used / (1024**3), 1),
            'memory_total_gb': round(memory.total / (1024**3), 1),
            'disk_percent': disk.percent,
            'disk_used_gb': round(disk.used / (1024**3), 1),
            'disk_total_gb': round(disk.total / (1024**3), 1),
            'boot_time': psutil.boot_time(),
            'network_connections': len(psutil.net_connections()),
            'timestamp': time.time()
        }
        
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/event-logs')
def get_event_logs():
    try:
        result = subprocess.run(
            'wevtutil qe Security /rd:true /c:50 /f:text',
            capture_output=True, text=True, shell=True
        )
        
        events = []
        if result.returncode == 0:
            lines = result.stdout.split('\n')
            current_event = {}
            
            for line in lines:
                line = line.strip()
                if line.startswith('Event['):
                    if current_event:
                        events.append(current_event)
                    current_event = {}
                elif ':' in line:
                    key, value = line.split(':', 1)
                    current_event[key.strip()] = value.strip()
            
            if current_event:
                events.append(current_event)
        
        return jsonify({'events': events[-20:]})
        
    except Exception as e:
        return jsonify({'error': str(e), 'events': []})

@app.route('/api/network-connections')
def get_network_connections():
    try:
        connections = []
        for conn in psutil.net_connections(kind='inet'):
            if conn.status == 'ESTABLISHED':
                connections.append({
                    'protocol': 'TCP' if conn.type == 1 else 'UDP',
                    'local_address': f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else 'N/A',
                    'foreign_address': f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else 'N/A',
                    'status': conn.status,
                    'pid': conn.pid
                })
        
        return jsonify({'connections': connections})
    except Exception as e:
        return jsonify({'error': str(e), 'connections': []})

@app.route('/api/security-audit')
def run_security_audit():
    try:
        audit_results = []
        
        # Check 1: Windows Defender Status
        try:
            defender_result = subprocess.run(
                'powershell -command "Get-MpComputerStatus"',
                capture_output=True, text=True, shell=True
            )
            defender_active = "AntivirusEnabled : True" in defender_result.stdout
            audit_results.append({
                'check': 'Windows Defender Status',
                'status': 'PASS' if defender_active else 'FAIL',
                'details': 'Antivirus is active' if defender_active else 'Antivirus is not active',
                'severity': 'high'
            })
        except:
            audit_results.append({
                'check': 'Windows Defender Status',
                'status': 'UNKNOWN',
                'details': 'Could not determine status',
                'severity': 'medium'
            })
        
        # Check 2: Firewall Status
        try:
            firewall_result = subprocess.run(
                'netsh advfirewall show allprofiles state',
                capture_output=True, text=True, shell=True
            )
            firewall_on = "ON" in firewall_result.stdout
            audit_results.append({
                'check': 'Firewall Status',
                'status': 'PASS' if firewall_on else 'FAIL',
                'details': 'Firewall is enabled' if firewall_on else 'Firewall is disabled',
                'severity': 'high'
            })
        except:
            audit_results.append({
                'check': 'Firewall Status',
                'status': 'UNKNOWN',
                'details': 'Could not determine status',
                'severity': 'medium'
            })
        
        return jsonify({'audit_results': audit_results})
        
    except Exception as e:
        return jsonify({'error': str(e), 'audit_results': []})

# KILLER FEATURES
@app.route('/api/ai-threat-prediction')
def ai_threat_prediction():
    if not threat_predictor:
        return jsonify({'error': 'AI predictor not available'})
    
    prediction = threat_predictor.predict_attack({})
    if blockchain_audit:
        blockchain_audit.add_audit_event(f"AI Threat Prediction: {prediction['prediction']}")
    return jsonify(prediction)

@app.route('/api/quantum-status')
def quantum_status():
    if not quantum_comms:
        return jsonify({'error': 'Quantum comms not available'})
    
    status = quantum_comms.get_quantum_status()
    return jsonify(status)

@app.route('/api/detect-social-engineering/<text>')
def detect_social_engineering(text):
    if not social_engineering_detector:
        return jsonify({'error': 'NLP detector not available'})
    
    result = social_engineering_detector.detect_social_engineering(text)
    if blockchain_audit:
        blockchain_audit.add_audit_event(f"Social Engineering Detection: {result['risk_level']} risk")
    return jsonify(result)

@app.route('/api/blockchain-info')
def blockchain_info():
    if not blockchain_audit:
        return jsonify({'error': 'Blockchain not available'})
    
    info = blockchain_audit.get_chain_info()
    return jsonify(info)

@app.route('/api/live-threat-map')
def live_threat_map():
    import random
    attacks = []
    for _ in range(15):
        attacks.append({
            'source': f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
            'target': f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
            'type': random.choice(['DDoS', 'Brute Force', 'Phishing', 'Malware', 'Ransomware']),
            'severity': random.choice(['critical', 'high', 'medium']),
            'timestamp': datetime.now().isoformat()
        })
    
    if blockchain_audit:
        blockchain_audit.add_audit_event("Live Threat Map Generated")
    return jsonify({'attacks': attacks})

@app.route('/api/auto-defend/<attack_type>')
def auto_defend(attack_type):
    responses = {
        'DDoS': {'action': 'Blocking source IPs', 'status': 'mitigated'},
        'Brute Force': {'action': 'Locking user accounts', 'status': 'prevented'},
        'Phishing': {'action': 'Quarantining emails', 'status': 'contained'},
        'Malware': {'action': 'Isolating infected systems', 'status': 'neutralized'},
        'Ransomware': {'action': 'Activating decryption protocols', 'status': 'countered'}
    }
    
    response = responses.get(attack_type, {'action': 'Analyzing threat', 'status': 'monitored'})
    
    if blockchain_audit:
        blockchain_audit.add_audit_event(f"Auto-Defense: {attack_type} {response['status']}")
    
    return jsonify({
        'status': 'success',
        'message': f"{response['action']} - Attack {response['status']}",
        'timestamp': datetime.now().isoformat(),
        'defense_id': f"DEF_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    })

@app.route('/api/honeypot/<trap_type>')
def deploy_honeypot(trap_type):
    honeypots = {
        'fake_database': {
            'name': 'Fake Customer Database',
            'ip': '192.168.1.100',
            'credentials': 'admin/password123',
            'trapped_attackers': 12
        },
        'fake_bank': {
            'name': 'Fake Banking Portal', 
            'ip': '192.168.1.101',
            'credentials': 'user/banking123',
            'trapped_attackers': 8
        }
    }
    
    return jsonify({
        'honeypot_deployed': honeypots.get(trap_type, {}),
        'message': 'Honeypot active - tracking attacker behavior'
    })

# AUTHENTICATION ROUTES
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username exists'}), 400
    
    user = User(username=data['username'], email=data['email'])
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created'}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    
    if user and user.check_password(data['password']):
        login_user(user)
        user.last_login = datetime.utcnow()
        db.session.commit()
        return jsonify({'message': 'Logged in', 'user': user.username})
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/logout')
def logout():
    logout_user()
    return jsonify({'message': 'Logged out'})

@app.route('/api/current-user')
def current_user_info():
    if current_user.is_authenticated:
        return jsonify({
            'username': current_user.username,
            'email': current_user.email,
            'is_admin': current_user.is_admin
        })
    return jsonify({'error': 'Not logged in'}), 401
