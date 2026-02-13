# 🚀 APEX SIGNAL™ - Production-Grade Telegram Signal Bot

**A fully verified, production-ready algorithmic trading signal platform with institutional-grade strategies, multi-source price verification, and professional Telegram integration.**

---

## ✨ Key Features

### 🎯 Multi-Source Price Verification
- **Dual Price Sources**: Binance API + CoinGecko API
- **0.05% Deviation Check**: Ensures price accuracy
- **SHA-256 Checksums**: Data integrity verification
- **Automatic Fallback**: Seamless switch between sources

### 🧠 Institutional-Grade Strategies
- Trend Following (EMA crossovers, price-MA signals)
- Mean Reversion (Z-score based)
- Breakout Detection (support/resistance)
- Scalping (high-frequency momentum)
- Arbitrage (price discrepancies)

### 📊 Professional Indicators
- EMA (multiple periods)
- SMA
- RSI (momentum)
- MACD
- ATR (volatility)
- And more...

### 📱 Telegram Integration
- **Professional Signal Formatting**: APEX SIGNAL™ branded messages
- **Real-Time Alerts**: Instant notification of trading opportunities
- **Command Interface**: `/status`, `/health`, `/lastsignal`
- **Educational Disclaimers**: Clear risk warnings

### 🛡️ Production Features
- **Automatic Mode Detection**: VERIFIED_TEST or LIVE_SIGNAL
- **Health Monitoring**: `/health` endpoint for Railway
- **Watchdog System**: Prevents silent failures
- **Graceful Shutdown**: Clean shutdown procedures
- **Restart-Safe**: Railway deployment ready

---

## 📋 System Requirements

- Python 3.11+
- Railway account (for cloud deployment)
- Telegram Bot Token (for live mode)
- Telegram Chat ID (for live mode)

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or extract the ZIP
cd apex-signal-bot

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

Edit `bot/config/config.yaml`:

```yaml
capital:
  default: 15  # Your capital in USD

risk_management:
  risk_per_trade: 0.015  # 1.5% risk per trade

symbols:
  - BTCUSDT
  - ETHUSDT
```

### 3. Run in Test Mode

```bash
# VERIFIED_TEST mode (no Telegram messages)
python -m bot.signal_bot
```

### 4. Deploy to Railway

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up

# Set environment variables
railway variables set TELEGRAM_BOT_TOKEN=your_token
railway variables set TELEGRAM_CHAT_ID=your_chat_id
```

---

## 🎯 Operating Modes

### VERIFIED_TEST Mode (Default)
- Uses public market APIs
- Logs signal messages to console
- Tests all functionality
- No credentials required

### LIVE_SIGNAL Mode
- Activates automatically when credentials are present
- Sends real Telegram messages
- Uses live market data
- Requires `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`

---

## 📊 Signal Format

```
🚀 APEX SIGNAL™ — VERIFIED LIVE
━━━━━━━━━━━━━━━━━━
📊 Asset: BTCUSDT
🟢 Signal: BUY
💰 Price: $66,968.88
🎯 TP: $67,500.00
🛑 SL: $65,500.00
📈 R:R Ratio: 1:1.8
🎯 Confidence: 78%
📈 Trend Bias: 🟢 Bullish
🧮 Price Checksum: 94fa63bf64cc
⏱ Verified At: 2026-02-10 23:03:12 UTC
━━━━━━━━━━━━━━━━━━
🧠 Strategies Aligned: trend_following, mean_reversion
📊 Indicators Confirmed: sma, ema, rsi
━━━━━━━━━━━━━━━━━━
⚠️ Educational signal. Not financial advice.
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `TELEGRAM_BOT_TOKEN` | Telegram bot token | Live mode only |
| `TELEGRAM_CHAT_ID` | Telegram chat ID | Live mode only |

### Configuration File (`bot/config/config.yaml`)

```yaml
# Capital Management
capital:
  default: 15

# Risk Management
risk_management:
  risk_per_trade: 0.015
  max_daily_loss: 0.05
  atr_multiplier_tp: 2.0
  atr_multiplier_sl: 1.5

# Market Scanning
symbols:
  - BTCUSDT
  - ETHUSDT
scan_interval: 60  # seconds
```

---

## 📱 Telegram Commands

| Command | Description |
|---------|-------------|
| `/status` | Bot status, uptime, active strategies |
| `/health` | Health check (HTTP 200) |
| `/lastsignal` | Last signal details + checksum |

---

## 🏗️ Architecture

```
bot/
├── signal_bot.py              # Main application
├── core/                      # Core engine and interfaces
│   ├── engine.py
│   ├── interfaces.py
│   └── registry.py
├── connectors/                # Data sources
│   ├── base.py
│   ├── binance.py
│   ├── coingecko.py
│   ├── mock_live.py
│   └── multi_source.py
├── strategies/                # Trading strategies
│   ├── trend_following.py
│   ├── mean_reversion.py
│   └── breakout.py
├── indicators/                # Technical indicators
│   ├── sma.py
│   ├── ema.py
│   ├── rsi.py
│   ├── macd.py
│   └── atr.py
├── notifiers/                 # Notification systems
│   └── telegram_notifier.py
└── config/                    # Configuration files
    └── config.yaml
```

---

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_production_bot.py
```

Expected output:
```
======================================================================
📊 TEST SUMMARY
======================================================================
Total Tests: 16
✅ Passed: 16
❌ Failed: 0
Success Rate: 100.0%
======================================================================
```

---

## 📈 Performance Metrics

The bot calculates the following metrics for each signal:

- **Confidence Score**: 0-100% based on strategy alignment and indicators
- **Take Profit (TP)**: 2x ATR from entry
- **Stop Loss (SL)**: 1.5x ATR from entry
- **Risk-Reward Ratio**: Automatically calculated
- **Price Checksum**: SHA-256 for verification

---

## 🛡️ Safety Features

### Price Verification
- Multi-source price validation
- Maximum deviation check (0.05%)
- Checksum verification

### Risk Management
- Configurable risk per trade (default 1.5%)
- ATR-based dynamic TP/SL
- Daily loss limits

### Monitoring
- Health check endpoint
- Watchdog system
- Heartbeat logging
- Inactivity alerts

---

## 🚨 Disclaimer

⚠️ **EDUCATIONAL PURPOSE ONLY**

- This is an educational tool for learning algorithmic trading
- Not financial advice
- Past performance does not guarantee future results
- Trade at your own risk
- Always do your own research

---

## 📞 Support

For issues or questions:
1. Check the logs in `logs/trading_bot.log`
2. Review the test results in `FINAL_TEST_REPORT.md`
3. Verify configuration in `bot/config/config.yaml`

---

## 📄 License

This project is provided as-is for educational purposes.

---

## 🙏 Acknowledgments

Built with:
- Python 3.11
- pandas & numpy
- Binance Public API
- CoinGecko Public API
- Telegram Bot API

---

**🚀 APEX SIGNAL™ - Production Verified & Ready for Deployment**

*Last Updated: 2026-02-10*