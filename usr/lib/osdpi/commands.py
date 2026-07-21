import subprocess
from .servers import primary as server
from .Version import Version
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
        print(f"osdpi: Cleaning up temporary files...")
        subprocess.call(["rm", "-rf", f"/tmp/osdpi/"])
    except:
        print(f"osdpi: Failed to clean up temporary files...")
        return 1
    
    print(f"osdpi: Successfully installed {package}.deb")
def remove(package):
    try: 
        print(f"osdpi: Removing {package}")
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