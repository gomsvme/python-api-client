import requests

class CustomerClient:
    def __init__(self):
        self.base_url="https://jsonplaceholder.typicode.com"

    #def get_customers(self): #customer_id
    def create_customer(self,customer_data):
        url=f"{self.base_url}/users" #{customer_id}
        #response=requests.get(url,timeout=10)
        response=requests.post(url, json=customer_data,timeout=10)
        response.raise_for_status()
        return response.json()
client = CustomerClient()
new_customer = {
    "name": "Anu",
    "username": "anu123",
    "email": "anu@example.com"
}

result = client.create_customer(new_customer)
print("Created Customer:")
print(result)

#customers=client.get_customers()
#print(customers)