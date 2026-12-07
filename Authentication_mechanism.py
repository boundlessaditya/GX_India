def internet_connectivity():
    import subprocess
    result = subprocess.run(
        ["ping", "8.8.8.8", "-n", "4"],
        capture_output=True,
        text=True
    )
    return result.returncode

def password_fetch():
    connectivity = internet_connectivity()
    if connectivity == 0:
        try:
            import requests
            url = "https://raw.githubusercontent.com/boundlessaditya/GX_India/main/license.txt"
            response = requests.get(url)
            if response.status_code != 200:
                print("Authentication Sever not found!!")
                return None
            return response.text
        except Exception as e:
            print("GitHub error ",e)
            return None
    else:
        print("Internet is not connected!!")
        return None

def authentication(license):
    password = password_fetch()
    if password == None:
        return None
    if license == password:
        print("Authentication successfull!!")
        return 0
    else:
        print("License expired contact Aditya!!")
        print("Your license : ", license)
        return 1

def extract_license():
    try:
        file = open("license.txt")
        code = authentication(str(file.read()))
    except Exception as e:
        print(e)
        code = None
    if code == None:
        return
    while code == 1:
        license = input("Enter license : ")
        with open("license.txt", "w") as f:
            f.write(str(license))
        code = authentication(license)
        
def main():
    extract_license()

main()