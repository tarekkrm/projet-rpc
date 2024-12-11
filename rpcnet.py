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

import socket

def call(host, port, xid, prog, vers, proc, args) -> bytes:
    try:
        result = b''
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        msg = rpcmsg.encode_call(xid, prog, vers, proc, args)
        s.sendto(msg, (host, port))
        result, _ = s.recvfrom(MAXMSG)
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
    # todo
    return

# EOF
