import os
import sys
import platform
import subprocess

def build():
    system = platform.system().lower()
    separator = ";" if system == "windows" else ":"
    
    icon_extension = {
        "windows": "ico",
        "darwin": "icns",  # macOS
        "linux": "png"
    }.get(system, "png")
    
    icon_path = f"src/resources/icon/beam.{icon_extension}"
    
    # Ensure the icon exists
    if not os.path.exists(icon_path):
        print(f"Warning: Icon file {icon_path} not found!")
        icon_option = ""
    else:
        icon_option = f"--icon={icon_path}"
    
    # Common options
    app_name = "Beam Analysis Tool"
    resources_option = f"--add-data=src/resources{separator}resources"
    
    # Platform-specific options
    window_option = "--noconsole" if system == "windows" else "--windowed"
    
    # Build command
    cmd = [
        "pyinstaller",
        icon_option,
        window_option,
        f"--name={app_name}",
        resources_option,
        "src/main.py"
    ]
    
    # Filter empty strings
    cmd = [part for part in cmd if part]
    
    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd)

if __name__ == "__main__":
    build()