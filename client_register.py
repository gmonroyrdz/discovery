import requests
import time
import sys
#NAME = 'servicio-api'
#IP = '172.18.49.118'
#DISCOVERY_URL = 'http://localhost:5000'

def register():
    res = requests.post(f'{DISCOVERY_URL}/register',json={'name':NAME,'ip':IP})
    print('Registrado:', res.json())

def heartbeat():
    res = requests.post(f'{DISCOVERY_URL}/heartbeat',json={'name':NAME})
    print('Heartbeat:',res.json())

if __name__ == '__main__':
    NAME = sys.argv[1]
    IP = sys.argv[2]
    DISCOVERY_URL = sys.argv[3]
        
    register()
    while True:
        heartbeat()
        time.sleep(5)