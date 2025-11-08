#!/usr/bin/env python3
"""
Blackbox AI CLI - Command-line interface for Blackbox AI
Integrate Blackbox AI capabilities directly into your Ubuntu terminal
"""

import os
import sys
import json
import argparse
import requests
from typing import Optional, Dict, Any
from pathlib import Path

try:
    from rich.console import Console
    from rich.markdown import Markdown
    from rich.panel import Panel
    from rich.prompt import Prompt
    from rich.syntax import Syntax
    from rich import print as rprint
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("Warning: 'rich' library not found. Install it for better formatting: pip install rich")

class BlackboxAI:
    """Blackbox AI API client"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("BLACKBOX_API_KEY")
        self.base_url = "https://api.blackbox.ai/v1"
        self.console = Console() if RICH_AVAILABLE else None
        
        if not self.api_key:
            self._print_error("API key not found. Set BLACKBOX_API_KEY environment variable or use --api-key flag.")
            sys.exit(1)
    
    def _print_error(self, message: str):
        """Print error message"""
        if self.console:
            self.console.print(f"[bold red]Error:[/bold red] {message}")
        else:
            print(f"Error: {message}")
    
    def _print_success(self, message: str):
        """Print success message"""
        if self.console:
            self.console.print(f"[bold green]✓[/bold green] {message}")
        else:
            print(f"✓ {message}")
    
    def _print_info(self, message: str):
        """Print info message"""
        if self.console:
            self.console.print(f"[bold blue]ℹ[/bold blue] {message}")
        else:
            print(f"ℹ {message}")
    
    def chat(self, message: str, model: str = "gpt-4o") -> Optional[str]:
        """Send a chat message to Blackbox AI"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messages": [
                    {"role": "user", "content": message}
                ],
                "model": model,
                "stream": False
            }
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("choices", [{}])[0].get("message", {}).get("content", "")
            else:
                self._print_error(f"API request failed with status {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            self._print_error(f"Request failed: {str(e)}")
            return None
        except Exception as e:
            self._print_error(f"Unexpected error: {str(e)}")
            return None
    
    def generate_code(self, prompt: str, language: Optional[str] = None) -> Optional[str]:
        """Generate code from a natural language prompt"""
        code_prompt = f"Generate {language + ' ' if language else ''}code for: {prompt}"
        if language:
            code_prompt += f"\n\nPlease provide only the {language} code with appropriate comments."
        
        return self.chat(code_prompt)
    
    def search_code(self, query: str) -> Optional[str]:
        """Search for code solutions"""
        search_prompt = f"Search and provide code examples for: {query}\n\nProvide practical, working code examples with explanations."
        return self.chat(search_prompt)
    
    def explain_code(self, code: str) -> Optional[str]:
        """Explain what a piece of code does"""
        explain_prompt = f"Explain the following code in detail:\n\n```\n{code}\n```"
        return self.chat(explain_prompt)
    
    def debug_code(self, code: str, error: Optional[str] = None) -> Optional[str]:
        """Help debug code"""
        debug_prompt = f"Debug the following code:\n\n```\n{code}\n```"
        if error:
            debug_prompt += f"\n\nError message: {error}"
        debug_prompt += "\n\nProvide the corrected code and explain the issues."
        return self.chat(debug_prompt)


def display_response(response: str, console: Optional[Console] = None, code_only: bool = False):
    """Display the API response with formatting"""
    if not response:
        return
    
    if code_only:
        # Extract code blocks from markdown
        lines = response.split('\n')
        in_code_block = False
        code_lines = []
        
        for line in lines:
            if line.strip().startswith('```'):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                code_lines.append(line)
        
        if code_lines:
            print('\n'.join(code_lines))
        else:
            print(response)
        return
    
    if console and RICH_AVAILABLE:
        # Try to render as markdown
        try:
            md = Markdown(response)
            console.print(md)
        except:
            console.print(response)
    else:
        print(response)


def interactive_mode(client: BlackboxAI):
    """Run interactive REPL mode"""
    console = client.console
    
    if console:
        console.print(Panel.fit(
            "[bold cyan]Blackbox AI Interactive Mode[/bold cyan]\n"
            "Type your questions or commands. Use 'exit' or 'quit' to leave.\n"
            "Commands: /code <prompt>, /search <query>, /explain <code>, /debug <code>",
            border_style="cyan"
        ))
    else:
        print("\n=== Blackbox AI Interactive Mode ===")
        print("Type your questions or commands. Use 'exit' or 'quit' to leave.")
        print("Commands: /code <prompt>, /search <query>, /explain <code>, /debug <code>\n")
    
    while True:
        try:
            if console:
                user_input = Prompt.ask("\n[bold green]You[/bold green]")
            else:
                user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'q']:
                client._print_info("Goodbye!")
                break
            
            # Handle special commands
            if user_input.startswith('/code '):
                prompt = user_input[6:].strip()
                if console:
                    console.print("\n[bold yellow]Generating code...[/bold yellow]")
                else:
                    print("\nGenerating code...")
                response = client.generate_code(prompt)
            elif user_input.startswith('/search '):
                query = user_input[8:].strip()
                if console:
                    console.print("\n[bold yellow]Searching...[/bold yellow]")
                else:
                    print("\nSearching...")
                response = client.search_code(query)
            elif user_input.startswith('/explain '):
                code = user_input[9:].strip()
                if console:
                    console.print("\n[bold yellow]Explaining code...[/bold yellow]")
                else:
                    print("\nExplaining code...")
                response = client.explain_code(code)
            elif user_input.startswith('/debug '):
                code = user_input[7:].strip()
                if console:
                    console.print("\n[bold yellow]Debugging...[/bold yellow]")
                else:
                    print("\nDebugging...")
                response = client.debug_code(code)
            else:
                # Regular chat
                if console:
                    console.print("\n[bold yellow]Thinking...[/bold yellow]")
                else:
                    print("\nThinking...")
                response = client.chat(user_input)
            
            if response:
                if console:
                    console.print("\n[bold cyan]Blackbox AI:[/bold cyan]")
                else:
                    print("\nBlackbox AI:")
                display_response(response, console)
            
        except KeyboardInterrupt:
            print("\n")
            client._print_info("Use 'exit' or 'quit' to leave interactive mode.")
        except EOFError:
            break


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Blackbox AI CLI - Integrate AI capabilities into your terminal",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Chat with Blackbox AI
  blackbox-cli chat "How do I reverse a string in Python?"
  
  # Generate code
  blackbox-cli generate "Create a REST API endpoint in Flask" --language python
  
  # Search for code examples
  blackbox-cli search "binary search algorithm in Python"
  
  # Interactive mode
  blackbox-cli interactive
  
  # Explain code
  blackbox-cli explain "def fib(n): return n if n <= 1 else fib(n-1) + fib(n-2)"
  
  # Debug code
  blackbox-cli debug "print('Hello World'" --error "SyntaxError: unexpected EOF"
        """
    )
    
    parser.add_argument(
        "--api-key",
        help="Blackbox AI API key (or set BLACKBOX_API_KEY env var)",
        default=None
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Chat command
    chat_parser = subparsers.add_parser("chat", help="Chat with Blackbox AI")
    chat_parser.add_argument("message", help="Your message or question")
    chat_parser.add_argument("--model", default="gpt-4o", help="Model to use (default: gpt-4o)")
    
    # Generate command
    gen_parser = subparsers.add_parser("generate", help="Generate code from description")
    gen_parser.add_argument("prompt", help="Description of what code to generate")
    gen_parser.add_argument("--language", "-l", help="Programming language")
    gen_parser.add_argument("--code-only", action="store_true", help="Output only code without explanations")
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search for code solutions")
    search_parser.add_argument("query", help="What to search for")
    
    # Explain command
    explain_parser = subparsers.add_parser("explain", help="Explain code")
    explain_parser.add_argument("code", help="Code to explain")
    
    # Debug command
    debug_parser = subparsers.add_parser("debug", help="Debug code")
    debug_parser.add_argument("code", help="Code to debug")
    debug_parser.add_argument("--error", help="Error message (optional)")
    
    # Interactive command
    interactive_parser = subparsers.add_parser("interactive", help="Start interactive mode")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Initialize client
    client = BlackboxAI(api_key=args.api_key)
    
    # Execute command
    if args.command == "chat":
        response = client.chat(args.message, model=args.model)
        if response:
            display_response(response, client.console)
    
    elif args.command == "generate":
        response = client.generate_code(args.prompt, language=args.language)
        if response:
            display_response(response, client.console, code_only=args.code_only)
    
    elif args.command == "search":
        response = client.search_code(args.query)
        if response:
            display_response(response, client.console)
    
    elif args.command == "explain":
        response = client.explain_code(args.code)
        if response:
            display_response(response, client.console)
    
    elif args.command == "debug":
        response = client.debug_code(args.code, error=args.error)
        if response:
            display_response(response, client.console)
    
    elif args.command == "interactive":
        interactive_mode(client)


if __name__ == "__main__":
    main()
