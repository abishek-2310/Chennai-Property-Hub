import os
from flask import Flask, jsonify, send_from_directory
from dotenv import load_dotenv
import requests
load_dotenv()
app=Flask(__name__,static_folder='static',static_url_path='/assets')
@app.get('/')
def home(): return send_from_directory(app.static_folder,'index.html')
@app.get('/manifest.json')
def manifest(): return send_from_directory(app.static_folder,'manifest.json')
@app.get('/icon192.png')
def icon192(): return send_from_directory(app.static_folder,'icon192.png')
@app.get('/icon512.png')
def icon512(): return send_from_directory(app.static_folder,'icon512.png')
@app.get('/sw.js')
def sw(): return app.response_class("self.addEventListener('fetch',()=>{});",mimetype='application/javascript')
@app.get('/api/properties')
def properties():
    try:
        r=requests.get(os.environ['SUPABASE_URL'].rstrip('/')+'/rest/v1/properties',headers={'apikey':os.environ['SUPABASE_PUBLISHABLE_KEY']},params={'select':'id,title,location,property_type,listing_type,price','status':'eq.Approved','order':'created_at.desc','limit':100},timeout=12)
        r.raise_for_status()
        return jsonify(r.json())
    except (requests.RequestException,KeyError,ValueError):
        return jsonify(error='Database connection failed. Check configuration and permissions.'),502
@app.get('/api/auth-config')
def auth_config():
    return jsonify(
        url=os.environ['SUPABASE_URL'],
        key=os.environ['SUPABASE_PUBLISHABLE_KEY']
    )
if __name__=='__main__': app.run(port=5000)
