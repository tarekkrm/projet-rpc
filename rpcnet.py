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
    result = b''
    # todo
    return result

###############################################
###               REPLY UDP                 ###
###############################################

def reply(sserver, handle):
    # todo
    return

# EOF
