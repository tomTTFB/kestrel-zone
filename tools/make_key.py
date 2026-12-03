import asyncssh

key = asyncssh.generate_private_key("ssh-ed25519")
key.write_private_key("host_key")
print("host key written")