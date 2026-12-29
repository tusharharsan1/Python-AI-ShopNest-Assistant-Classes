# given: talk to the assistant in the terminal. An empty line ends the chat
import httpx

URL = "http://localhost:8006/api/v1/assistant/chat"

while message := input("\nyou > "):
    answer = httpx.post(URL, json={"message": message}, timeout=60)
    reply = answer.json()
    if answer.is_error:
        print("error", answer.status_code, reply["detail"])
    else:
        print("bot >", reply["answer"], f"({reply['tokens']} tokens)")
