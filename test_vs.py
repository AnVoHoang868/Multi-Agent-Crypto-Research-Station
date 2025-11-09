# test_vscode.py
import sys
import os
from dotenv import load_dotenv

print("=" * 60)
print("VS Code Environment Test")
print("=" * 60)
print()

# Test 1: Python path
print("1. Python Interpreter:")
print(f"   {sys.executable}")
print()

# Test 2: Python version
print("2. Python Version:")
print(f"   {sys.version}")
print()

# Test 3: Packages
print("3. Testing Package Imports:")
try:
    import openai
    print("   ✅ openai")
except ImportError as e:
    print(f"   ❌ openai: {e}")

try:
    import anthropic
    print("   ✅ anthropic")
except ImportError as e:
    print(f"   ❌ anthropic: {e}")

try:
    import aiohttp
    print("   ✅ aiohttp")
except ImportError as e:
    print(f"   ❌ aiohttp: {e}")

try:
    import fastapi
    print("   ✅ fastapi")
except ImportError as e:
    print(f"   ❌ fastapi: {e}")

try:
    import pydantic
    print("   ✅ pydantic")
except ImportError as e:
    print(f"   ❌ pydantic: {e}")

try:
    import httpx
    print("   ✅ httpx")
except ImportError as e:
    print(f"   ❌ httpx: {e}")

print()

# Test 4: Environment variables
print("4. Testing .env File:")
load_dotenv()

deepseek_key = os.getenv("DEEPSEEK_API_KEY")
tavily_key = os.getenv("TAVILY_API_KEY")

if deepseek_key and not deepseek_key.startswith("your-"):
    print(f"   ✅ DEEPSEEK_API_KEY: {deepseek_key[:15]}...")
else:
    print("   ❌ DEEPSEEK_API_KEY not configured")

if tavily_key and not tavily_key.startswith("your-"):
    print(f"   ✅ TAVILY_API_KEY: {tavily_key[:15]}...")
else:
    print("   ❌ TAVILY_API_KEY not configured")

print()
print("=" * 60)
print("🎉 Setup Complete! Ready for Day 2!")
print("=" * 60)