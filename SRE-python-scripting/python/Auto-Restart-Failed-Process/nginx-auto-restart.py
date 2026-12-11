
import psutil ##prints all runiing processs
import subprocess ##to run linux cmds 

#print all running process with names 
for process in psutil.process_iter(['name']): # process_iter( ) is fixed that function which fetches 
        #'name' ** tells  psutil to fetch the process name. ex u can fetech pid and name too ['pid' ,'name']

#checks each  running process one by one     
#  PID	Process name
#  100	systemd
#  200	sshd
#  300	nginx 
        
    if process.info['name'] == "nginx": ##check for nginx in above 

        print("Nginx is running")
        break
  
        
     # found  300	nginx ........yes nginx is found and running  
        

## if no nginx found 

else:  ##we r implementing for-else not if -else 

    print("Nginx is NOT running")

    subprocess.run(["systemctl", "restart", "nginx"])

    print("Nginx restarted")    


# Remember this simple rule:

# For-else = Did the loop finish without a break?

# If-else = Was the condition True or False?

# That's the difference!
