from typing import List, Any


def validate_key_bundle(identity_key: str, signed_prekey: str, one_time_prekeys: List[Any]) -> bool:
    if not identity_key or not signed_prekey:
        return False
    if not isinstance(one_time_prekeys, list):
        return False
    return True

