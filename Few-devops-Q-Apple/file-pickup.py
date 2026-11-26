file_paths = ["/app/main.py", "/etc/config.json", "/app/utils.py", "/var/log/app.log"]

# Keep only paths that end with .py
python_files = [path for path in file_paths if path.endswith(".py")]

print(python_files)

# O/P : ['/app/main.py', '/app/utils.py']

# .endswith(".py") is built directly into Python strings, 
# meaning you don't have to mess with messy slicing (path[-3:] == '.py') or regular expressions.

# List comprehensions ([...] for ... in ... if ...) show the interviewer
#  you know how to write compact, pythonic filters in a single line.