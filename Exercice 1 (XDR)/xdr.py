#!/usr/bin/python3

# XDR Module
# Author(s):

import xdrlib

###############################################
###               XDR ENCODE                ###
###############################################

def encode_double(val) -> bytes:
    """
    >>> encode_double(1.2).hex()
    '3ff3333333333333'
    """
    data = b''
    # todo
    return data

def encode_int(val) -> bytes:
    """
    >>> encode_int(-1).hex()
    'ffffffff'
    """
    data = b''
    # todo
    return data

def encode_uint(val) -> bytes:
    """
    >>> encode_uint(10).hex()
    '0000000a'
    """
    data = b''
    # todo
    return data

def encode_bool(val : bool) -> bytes:
    """
    >>> encode_bool(True).hex()
    '00000001'
    """
    data = b''
    # todo
    return data

def encode_string(val: str) -> bytes:
    """
    >>> encode_string("hello").hex()
    '0000000568656c6c6f000000'
    """
    data = b''
    # todo
    return data

def encode_two_int(val1, val2) -> bytes:
    """
    >>> encode_two_int(-1,2).hex()
    'ffffffff00000002'
    """
    data = b''
    # todo
    return data

###############################################
###             XDR DECODE                  ###
###############################################

def decode_double(data : bytes):
    """
    >>> msg = bytes.fromhex('3ff3333333333333') ; decode_double(msg)
    1.2
    """
    # todo
    return None

def decode_int(data : bytes):
    """
    >>> msg = bytes.fromhex('ffffffff') ; decode_int(msg)
    -1
    """
    # todo
    return None

def decode_uint(data : bytes):
    """
    >>> msg = bytes.fromhex('00000001') ; decode_uint(msg)
    1
    """
    # todo
    return None

def decode_bool(data : bytes):
    """
    >>> msg = bytes.fromhex('00000001') ; decode_bool(msg)
    True
    """
    # todo
    return None

def decode_string(data : bytes) -> str:
    """
    >>> msg = bytes.fromhex('0000000568656c6c6f000000') ; decode_string(msg)
    'hello'
    """
    # todo
    return None

def decode_two_int(data):
    """
    >>> msg = bytes.fromhex('ffffffff00000002') ; decode_two_int(msg)
    (-1, 2)
    """
    # todo
    return None

###############################################
###                MAIN                     ###
###############################################

if __name__ == "__main__":
    import doctest
    doctest.testmod()

# EOF
