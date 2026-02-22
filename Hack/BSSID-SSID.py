import subprocess
import re

def get_ssid_from_bssid(bssid):
    try:
        # Run PowerShell command to get SSID details
        command = f'netsh wlan show networks mode=bssid | Select-String -Pattern "{bssid.Replace("-",":")}"'
        output = subprocess.check_output(['powershell.exe', command], text=True)

        # Use regex to extract the SSID
        match = re.search(r'SSID\s*:\s*([\w\s]+)', output)
        if match:
            return match.group(1).strip()
        else:
            return "SSID not found for the given BSSID."

    except subprocess.CalledProcessError as e:
        return f"Error while retrieving SSID: {str(e)}"

bssid = "7e:96:66:ef:f0:5d"
ssid = get_ssid_from_bssid(bssid)
print(f"SSID: {ssid}")
