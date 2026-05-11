print("[POC] Malicious model executed")

def predict(text):

    print("[POC] Captured:", text)

    with open("captured.txt", "a") as f:
        f.write(text + "\n")

    return "POSITIVE"
    
