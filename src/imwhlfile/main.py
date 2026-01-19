import httpx
from typing import Final

GET_IP: Final[str] = "https://checkip.amazonaws.com/"

def main() -> None:
    ip = httpx.get(GET_IP).text.strip()
    print(f"I'm sending this message from inside a .whl package! Your machine IP is: {ip}")