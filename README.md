# AI Network Assistant

An AI-powered network assistant that converts natural language into network device commands using **Ollama (LLaMA3)** and **Netmiko**.

Instead of memorizing CLI syntax, just type something like:
> "Show me the interfaces on Router1 and Router2"

The assistant interprets the intent, translates it into device commands (`show ip interface brief`), and executes them via SSH on network devices hosted in EVE-NG.

## How It Works

1. **User** types a natural language request
2. **LLaMA3** converts it into structured JSON (action, devices, commands)
3. **Netmiko** executes the commands on the target routers via SSH
4. **Rich** displays the output in a formatted terminal

## Prerequisites

- [Ollama](https://ollama.com/) installed and running
- LLaMA3 model pulled: `ollama pull llama3`
- EVE-NG with Arista IOS routers (or any SSH-reachable network devices)
- Python 3.8+

## Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/ai-network-assistant.git
cd ai-network-assistant

# Create virtual environment
python3 -m venv venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Edit `DEVICE_INVENTORY` in `ai_network_assistant.py` to match your lab devices:

```python
DEVICE_INVENTORY = {
    "Router1": {
        "device_type": "arista_eos",
        "host": "10.255.1.101",
        "username": "admin",
        "password": "admin",
    },
    "Router2": {
        "device_type": "arista_eos",
        "host": "10.255.1.102",
        "username": "admin",
        "password": "admin",
    },
}
```

## Usage

1. Make sure Ollama is running: `ollama serve`
2. Run the script:

```bash
python ai_network_assistant.py
```

3. Try these prompts:
   - `Show me IP interfaces on Router1`
   - `Check Router2 OSPF neighbors`
   - `Show version on Router1 and Router2`

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| [Ollama](https://ollama.com/) | Local LLM runner |
| [LLaMA3](https://llama.meta.com/) | Meta's open-source LLM |
| [Netmiko](https://github.com/ktbyers/netmiko) | SSH to network devices |
| [Rich](https://github.com/Textualize/rich) | Pretty terminal output |
| [EVE-NG](https://www.eve-ng.net/) | Network lab environment |

## License

MIT
