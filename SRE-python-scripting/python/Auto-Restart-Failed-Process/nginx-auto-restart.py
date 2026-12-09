# Import psutil library
# Used for inspecting running processes
import psutil


# Import subprocess module
# Used for running Linux commands
import subprocess


# Name of process to monitor
process_name = "nginx"


# Variable to track process status
process_running = False


# Loop through all running processes
#
# process_iter fetches active system processes
for process in psutil.process_iter(['name']):

    try:

        # Check process name
        #
        # process.info returns process metadata
        #
        # Example:
        # {'name': 'nginx'}
        if process.info['name'] == process_name:

            process_running = True

            print(f"{process_name} is running.")

            # Stop searching once process found
            break


    # Some processes may terminate during iteration
    # Prevents script crash
    except (psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess):

        pass


# If process not running
if not process_running:

    print(f"{process_name} is NOT running!")

    print(f"Restarting {process_name}...")


    try:

        # Restart service using systemctl
        #
        # Equivalent to:
        # systemctl restart nginx
        subprocess.run(
            ["systemctl", "restart", process_name],
            check=True
        )

        print(f"{process_name} restarted successfully.")


    except subprocess.CalledProcessError:

        print(f"Failed to restart {process_name}")