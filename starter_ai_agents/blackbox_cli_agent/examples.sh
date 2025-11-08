#!/bin/bash

# Blackbox AI CLI - Usage Examples
# This script demonstrates various ways to use the Blackbox AI CLI

echo "🎯 Blackbox AI CLI - Usage Examples"
echo "===================================="
echo ""

# Check if API key is set
if [ -z "$BLACKBOX_API_KEY" ]; then
    echo "⚠️  Warning: BLACKBOX_API_KEY is not set"
    echo "Set it with: export BLACKBOX_API_KEY='your_api_key_here'"
    echo ""
    exit 1
fi

CLI_CMD="python3 blackbox_cli.py"

echo "1️⃣  Chat Example"
echo "----------------"
echo "Command: $CLI_CMD chat \"What is the difference between list and tuple in Python?\""
echo ""
# Uncomment to run:
# $CLI_CMD chat "What is the difference between list and tuple in Python?"
echo ""

echo "2️⃣  Code Generation Example"
echo "----------------------------"
echo "Command: $CLI_CMD generate \"Create a function to calculate factorial\" --language python"
echo ""
# Uncomment to run:
# $CLI_CMD generate "Create a function to calculate factorial" --language python
echo ""

echo "3️⃣  Code Generation (Code Only)"
echo "--------------------------------"
echo "Command: $CLI_CMD generate \"Quick sort algorithm\" --language python --code-only"
echo ""
# Uncomment to run:
# $CLI_CMD generate "Quick sort algorithm" --language python --code-only
echo ""

echo "4️⃣  Search Example"
echo "-------------------"
echo "Command: $CLI_CMD search \"how to read JSON file in Python\""
echo ""
# Uncomment to run:
# $CLI_CMD search "how to read JSON file in Python"
echo ""

echo "5️⃣  Explain Code Example"
echo "-------------------------"
echo "Command: $CLI_CMD explain \"lambda x: x**2\""
echo ""
# Uncomment to run:
# $CLI_CMD explain "lambda x: x**2"
echo ""

echo "6️⃣  Debug Code Example"
echo "-----------------------"
echo "Command: $CLI_CMD debug \"for i in range(10) print(i)\" --error \"SyntaxError\""
echo ""
# Uncomment to run:
# $CLI_CMD debug "for i in range(10) print(i)" --error "SyntaxError"
echo ""

echo "7️⃣  Interactive Mode"
echo "---------------------"
echo "Command: $CLI_CMD interactive"
echo ""
echo "In interactive mode, you can:"
echo "  - Type regular questions for chat"
echo "  - Use /code <prompt> to generate code"
echo "  - Use /search <query> to search"
echo "  - Use /explain <code> to explain code"
echo "  - Use /debug <code> to debug"
echo "  - Type 'exit' or 'quit' to leave"
echo ""

echo "8️⃣  Piping Output to File"
echo "--------------------------"
echo "Command: $CLI_CMD generate \"Flask hello world\" --code-only > app.py"
echo ""
# Uncomment to run:
# $CLI_CMD generate "Flask hello world" --code-only > app.py
echo ""

echo "9️⃣  Using Different Models"
echo "---------------------------"
echo "Command: $CLI_CMD chat \"Explain async/await\" --model gpt-4o"
echo ""
# Uncomment to run:
# $CLI_CMD chat "Explain async/await" --model gpt-4o
echo ""

echo "🔟 Chaining Commands"
echo "--------------------"
echo "Command: $CLI_CMD generate \"Python web scraper\" --code-only | head -20"
echo ""
# Uncomment to run:
# $CLI_CMD generate "Python web scraper" --code-only | head -20
echo ""

echo "✅ Examples complete!"
echo ""
echo "To run these examples, uncomment the commands in this script"
echo "or copy and paste them into your terminal."
echo ""
echo "For more information, run: $CLI_CMD --help"
