class SriError(Exception):
    pass

class SriSignatureError(SriError):
    pass

class SriBadRequest(SriError):
    pass

class SriFloodWait(SriError):
    pass
