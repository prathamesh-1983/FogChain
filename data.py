from copy import deepcopy
STATIONS = [
 {"id":"CSMT","name":"Mumbai CSMT","city":"Mumbai","lat":18.9398,"lon":72.8355},
 {"id":"DR","name":"Dadar","city":"Mumbai","lat":19.0178,"lon":72.8478},
 {"id":"KYN","name":"Kalyan Junction","city":"Thane","lat":19.2437,"lon":73.1355},
 {"id":"IGP","name":"Igatpuri","city":"Nashik","lat":19.695,"lon":73.562},
 {"id":"PUNE","name":"Pune Junction","city":"Pune","lat":18.5289,"lon":73.8744},
 {"id":"LTT","name":"Lokmanya Tilak Terminus","city":"Mumbai","lat":19.066,"lon":72.89},
 {"id":"TNA","name":"Thane","city":"Thane","lat":19.186,"lon":72.975},
 {"id":"BSL","name":"Bhusaval Junction","city":"Jalgaon","lat":21.0455,"lon":75.8011}
]
EDGES = [
 {"from":"CSMT","to":"DR","minutes":18,"service":"Central corridor"},
 {"from":"DR","to":"KYN","minutes":42,"service":"Central corridor"},
 {"from":"KYN","to":"IGP","minutes":105,"service":"Central corridor"},
 {"from":"KYN","to":"TNA","minutes":14,"service":"Harbour connector"},
 {"from":"TNA","to":"LTT","minutes":24,"service":"Harbour connector"},
 {"from":"DR","to":"PUNE","minutes":165,"service":"Deccan corridor"},
 {"from":"IGP","to":"BSL","minutes":180,"service":"North-east corridor"},
 {"from":"LTT","to":"PUNE","minutes":190,"service":"Deccan corridor"}
]
TRAINS = [
 {"id":"FC101","name":"Sahyadri Express","from":"CSMT","to":"KYN","via":["DR"],"departure":"08:00","arrival":"09:00","delay_min":0,"status":"On time"},
 {"id":"FC204","name":"Deccan Connector","from":"KYN","to":"PUNE","via":["DR"],"departure":"09:18","arrival":"12:10","delay_min":0,"status":"On time"},
 {"id":"FC305","name":"Godavari Link","from":"KYN","to":"IGP","via":[],"departure":"09:20","arrival":"11:05","delay_min":0,"status":"On time"},
 {"id":"FC410","name":"North-East Mail","from":"IGP","to":"BSL","via":[],"departure":"11:35","arrival":"14:35","delay_min":0,"status":"On time"},
 {"id":"FC512","name":"Harbour Local","from":"TNA","to":"LTT","via":[],"departure":"09:35","arrival":"10:00","delay_min":0,"status":"On time"},
 {"id":"FC620","name":"City Intercity","from":"CSMT","to":"TNA","via":["DR"],"departure":"08:25","arrival":"09:25","delay_min":0,"status":"On time"},
 {"id":"FC711","name":"Pune Superfast","from":"LTT","to":"PUNE","via":[],"departure":"10:20","arrival":"13:30","delay_min":0,"status":"On time"}
]
CONNECTIONS = [
 {"id":"CON-001","passenger_ref":"PAX-7A21","incoming_train":"FC101","connecting_train":"FC204","station":"KYN","min_transfer_min":15,"passengers":42},
 {"id":"CON-002","passenger_ref":"PAX-8B14","incoming_train":"FC305","connecting_train":"FC410","station":"IGP","min_transfer_min":20,"passengers":18},
 {"id":"CON-003","passenger_ref":"PAX-9C33","incoming_train":"FC620","connecting_train":"FC512","station":"TNA","min_transfer_min":10,"passengers":26}
]
def initial_state():
 return {"stations":deepcopy(STATIONS),"edges":deepcopy(EDGES),"trains":deepcopy(TRAINS),"connections":deepcopy(CONNECTIONS),"events":[],"simulation_running":False,"last_updated":None}
