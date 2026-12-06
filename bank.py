"""Bank System — by Shabd Vyas."""
import json, os, sys

FILE = "accounts.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else {}

def save(data):
    json.dump(data, open(FILE, "w"), indent=2)

if __name__ == "__main__":
    data = load()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    if cmd == "create":
        data[sys.argv[2]] = 0; save(data); print("Account created for", sys.argv[2])
    elif cmd == "deposit":
        data[sys.argv[2]] = data.get(sys.argv[2], 0) + float(sys.argv[3]); save(data)
        print("Balance:", data[sys.argv[2]])
    elif cmd == "withdraw":
        name, amount = sys.argv[2], float(sys.argv[3])
        if data.get(name, 0) >= amount:
            data[name] -= amount; save(data); print("Balance:", data[name])
        else:
            print("Insufficient balance.")
    elif cmd == "balance":
        print("Balance:", data.get(sys.argv[2], 0))
    else:
        print("Commands: create, deposit, withdraw, balance")
