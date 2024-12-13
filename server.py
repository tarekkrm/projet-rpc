#!/usr/bin/python3

# RPC Server (UDP)
# Author(s):

import sys
import socket
import xdr      # module provided by teacher in VPL
import rpcnet   # module provided by teacher in VPL
import rpcmsg   # module provided by teacher in VPL
import rpcbind  # module provided by teacher in VPL
import xdrlib

###############################################
###              CONSTANTS                  ###
###############################################

TEST_PROG = 0x20000001
TEST_VERS = 1

PROC_NULL = 0
PROC_PI = 1
PROC_INC = 2
PROC_ADD = 3
PROC_ECHO = 4

###############################################
###             PROCEDURE                   ###
###############################################

def handle(xid, prog, vers, proc, args):

    result = b''
    unpacker = xdrlib.Unpacker(args)

    # Gestion des procédures
    if proc == PROC_NULL:
        pass  

    elif proc == PROC_PI:
        packer = xdrlib.Packer()
        packer.pack_double(3.1415926)
        result = packer.get_buffer()

    elif proc == PROC_INC:
        x = unpacker.unpack_int()
        packer = xdrlib.Packer()
        packer.pack_int(x+1)
        result = packer.get_buffer()

    elif proc == PROC_ADD:
        x = unpacker.unpack_int()
        y = unpacker.unpack_int()
        packer = xdrlib.Packer()
        packer.pack_int(x +y)
        result = packer.get_buffer()

    elif proc == PROC_ECHO:
        s = unpacker.unpack_string().decode()
        packer = xdrlib.Packer()
        packer.pack_string(s.encode())
        result = packer.get_buffer()

    else:
        raise Exception("Procédure non reconnue:", proc)

    return result

###############################################
###                 MAIN                    ###
###############################################

if (len(sys.argv) != 2) :
    print("Usage: server.py <port>")
    sys.exit(1)

host = ''
port = int(sys.argv[1])

try:
    sserver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sserver.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sserver.bind((host, port))

    uaddr = f"127.0.0.1.{port //256}.{port % 256}"
    if not rpcbind.register(1, TEST_PROG, TEST_VERS, port):
        print("Erreur : impossible d'enregistrer le programme auprès de rpcbind")
        sys.exit(1)

    while True:
        rpcnet.reply(sserver, handle)

except KeyboardInterrupt:
    print("\nArrêt du serveur...")
finally:
    rpcbind.unregister(2, TEST_PROG, TEST_VERS)
    sserver.close()

# EOF