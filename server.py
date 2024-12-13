#!/usr/bin/python3

# RPC Server (UDP)
# Author(s):

import sys
import socket
import xdr      # module provided by teacher in VPL
import rpcnet   # module provided by teacher in VPL
import rpcmsg   # module provided by teacher in VPL
import rpcbind  # module provided by teacher in VPL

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

# todo

###############################################
###                 MAIN                    ###
###############################################

if (len(sys.argv) != 2) :
    print("Usage: server.py <port>")
    sys.exit(1)

host = ''
port = int(sys.argv[1])

# todo

# EOF