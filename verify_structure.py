from srigram import SriClient, SriSignatureError
from srigram.methods.base import Methods

def verify_structure():
    print("Verifying structure...")

    # 1. Verify SriClient class name and signature requirement
    try:
        client = SriClient("token")
        print("FAIL: SriClient initialized without signature.")
        exit(1)
    except SriSignatureError:
        print("PASS: SriClient raised SriSignatureError when signature missing.")
    except Exception as e:
        print(f"FAIL: SriClient raised unexpected exception: {e}")
        exit(1)

    try:
        client = SriClient("token", signature="Wrong")
        print("FAIL: SriClient initialized with wrong signature.")
        exit(1)
    except SriSignatureError:
        print("PASS: SriClient raised SriSignatureError when signature wrong.")

    try:
        client = SriClient("token", signature="Sri")
        print("PASS: SriClient initialized with correct signature.")
    except Exception as e:
        print(f"FAIL: SriClient raised unexpected exception with correct signature: {e}")
        exit(1)

    # 2. Verify inheritance
    if not isinstance(client, Methods):
        print("FAIL: SriClient does not inherit from Methods.")
        exit(1)
    print("PASS: SriClient inherits from Methods.")

    # 3. Verify method prefixes
    if not hasattr(client, "sri_send_message"):
        print("FAIL: SriClient missing sri_send_message method.")
        exit(1)
    print("PASS: SriClient has sri_send_message method.")

    if not hasattr(client, "sri_on_message"):
        print("FAIL: SriClient missing sri_on_message decorator.")
        exit(1)
    print("PASS: SriClient has sri_on_message decorator.")

    print("Structure verification successful!")

if __name__ == "__main__":
    verify_structure()
