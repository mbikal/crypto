from math import gcd
import argparse

parser = argparse.ArgumentParser(description="Simple RSA command-line tool")
parser.add_argument("-p", type=int, required=True, help = "Prime num")
parser.add_argument("-q", type=int, required=True, help = "prime num")
parser.add_argument("-m", type=int, required=True, help = "Message to encrypt/decrypt")
parser.add_argument("-en", action="store_true", help="ENcrypt the message")
parser.add_argument("-de", action="store_true", help="Decrypt the message")
args = parser.parse_args()

p = args.p
q = args.q
N = p*q
phi = (p-1)*(q-1)
m = args.m


def public_ex():
        for i in range(2,phi):
                if gcd(i,phi) ==1:
                        return i
def encryption():
        return pow(m,e,N)
def decryption():
        return pow(m,d,N)

e = public_ex()
d = pow(e, -1, phi)
y = encryption()
x = decryption()

if args.en:
        print(y)
if args.de:
        print(x)
