import uuid
import subprocess
import winreg
import hashlib
import platform

def powershell(cmd):
    try:
        return subprocess.check_output(
            ["powershell", "-Command", cmd],
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW
        ).decode().strip()
    except:
        return ""

def get_mac():
    mac = uuid.getnode()
    return ':'.join(f'{(mac >> ele) & 0xff:02x}' for ele in range(0, 8*6, 8)[::-1])

def get_machine_guid():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\Microsoft\Cryptography"
        )
        value, _ = winreg.QueryValueEx(key, "MachineGuid")
        return value
    except:
        return ""

def get_uuid():
    return powershell("(Get-CimInstance -Class Win32_ComputerSystemProduct).UUID")

def get_bios_serial():
    return powershell("(Get-CimInstance -Class Win32_BIOS).SerialNumber")

def get_baseboard_serial():
    return powershell("(Get-CimInstance -Class Win32_BaseBoard).SerialNumber")

def get_cpu_id():
    return powershell("(Get-CimInstance -Class Win32_Processor).ProcessorId")

def get_disk_signature():
    return powershell("(Get-CimInstance -Class Win32_DiskDrive)[0].SerialNumber")

def get_os_info():
    return powershell("(Get-CimInstance -Class Win32_OperatingSystem).Caption")

def get_username():
    return powershell("$env:USERNAME")

def get_hostname():
    return platform.node()

def generate_hwid():
    parts = [
        get_mac(),
        get_uuid(),
        get_machine_guid(),
        get_bios_serial(),
        get_baseboard_serial(),
        get_cpu_id(),
        get_disk_signature(),
        get_os_info(),
        get_username(),
        get_hostname()
    ]
    raw = "|".join(parts)
    return hashlib.sha256(raw.encode()).hexdigest()

def dump_verbose():
    print("MAC Address        :", get_mac())
    print("System UUID        :", get_uuid())
    print("Machine GUID       :", get_machine_guid())
    print("BIOS Serial        :", get_bios_serial())
    print("Baseboard Serial   :", get_baseboard_serial())
    print("CPU ID             :", get_cpu_id())
    print("Disk Signature     :", get_disk_signature())
    print("OS Info            :", get_os_info())
    print("Username           :", get_username())
    print("Hostname           :", get_hostname())
    print("System HWID        :", generate_hwid())

if __name__ == "__main__":
    dump_verbose()