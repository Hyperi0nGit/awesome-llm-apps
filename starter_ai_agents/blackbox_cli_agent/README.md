# 🖥️ Blackbox AI CLI Integration

A powerful command-line interface that integrates Blackbox AI capabilities directly into your Ubuntu terminal. Generate code, get AI assistance, search for solutions, and debug code without leaving your terminal.

## ✨ Features

- 💬 **Chat Mode**: Have conversations with Blackbox AI directly from your terminal
- 🔧 **Code Generation**: Generate code from natural language descriptions
- 🔍 **Code Search**: Search for code examples and solutions
- 📖 **Code Explanation**: Get detailed explanations of code snippets
- 🐛 **Code Debugging**: Debug code with AI assistance
- 🎨 **Interactive Mode**: REPL-style interface for continuous interaction
- 🌈 **Rich Formatting**: Beautiful terminal output with syntax highlighting

## 📋 Prerequisites

- Ubuntu/Linux system (or any Unix-like OS)
- Python 3.8 or higher
- Blackbox AI API key

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/starter_ai_agents/blackbox_cli_agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install globally:

```bash
sudo pip install -r requirements.txt
```

### 3. Get Your Blackbox AI API Key

1. Visit [Blackbox AI](https://www.blackbox.ai/)
2. Sign up or log in to your account
3. Navigate to API settings
4. Generate your API key

### 4. Configure API Key

**Option 1: Environment Variable (Recommended)**

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
export BLACKBOX_API_KEY="your_api_key_here"
```

Then reload your shell:

```bash
source ~/.bashrc  # or source ~/.zshrc
```

**Option 2: .env File**

Create a `.env` file in the project directory:

```bash
cp .env.example .env
# Edit .env and add your API key
nano .env
```

**Option 3: Command-line Flag**

Pass the API key directly when running commands:

```bash
python blackbox_cli.py --api-key "your_api_key_here" chat "Hello"
```

### 5. Make CLI Executable (Optional)

For easier access, make the script executable and add it to your PATH:

```bash
chmod +x blackbox_cli.py

# Create a symbolic link (adjust paths as needed)
sudo ln -s $(pwd)/blackbox_cli.py /usr/local/bin/blackbox-cli
```

Now you can run it from anywhere:

```bash
blackbox-cli chat "Hello, Blackbox!"
```

## 📖 Usage

### Basic Commands

#### 1. Chat with Blackbox AI

```bash
python blackbox_cli.py chat "How do I reverse a string in Python?"
```

#### 2. Generate Code

```bash
# Generate code with automatic language detection
python blackbox_cli.py generate "Create a REST API endpoint in Flask"

# Specify programming language
python blackbox_cli.py generate "Create a binary search function" --language python

# Get only code without explanations
python blackbox_cli.py generate "Quick sort algorithm" --language python --code-only
```

#### 3. Search for Code Examples

```bash
python blackbox_cli.py search "binary search algorithm in Python"
python blackbox_cli.py search "how to connect to MongoDB in Node.js"
```

#### 4. Explain Code

```bash
python blackbox_cli.py explain "def fib(n): return n if n <= 1 else fib(n-1) + fib(n-2)"
```

#### 5. Debug Code

```bash
# Debug with error message
python blackbox_cli.py debug "print('Hello World'" --error "SyntaxError: unexpected EOF"

# Debug without specific error
python blackbox_cli.py debug "for i in range(10) print(i)"
```

#### 6. Interactive Mode

Start an interactive REPL session:

```bash
python blackbox_cli.py interactive
```

In interactive mode, you can use special commands:
- `/code <prompt>` - Generate code
- `/search <query>` - Search for code
- `/explain <code>` - Explain code
- `/debug <code>` - Debug code
- Regular text - Chat with AI
- `exit` or `quit` - Exit interactive mode

### Advanced Usage Examples

#### Generate a Complete Python Script

```bash
python blackbox_cli.py generate "Create a Python script that reads a CSV file, processes the data, and generates a bar chart using matplotlib" --language python --code-only > script.py
```

#### Pipeline with Other Commands

```bash
# Save generated code to a file
python blackbox_cli.py generate "Flask hello world app" --code-only > app.py

# Get explanation of existing code
cat mycode.py | xargs -I {} python blackbox_cli.py explain "{}"
```

#### Use Different Models

```bash
python blackbox_cli.py chat "Explain quantum computing" --model gpt-4o
```

## 🎯 Use Cases

### 1. Quick Code Snippets

```bash
blackbox-cli generate "Python function to validate email addresses" --code-only
```

### 2. Learning and Understanding

```bash
blackbox-cli explain "$(cat complex_algorithm.py)"
```

### 3. Debugging Assistance

```bash
blackbox-cli debug "$(cat buggy_code.py)" --error "$(python buggy_code.py 2>&1)"
```

### 4. Research and Discovery

```bash
blackbox-cli search "best practices for React hooks"
```

### 5. Interactive Development

```bash
blackbox-cli interactive
# Then interactively ask questions, generate code, and get help
```

## 🛠️ Configuration

### Environment Variables

- `BLACKBOX_API_KEY` - Your Blackbox AI API key (required)

### Command-line Options

- `--api-key` - Provide API key directly
- `--model` - Choose AI model (default: gpt-4o)
- `--language` - Specify programming language for code generation
- `--code-only` - Output only code without explanations
- `--error` - Provide error message for debugging

## 🎨 Features in Detail

### Rich Terminal Output

The CLI uses the `rich` library to provide:
- Syntax-highlighted code blocks
- Formatted markdown rendering
- Colored output for better readability
- Progress indicators
- Beautiful panels and formatting

### Interactive Mode

The interactive mode provides a REPL-like experience:
- Persistent conversation context
- Special commands for different operations
- Easy switching between chat and code generation
- Graceful error handling

### Code-Only Mode

Perfect for scripting and automation:
- Extracts only code from responses
- Removes explanations and markdown
- Ready to pipe into files or other commands

## 🔧 Troubleshooting

### API Key Issues

**Problem**: "API key not found" error

**Solution**: 
- Verify your API key is set correctly
- Check environment variable: `echo $BLACKBOX_API_KEY`
- Try using `--api-key` flag directly

### Connection Issues

**Problem**: "Request failed" or timeout errors

**Solution**:
- Check your internet connection
- Verify Blackbox AI API is accessible
- Try increasing timeout in the code if needed

### Import Errors

**Problem**: "ModuleNotFoundError: No module named 'rich'"

**Solution**:
```bash
pip install -r requirements.txt
```

### Permission Issues

**Problem**: Permission denied when creating symbolic link

**Solution**:
```bash
# Use sudo for system-wide installation
sudo ln -s $(pwd)/blackbox_cli.py /usr/local/bin/blackbox-cli

# Or use user-local bin directory
mkdir -p ~/.local/bin
ln -s $(pwd)/blackbox_cli.py ~/.local/bin/blackbox-cli
# Add ~/.local/bin to PATH if not already
```

## 📝 Examples

### Example 1: Generate a Web Scraper

```bash
blackbox-cli generate "Python web scraper using BeautifulSoup to extract article titles from a news website" --language python
```

### Example 2: Debug a Function

```bash
blackbox-cli debug "def divide(a, b): return a / b" --error "ZeroDivisionError: division by zero"
```

### Example 3: Learn a New Concept

```bash
blackbox-cli chat "Explain the difference between async/await and promises in JavaScript with examples"
```

### Example 4: Interactive Development Session

```bash
blackbox-cli interactive

# In interactive mode:
You: /code Create a FastAPI endpoint for user registration
Blackbox AI: [generates code]

You: /explain the password hashing part
Blackbox AI: [explains password hashing]

You: How can I add email validation?
Blackbox AI: [provides email validation solution]
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is part of the [Awesome LLM Apps](https://github.com/Shubhamsaboo/awesome-llm-apps) repository.

## 🙏 Acknowledgments

- Built with [Blackbox AI](https://www.blackbox.ai/)
- Terminal UI powered by [Rich](https://github.com/Textualize/rich)
- Part of the Awesome LLM Apps collection

## 🔗 Related Projects

Check out other AI agents in the [Awesome LLM Apps](https://github.com/Shubhamsaboo/awesome-llm-apps) repository:
- AI Travel Agent
- AI Research Agent
- AI Data Analysis Agent
- And many more!

## 📞 Support

For issues and questions:
- Open an issue on [GitHub](https://github.com/Shubhamsaboo/awesome-llm-apps/issues)
- Check existing documentation
- Review troubleshooting section

---

**Happy Coding with Blackbox AI! 🚀**
