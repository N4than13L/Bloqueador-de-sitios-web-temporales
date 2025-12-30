import time
from datetime import datetime as dt

hosts_path_windows = r"C:\Windows\System32\drivers\etc\hosts"
# hosts_path_unix = "/etc/hosts"
hosts_dir = hosts_path_windows 
redirect = "127.0.0.1"

website_list = ["www.facebook.com", 
                "www.youtube.com",
                "www.twitter.com", 
                "www.instagram.com", 
                "www.reddit.com", ""
                "www.netflix.com", 
                "https://www.tiktok.com"
                ]

from_hour = 15
to_hour = 20

while True:
   if dt (dt.now().year, dt.now().month, dt.now().day, from_hour) < dt.now() < dt(dt.now().year, dt.now().month, dt.now().day, to_hour):
       print("Trabajando, bloqueando sitios web") 
       # r+ para acceder a los perminos        
       with open(hosts_dir, 'r+') as file:
           content = file.read()
           # print(content)
           for website in website_list:
               if website in content:
                   pass
               else:
                   file.write(redirect + " " + website + " \n")
   else:
        with open(hosts_dir, 'r+') as file:
            content = file.readlines()
            file.seek(0)
            for line in content:
                if not any(website in line for website in website_list):
                    file.write(line)
            file.truncate()
            print("Horas libres entretenimiento")
        time.sleep(1)     