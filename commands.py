import subprocess
from servers import primary as server
def install(package):
    downloadExitcode = subprocess.call(["wget", "--spider", f"{server}{package}.deb"])
    if downloadExitcode != 0:
        print(f"osdpi: Package {server}{package}.deb not found.")
        return 1
    else:
        try: subprocess.call(["wget", f"{server}{package}.deb"])
        except: 
            print(f"osdpi: Failed to download {server}{package}.deb")
            return 2
        try: subprocess.call(["sudo", "dpkg", "-i", f"/tmp/osdpi/{package}.deb"])
        except: 
            print(f"osdpi: Failed to install {server}{package}.deb")
            return 3