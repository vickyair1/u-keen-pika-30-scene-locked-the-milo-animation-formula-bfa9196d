"""Scene-locked Milo animation formula (make.fun program/v1 entry).

Running this module emits the judged formula text. The text is a fixed
constant, so repeated runs produce identical bytes. It fits the bounty
gate of 1..1000 UTF-8 characters.
"""

from pathlib import Path

TITLE = "MILO AND THE RAIN LANTERN"

LOCK_LINES = (
    "1 CHAR LOCK: C='Milo, small orange tabby cat, big green eyes, blue knitted scarf' verbatim; fixed head 1/3 body, 3 stripes, knot left. MJ v6.1 sheet C+' front/side/back+3expr'=REF; --cref REF --cw 100 --seed 7319.",
    "2 TEMPLATE: '[C] [ACTION], [SETTING], [LIGHT], Pixar-style 3D, 35mm slow push-in --ar 9:16 --cref REF --cw 100 --seed 7319'",
    "3 WORKFLOW: REF>stills>Runway Gen-4 img2vid 10s 720x1280 seed 7319 motion low>reject morph/drift/limbs, regen>Topaz 1080x1920 24fps. Blue-grey>gold; key=lantern.",
    "4 SOUND LOCK: rain -18dB loop S1-S3; lantern hum -24dB sine+paper: off S1, in S2, hold S3; Suno 'gentle piano, no vocals', same motif S2-S3; meow: ElevenLabs 1 voice .6/.8, reused S2+S3.",
)

SCENE_LINES = (
    "SCENES (C verbatim each): S1 walks alone|wet lane, rain|dim blue, lantern unlit S2 stops, looks up amazed|lane|warm gold, rain>sparkles S3 sits center, friends|one big umbrella|gold faces",
    "CARRY: last frame>next (ffmpeg -sseof -0.1); C/REF/seed/rain/hum. Limbs=motion lower; voice=reuse.",
)

FORMULA_LINES = (TITLE, *LOCK_LINES, *SCENE_LINES)

OUTPUT_PATH = Path("/output/entry.txt")


def build_formula() -> str:
    """Assemble the judged text from its locked sections, in order."""
    sections = (TITLE, *LOCK_LINES, *SCENE_LINES)
    return "\n".join(sections)


EXPECTED_LENGTH = 999


def validate_payload(payload: str) -> bytes:
    """Enforce the gate limits and return the exact bytes to write.

    Checks character count, UTF-8 round-trip, the locked 999-character
    length, and that no trailing newline sneaks into the judged text.
    """
    size = len(payload)
    if not 1 <= size <= 1000:
        raise ValueError(f"formula length {size} outside 1..1000 gate")
    if size != EXPECTED_LENGTH:
        raise ValueError(f"formula length {size} != locked {EXPECTED_LENGTH}")
    if not payload.strip():
        raise ValueError("formula must contain visible characters")
    if payload.endswith("\n") or payload.endswith("\r"):
        raise ValueError("formula must not end with a newline")
    encoded = payload.encode("utf-8")
    if encoded.decode("utf-8") != payload:
        raise ValueError("formula does not round-trip as UTF-8")
    if len(encoded) != size:
        raise ValueError("formula must be single-byte UTF-8 for byte parity")
    return encoded


def emit() -> Path:
    """Validate the gate limits, then write the formula to disk."""
    encoded = validate_payload(build_formula())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(encoded)
    return OUTPUT_PATH


if __name__ == "__main__":
    emit()
