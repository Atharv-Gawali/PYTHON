import platform
import psutil

print("processor :", platform.processor)
print("architectiure:", platform.machine)
print("physical cores", psutil.cpu_count(logical=False))
print("logical cores", psutil.cpu_count(logical=True))

ram = psutil.virtual_memory()
print("total ram:", ram.total / (1024**3), "GB")

HDD = psutil.disk_usage("/")
print("total disk size:", HDD.total/ (1024**3), "GB")
print("used disk size:", HDD.used/ (1024**3), "GB")
print("free disk size:", HDD.free/ (1024**3), "GB")