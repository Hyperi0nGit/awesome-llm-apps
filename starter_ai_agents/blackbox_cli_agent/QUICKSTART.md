# 🚀 Quick Start Guide - Blackbox AI CLI

Get started with Blackbox AI CLI in 5 minutes!

## Step 1: Installation

### Automated Installation (Recommended)

```bash
cd starter_ai_agents/blackbox_cli_agent
./install.sh
```

The installation script will:
- ✅ Check Python and pip installation
- ✅ Install required dependencies
- ✅ Set up the CLI tool
- ✅ Optionally configure your API key

### Manual Installation

```bash
# Install dependencies
pip3 install -r requirements.txt

# Make script executable
chmod +x blackbox_cli.py
```

## Step 2: Get Your API Key

1. Visit [Blackbox AI](https://www.blackbox.ai/)
2. Sign up or log in
3. Navigate to API settings
4. Generate your API key

## Step 3: Configure API Key

### Option A: Environment Variable (Recommended)

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
export BLACKBOX_API_KEY="your_api_key_here"
```

Then reload:

```bash
source ~/.bashrc  # or source ~/.zshrc
```

### Option B: Use with --api-key flag

```bash
python3 blackbox_cli.py --api-key "your_api_key_here" chat "Hello"
```

## Step 4: Test Your Installation

```bash
# Test help command
python3 blackbox_cli.py --help

# Test chat (requires API key)
python3 blackbox_cli.py chat "Hello, Blackbox!"
```

## Step 5: Try Common Commands

### Generate Code

```bash
python3 blackbox_cli.py generate "Create a Python function to reverse a string" --language python
```

### Search for Solutions

```bash
python3 blackbox_cli.py search "how to read CSV file in Python"
```

### Interactive Mode

```bash
python3 blackbox_cli.py interactive
```

Then try:
- Regular questions: `What is Python?`
- Generate code: `/code Create a Flask app`
- Search: `/search binary search algorithm`
- Exit: `exit` or `quit`

## Common Use Cases

### 1. Quick Code Snippet

```bash
python3 blackbox_cli.py generate "factorial function" --language python --code-only > factorial.py
```

### 2. Learn a Concept

```bash
python3 blackbox_cli.py chat "Explain decorators in Python with examples"
```

### 3. Debug Code

```bash
python3 blackbox_cli.py debug "def add(a, b) return a + b" --error "SyntaxError"
```

### 4. Explain Code

```bash
python3 blackbox_cli.py explain "list(map(lambda x: x**2, range(10)))"
```

## Optional: Global Installation

To use `blackbox-cli` from anywhere:

```bash
# Create symbolic link
ln -s $(pwd)/blackbox_cli.py ~/.local/bin/blackbox-cli

# Add to PATH if needed
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Now use it anywhere:

```bash
blackbox-cli chat "Hello!"
blackbox-cli generate "REST API in Flask"
blackbox-cli interactive
```

## Troubleshooting

### "API key not found" error

Make sure you've set the `BLACKBOX_API_KEY` environment variable:

```bash
echo $BLACKBOX_API_KEY  # Should show your key
```

If empty, set it:

```bash
export BLACKBOX_API_KEY="your_api_key_here"
```

### "Module not found" error

Install dependencies:

```bash
pip3 install -r requirements.txt
```

### Permission denied

Make script executable:

```bash
chmod +x blackbox_cli.py
```

## Next Steps

- 📖 Read the full [README.md](README.md) for detailed documentation
- 🎯 Check [examples.sh](examples.sh) for more usage examples
- 💡 Explore all commands with `python3 blackbox_cli.py --help`

## Need Help?

- Run `python3 blackbox_cli.py <command> --help` for command-specific help
- Check the [README.md](README.md) for detailed documentation
- Open an issue on GitHub

---

**Happy Coding! 🎉**
