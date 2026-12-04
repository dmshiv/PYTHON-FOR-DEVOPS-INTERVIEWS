for file_path in all_logs:

    file = open(file_path, "r") ##wrong

    #  # with open automatically closes file
    # with open(file_path, "r") as file:  ##right 


    data = file.read()

    print(len(data))

#     How detect FD leak in Linux?

#fd leaks hapens due to ulmit 

# VERY common SRE interview question.

# Commands:

# lsof -p <pid>

# Shows open files.