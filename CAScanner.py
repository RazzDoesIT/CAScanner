import subprocess
from pathlib import Path
import os




banner=""" 

    _________       _____                                 
  / ____/   |      / ___/_________ _____  ____  ___  _____
 / /   / /| |______\__ \/ ___/ __ `/ __ \/ __ \/ _ \/ ___/
/ /___/ ___ /_____/__/ / /__/ /_/ / / / / / / /  __/ /    
\____/_/  |_|    /____/\___/\__,_/_/ /_/_/ /_/\___/_/     
                                                          """



def grab_public_ca(domain):
    print(f"Checking Certficaite Chain for piblic domain {domain}")
    print("")
    grab_publics_cmd = f"""output=$(openssl s_client -showcerts -verify 10 -servername {domain} -connect {domain}:443 </dev/null 2>&1); echo "$output" | awk '/BEGIN CERTIFICATE/{{a++;out="/tmp/cert"a".pem";inside=1}} inside{{print > out}} /END CERTIFICATE/{{close(out);inside=0}} END{{for(i=1;i<=a;i++){{print "\\n===== CERTIFICATE "i" ====="; system("openssl x509 -in /tmp/cert"i".pem -noout -subject -issuer -dates -serial -fingerprint -sha256"); system("rm -f /tmp/cert"i".pem")}}}}'; echo "$output" | awk '/Verification:|Verify return code:|verify error:|depth=/{{if(!printed++)print "\\n===== VERIFICATION RESULTS ====="; print}}'"""
    result=subprocess.run([grab_publics_cmd],capture_output=True,shell=True,text=True,input="\n")
    print(result.stdout)
  



def grab_domain_user():
    domain=input("Please Enter FQDN: ")
    print("")
    return domain
def check_ca_file_pem():
    print("Please enter full directory to .pem or .crt / .cer file")
    print("")
    directory=input("Full DIR: ")
    if os.path.isfile(directory) and directory.lower().endswith(".pem"):
        pem_command = f'''f="{directory}"; awk '/BEGIN CERTIFICATE/{{a++;out="/tmp/cert"a".pem";inside=1}} inside{{print > out}} /END CERTIFICATE/{{close(out);inside=0}} END{{for(i=1;i<=a;i++){{print "\\n===== CERTIFICATE "i" ====="; system("openssl x509 -in /tmp/cert"i".pem -noout -subject -issuer -dates -serial -fingerprint -sha256"); system("rm -f /tmp/cert"i".pem")}}}}' "$f"'''
        result=subprocess.run([pem_command],capture_output=True,shell=True,text=True,input="\n")
        print(result.stdout)
        return
    if os.path.isfile(directory) and directory.lower().endswith(".crt"):
        crt_command = f'''f="{directory}"; if openssl x509 -in "$f" -inform PEM -noout 2>/dev/null; then fmt=PEM; else fmt=DER; fi; openssl x509 -in "$f" -inform $fmt -out /tmp/cert1.pem 2>/dev/null; awk '/BEGIN CERTIFICATE/{{a++;out="/tmp/cert"a".pem";inside=1}} inside{{print > out}} /END CERTIFICATE/{{close(out);inside=0}} END{{for(i=1;i<=a;i++){{print "\\n===== CERTIFICATE "i" ====="; system("openssl x509 -in /tmp/cert"i".pem -noout -subject -issuer -dates -serial -fingerprint -sha256"); system("rm -f /tmp/cert"i".pem")}}}}' /tmp/cert1.pem 2>/dev/null || openssl x509 -in "$f" -inform $fmt -noout -subject -issuer -dates -serial -fingerprint -sha256'''
        result=subprocess.run([crt_command],capture_output=True,shell=True,text=True,input="\n")
        print(result.stdout)
        return
    if os.path.isfile(directory) and directory.lower().endswith(".cer"):
            crt_command = f'''f="{directory}"; if openssl x509 -in "$f" -inform PEM -noout 2>/dev/null; then fmt=PEM; else fmt=DER; fi; openssl x509 -in "$f" -inform $fmt -out /tmp/cert1.pem 2>/dev/null; awk '/BEGIN CERTIFICATE/{{a++;out="/tmp/cert"a".pem";inside=1}} inside{{print > out}} /END CERTIFICATE/{{close(out);inside=0}} END{{for(i=1;i<=a;i++){{print "\\n===== CERTIFICATE "i" ====="; system("openssl x509 -in /tmp/cert"i".pem -noout -subject -issuer -dates -serial -fingerprint -sha256"); system("rm -f /tmp/cert"i".pem")}}}}' /tmp/cert1.pem 2>/dev/null || openssl x509 -in "$f" -inform $fmt -noout -subject -issuer -dates -serial -fingerprint -sha256'''
            result=subprocess.run([crt_command],capture_output=True,shell=True,text=True,input="\n")
            print(result.stdout)
            return
    else:
        print("Are you sure that is the correct File ?")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
def main():
    try:
        subprocess.run('clear')
        print(banner)
        print("")
        print("1. Check a Website Certficate")
        print("2. Check Certficate File")
        print("")
        selection=input(":")
        
        if selection ==("1"):
            domain = grab_domain_user() 
            grab_public_ca(domain)
        if selection ==("2"):
            check_ca_file_pem()
    except KeyboardInterrupt:
        print(" User Break Exiting....")
        exit()
    
    


main()
