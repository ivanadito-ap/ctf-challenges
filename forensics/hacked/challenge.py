#!/usr/bin/env python3

# NOTE:
# This file is a recreation and not part of the original challenge files.
# These are the questions that will have to be answered on netcat.
# Port: 9082
import socketserver

FLAG = "flag{insert_flag_here}"

QUESTIONS = [
    {
        "q": "Repositori yang digunakan threat actor\nFormat: https://example/path/to/repo",
        "a": "https://github.com/walawe1337-oss/simple-python-server"
    },
    {
        "q": "Hash MD5 file yang bersifat malicious (Lower case)\nFormat: -",
        "a": "11e128c2bf2f82f4e966a0ec2ff072bb"
    },
    {
        "q": "Key and IV yang digunakan untuk enkripsi\nFormat: key:iv",
        "a": "this_is_my_secret_aes_256_key!!!:abcdef1234567890"
    },
    {
        "q": "IP dan port yang digunakan oleh penyerang\nFormat: ip:port",
        "a": "165.232.133.53:12311"
    },
    {
        "q": "Perintah yang dieksekusi threat actor (didalam binary)\nFormat: -",
        "a": 'echo \"ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICUHM+DTrehpFANzpOzDPUJi1DYaK1xwMpMLz1QqwxJ0 kali@kali\" >> /root/.ssh/authorized_keys'
    },
    {
        "q": "Teknik MITRE ATT&CK berdasarkan pertanyaan sebelumnya\nFormat: T12345.123",
        "a": "T1098.004"
    }
]

class Handler(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.sendall(b"Please answer the following questions:\n\n")
        for i, qa in enumerate(QUESTIONS, start=1):
            self.request.sendall(f"No {i}:\nQuestion: {qa['q']}\nAnswer: ".encode())
            answer = self.request.recv(4096).decode().strip()
            if answer == qa['a']:
                self.request.sendall(b"Correct\n\n")
            else:
                self.request.sendall(b"Incorrect\n")
                return
        self.request.sendall(f"Congrats! Flag: {FLAG}\n".encode())

if __name__ == "__main__":
    HOST, PORT = "0.0.0.0", 9082
    with socketserver.TCPServer((HOST, PORT), Handler) as server:
        server.serve_forever()
