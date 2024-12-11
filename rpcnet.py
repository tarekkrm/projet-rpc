#!/usr/bin/python3

# RPC Net Module
# Author(s):

import socket
import rpcmsg

###############################################
###           CONSTANTS                     ###
###############################################

MAXMSG = 1500

###############################################
###                CALL UDP                 ###
###############################################


def call(host, port, xid, prog, vers, proc, args) -> bytes:
    try:
        result = b''
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(2)
        msg = rpcmsg.encode_call(xid, prog, vers, proc, args)
        s.sendto(msg, (host, port))
        reply, _ = s.recvfrom(MAXMSG)
        received_xid, result = rpcmsg.decode_reply(reply)
        return result
    except socket.error as e:
        print("Erreur:",e)
        return None
    finally:
        s.close()


###############################################
###               REPLY UDP                 ###
###############################################

def reply(sserver, handle):
    
    try:
        message, client_address = sserver.recvfrom(1500)  
        xid, prog, vers, proc, args = rpcmsg.decode_call(message)
        result = handle(xid, prog, vers, proc, args)
        reply_message = rpcmsg.encode_reply(xid, result)
        sserver.sendto(reply_message, client_address)

    except Exception as e:
        print("Erreur :", e)

