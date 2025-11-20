def buggy_function(name: str, roadshow: str = "Accra") -> str:
    if roadshow == "Accra":
        return "Hello, " + name + ", " + "welcome to the Google Cloud Roadshow, Accra!"
    else:
        return "This isn't Accra!"
    
if __name__ == "__main__":
    location = "Accra"
    print(buggy_function(name = "John", roadshow = location))
