# Multi-Channel Outreach System

**Smart LinkedIn + Email outreach automation with cross-platform reply detection**

---

## What This Does

This system automates your outreach across LinkedIn and email while intelligently preventing spam:

1. **LinkedIn First**: Sends connection request + follow-up via HeyReach
2. **Email Fallback**: If no LinkedIn response after 7 days, sends emails via Instantly
3. **Smart Reply Detection**: Monitors both platforms for replies every 15 minutes
4. **Cross-Platform Sync**: When someone replies on either platform, **stops outreach on both**

**Result:** Professional, non-spammy outreach that respects your prospects' time.

---

## Quick Start

### 1. Prerequisites

- n8n instance (cloud or self-hosted)
- HeyReach account + API key
- Instantly account + API key
- Google Sheets access
- Python 3.8+ (for validation scripts)

### 2. Installation

```bash
# Clone or download this repository
git clone <your-repo-url>
cd multi-channel-outreach

# Install Python dependencies for validation scripts
pip install requests

# Copy environment template
cp .env.template .env
# Edit .env with your actual API keys and IDs
```

### 3. Setup

Follow the comprehensive setup guide: [SETUP-GUIDE.md](SETUP-GUIDE.md)

**Quick setup summary:**

1. ✅ Validate your contact CSV
2. ✅ Test API connections
3. ✅ Create campaigns in HeyReach & Instantly
4. ✅ Set up Google Sheets database
5. ✅ Import n8n workflows
6. ✅ Configure environment variables
7. ✅ Test with 2-3 contacts
8. ✅ Scale to full list

---

## Project Structure

```
.
├── README.md                          # This file
├── SETUP-GUIDE.md                     # Comprehensive setup instructions
├── outreach-system-design.md          # System architecture documentation
├── .env.template                      # Environment variables template
│
├── n8n-workflows/                     # n8n workflow JSON files (import these)
│   ├── 1-csv-import-workflow.json
│   ├── 2-linkedin-outreach-workflow.json
│   ├── 3-email-outreach-workflow.json
│   └── 4-reply-detection-sync-workflow.json
│
├── templates/                         # Message and data templates
│   ├── contacts-template.csv          # CSV format example
│   ├── linkedin-messages.md           # LinkedIn message templates
│   └── email-templates.md             # Email templates & best practices
│
└── scripts/                           # Python helper scripts
    ├── validate_contacts.py           # Validate CSV before import
    └── test_api_connections.py        # Test HeyReach & Instantly APIs
```

---

## Workflows Overview

### Workflow 1: CSV Import & Contact Initialization
- **Trigger**: Manual
- **What it does**: Imports contacts from CSV, validates them, saves to Google Sheets
- **Run when**: You have new contacts to add

### Workflow 2: LinkedIn Outreach via HeyReach
- **Trigger**: Hourly schedule
- **What it does**:
  - Adds NEW contacts to HeyReach campaign
  - Checks for LinkedIn timeouts (moves to email after 7 days)
- **Automation**: Fully automated after setup

### Workflow 3: Email Outreach via Instantly
- **Trigger**: Hourly schedule
- **What it does**: Adds LINKEDIN_NO_RESPONSE contacts to Instantly email campaign
- **Automation**: Fully automated after setup

### Workflow 4: Reply Detection & Cross-Platform Sync ⭐
- **Trigger**: Every 15 minutes
- **What it does**:
  - Checks HeyReach for LinkedIn replies
  - Checks Instantly for email replies
  - Updates contact state to REPLIED
  - **STOPS outreach on the other platform**
- **Critical**: This prevents spam!

---

## Contact States

Contacts move through these states:

```
NEW
  ↓
LINKEDIN_SENT (connection request sent)
  ↓
LINKEDIN_FOLLOWUP_SENT (follow-up sent after connection)
  ↓
├─→ REPLIED ✅ (got reply - STOP ALL)
└─→ LINKEDIN_NO_RESPONSE (after 7 days)
      ↓
    EMAIL_SENT (intro email sent)
      ↓
    EMAIL_FOLLOWUP_SENT (follow-up sent)
      ↓
    ├─→ REPLIED ✅ (got reply - STOP ALL)
    └─→ NO_RESPONSE (campaign completed)
```

---

## Usage

### Adding New Contacts

1. **Prepare CSV** using `templates/contacts-template.csv`:
   ```csv
   name,email,linkedin_url,company
   John Doe,john@example.com,https://linkedin.com/in/johndoe,Acme Inc
   ```

2. **Validate CSV**:
   ```bash
   python scripts/validate_contacts.py your-contacts.csv
   ```

3. **Import to n8n**:
   - Open Workflow 1 in n8n
   - Click "Execute Workflow"
   - Upload your CSV

4. **Monitor**:
   - Check Google Sheets for status updates
   - Watch workflow execution logs
   - Track replies in both platforms

### Testing API Connections

Before going live, test your APIs:

```bash
# Set your API keys in environment or .env file
export HEYREACH_API_KEY="your_key"
export INSTANTLY_API_KEY="your_key"

# Run test script
python scripts/test_api_connections.py
```

---

## Configuration

### Timing Parameters

Adjust these in your n8n environment variables:

| Parameter | Default | Recommended Range |
|-----------|---------|-------------------|
| `LINKEDIN_TO_EMAIL_DAYS` | 7 | 5-10 days |
| `LINKEDIN_FOLLOWUP_DAYS` | 2 | 2-3 days |
| `EMAIL_FOLLOWUP_DAYS` | 4 | 3-5 days |

### Daily Limits

Configure in HeyReach and Instantly directly:

- **LinkedIn**: 20-30 connections/day (per account)
- **Email**: 50-100 emails/day (start conservative)

---

## Best Practices

### ✅ Do This

- Start with a small test batch (2-3 contacts)
- Validate your CSV before importing
- Monitor daily for the first week
- Personalize your messages
- Test different message variations (A/B testing)
- Keep your contact list clean and up-to-date
- Respect opt-outs immediately
- Gradually increase daily limits

### ❌ Avoid This

- Importing large lists without testing
- Generic, copy-paste messages
- Ignoring API rate limits
- Sending to purchased email lists
- Spamming the same person on multiple channels
- Using spam trigger words
- Sending high volume immediately

---

## Monitoring & Metrics

### Key Metrics to Track

**LinkedIn (HeyReach):**
- Connection acceptance rate (target: >40%)
- Response rate (target: >10%)
- Accounts flagged/restricted (keep at 0)

**Email (Instantly):**
- Deliverability rate (target: >95%)
- Open rate (target: >40%)
- Reply rate (target: >5%)
- Spam complaints (keep at <0.1%)

**Overall:**
- Total contacts processed
- Replies by platform
- Cross-platform sync success rate
- Conversion rate (reply → conversation → meeting)

### Where to Monitor

1. **Google Sheets**: Real-time contact status
2. **n8n Dashboard**: Workflow execution logs
3. **HeyReach**: LinkedIn campaign metrics
4. **Instantly**: Email campaign metrics

---

## Troubleshooting

### Quick Fixes

**Workflows not running?**
- Check if workflows are activated
- Verify environment variables are set
- Check n8n execution logs

**Contacts not being added?**
- Validate API keys with test script
- Check campaign IDs are correct
- Review API rate limits

**Replies not detected?**
- Check Workflow 4 execution logs
- Verify API response structure (may need adjustment)
- Increase polling frequency if needed

**Full troubleshooting guide:** See [SETUP-GUIDE.md](SETUP-GUIDE.md#troubleshooting-guide)

---

## Advanced Customization

### Adding More Sequence Steps

To add more LinkedIn or email steps:

1. Add them directly in HeyReach/Instantly (not in n8n)
2. The n8n workflows just add contacts to campaigns
3. The platforms handle the sequence automatically

### Multiple Campaigns

To run multiple campaigns:

1. Duplicate the workflows
2. Use different campaign IDs
3. Use different Google Sheets (or tabs)
4. Name workflows clearly: "Campaign A - LinkedIn Outreach"

### Custom Fields

To add more personalization:

1. Add columns to your CSV
2. Update the enrichment script in Workflow 1
3. Map variables in HeyReach/Instantly

---

## Compliance & Legal

⚠️ **Important**: You are responsible for compliance with:

- **GDPR** (EU): Get consent, honor opt-outs, maintain records
- **CAN-SPAM** (US): Include unsubscribe, honor opt-outs within 10 days
- **CASL** (Canada): Get consent before sending
- **LinkedIn Terms**: Don't use automation that violates ToS
- **Local laws**: Check your jurisdiction

This system provides the tools, but **you must ensure legal compliance**.

Consult with legal counsel if uncertain.

---

## Support

### Resources

- [Setup Guide](SETUP-GUIDE.md) - Comprehensive setup instructions
- [System Design](outreach-system-design.md) - Architecture documentation
- [HeyReach API Docs](https://documenter.getpostman.com/view/23808049/2sA2xb5F75)
- [Instantly API Docs](https://developer.instantly.ai/)
- [n8n Documentation](https://docs.n8n.io/)

### Getting Help

1. Check workflow execution logs in n8n
2. Review the troubleshooting section
3. Run validation scripts
4. Check API status pages
5. Contact platform support for API issues

---

## License

This project is provided as-is for educational and business use.

---

## Contributing

Improvements welcome! Areas for contribution:

- Additional validation scripts
- Enhanced error handling
- More message templates
- Metrics dashboard
- Additional integrations

---

## Changelog

### Version 1.0 (2025-12-19)
- Initial release
- 4 n8n workflows
- HeyReach + Instantly integration
- Cross-platform reply detection
- Google Sheets database
- Python validation scripts
- Comprehensive documentation

---

## What's Next?

1. Follow the [SETUP-GUIDE.md](SETUP-GUIDE.md)
2. Test with a small batch
3. Monitor and optimize
4. Scale gradually
5. Track your metrics
6. Keep improving your messaging

**Good luck with your outreach! 🚀**

---

**Built with:** n8n, HeyReach, Instantly, Google Sheets, Python
