# imports
import json
import ollama
from netmiko import ConnectHandler
from rich.console import Console
from rich.markdown import Markdown

console = Console()

# device inventory
DEVICE_INVENTORY = {
    "r1": {
        "device_type": "arista_eos",
        "host": "192.168.0.201",
        "username": "admin",
        "password": "admin"
    },
    "r2": {
        "device_type": "arista_eos",
        "host": "192.168.0.202",
        "username": "admin",
        "password": "admin"
    },
    "r3": {
        "device_type": "arista_eos",
        "host": "192.168.0.203",
        "username": "admin",
        "password": "admin"
    }
}


# interpretation of natural language
def interpret_prompt(user_prompt):
    system_prompt = """
    You are a network assistant. Extract intent from the user's natural language command and return a JSON with:
    {
        "action": "run_command",
        "devices": ["r1", "r2", "r3"],
        "commands": ["show ip interface brief","show version"]
    }
    Only reply with JSON output. Do not add explanation.
    """
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    try:
        return json.loads(response["message"]["content"])
    except:
        return None


# commands execution
def execute_commands(devices, commands):
    for device in devices:
        device_conn_dict = DEVICE_INVENTORY.get(device)
        if not device_conn_dict:
            console.print(f"[red]Unknown device: {device}[/red]")
            continue

        console.print(f"[cyan]Connecting to {device}...[/cyan]")
        try:
            with ConnectHandler(**device_conn_dict) as conn:
                for cmd in commands:
                    console.print(f"[green]{device}> {cmd}[/green]")
                    output = conn.send_command(cmd)
                    console.print(Markdown(f"```\n{output}\n```"))
        except Exception as e:
            console.print(f"[red]Failed to connect to {device}: {e}[/red]")


# chat loop
def main():
    console.print("[bold blue] AI Network Assistant (Local LLM + Netmiko)[/bold blue]")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        intent = interpret_prompt(user_input)
        if intent and intent["action"] == "run_command":
            execute_commands(intent["devices"], intent["commands"])
        else:
            console.print("[red]Could not understand the command.[/red]")


if __name__ == "__main__":
    main()
