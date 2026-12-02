import platform

print("Systeminformationen")
print("-------------------")
print("Betriebssystem:", platform.system())
print("Computername:", platform.node())
print("Architektur:", platform.machine())

input("Enter zum Beenden...")

