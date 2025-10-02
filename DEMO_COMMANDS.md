# 🚀 Demo Commands - LLM Trading Agents

Quick reference for running clean demonstrations.

## 📋 Quick Commands

### **Clean Terminal Output (Recommended for Demos)**
```powershell
$env:LLM_PROVIDER='mock' ; uv run python main.py --quiet
```
✨ Shows only beautiful tables and results - no log messages!

### **With Full Logs (for Debugging)**
```powershell
$env:LLM_PROVIDER='mock' ; uv run python main.py
```
Shows all detailed logging information.

### **Real AI with Clean Output**
```powershell
$env:LLM_PROVIDER='openrouter' ; uv run python main.py --quiet
```
⏱️ Takes ~12 minutes but shows real AI reasoning (clean output).

### **Real AI with Full Logs**
```powershell
$env:LLM_PROVIDER='openrouter' ; uv run python main.py
```
Full detailed logs with real AI decision-making.

---

## 🎯 Mode Comparison

| Mode | Speed | Output | Use Case |
|------|-------|--------|----------|
| `mock --quiet` | 30s | Clean tables only | **Best for presentations** |
| `mock` (normal) | 30s | Tables + logs | Debugging |
| `openrouter --quiet` | 12min | Clean tables + AI reasoning | **Live AI demo** |
| `openrouter` (normal) | 12min | Full logs + AI | Development |

---

## 💡 Tips

- **For tomorrow's presentation**: Use `--quiet` mode to keep terminal clean
- **Quick demo**: Mock mode (30 seconds)
- **Impressive demo**: OpenRouter mode (12 minutes) - shows real AI thinking
- **Screenshots**: Run quiet mode and capture the beautiful tables
- **Debugging**: Remove `--quiet` to see what's happening behind the scenes

---

## 📊 What You'll See (Quiet Mode)

✅ Beautiful banner  
✅ Market price tables with color-coded arrows (↑↓→)  
✅ Agent names and full reasoning  
✅ Portfolio performance panels  
✅ Active positions with P&L  
✅ Trade execution boxes with emojis  
✅ Final results summary  

❌ No timestamp logs  
❌ No debug messages  
❌ No INFO/DEBUG noise  

---

## 🎓 For Dissertation Presentation

**Recommended flow:**
1. Start with `mock --quiet` (30s quick demo)
2. Explain the architecture while it runs
3. Show the clean output
4. If time permits, run `openrouter --quiet` to show real AI

Good luck with your presentation! 🚀
