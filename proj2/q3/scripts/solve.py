import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

import cv2
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
QUESTION_HTML = ROOT / "questionData.html"
REPAIRED_QR = ROOT / "repaired_qr.png"
TRANSACTION_JSON = ROOT / "transaction.json"


def parse_qr_rectangles(html: str):
    path = re.search(r'<path d="([^"]+)" fill="#000000"', html).group(1)
    return [
        tuple(map(int, match))
        for match in re.findall(r"M(\d+),(\d+)h(\d+)v(\d+)h-\d+z", path)
    ]


def render_repaired_qr(rectangles):
    image = Image.new("RGB", (406, 406), "white")
    draw = ImageDraw.Draw(image)
    for x, y, width, height in rectangles:
        draw.rectangle([x, y, x + width - 1, y + height - 1], fill="black")
    image.save(REPAIRED_QR)


def decode_qr():
    image = cv2.imread(str(REPAIRED_QR))
    detector = cv2.QRCodeDetector()
    for scale in (1, 2, 4, 8):
        scaled = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)
        data, _, _ = detector.detectAndDecode(scaled)
        if data:
            return data
    raise RuntimeError("Could not decode repaired QR")


def extract_masked_signature(html: str):
    masked_block = re.search(r'<div class="masked">(.*?)</div>', html, re.S).group(1)
    code = re.search(r"<code>(.*?)</code>", masked_block, re.S).group(1)
    code = re.sub(r"<span[^>]*>-------</span>", "-------", code)
    return re.sub(r"<[^>]+>", "", code).strip()


def get_transaction(signature: str):
    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getTransaction",
        "params": [
            signature,
            {
                "encoding": "jsonParsed",
                "commitment": "confirmed",
                "maxSupportedTransactionVersion": 0,
            },
        ],
    }
    request = Request(
        "https://api.devnet.solana.com",
        data=json.dumps(body).encode("utf-8"),
        headers={"content-type": "application/json"},
        method="POST",
    )
    with urlopen(request) as response:
        result = json.loads(response.read().decode("utf-8"))
    TRANSACTION_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result["result"]


def extract_transfer(transaction):
    instructions = transaction["transaction"]["message"]["instructions"]
    for instruction in instructions:
        parsed = instruction.get("parsed")
        if isinstance(parsed, dict) and parsed.get("type") == "transfer":
            info = parsed["info"]
            lamports = int(info["lamports"])
            amount = f"{lamports / 1_000_000_000:.9f}".rstrip("0").rstrip(".")
            return {
                "from": info["source"],
                "to": info["destination"],
                "amount": amount,
            }
    raise RuntimeError("No system transfer instruction found")


def main():
    html = QUESTION_HTML.read_text(encoding="utf-8")
    render_repaired_qr(parse_qr_rectangles(html))
    fragment = decode_qr()
    masked_signature = extract_masked_signature(html)
    signature = masked_signature.replace("-------", fragment)
    transaction = get_transaction(signature)
    answer = extract_transfer(transaction)

    print("QR fragment:", fragment)
    print("Signature:", signature)
    print(json.dumps(answer, indent=2))


if __name__ == "__main__":
    main()
