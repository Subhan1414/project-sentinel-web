# run.py
from app import app

if __name__ == '__main__':
    print("Starting Project Sentinel Web...")
    print("Available routes:")
    for rule in app.url_map.iter_rules():
        print(f"  {rule.rule} -> {rule.endpoint}")
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)