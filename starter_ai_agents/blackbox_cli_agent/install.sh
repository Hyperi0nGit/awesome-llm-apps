#!/bin/bash

# Blackbox AI CLI Installation Script
# This script installs the Blackbox AI CLI tool on Ubuntu/Linux systems

set -e

echo "🚀 Installing Blackbox AI CLI..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "⚠️  pip3 not found. Installing pip..."
    
    # Try to install pip based on the system
    if command -v apt-get &> /dev/null; then
        sudo apt-get update
        sudo apt-get install -y python3-pip
    elif command -v dnf &> /dev/null; then
        sudo dnf install -y python3-pip
    elif command -v yum &> /dev/null; then
        sudo yum install -y python3-pip
    else
        echo "❌ Could not install pip. Please install it manually."
        exit 1
    fi
fi

echo "✓ pip3 found"

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

echo ""
echo "✓ Dependencies installed"

# Make script executable
chmod +x blackbox_cli.py

# Ask user if they want to install globally
echo ""
read -p "Do you want to install blackbox-cli globally? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Check if ~/.local/bin exists, create if not
    if [ ! -d "$HOME/.local/bin" ]; then
        mkdir -p "$HOME/.local/bin"
        echo "✓ Created ~/.local/bin directory"
    fi
    
    # Create symbolic link
    ln -sf "$(pwd)/blackbox_cli.py" "$HOME/.local/bin/blackbox-cli"
    echo "✓ Created symbolic link at ~/.local/bin/blackbox-cli"
    
    # Check if ~/.local/bin is in PATH
    if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
        echo ""
        echo "⚠️  ~/.local/bin is not in your PATH"
        echo "Add the following line to your ~/.bashrc or ~/.zshrc:"
        echo ""
        echo "    export PATH=\"\$HOME/.local/bin:\$PATH\""
        echo ""
        echo "Then run: source ~/.bashrc (or source ~/.zshrc)"
    fi
fi

# Setup API key
echo ""
echo "🔑 API Key Setup"
echo ""

if [ -z "$BLACKBOX_API_KEY" ]; then
    echo "BLACKBOX_API_KEY environment variable is not set."
    echo ""
    read -p "Do you want to set it now? (y/n) " -n 1 -r
    echo ""
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter your Blackbox AI API key: " api_key
        
        # Determine which shell config file to use
        if [ -f "$HOME/.zshrc" ]; then
            shell_config="$HOME/.zshrc"
        else
            shell_config="$HOME/.bashrc"
        fi
        
        echo "" >> "$shell_config"
        echo "# Blackbox AI API Key" >> "$shell_config"
        echo "export BLACKBOX_API_KEY=\"$api_key\"" >> "$shell_config"
        
        echo "✓ API key added to $shell_config"
        echo "Run: source $shell_config"
    else
        echo ""
        echo "You can set the API key later by adding this to your ~/.bashrc or ~/.zshrc:"
        echo ""
        echo "    export BLACKBOX_API_KEY=\"your_api_key_here\""
        echo ""
    fi
else
    echo "✓ BLACKBOX_API_KEY is already set"
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "Usage examples:"
echo "  python3 blackbox_cli.py chat \"Hello, Blackbox!\""
echo "  python3 blackbox_cli.py generate \"Create a Flask app\" --language python"
echo "  python3 blackbox_cli.py interactive"
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Or use the global command:"
    echo "  blackbox-cli chat \"Hello, Blackbox!\""
    echo "  blackbox-cli generate \"Create a Flask app\" --language python"
    echo "  blackbox-cli interactive"
    echo ""
fi

echo "For more information, see README.md"
echo ""
echo "🎉 Happy coding with Blackbox AI!"
