import subprocess
import os
from .servers import primary as server
from .Version import Version
import pickle

_HERE = os.path.dirname(os.path.abspath(__file__))
_INSTALLED_PKL = os.path.join(_HERE, "installed.pkl")
def install(package):
    try: 
        print(f"osdpi: Downloading {server}{package}.deb")
        subprocess.call(["wget", "--tries=1", '--user-agent="Mozilla/5.0"', "-P", "/tmp/osdpi", f"{server}{package}.deb"])
    except:
        print(f"osdpi: Failed to download {server}{package}.deb")
        return 1
    try:
        print(f"osdpi: Installing {package}.deb") 
        subprocess.call(["dpkg", "-i", f"/tmp/osdpi/{package}.deb"])
    except:
        print(f"osdpi: Failed to install {server}{package}.deb")
        return 1
    try:
        print(f"osdpi: Adding {package} to installed.pkl...")
        with open(_INSTALLED_PKL, "rb") as f:
            installed = pickle.load(f)
        installed.append(package)
        with open(_INSTALLED_PKL, "wb") as f:
            pickle.dump(installed, f)
        
    except:
        print(f"osdpi: Failed to add package to installed.pkl")
        return 1
    try: 
        print(f"osdpi: Cleaning up temporary files...")
        subprocess.call(["rm", "-rf", f"/tmp/osdpi/"])
    except:
        print(f"osdpi: Failed to clean up temporary files...")
        return 1
    
    print(f"osdpi: Successfully installed {package}.deb")
def remove(package):
    try:
        print(f"osdpi: consulting if it's possible...")
        with open(_INSTALLED_PKL, "rb") as f:
            installed = pickle.load(f)
        if package not in installed:
            print(f"osdpi: {package} is not installed")
            return 1
    except:
        print(f"osdpi: Failed to consult installed.pkl")
        return 1
    try: 
        print(f"osdpi: Removing {package}")
        with open(_INSTALLED_PKL, "rb") as f:
            installed = pickle.load(f)
        installed.remove(package)
        with open(_INSTALLED_PKL, "wb") as f:
            pickle.dump(installed, f)
        subprocess.call(["dpkg", "-r", package])
    except:
        print(f"osdpi: Failed to remove {package}")
        return 1
    
    print(f"osdpi: Successfully removed {package}")
def version(voidarg):
    print(f"osdpi {Version.version}")
def cleanup(voidarg):
    try: 
        print(f"osdpi: Cleaning up temporary files...")
        subprocess.call(["rm", "-rf", f"/tmp/osdpi/"])
    except:
        print(f"osdpi: Failed to clean up temporary files...")
        return 1
    
    print(f"osdpi: Successfully cleaned up temporary files")