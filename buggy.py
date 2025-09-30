def buggy_function(roadshow: str = "Accra", name: str) -> str:
    if roadshow == "Accra":
        return "Hello, " + name + ", " - "welcome to the Google Cloud Roadshow, Accra!" 
    else:
        return "This isn't Accra!"
    
if __name__ == "__main__":
    location = "Accra"
    print(buggy_functon(name = "John", roadshow = location))