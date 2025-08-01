import requests
import sys
#DISCOVERY_URL = 'http://localhost:5000'
#SERVICE_TO_FIND = 'servicio-api'

def discover():
    res = requests.get(f'{DISCOVERY_URL}/services')
    print('Resultado de descubrimiento:', res.json())

if __name__ == '__main__':
    
    if len(sys.argv) == 3:
        DISCOVERY_URL = sys.argv[1]
        SERVICE_TO_FIND = sys.argv[2]
        discover()
    else:
        print("Uso: python client_discover [DISCOVERY_URL] [SERVICE_TO_FIND]") 
        