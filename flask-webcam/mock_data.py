data = {"message": "Hello from Flask API!"}
def got_details(name: str, age: [int]) -> bool:
    if(name == 'doe' and age[1] > 18):
        return True
    return False