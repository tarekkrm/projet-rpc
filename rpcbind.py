#!/usr/bin/python3

# RPC Bind Module
# Author(s): 

import xdrlib
import xdr      # module provided by teacher in VPL
import rpcnet   # module provided by teacher in VPL
import rpcmsg   # module provided by teacher in VPL

###############################################
###           CONSTANTS                     ###
###############################################

RPCB_HOST = "localhost"
RPCB_PORT = 111
RPCB_PROG = 100000 # rpcbind / portmap
RPCB_VERS = 4

RPCBPROC_SET = 1
RPCBPROC_UNSET = 2
RPCBPROC_GETADDR = 3

###############################################
###                GETPORT                  ###
###############################################

def getport(xid, prog, vers) -> int:
    port = -1
    try:
        packer = xdrlib.Packer()
        packer.pack_uint(prog)
        packer.pack_uint(vers)
        packer.pack_string(b"udp")  #netid= "udp"
        packer.pack_string(b"")   #uaddr= ignoré
        packer.pack_string(b"")   #owner= ignoré
        args = packer.get_buffer()
        
        #GETADDR
        reply = rpcnet.call(RPCB_HOST, RPCB_PORT, xid, RPCB_PROG, RPCB_VERS, RPCBPROC_GETADDR, args)
        
        if reply is None:
            raise Exception("Aucune réponse reçue du service rpcbind")
        
        # Décodage de la réponse pour extraire l'adresse universelle
        unpacker = xdrlib.Unpacker(reply)
        uaddr = unpacker.unpack_string().decode() 
        
        # Conversion de l'adresse universelle en numéro de port
        ip_parts = uaddr.split('.')
        if len(ip_parts) == 6:
            port = int(ip_parts[4]) * 256 + int(ip_parts[5])
    
    except Exception as e:
        print("Erreur:", e)
    
    return port

###############################################
###                 REGISTER                ###
###############################################

def register(xid, prog, vers, port) -> bool:
    success = False
    try:
        # Conversion du numéro de port en adresse universelle
        uaddr = f"127.0.0.1.{port // 256}.{port % 256}"
        
        packer = xdrlib.Packer()
        packer.pack_uint(prog)
        packer.pack_uint(vers)
        packer.pack_string(b"udp")  # netid= "udp"
        packer.pack_string(uaddr.encode())  # uaddr = adresse universelle
        packer.pack_string(b"")  #owner = ignoré
        args = packer.get_buffer()
        
        #SET
        reply = rpcnet.call(RPCB_HOST, RPCB_PORT, xid, RPCB_PROG, RPCB_VERS, RPCBPROC_SET, args)
        
        unpacker = xdrlib.Unpacker(reply)
        success = unpacker.unpack_bool()
    
    except Exception as e:
        print(f"Erreur:", e)
    
    return success

###############################################
###              UNREGISTER                 ###
###############################################

def unregister(xid, prog, vers) -> bool:
    success = False
    try:
        packer = xdrlib.Packer()
        packer.pack_uint(prog)
        packer.pack_uint(vers)
        packer.pack_string(b"udp")      # netid= "udp"
        packer.pack_string(b"")   # uaddr= ignoré
        packer.pack_string(b"")   # owner= ignoré
        args = packer.get_buffer()
        
        #UNSET
        reply = rpcnet.call(RPCB_HOST, RPCB_PORT, xid, RPCB_PROG, RPCB_VERS, RPCBPROC_UNSET, args)
        
        if reply is None:
            raise Exception("Aucune réponse reçue du service rpcbind")
        
        unpacker = xdrlib.Unpacker(reply)
        success = unpacker.unpack_bool()
    
    except Exception as e:
        print("Erreur :", e)
    
    return success

# EOF
