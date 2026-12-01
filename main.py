
import requests


class CustomerClient:

    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"

    # 1. GET - Retrieve customer details
    def get_customer(self, customer_id):

        url = f"{self.base_url}/users/{customer_id}"

        response = requests.get(url, timeout=10)

        response.raise_for_status()

        return response.json()

    # 2. POST - Create a new customer
    def create_customer(self, customer_data):

        url = f"{self.base_url}/users"

        response = requests.post(
            url,
            json=customer_data,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    # 3. PUT - Update the entire customer record
    def update_customer(self, customer_id, customer_data):

        url = f"{self.base_url}/users/{customer_id}"

        response = requests.put(
            url,
            json=customer_data,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    # 4. PATCH - Update selected customer information
    def patch_customer(self, customer_id, customer_data):

        url = f"{self.base_url}/users/{customer_id}"

        response = requests.patch(
            url,
            json=customer_data,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    # 5. DELETE - Delete a customer
    def delete_customer(self, customer_id):

        url = f"{self.base_url}/users/{customer_id}"

        response = requests.delete(
            url,
            timeout=10
        )

        response.raise_for_status()

        return response.status_code


# Main program
client = CustomerClient()

try:

    # GET
    customer = client.get_customer(2)
    print("\nGET - Customer Details:")
    print(customer)

    # POST
    new_customer = {
        "name": "John Bosco",
        "username": "john",
        "email": "john@example.com"
    }

    created = client.create_customer(new_customer)
    print("\nPOST - Created Customer:")
    print(created)

    # PUT
    updated_customer = {
        "name": "John Bosco",
        "username": "john_updated",
        "email": "johnnew@example.com"
    }

    updated = client.update_customer(2, updated_customer)
    print("\nPUT - Updated Customer:")
    print(updated)

    # PATCH
    changed_data = {
        "email": "johnpatch@example.com"
    }

    patched = client.patch_customer(2, changed_data)
    print("\nPATCH - Partially Updated Customer:")
    print(patched)

    # DELETE
    deleted = client.delete_customer(2)
    print("\nDELETE - Status Code:")
    print(deleted)

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.ConnectionError:
    print("Unable to connect to the server.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)
