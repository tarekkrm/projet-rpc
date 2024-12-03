#!/usr/bin/python3

# RPC Message Module
# Author(s):

import xdrlib
from xdr import encode_uint, decode_uint

###############################################
###             RPC CONSTANTS               ###
###############################################

CALL = 0
REPLY = 1
RPC_VERSION = 2
AUTH_NONE = 0
MSG_ACCEPTED = 0
MSG_DENIED = 1
SUCCESS = 0

###############################################
###             ENCODE CALL                 ###
###############################################

def encode_call(xid, prog, vers, proc, data) -> bytes:
    """
    >>> encode_call(1, 1, 1, 1, b'ABCD').hex()
    '0000000100000000000000020000000100000001000000010000000000000000000000000000000041424344'
    """
    msg = b''
    msg += encode_uint(xid)
    msg += encode_uint(CALL)
    msg += encode_uint(RPC_VERSION)
    msg += encode_uint(prog)
    msg += encode_uint(vers)
    msg += encode_uint(proc)
    msg += encode_uint(AUTH_NONE)
    msg += encode_uint(0)
    msg += encode_uint(AUTH_NONE)
    msg += encode_uint(0)
    msg += data

    # padding_length = (4 - len(msg) % 4) % 4
    # msg += b'\x00' * padding_length

    return msg

###############################################
###             ENCODE REPLY                ###
###############################################

def encode_reply(xid, data) -> bytes:
    """
    >>> encode_reply(1, b'ABCD').hex()
    '00000001000000010000000000000000000000000000000041424344'
    """
    msg = b''
    msg += encode_uint(xid)
    msg += encode_uint(REPLY)
    msg += encode_uint(MSG_ACCEPTED)
    msg += encode_uint(AUTH_NONE)
    msg += encode_uint(0)
    msg += encode_uint(SUCCESS)
    msg += data

    # padding_length = (4 - len(msg) % 4) % 4
    # msg += b'\x00' * padding_length
    
    return msg

###############################################
###            DECODE CALL                  ###
###############################################

def decode_call(msg : bytes):
    """
    >>> msg = bytes.fromhex('0000000100000000000000020000000100000001000000010000000000000000000000000000000041424344') ; decode_call(msg)
    (1, 1, 1, 1, b'ABCD')
    """
    xid = prog = vers = proc = 0
    data = b''

    u = xdrlib.Unpacker(msg)
    xid = u.unpack_uint()
    msgtype = u.unpack_uint()
    rpcvers = u.unpack_uint()
    prog = u.unpack_uint()
    vers = u.unpack_uint()
    proc = u.unpack_uint()
    cred = u.unpack_uint(), u.unpack_uint()
    verf = u.unpack_uint(), u.unpack_uint()
    data = u.get_buffer()[u.get_position():]

    return (xid, prog, vers, proc, data)

###############################################
###             DECODE REPLY                ###
###############################################

def decode_reply(msg):
    """
    >>> msg = bytes.fromhex('00000001000000010000000000000000000000000000000041424344') ; decode_reply(msg)
    (1, b'ABCD')
    """
    xid = 0
    data = b''
    u = xdrlib.Unpacker(msg)
    xid = u.unpack_uint()
    msgtype = u.unpack_uint()
    reply_state = u.unpack_uint()
    verf = u.unpack_uint(), u.unpack_uint()
    accept_state = u.unpack_uint()
    data = u.get_buffer()[u.get_position():]


    return (xid, data)

###############################################
###                MAIN                     ###
###############################################

if __name__ == "__main__":
    import doctest
    doctest.testmod()

# EOF