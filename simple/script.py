import paramiko

hostname = "localhost"
port = 2222
username = "admin"
password = "root"

with open("command.txt", "r") as f:
    command = f.read().strip()

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect(hostname, port=port, username=username, password=password)

stdin, stdout, stderr = ssh.exec_command(command)

output = stdout.read().decode()
with open("ssh_output.txt", "w") as f:
    f.write(output)

ssh.close()
print("Done! Check ssh_output.txt")
