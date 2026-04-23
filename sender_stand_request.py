import configuration
import requests
import data

def post_new_user(body):
    # print('body en sender_stand:',body)
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,  # inserta la dirección URL completa
                         json=body,  # inserta el cuerpo de solicitud
                         headers=data.headers)  # inserta los encabezados

response = post_new_user(data.user_body)

def post_new_kit(body):
    # kit_header = {'Authorization':'Bearer ' + response.json()['access_token']}
    # print(kit_header)
    return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                         json=body,
                         headers={"Content-Type": "application/json", "Authorization": f"Bearer {response.json()['authToken']}"})

post_new_kit("KitDePrueba")