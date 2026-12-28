#!/usr/bin/env python3
import argparse,json,platform,shutil,subprocess,sys
def validate_ram(gb):
    if not 1<=gb<=16:raise ValueError("RAM must be between 1 and 16 GB")
    return gb*1024
def plan(name="CyberPhone",ram_gb=4,api=35):
    mb=validate_ram(ram_gb)
    return {"name":name,"ram_mb":mb,"api":api,"system_image":f"system-images;android-{api};google_apis;x86_64","commands":[f'sdkmanager "system-images;android-{api};google_apis;x86_64"',f'avdmanager create avd -n {name} -k "system-images;android-{api};google_apis;x86_64" --device pixel_8',f"emulator -avd {name} -memory {mb} -gpu host -no-snapshot-load"],"official_download":"https://developer.android.com/studio"}
def check():
    return {"os":platform.system(),"python":platform.python_version(),"emulator_found":bool(shutil.which("emulator")),"adb_found":bool(shutil.which("adb")),"avdmanager_found":bool(shutil.which("avdmanager"))}
def main():
    a=argparse.ArgumentParser();a.add_argument("--name",default="CyberPhone");a.add_argument("--ram",type=int,default=4);a.add_argument("--api",type=int,default=35);a.add_argument("--check",action="store_true");a.add_argument("--launch",action="store_true");x=a.parse_args()
    print(json.dumps({"check":check(),"plan":plan(x.name,x.ram,x.api)},indent=2))
    if x.launch:
        if not shutil.which("emulator"):print("Android Emulator not found. Install Android Studio first.");return 1
        subprocess.Popen(["emulator","-avd",x.name,"-memory",str(validate_ram(x.ram)),"-gpu","host"])
    return 0
if __name__=="__main__":sys.exit(main())
