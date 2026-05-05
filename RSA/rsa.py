import random
import math
    
def miller_rabin(n, k):
    # Retorna FALSE se número for composto
    # Retorna TRUE se número for provavelmente primo

    if n < 2: return False
    if n == 2 or n == 3: return True
    if n % 2 == 0: return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a,d,n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = pow(x,2,n)
            if x == n-1: break
        
        else:
            return False
    return True

def perfect_power(n):
    for b in range(2,int(math.log2(n))+1):
        a = round(n**(1/b))
        #print(a)

        if a**b == n:
            return True
    return False

def generate_candidate(n):
    b = bytearray(random.randbytes(n))

    b[0] |= 0x80
    b[-1] |= 0x01

    return int.from_bytes(b, byteorder='big')

def generate_prime():
    candidate = generate_candidate(128)
    while not miller_rabin(candidate,40):
        candidate = generate_candidate(128)
    return candidate

def generate_keys():
    p = generate_prime()
    q = generate_prime()

    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537

    d = pow(e,-1, phi)

    return n, e, d

public_n, public_e, private_d = generate_keys()

mensagem = "Olá Pedro"
m_bytes = mensagem.encode('utf-8')
M = int.from_bytes(m_bytes, byteorder='big')

C = pow(M, public_e, public_n)

C_interceptado = C.to_bytes((C.bit_length() + 7)//8, byteorder='big')
print(f"Texto Decifrado: {C_interceptado.decode('utf-8')}")

M_recuperado = pow(C, private_d, public_n)

m_bytes_recuperado = M_recuperado.to_bytes((M_recuperado.bit_length() + 7)//8, byteorder='big')
print(f"Texto Decifrado: {m_bytes_recuperado.decode('utf-8')}")


#print(f"{a} é primo? {miller_rabin(a,1)}")
